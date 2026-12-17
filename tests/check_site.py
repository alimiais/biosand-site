#!/usr/bin/env python3
"""Check the built site: pages, relative links, language switch, and editorial limits."""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

FORBIDDEN = [
    "علمٌ سعودي",
    "يصنع مستقبل الرعاية",
    "الحرس الوطني",
    "MNGHA",
    "نوبكو",
    "NUPCO",
    "لايفيرا",
    "Lifera",
    "الألف ميل",
    "1000 Mile",
    "سامر",
    "العايدي",
    "العقيلي",
    "مليون",
    "ريال",
    "Arena",
    "مصنع",
    "factory",
    "جينالايف",
    "Centogene",
]

ARABIC_DIGITS = re.compile(r"[\u0660-\u0669\u06F0-\u06F9]")


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.attrs = []
        self.h1 = 0
        self.text = []

    def handle_starttag(self, tag, attrs):
        self.attrs.append((tag, dict(attrs)))
        if tag == "h1":
            self.h1 += 1

    def handle_data(self, data):
        self.text.append(data)


def resolve(page: Path, url: str) -> Path | None:
    if not url or url.startswith(("mailto:", "tel:", "javascript:", "data:")):
        return None
    if url.startswith("#"):
        return page
    path = url.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return page
    if path.startswith(("http://", "https://", "//")):
        raise AssertionError(f"Absolute URL in {page.relative_to(DIST)}: {url}")
    if path.startswith("/"):
        raise AssertionError(f"Root-absolute path in {page.relative_to(DIST)}: {url}")
    target = (page.parent / path).resolve()
    if target.is_dir():
        target = target / "index.html"
    return target


def main() -> int:
    html_files = sorted(DIST.rglob("*.html"))
    if len(html_files) < 21:
        raise AssertionError(f"Expected at least 21 HTML files, found {len(html_files)}")
    if (DIST / "CNAME").exists() or (ROOT / "CNAME").exists():
        raise AssertionError("CNAME must not be added in this version")
    workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
    for needle in ("actions/deploy-pages", "actions/upload-pages-artifact", "actions/configure-pages"):
        if needle not in workflow:
            raise AssertionError(f"Workflow is missing {needle}")

    pages = {}
    for path in html_files:
        parser = Collector()
        text = path.read_text(encoding="utf-8")
        parser.feed(text)
        pages[path] = (parser, text)
        if ARABIC_DIGITS.search(text):
            raise AssertionError(f"Arabic-Indic digits in {path.relative_to(DIST)}")
        for phrase in FORBIDDEN:
            if phrase.lower() in text.lower():
                raise AssertionError(f"Forbidden phrase {phrase!r} in {path.relative_to(DIST)}")
        for external in re.findall(r"https?://[^\"'\s]+", text):
            if not external.startswith("https://schema.org"):
                raise AssertionError(f"Unexpected external URL {external} in {path.relative_to(DIST)}")

    content_pages = [path for path in pages if path.name == "index.html"]
    for path, (parser, text) in pages.items():
        if path.name != "index.html":
            continue
        html_tag = next(attrs for tag, attrs in parser.attrs if tag == "html")
        lang = html_tag.get("lang")
        direction = html_tag.get("dir")
        if lang == "ar" and direction != "rtl":
            raise AssertionError(f"{path} should be rtl")
        if lang == "en" and direction != "ltr":
            raise AssertionError(f"{path} should be ltr")
        if parser.h1 != 1:
            raise AssertionError(f"{path.relative_to(DIST)} has {parser.h1} h1 elements")
        switch = [
            attrs for tag, attrs in parser.attrs
            if tag == "a" and attrs.get("class") == "lang"
        ]
        if len(switch) != 1:
            raise AssertionError(f"{path} is missing the language switch")
        target = resolve(path, switch[0]["href"])
        if target is None or target not in pages:
            raise AssertionError(f"Language switch from {path.relative_to(DIST)} does not resolve")
        back = Collector()
        back.feed(pages[target][1])
        back_switch = next(attrs for tag, attrs in back.attrs if tag == "a" and attrs.get("class") == "lang")
        back_target = resolve(target, back_switch["href"])
        if back_target != path:
            raise AssertionError(f"Language switch does not round-trip for {path.relative_to(DIST)}")
        for tag, attrs in parser.attrs:
            for key in ("href", "src", "content"):
                if key not in attrs:
                    continue
                if key == "content" and tag != "meta":
                    continue
                url = attrs[key]
                if tag == "meta" and not url.startswith((".", "/")) and "://" not in url and not url.endswith((".jpg", ".png", ".webp", ".svg")):
                    continue
                if tag == "meta" and "://" in url:
                    continue
                if tag == "link" and attrs.get("rel") in {"canonical", "alternate"} and url in {"./", ""}:
                    continue
                if tag == "link" and attrs.get("rel") in {"canonical", "alternate"}:
                    resolved = resolve(path, url)
                    if resolved is not None and resolved not in pages and not url.endswith("/"):
                        raise AssertionError(f"Bad {attrs.get('rel')} link in {path.relative_to(DIST)}: {url}")
                if tag in {"a", "img", "script", "link"} and key in {"href", "src"}:
                    if tag == "link" and attrs.get("rel") in {"canonical", "alternate", "preload"}:
                        if attrs.get("rel") == "preload":
                            font = resolve(path, url.split("?")[0]) if not url.startswith("http") else None
                            if font is not None and not font.is_file():
                                raise AssertionError(f"Missing preload {url} from {path.relative_to(DIST)}")
                        elif attrs.get("rel") in {"canonical", "alternate"}:
                            resolved = resolve(path, url)
                            if resolved is not None and not resolved.is_file() and url not in {"./", ""}:
                                # directory links are normalised to index.html
                                if not resolved.is_file():
                                    raise AssertionError(f"Missing {url} from {path.relative_to(DIST)}")
                        continue
                    resolved = resolve(path, url)
                    if resolved is None:
                        continue
                    if not resolved.is_file():
                        raise AssertionError(f"Missing {url} from {path.relative_to(DIST)}")
            if tag == "source" and "srcset" in attrs:
                resolved = resolve(path, attrs["srcset"])
                if resolved is None or not resolved.is_file():
                    raise AssertionError(f"Missing image {attrs['srcset']} from {path.relative_to(DIST)}")
            if tag == "img" and not attrs.get("alt"):
                raise AssertionError(f"Image without alt in {path.relative_to(DIST)}")

    contact_ar = DIST / "contact" / "index.html"
    contact_en = DIST / "en" / "contact" / "index.html"
    for path, token in ((contact_ar, "[البريد الإلكتروني]"), (contact_en, "[Email]")):
        if token not in path.read_text(encoding="utf-8"):
            raise AssertionError(f"Contact placeholder missing in {path.relative_to(DIST)}")
    home = (DIST / "index.html").read_text(encoding="utf-8")
    if 'lang="ar"' not in home or 'dir="rtl"' not in home:
        raise AssertionError("Arabic home is not the site root")
    if "GenSAND" not in home or "AiSAND" not in home or "ProSAND" not in home:
        raise AssertionError("Home is missing a division")
    gensand = DIST / "divisions" / "gensand" / "index.html"
    aisand = DIST / "divisions" / "aisand" / "index.html"
    prosand = DIST / "divisions" / "prosand" / "index.html"
    for path in (gensand, aisand, prosand, DIST / "en" / "index.html"):
        if not path.is_file():
            raise AssertionError(f"Missing {path.relative_to(DIST)}")
    if "<picture>" not in (DIST / "divisions" / "aisand" / "index.html").read_text(encoding="utf-8"):
        raise AssertionError("AiSAND page should use a photograph")
    if "<picture>" in gensand.read_text(encoding="utf-8"):
        raise AssertionError("GenSAND should stay typographic")
    font = DIST / "assets" / "fonts" / "ibm-plex-sans-arabic-400.woff2"
    if font.read_bytes()[:4] != b"wOF2":
        raise AssertionError("Arabic font is not woff2")
    print(f"Checked {len(content_pages)} content pages")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
