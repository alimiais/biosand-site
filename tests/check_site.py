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


def jpeg_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if data[:2] != b"\xff\xd8":
        raise AssertionError(f"{path.name} is not a JPEG")
    index = 2
    while index < len(data) - 8:
        if data[index] != 0xFF:
            index += 1
            continue
        marker = data[index + 1]
        if marker in {0xC0, 0xC1, 0xC2}:
            height = int.from_bytes(data[index + 5:index + 7], "big")
            width = int.from_bytes(data[index + 7:index + 9], "big")
            return width, height
        if marker in {0xD8, 0xD9}:
            index += 2
            continue
        length = int.from_bytes(data[index + 2:index + 4], "big")
        if length < 2:
            break
        index += 2 + length
    raise AssertionError(f"Could not read the size of {path.name}")


def main() -> int:
    html_files = sorted(DIST.rglob("*.html"))
    if len(html_files) < 21:
        raise AssertionError(f"Expected at least 21 HTML files, found {len(html_files)}")
    if (DIST / "CNAME").exists() or (ROOT / "CNAME").exists():
        raise AssertionError("CNAME must not be added in this version")
    workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
    for needle in ("actions/deploy-pages", "actions/upload-pages-artifact"):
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
            if external.startswith("https://schema.org"):
                continue
            if external == "https://alimiais.github.io/biosand-site/assets/img/og-cover-v5.jpg":
                continue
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
    gensand_html = gensand.read_text(encoding="utf-8")
    if "lab.webp" not in gensand_html:
        raise AssertionError("GenSAND should show the laboratory photograph")
    if "hq.webp" not in home:
        raise AssertionError("Home hero should use the virtual headquarters photograph")
    if "تصور معماري" not in home:
        raise AssertionError("Home should label the headquarters image as an architectural concept")
    og = "https://alimiais.github.io/biosand-site/assets/img/og-cover-v5.jpg"
    og_alt = "BioSAND — Genomics and Medical AI precision diagnostics interface on a clinician"
    for path in content_pages:
        text = pages[path][1]
        if og not in text or 'property="og:image:width" content="1200"' not in text:
            raise AssertionError(f"Missing the social preview image on {path.relative_to(DIST)}")
        if "og-cover-v2.jpg" in text:
            raise AssertionError(f"Stale social preview image on {path.relative_to(DIST)}")
        if og_alt not in text or 'property="og:image:alt"' not in text:
            raise AssertionError(f"Missing the social preview alt on {path.relative_to(DIST)}")
        if 'name="twitter:card" content="summary_large_image"' not in text:
            raise AssertionError(f"Missing the large Twitter card on {path.relative_to(DIST)}")
        if 'name="twitter:image"' not in text or og not in text:
            raise AssertionError(f"Missing the Twitter image on {path.relative_to(DIST)}")
    cover = DIST / "assets" / "img" / "og-cover-v5.jpg"
    width, height = jpeg_size(cover)
    if (width, height) != (1200, 630):
        raise AssertionError(f"og-cover-v5.jpg is {width}x{height}, expected 1200x630")
    css = (DIST / "assets" / "css" / "site.css").read_text(encoding="utf-8")
    for banned in ("#04161a", "#2ee6b6", "#52d6ff", "#e6bb6a", "#13b894", "#0d3b3a"):
        if banned in css.lower():
            raise AssertionError(f"Deck color {banned} leaked into the stylesheet")
    font = DIST / "assets" / "fonts" / "ibm-plex-sans-arabic-400.woff2"
    if font.read_bytes()[:4] != b"wOF2":
        raise AssertionError("Arabic font is not woff2")
    if re.search(r"\.rv\b[^{]*\{[^}]*opacity\s*:\s*0", css):
        raise AssertionError("Scroll reveal still hides content at opacity 0")
    if "logos/biosand-dark.webp" not in home or "logos/biosand-light.webp" not in home:
        raise AssertionError("Home is missing an official BioSAND lockup")
    if 'class="lang-icon"' not in home or 'stroke="currentColor"' not in home:
        raise AssertionError("Language toggle is missing the globe icon")
    if ">English</span>" not in home:
        raise AssertionError("Arabic pages should label the globe English")
    en_home = (DIST / "en" / "index.html").read_text(encoding="utf-8")
    if ">العربية</span>" not in en_home:
        raise AssertionError("English pages should label the globe العربية")
    if 'class="scroll-progress"' not in home or "data-chain" not in home:
        raise AssertionError("Home is missing the scroll progress or the division chain")
    if 'data-chain-auto="3000"' not in home or 'data-chain-fill' not in home or 'class="chain-halo"' not in home:
        raise AssertionError("Home chain is missing the 3-second track or the active halo")
    if 'class="hero-aurora"' not in home or 'data-motes' not in home:
        raise AssertionError("Home is missing the living aurora or the mote canvas")
    if 'data-chain-auto="3000"' not in en_home or 'class="hero-aurora"' not in en_home:
        raise AssertionError("English home is missing the living chain")
    for living in ("rgba(168, 156, 255, 0.28)", "rgba(201, 168, 76, 0.22)", "hq-breathe", "gold-beacon", "halo-pulse", "cta-sheen"):
        if living not in css:
            raise AssertionError(f"Living motion is missing {living}")
    if ".chain-panel.is-on" not in css or "opacity: 1 !important" not in css:
        raise AssertionError("Active division card must stay fully opaque")
    nav_rule = css.split(".nav {", 1)[1].split("}", 1)[0]
    if "background: #fff;" not in nav_rule or "backdrop-filter" in nav_rule:
        raise AssertionError("Mobile menu panel should be solid white")
    header_rule = css.split(".site-header {", 1)[1].split("}", 1)[0]
    if "background-color: transparent" not in header_rule or "border-bottom: 0" not in header_rule:
        raise AssertionError("Header should be transparent and borderless at the top")
    if "rgba(255, 255, 255, 0.72)" not in css or "blur(18px)" not in css or ".site-header.is-scrolled" not in css:
        raise AssertionError("Scrolled header should become frosted glass")
    if "logos/gensand-dark.webp" not in gensand_html or "logos/gensand-light.webp" not in gensand_html:
        raise AssertionError("GenSAND page is missing its lockup")
    about = (DIST / "about" / "index.html").read_text(encoding="utf-8")
    if "hq.webp" not in about or "riyadh.webp" not in about:
        raise AssertionError("About should show the headquarters concept and the Riyadh skyline")
    # Light / Dark appearance switch inside the navigation menu, dark theme, and logo swap.
    js = (DIST / "assets" / "js" / "site.js").read_text(encoding="utf-8")
    for needle in ('[data-theme="dark"]', ".theme-toggle", ".drawer-head", ".nav-backdrop",
                   "rgba(13, 13, 34, 0.78)", "background: #13132e;", ".logo-for-dark { display: none; }",
                   'html[data-theme="dark"] .logo-for-dark { display: block; }'):
        if needle not in css:
            raise AssertionError(f"Theme CSS is missing {needle}")
    if "biosand-theme" not in js or "data-theme-toggle" not in js:
        raise AssertionError("Theme script is missing from site.js")
    for path in content_pages:
        text = pages[path][1]
        lang = "en" if path.relative_to(DIST).parts[0] == "en" else "ar"
        light_label, dark_label = ("Light", "Dark") if lang == "en" else ("فاتح", "داكن")
        nav_html = text.split('id="site-nav"', 1)[1].split("</nav>", 1)[0] if 'id="site-nav"' in text else ""
        if 'class="theme-toggle"' not in nav_html or 'data-theme-toggle' not in nav_html:
            raise AssertionError(f"Theme toggle is not inside the navigation menu on {path.relative_to(DIST)}")
        if nav_html.count("data-theme-toggle") != 1 or 'theme-switch' in text:
            raise AssertionError(f"Expected one single theme toggle on {path.relative_to(DIST)}")
        if f'class="theme-label theme-label-light">{light_label}</span>' not in nav_html or f'class="theme-label theme-label-dark">{dark_label}</span>' not in nav_html:
            raise AssertionError(f"Theme toggle labels wrong on {path.relative_to(DIST)}")
        if "Dark mode" in nav_html or "Light mode" in nav_html or "الوضع" in nav_html:
            raise AssertionError(f"Theme toggle must use the short labels only on {path.relative_to(DIST)}")
        if 'class="drawer-head"' not in nav_html or "data-nav-close" not in nav_html or "drawer-logo" not in nav_html:
            raise AssertionError(f"Drawer header with logo and close button missing on {path.relative_to(DIST)}")
        if "data-nav-backdrop" not in text:
            raise AssertionError(f"Drawer backdrop missing on {path.relative_to(DIST)}")
        head_html = text.split("</head>", 1)[0]
        if "biosand-theme" not in head_html or head_html.index("biosand-theme") > head_html.index('rel="stylesheet"'):
            raise AssertionError(f"Theme boot script must run before the stylesheet on {path.relative_to(DIST)}")
        if "logo-for-light" not in text or "logo-for-dark" not in text:
            raise AssertionError(f"Logo variants for dark mode missing on {path.relative_to(DIST)}")
    missing = (DIST / "404.html").read_text(encoding="utf-8")
    if "biosand-theme" not in missing:
        raise AssertionError("404 page is missing the theme boot script")
    print(f"Checked {len(content_pages)} content pages")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
