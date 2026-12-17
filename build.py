#!/usr/bin/env python3
"""Build the BioSAND static site into dist/. Standard library only."""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

import src.config as config
from src.content import DIVISION_NAV, FOOTER_DIVISIONS, IMAGES, NAV, PAGES, UI

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
DIST = ROOT / "dist"

PAGES_BY_ID = {page["id"]: page for page in PAGES}
DIVISION_IDS = {item[0] for item in DIVISION_NAV}

BIDI_TOKENS = [
    "BIO SAND LLC",
    "GenSAND",
    "AiSAND",
    "ProSAND",
    "BioSAND",
    "qPCR",
    "MMLV",
    "RNase",
    "PDPL",
    "SFDA",
    "Taq",
    "RNA",
]


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def apply_tokens(text: str, lang: str) -> str:
    return (
        text.replace("%%EMAIL%%", config.EMAIL[lang])
        .replace("%%ADDRESS%%", config.NATIONAL_ADDRESS[lang])
        .replace("%%CR%%", config.CR_NUMBER[lang])
    )


def plain(text: str, lang: str) -> str:
    return apply_tokens(text, lang)


def rich(text: str, lang: str) -> str:
    text = esc(apply_tokens(text, lang))
    for token in BIDI_TOKENS:
        safe = esc(token)
        text = text.replace(safe, f"<bdi>{safe}</bdi>")
    text = re.sub(r"(\d+)", r'<span class="num" lang="en">\1</span>', text)
    return text


def paragraphs(items: list[str], lang: str) -> str:
    return "\n".join(f"<p>{rich(item, lang)}</p>" for item in items)


def rel_url(from_dir: str, to_dir: str) -> str:
    """Relative URL from one page directory to another. Directories end with / or are empty."""
    from_parts = [part for part in from_dir.split("/") if part]
    to_parts = [part for part in to_dir.split("/") if part]
    shared = 0
    while shared < len(from_parts) and shared < len(to_parts) and from_parts[shared] == to_parts[shared]:
        shared += 1
    ups = len(from_parts) - shared
    down = to_parts[shared:]
    if ups == 0 and not down:
        return "./"
    prefix = "../" * ups
    if not down:
        return prefix
    return prefix + "/".join(down) + "/"


def page_dir(lang: str, path: str) -> str:
    if lang == "en":
        return "en/" + path
    return path


def asset(from_dir: str, relative: str) -> str:
    root = rel_url(from_dir, "")
    if root == "./":
        return relative
    return root + relative


def href_to(from_dir: str, lang: str, page_id: str) -> str:
    target = page_dir(lang, PAGES_BY_ID[page_id]["path"])
    return rel_url(from_dir, target)


def public_url(origin: str, directory: str) -> str:
    if not origin:
        return "./"
    return origin.rstrip("/") + "/" + directory


def alternate_url(from_dir: str, origin: str, target_dir: str) -> str:
    if origin:
        return origin.rstrip("/") + "/" + target_dir
    return rel_url(from_dir, target_dir)


def picture(from_dir: str, name: str, alt: str, eager: bool = False) -> str:
    meta = IMAGES[name]
    prefix = asset(from_dir, "assets/img/")
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        "<picture>"
        f'<source srcset="{prefix}{name}.webp" type="image/webp">'
        f'<img src="{prefix}{name}.jpg" alt="{esc(alt)}" width="{meta["w"]}" height="{meta["h"]}" {loading}>'
        "</picture>"
    )


LOGO_DIR = SRC / "img" / "logos"
DIVISION_MARK = {
    "gensand": "GenSAND",
    "aisand": "AiSAND",
    "prosand": "ProSAND",
}


def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a PNG: {path}")
    return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")


def logo_markup(from_dir: str, stem: str, alt: str, class_name: str, variant: str = "") -> str:
    width, height = png_size(LOGO_DIR / f"{stem}.png")
    prefix = asset(from_dir, "assets/img/logos/")
    classes = f"{class_name} {variant}".strip()
    return (
        f'<picture class="{classes}">'
        f'<source srcset="{prefix}{stem}.webp" type="image/webp">'
        f'<img src="{prefix}{stem}.png" alt="{esc(alt)}" width="{width}" height="{height}">'
        "</picture>"
    )


def logo_picture(from_dir: str, stem: str, alt: str, class_name: str) -> str:
    """WebP with a PNG fallback. Height is set in CSS so the mark is never stretched.

    Logos drawn for light backgrounds (``*-dark``) get a ``*-light`` twin that CSS shows in dark mode,
    so the swap happens before first paint with no script and no flash.
    """
    if stem.endswith("-dark") and class_name in {"brand-logo", "drawer-logo", "card-logo", "division-logo"}:
        light_stem = stem[: -len("-dark")] + "-light"
        return (
            logo_markup(from_dir, stem, alt, class_name, "logo-for-light")
            + logo_markup(from_dir, light_stem, alt, class_name, "logo-for-dark")
        )
    return logo_markup(from_dir, stem, alt, class_name)


def figure(from_dir: str, name: str, alt: str, caption: str, lang: str, eager: bool = False) -> str:
    portrait = " portrait" if IMAGES[name]["portrait"] else ""
    return (
        f'<figure class="shot{portrait}">'
        f'<div class="frame">{picture(from_dir, name, alt, eager)}</div>'
        f'<figcaption class="caption">{rich(caption, lang)}</figcaption>'
        "</figure>"
    )


def render_block(block: dict, lang: str, from_dir: str, page_id: str = "") -> str:
    kind = block["type"]
    tone = block.get("tone", "")

    if kind == "hero":
        primary = href_to(from_dir, lang, block["primary"][0])
        secondary = href_to(from_dir, lang, block["secondary"][0])
        photo = picture(from_dir, block["image"], block["alt"], eager=True)
        concept = ""
        if block.get("concept"):
            concept = f'<p class="concept-tag">{rich(block["concept"], lang)}</p>'
        chips = block.get("chips") or []
        chain = '<span dir="ltr">' + " · ".join(f"<bdi>{esc(chip)}</bdi>" for chip in chips[:3]) + "</span>"
        data_line = rich(chips[3], lang) if len(chips) > 3 else ""
        if lang == "ar":
            chain_k, data_k = "سلسلة واحدة", "سيادة البيانات"
            law_title = rich("نظام حماية البيانات الشخصية", lang)
        else:
            chain_k, data_k = "One chain", "Data sovereignty"
            law_title = rich("Personal Data Protection Law", lang)
        label = "أقسام BioSAND" if lang == "ar" else "BioSAND divisions"
        floaters = f"""<ul class="floaters" aria-label="{esc(label)}">
        <li class="floater floater-chain"><p class="floater-kicker">{rich(chain_k, lang)}</p><p class="floater-title">{chain}</p></li>
        <li class="floater floater-data"><p class="floater-kicker">{rich(data_k, lang)}</p><p class="floater-title">{data_line}</p></li>
        <li class="floater floater-law"><p class="floater-kicker"><bdi>PDPL</bdi></p><p class="floater-title">{law_title}</p></li>
      </ul>"""
        return f"""<section class="hero">
  <div class="hero-aurora" aria-hidden="true">
    <span class="aurora aurora-ruh"></span>
    <span class="aurora aurora-gold"></span>
    <span class="aurora aurora-ruh aurora-late"></span>
  </div>
  <canvas class="motes" data-motes aria-hidden="true"></canvas>
  <div class="wrap hero-center">
    <p class="kicker">{rich(block["kicker"], lang)}</p>
    <h1>{rich(block["title"], lang)}</h1>
    <p class="lede">{rich(block["lede"], lang)}</p>
    <div class="actions">
      <a class="btn btn-soul" href="{primary}">{rich(block["primary"][1], lang)}</a>
      <a class="btn btn-line" href="{secondary}">{rich(block["secondary"][1], lang)}</a>
    </div>
    <figure class="hero-figure">
      <div class="hero-frame-wrap">
        <div class="hero-frame">{photo}{concept}</div>
        {floaters}
      </div>
      <figcaption class="caption">{rich(block["caption"], lang)}</figcaption>
    </figure>
  </div>
</section>"""

    if kind == "prose":
        title = f"<h2>{rich(block['title'], lang)}</h2>" if block.get("title") else ""
        return f"""<section class="section {tone}">
  <div class="wrap stack">
    {title}
    {paragraphs(block["paragraphs"], lang)}
  </div>
</section>"""

    if kind == "cards":
        title = f"<h2>{rich(block['title'], lang)}</h2>" if block.get("title") else ""
        intro = f"<p class=\"lede\">{rich(block['intro'], lang)}</p>" if block.get("intro") else ""
        chain = [item.get("href") for item in block["items"]] == ["gensand", "aisand", "prosand"]
        cards = []
        nodes = []
        for item in block["items"]:
            photo = ""
            photo_class = ""
            if item.get("image"):
                photo_class = " has-photo"
                photo = f'<div class="card-photo">{picture(from_dir, item["image"], item["alt"])}</div>'
            mark = ""
            if item.get("href") in DIVISION_MARK:
                mark = logo_picture(from_dir, f'{item["href"]}-dark', DIVISION_MARK[item["href"]], "card-logo")
            classes = f"card{photo_class}"
            attrs = ""
            if chain:
                selected = item["href"] == "gensand"
                classes += " chain-panel is-on" if selected else " chain-panel"
                panel_id = f'chain-panel-{item["href"]}'
                tab_id = f'chain-tab-{item["href"]}'
                attrs = f' id="{panel_id}" role="tabpanel" aria-labelledby="{tab_id}"'
                nodes.append(
                    f'<button class="chain-node{" is-on" if selected else ""}" type="button" role="tab"'
                    f' id="{tab_id}" aria-selected="{"true" if selected else "false"}" aria-controls="{panel_id}">'
                    f'<span class="chain-mark" aria-hidden="true"><span class="chain-halo"></span><span class="chain-dot"></span></span>'
                    f'<span class="chain-index" lang="en">{esc(item["index"])}</span>'
                    f'<span class="chain-name">{rich(item["title"], lang)}</span>'
                    f"</button>"
                )
            cards.append(
                f"""<a class="{classes}"{attrs} href="{href_to(from_dir, lang, item["href"])}">
        {photo}
        <div class="card-body">
        <div class="card-brand">
        <p class="index" lang="en">{esc(item["index"])}</p>
        {mark}
        </div>
        <h3>{rich(item["title"], lang)}</h3>
        <p class="card-kicker">{rich(item["kicker"], lang)}</p>
        <p>{rich(item["text"], lang)}</p>
        <p class="more">{rich(item["more"], lang)}</p>
        </div>
      </a>"""
            )
        if chain:
            rail = block.get("title") or " · ".join(item["title"] for item in block["items"])
            auto = ' data-chain-auto="3000"' if page_id == "home" else ""
            grid = f"""<div class="chain" data-chain{auto}>
      <div class="chain-rail chain-stepper" role="tablist" aria-label="{esc(rail)}">
        <span class="chain-track" aria-hidden="true"><span class="chain-fill" data-chain-fill></span></span>
        {"".join(nodes)}
      </div>
      <div class="chain-stage">
        {"".join(cards)}
      </div>
      <noscript><style>.chain-panel{{display:flex !important;width:auto !important;margin-inline:0 !important}}.chain-fill{{width:100% !important}}@media (min-width:1040px){{.chain-stage{{grid-template-columns:repeat(3,1fr) !important}}}}</style></noscript>
    </div>"""
        else:
            grid = f"""<div class="cards cols-3">
      {"".join(cards)}
    </div>"""
        return f"""<section class="section {tone}">
  <div class="wrap">
    {title}
    {intro}
    {grid}
  </div>
</section>"""

    if kind == "principles":
        if page_id == "commitments":
            tone = "soul-showcase"
        title = f"<h2>{rich(block['title'], lang)}</h2>" if block.get("title") else ""
        mark = logo_picture(from_dir, "biosand-light", "BioSAND", "band-logo") if page_id == "commitments" else ""
        intro = f"<p class=\"lede\">{rich(block['intro'], lang)}</p>" if block.get("intro") else ""
        items = []
        for index, item in enumerate(block["items"], start=1):
            items.append(
                f"""<li class="principle">
        <p class="index" lang="en">{index:02d}</p>
        <div>
          <h3>{rich(item["title"], lang)}</h3>
          <p>{rich(item["text"], lang)}</p>
        </div>
      </li>"""
            )
        cols = " cols-3" if block.get("columns") else ""
        canvas = '<canvas class="motes" data-motes aria-hidden="true"></canvas>' if page_id == "commitments" else ""
        return f"""<section class="section {tone}">
  {canvas}
  <div class="wrap">
    {mark}
    {title}
    {intro}
    <ol class="principles{cols}">
      {"".join(items)}
    </ol>
  </div>
</section>"""

    if kind == "quotes":
        title = f"<h2>{rich(block['title'], lang)}</h2>" if block.get("title") else ""
        intro = f"<p>{rich(block['intro'], lang)}</p>" if block.get("intro") else ""
        items = []
        for item in block["items"]:
            items.append(
                f"""<blockquote class="quote">
        <p class="label">{rich(item["label"], lang)}</p>
        <p>{rich(item["text"], lang)}</p>
      </blockquote>"""
            )
        return f"""<section class="section {tone}">
  <div class="wrap">
    {title}
    {intro}
    <div class="quotes cols-2">
      {"".join(items)}
    </div>
  </div>
</section>"""

    if kind == "offers":
        title = f"<h2>{rich(block['title'], lang)}</h2>" if block.get("title") else ""
        items = []
        for item in block["items"]:
            items.append(
                f"""<li class="offer">
        <h3>{rich(item["title"], lang)}</h3>
        <p>{rich(item["text"], lang)}</p>
      </li>"""
            )
        return f"""<section class="section {tone}">
  <div class="wrap">
    {title}
    <ul class="offers cols-3">
      {"".join(items)}
    </ul>
  </div>
</section>"""

    if kind == "stages":
        title = f"<h2>{rich(block['title'], lang)}</h2>" if block.get("title") else ""
        intro = f"<p>{rich(block['intro'], lang)}</p>" if block.get("intro") else ""
        items = []
        for item in block["items"]:
            items.append(
                f"""<li class="stage">
        <p class="stage-label">{rich(item["label"], lang)}</p>
        <div>
          <h3>{rich(item["title"], lang)}</h3>
          <p>{rich(item["text"], lang)}</p>
        </div>
      </li>"""
            )
        return f"""<section class="section {tone}">
  <div class="wrap">
    {title}
    {intro}
    <ol class="stages">
      {"".join(items)}
    </ol>
  </div>
</section>"""

    if kind == "split":
        title = f"<h2>{rich(block['title'], lang)}</h2>" if block.get("title") else ""
        body = f"""<div class="stack">{title}{paragraphs(block["paragraphs"], lang)}</div>"""
        media = figure(from_dir, block["image"], block["alt"], block["caption"], lang)
        ordered = f"{media}{body}" if block.get("reverse") else f"{body}{media}"
        reverse = " reverse" if block.get("reverse") else ""
        return f"""<section class="section {tone}">
  <div class="wrap split{reverse}">
    {ordered}
  </div>
</section>"""

    if kind == "note":
        light = " light" if tone == "mist" else ""
        title = f"<h2>{rich(block['title'], lang)}</h2>" if block.get("title") else ""
        mark = ""
        if not light and page_id in DIVISION_MARK:
            mark = logo_picture(from_dir, f"{page_id}-light", DIVISION_MARK[page_id], "accent-logo")
        return f"""<section class="section">
  <div class="wrap">
    <aside class="note{light}">
      {mark}
      {title}
      {paragraphs(block["paragraphs"], lang)}
    </aside>
  </div>
</section>"""

    if kind == "band":
        classes = "band mist" if tone == "mist" else "band"
        button = "btn btn-soul" if block.get("button") == "soul" else "btn btn-gold"
        kicker = f"<p class=\"kicker\">{rich(block['kicker'], lang)}</p>" if block.get("kicker") else ""
        cta = ""
        if block.get("href"):
            cta = f'<div class="actions"><a class="{button}" href="{href_to(from_dir, lang, block["href"])}">{rich(block["cta"], lang)}</a></div>'
        mark = ""
        shell = "wrap"
        if tone != "mist":
            mark = logo_picture(from_dir, "biosand-light", "BioSAND", "band-logo")
            shell = "wrap executive"
        living = "" if tone == "mist" else '<canvas class="motes" data-motes aria-hidden="true"></canvas>'
        return f"""<section class="{classes}">
  {living}
  <div class="{shell}">
    {mark}
    {kicker}
    <h2>{rich(block["title"], lang)}</h2>
    {paragraphs(block["paragraphs"], lang)}
    {cta}
  </div>
</section>"""

    if kind == "related":
        links = []
        for page_id, label in block["links"]:
            links.append(f'<a href="{href_to(from_dir, lang, page_id)}">{rich(label, lang)}</a>')
        return f"""<section class="section">
  <div class="wrap">
    <h2>{rich(block["title"], lang)}</h2>
    <div class="related-list">{"".join(links)}</div>
  </div>
</section>"""

    if kind == "contact":
        return render_contact(lang, from_dir)

    if kind == "legal":
        sections = []
        for section in block["sections"]:
            sections.append(
                f"""<section class="legal-section">
        <h2>{rich(section["title"], lang)}</h2>
        {paragraphs(section["paragraphs"], lang)}
      </section>"""
            )
        return f"""<section class="section">
  <div class="wrap narrow">
    <p class="banner">{rich(block["banner"], lang)}</p>
    {"".join(sections)}
  </div>
</section>"""

    raise ValueError(f"Unknown block type: {kind}")


def render_contact(lang: str, from_dir: str) -> str:
    ui = UI[lang]
    email = config.live_email()
    options = [f'<option value="">{esc(ui["choose"])}</option>']
    for value, label in ui["kinds"]:
        options.append(f'<option value="{esc(value)}">{esc(label)}</option>')
    rows = [
        f"<div><dt>{rich('المدينة' if lang == 'ar' else 'City', lang)}</dt><dd>{rich(ui['city'], lang)}</dd></div>",
        f"<div><dt>{rich(ui['email_label'], lang)}</dt><dd>{rich(config.EMAIL[lang], lang)}</dd></div>",
        f"<div><dt>{rich(ui['address_label'], lang)}</dt><dd>{rich(config.NATIONAL_ADDRESS[lang], lang)}</dd></div>",
        f"<div><dt>{rich(ui['cr_label'], lang)}</dt><dd>{rich(config.CR_NUMBER[lang], lang)}</dd></div>",
    ]
    fields = [
        ("name", ui["name"], "text", "name", False),
        ("organization", ui["org"], "text", "organization", False),
        ("request", ui["kind"], "select", None, False),
        ("message", ui["message"], "textarea", None, False),
    ]
    field_html = []
    for field_id, label, field_type, autocomplete, _ in fields:
        required = f'<span class="req" aria-hidden="true">*</span> <span class="visually-hidden">{esc(ui["required"])}</span>'
        error = f'<p class="field-error" id="{field_id}-error" hidden>{esc(ui["field_error"])}</p>'
        if field_type == "select":
            control = f'<select id="{field_id}" name="{field_id}" required aria-describedby="{field_id}-error">{"".join(options)}</select>'
        elif field_type == "textarea":
            control = f'<textarea id="{field_id}" name="{field_id}" required aria-describedby="{field_id}-error"></textarea>'
        else:
            control = (
                f'<input id="{field_id}" name="{field_id}" type="text" required '
                f'autocomplete="{esc(autocomplete)}" aria-describedby="{field_id}-error">'
            )
        field_html.append(
            f"""<div class="field">
        <label for="{field_id}">{esc(label)} {required}</label>
        {control}
        {error}
      </div>"""
        )
    return f"""<section class="section">
  <div class="wrap contact-grid">
    <dl class="facts">
      {"".join(rows)}
    </dl>
    <form id="contact-form" action="./" method="post" novalidate data-email="{esc(email)}" data-pending="{esc(plain(ui["pending"], lang))}" data-mailto="{esc(plain(ui["mailto"], lang))}">
      <p class="form-note">{rich(ui["form_note"], lang)}</p>
      {"".join(field_html)}
      <button class="btn btn-soul" type="submit">{esc(ui["send"])}</button>
      <p id="form-status" role="status" hidden></p>
    </form>
  </div>
</section>"""


def crumbs(page: dict, lang: str, from_dir: str) -> str:
    if page["id"] == "home":
        return ""
    ui = UI[lang]
    items = [f'<li><a href="{href_to(from_dir, lang, "home")}">{esc(NAV[0][1][lang])}</a></li>']
    if page["id"] in DIVISION_IDS and page["id"] != "divisions":
        items.append(
            f'<li><a href="{href_to(from_dir, lang, "divisions")}">{esc(PAGES_BY_ID["divisions"]["crumb"][lang])}</a></li>'
        )
    items.append(f'<li aria-current="page">{esc(page["crumb"][lang])}</li>')
    return f'<nav class="crumbs" aria-label="{esc(ui["crumbs"])}"><ol>{"".join(items)}</ol></nav>'


def subnav(page: dict, lang: str, from_dir: str) -> str:
    if page["id"] not in DIVISION_IDS:
        return ""
    links = []
    for page_id, labels in DIVISION_NAV:
        current = ' aria-current="page"' if page_id == page["id"] else ""
        links.append(f'<a href="{href_to(from_dir, lang, page_id)}"{current}>{esc(labels[lang])}</a>')
    label = "أقسام الموقع" if lang == "ar" else "Division pages"
    return f'<nav class="subnav" aria-label="{esc(label)}">{"".join(links)}</nav>'


def flagship_figure(copy: dict, lang: str, from_dir: str) -> str:
    name = copy.get("flagship_image")
    if not name:
        return ""
    tag = ""
    if copy.get("flagship_concept"):
        tag = f'<p class="concept-tag">{rich(copy["flagship_concept"], lang)}</p>'
    return f"""<figure class="flagship">
  <div class="hero-frame">{picture(from_dir, name, copy["flagship_alt"], eager=True)}{tag}</div>
  <figcaption class="caption">{rich(copy["flagship_caption"], lang)}</figcaption>
</figure>"""


def page_head(page: dict, lang: str, from_dir: str) -> str:
    copy = page[lang]
    if not copy.get("heading"):
        return ""
    status = f'<p class="status">{rich(copy["status"], lang)}</p>' if copy.get("status") else ""
    mark = ""
    hero = ""
    intro = "page-intro"
    if page["id"] in DIVISION_MARK:
        mark = logo_picture(from_dir, f'{page["id"]}-dark', DIVISION_MARK[page["id"]], "division-logo")
        hero = " division-hero"
        intro = "page-intro glass"
    return f"""<header class="page-head{hero}">
  <div class="wrap">
    {crumbs(page, lang, from_dir)}
    <div class="{intro}">
      {mark}
      <p class="page-kicker">{rich(copy["kicker"], lang)}</p>
      {status}
      <h1>{rich(copy["heading"], lang)}</h1>
      <p class="lede">{rich(copy["lede"], lang)}</p>
      {subnav(page, lang, from_dir)}
    </div>
    {flagship_figure(copy, lang, from_dir)}
  </div>
</header>"""


def header(page: dict, lang: str, from_dir: str) -> str:
    ui = UI[lang]
    other = "en" if lang == "ar" else "ar"
    other_dir = page_dir(other, page["path"])
    home = href_to(from_dir, lang, "home")
    if lang == "ar":
        theme_light, theme_dark = "فاتح", "داكن"
    else:
        theme_light, theme_dark = "Light", "Dark"
    links = []
    for page_id, labels in NAV:
        current = ' aria-current="page"' if page_id == page["id"] else ""
        section = ""
        if page["id"] in {"gensand", "aisand", "prosand"} and page_id == "divisions":
            section = ' class="is-section"'
        links.append(f'<a href="{href_to(from_dir, lang, page_id)}"{current}{section}>{esc(labels[lang])}</a>')
    return f"""<a class="skip" href="#main">{esc(ui["skip"])}</a>
<header class="site-header">
  <div class="nav-backdrop" data-nav-backdrop aria-hidden="true"></div>
  <div class="scroll-progress" aria-hidden="true"></div>
  <div class="wrap header-bar">
    <a class="brand" href="{home}">{logo_picture(from_dir, "biosand-dark", "BioSAND", "brand-logo")}</a>
    <div class="header-end">
      <nav class="nav" id="site-nav" aria-label="{esc("التنقل الرئيسي" if lang == "ar" else "Primary")}">
        <div class="drawer-head">
          <a class="drawer-brand" href="{home}">{logo_picture(from_dir, "biosand-dark", "BioSAND", "drawer-logo")}</a>
          <button class="drawer-close" type="button" data-nav-close aria-label="{esc(ui["menu_close"])}">
            <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18"></path></svg>
          </button>
        </div>
        <div class="drawer-links">
        {"".join(links)}
        </div>
        <div class="drawer-foot">
          <button class="theme-toggle" type="button" data-theme-toggle><svg class="theme-icon theme-icon-moon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M20.2 14.6A8.4 8.4 0 0 1 9.4 3.8a8.4 8.4 0 1 0 10.8 10.8z"></path></svg><svg class="theme-icon theme-icon-sun" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4"></circle><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"></path></svg><span class="theme-label theme-label-dark">{esc(theme_dark)}</span><span class="theme-label theme-label-light">{esc(theme_light)}</span></button>
        </div>
        <div class="drawer-dna" data-dna-lottie data-lib="{asset(from_dir, "assets/js/lottie_light.min.js")}" data-src="{asset(from_dir, "assets/img/dna-lottie.json")}" aria-hidden="true"></div>
      </nav>
      <div class="header-tools">
        <a class="lang" href="{rel_url(from_dir, other_dir)}" hreflang="{other}" lang="{ui["lang_code"]}">
          <svg class="lang-icon" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">
            <circle cx="12" cy="12" r="9"></circle>
            <path d="M3 12h18"></path>
            <path d="M12 3c2.6 2.7 3.9 5.7 3.9 9s-1.3 6.3-3.9 9c-2.6-2.7-3.9-5.7-3.9-9s1.3-6.3 3.9-9z"></path>
          </svg>
          <span class="lang-name">{esc(ui["lang_label"])}</span>
        </a>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" data-open="{esc(ui["menu_open"])}" data-close="{esc(ui["menu_close"])}">
          <span class="bars" aria-hidden="true"></span>
          <span class="visually-hidden">{esc(ui["menu_open"])}</span>
        </button>
      </div>
    </div>
  </div>
</header>"""


def footer(lang: str, from_dir: str) -> str:
    ui = UI[lang]
    explore = []
    for page_id, labels in NAV:
        explore.append(f'<li><a href="{href_to(from_dir, lang, page_id)}">{esc(labels[lang])}</a></li>')
    divisions = []
    for page_id, labels in FOOTER_DIVISIONS:
        divisions.append(f'<li><a href="{href_to(from_dir, lang, page_id)}">{esc(labels[lang])}</a></li>')
    legal = [
        f'<li><a href="{href_to(from_dir, lang, "privacy")}">{esc(ui["privacy"])}</a></li>',
        f'<li><a href="{href_to(from_dir, lang, "terms")}">{esc(ui["terms"])}</a></li>',
    ]
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <a class="brand" href="{href_to(from_dir, lang, "home")}">{logo_picture(from_dir, "biosand-light", "BioSAND", "footer-logo")}</a>
      <p>{rich(ui["blurb"], lang)}</p>
      <p>{rich(ui["city"], lang)}</p>
    </div>
    <div>
      <h2>{esc(ui["explore"])}</h2>
      <ul class="footer-links">{"".join(explore)}</ul>
    </div>
    <div>
      <h2>{esc(ui["divisions"])}</h2>
      <ul class="footer-links">{"".join(divisions)}</ul>
    </div>
    <div>
      <h2>{esc(ui["legal"])}</h2>
      <ul class="footer-links">{"".join(legal)}</ul>
      <p>{rich(ui["email_label"], lang)}: {rich(config.EMAIL[lang], lang)}</p>
      <p>{rich(ui["address_label"], lang)}: {rich(config.NATIONAL_ADDRESS[lang], lang)}</p>
      <p>{rich(ui["cr_label"], lang)}: {rich(config.CR_NUMBER[lang], lang)}</p>
    </div>
  </div>
  <div class="wrap legal-line">
    <p>{rich(ui["prelim"], lang)}</p>
    <p lang="en">{esc(ui["rights"])}</p>
  </div>
</footer>"""


def json_ld(page: dict, lang: str, directory: str) -> str:
    if page["id"] != "home" or lang != "ar":
        return ""
    data = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "BioSAND",
        "legalName": "BIO SAND LLC",
        "foundingDate": "2026-08-25",
        "description": plain(page["ar"]["description"], "ar"),
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Riyadh",
            "addressCountry": "SA",
        },
        "knowsLanguage": ["ar", "en"],
    }
    if config.SITE_ORIGIN:
        data["url"] = config.SITE_ORIGIN.rstrip("/") + "/"
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def head(page: dict, lang: str, from_dir: str, directory: str) -> str:
    copy = page[lang]
    other = "en" if lang == "ar" else "ar"
    title = plain(copy["title"], lang)
    description = plain(copy["description"], lang)
    canonical = public_url(config.SITE_ORIGIN, directory)
    ar_href = alternate_url(from_dir, config.SITE_ORIGIN, page_dir("ar", page["path"]))
    en_href = alternate_url(from_dir, config.SITE_ORIGIN, page_dir("en", page["path"]))
    # Social apps need an absolute image. This is the GitHub Pages file, not a second site.
    og_image = "https://alimiais.github.io/biosand-site/assets/img/og-cover-v5.jpg"
    if config.SITE_ORIGIN:
        canonical = public_url(config.SITE_ORIGIN, directory)
    locale = "ar_SA" if lang == "ar" else "en_US"
    alt_locale = "en_US" if lang == "ar" else "ar_SA"
    og_alt = "BioSAND — Genomics and Medical AI precision diagnostics interface on a clinician's workstation."
    font_names = ["noto-kufi-arabic.woff2", "noto-sans-arabic.woff2", "plus-jakarta-sans.woff2"] if lang == "ar" else ["plus-jakarta-sans.woff2", "noto-sans-arabic.woff2"]
    font_links = "\n".join(
        f'<link rel="preload" href="{asset(from_dir, "assets/fonts/" + name)}" as="font" type="font/woff2" crossorigin>'
        for name in font_names
    )
    icons = {
        "svg": asset(from_dir, "favicon.svg"),
        "png": asset(from_dir, "favicon-32.png"),
        "apple": asset(from_dir, "apple-touch-icon.png"),
    }
    css = asset(from_dir, "assets/css/site.css")
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="theme-color" content="#F7F6FF">
<script>(function(){{var t="light";try{{var s=localStorage.getItem("biosand-theme");if(s==="dark"||s==="light")t=s;}}catch(e){{}}document.documentElement.setAttribute("data-theme",t);var m=document.querySelector('meta[name="theme-color"]');if(m)m.setAttribute("content",t==="dark"?"#0D0D22":"#F7F6FF");}})();</script>
<meta name="format-detection" content="telephone=no">
<link rel="canonical" href="{esc(canonical)}">
<link rel="alternate" hreflang="ar" href="{esc(ar_href)}">
<link rel="alternate" hreflang="en" href="{esc(en_href)}">
<link rel="alternate" hreflang="x-default" href="{esc(ar_href)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BioSAND">
<meta property="og:locale" content="{locale}">
<meta property="og:locale:alternate" content="{alt_locale}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(og_image)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{esc(og_image)}">
<link rel="icon" href="{icons["svg"]}" type="image/svg+xml">
<link rel="icon" href="{icons["png"]}" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{icons["apple"]}">
{font_links}
<link rel="stylesheet" href="{css}">
{json_ld(page, lang, directory)}"""


def render_page(page: dict, lang: str) -> str:
    directory = page_dir(lang, page["path"])
    direction = "rtl" if lang == "ar" else "ltr"
    blocks = "\n".join(render_block(block, lang, directory, page["id"]) for block in page[lang]["blocks"])
    js = asset(directory, "assets/js/site.js")
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
{head(page, lang, directory, directory)}
</head>
<body>
{reveal_boot()}
{ambience()}
{header(page, lang, directory)}
<main id="main" tabindex="-1">
{page_head(page, lang, directory)}
{blocks}
</main>
{footer(lang, directory)}
<script src="{js}" defer></script>
</body>
</html>
"""


def ambience() -> str:
    return ""


def reveal_boot() -> str:
    """Content is readable immediately. Nothing may start at opacity 0."""
    return ""


def render_404() -> str:
    """Arabic-primary 404. Links are resolved in the browser because Pages keeps the missing URL."""
    ui_ar = UI["ar"]
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(ui_ar["missing_title"])} | BioSAND</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#F7F6FF">
<script>(function(){{var t="light";try{{var s=localStorage.getItem("biosand-theme");if(s==="dark"||s==="light")t=s;}}catch(e){{}}document.documentElement.setAttribute("data-theme",t);var m=document.querySelector('meta[name="theme-color"]');if(m)m.setAttribute("content",t==="dark"?"#0D0D22":"#F7F6FF");}})();</script>
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
{ambience()}
<main id="main" class="missing">
  <div class="wrap">
    <p class="page-kicker">BioSAND</p>
    <h1>{esc(ui_ar["missing_title"])}</h1>
    <p class="lede">{esc(ui_ar["missing_text"])}</p>
    <div class="actions">
      <a class="btn btn-soul" id="link-home" href="./">{esc(ui_ar["missing_home"])}</a>
      <a class="btn btn-line" id="link-en" href="en/" lang="en">English</a>
    </div>
  </div>
</main>
<script>
(function () {{
  var parts = location.pathname.split("/").filter(Boolean);
  var origin = location.origin;
  var candidates = [];
  if (parts.length) candidates.push(origin + "/" + parts[0] + "/");
  candidates.push(origin + "/");
  function apply(root) {{
    document.getElementById("link-home").setAttribute("href", root);
    document.getElementById("link-en").setAttribute("href", root + "en/");
    var css = document.querySelector('link[rel="stylesheet"]');
    if (css) css.setAttribute("href", root + "assets/css/site.css");
  }}
  (async function () {{
    for (var i = 0; i < candidates.length; i++) {{
      try {{
        var response = await fetch(candidates[i] + "favicon.svg", {{ method: "HEAD" }});
        if (response.ok) {{ apply(candidates[i]); return; }}
      }} catch (error) {{}}
    }}
  }})();
}})();
</script>
</body>
</html>
"""


def write_page(directory: str, contents: str) -> None:
    target = DIST / directory / "index.html" if directory else DIST / "index.html"
    if directory and not directory.endswith("/"):
        target = DIST / directory
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(contents, encoding="utf-8")


def copy_assets() -> None:
    mapping = {
        SRC / "css": DIST / "assets" / "css",
        SRC / "js": DIST / "assets" / "js",
        SRC / "fonts": DIST / "assets" / "fonts",
        SRC / "img": DIST / "assets" / "img",
    }
    for source, dest in mapping.items():
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(source, dest)
    for name in ("favicon.svg", "favicon-32.png", "favicon.ico", "apple-touch-icon.png"):
        shutil.copy2(SRC / "img" / name, DIST / name)


def write_robots() -> None:
    lines = ["User-agent: *", "Allow: /"]
    if config.SITE_ORIGIN:
        lines.append(f"Sitemap: {config.SITE_ORIGIN.rstrip('/')}/sitemap.xml")
    (DIST / "robots.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_sitemap() -> None:
    if not config.SITE_ORIGIN:
        return
    origin = config.SITE_ORIGIN.rstrip("/")
    urls = []
    for page in PAGES:
        for lang in ("ar", "en"):
            urls.append(origin + "/" + page_dir(lang, page["path"]))
    body = ["<?xml version=\"1.0\" encoding=\"UTF-8\"?>", '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url in urls:
        body.append(f"<url><loc>{esc(url)}</loc></url>")
    body.append("</urlset>")
    (DIST / "sitemap.xml").write_text("\n".join(body) + "\n", encoding="utf-8")


def main() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    copy_assets()
    for page in PAGES:
        for lang in ("ar", "en"):
            directory = page_dir(lang, page["path"])
            write_page(directory, render_page(page, lang))
    (DIST / "404.html").write_text(render_404(), encoding="utf-8")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    write_robots()
    write_sitemap()
    print(f"Built {len(PAGES) * 2} pages into {DIST}")


if __name__ == "__main__":
    main()
