#!/usr/bin/env python3
"""khawa.tech, built from the Markdown pages of content/.

usage (from the repository root):
    python3 site/build.py               build the review preview into site/dist/
    python3 site/build.py --serve       same, serve it on http://127.0.0.1:4105/, rebuild when a source changes
    python3 site/build.py --serve 8000  same, on another port
    python3 site/build.py --final       write the site to publish into public/, or nothing if it is not ready (Netlify runs this)
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SITE = Path(__file__).resolve().parent
REPO = SITE.parent
DIST = SITE / "dist"
PUBLIC = REPO / "public"
STATIC = SITE / "static"
PREVIEW = SITE / "preview"
BRAND = SITE / "brand"
REDIRECTS = SITE / "_redirects"
IMAGES = REPO / "images"
ICONS = {"favicon.png": "favicon-32x32.png", "favicon-196.png": "favicon-196x196.png",
         "apple-touch-icon.png": "apple-touch-icon-180x180.png"}
CONTENT = REPO / "content"
FINAL = False
ORIGIN = "https://khawa.tech"
FORM_ACTION = "https://formspree.io/f/xyylnedv"
OG_IMAGE = "/assets/og.png"
BOOKING_URL = "https://calendly.com/francois-khawa/30min"
NB = "\u00a0"

PLACEHOLDER = re.compile(r"\[à (?:compléter|vérifier) : [^\]]*\]")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
LINKS_ONLY = re.compile(r"\[[^\]]+\]\([^)\s]+\)(?:\s*·\s*\[[^\]]+\]\([^)\s]+\))*")

UI = {
    "fr": {
        "home": "Accueil",
        "groups": [
            ("Pour qui", [("E-commerce", "/e-commerce"), ("SaaS", "/saas")]),
            ("Prestations", [
                ("Reprise d'application", "/reprise-application"),
                ("Maintenance et support", "/maintenance-et-support"),
                ("Agents IA", "/workflow-agentique"),
                ("Automatisation IA", "/automatisation-ia"),
            ]),
        ],
        "links": [("Méthode", "/methode"), ("Réalisations", "/realisations"), ("Équipe", "/equipe")],
        "cta": ("Réserver un appel", "/contact"),
        "footer": [("Labels et studios", "/labels-et-studios"), ("Labo", "/labo"),
                   ("Mentions légales", "/mentions-legales"), ("Contact", "/contact")],
        "identity": "Khawa Technology, SARL fondée en 2016 · Strasbourg et La Rochelle",
        "cases": ("Réalisations", "/realisations"),
        "menu": "Menu",
        "skip": "Aller au contenu", "crumb": "Fil d'Ariane", "foot": "Pied de page",
        "other": ("English", "en"),
    },
    "en": {
        "home": "Home",
        "groups": [
            ("Who we work for", [("E-commerce", "/en/e-commerce"), ("SaaS", "/en/saas")]),
            ("Services", [
                ("Application takeover", "/en/application-takeover"),
                ("Maintenance and support", "/en/maintenance-and-support"),
                ("AI agents", "/en/agentic-workflows"),
                ("AI automation", "/en/ai-automation"),
            ]),
        ],
        "links": [("How we work", "/en/how-we-work"), ("Case studies", "/en/case-studies"), ("Team", "/en/team")],
        "cta": ("Book a call", "/en/contact"),
        "footer": [("Labels and studios", "/en/labels-and-studios"), ("Lab", "/en/lab"),
                   ("Legal notice", "/en/legal-notice"), ("Contact", "/en/contact")],
        "identity": "Khawa Technology, a SARL founded in 2016 · Strasbourg and La Rochelle, France",
        "cases": ("Case studies", "/en/case-studies"),
        "menu": "Menu",
        "skip": "Skip to content", "crumb": "Breadcrumb", "foot": "Footer",
        "other": ("Français", "fr"),
    },
}

PHOTOS = {"Sacha Pavan": "SP", "Guillaume Sempe": "GS", "Antoine Petit": "AP", "Guillaume Ebelmann": "GE",
          "Arnaud Lecus": "AL", "Alexandre Roze": "AR", "Philippe Audra": "PA", "Vanessa Perillat": "VP"}
LOGOS = {"OR DU MONDE": "clients/logo_ordumonde.png", "Kelvin": "clients/logo_kelvin.png",
         "Direct Market": "clients/logo_directmarket.png", "Babasport": "case_studies/logo-babasport.jpg",
         "Visorando": "clients/logo_visorando.png", "WhiteQuest": "clients/logo_whitequest.png",
         "Fondation Hippocrène": "clients/logo_hippocrene.png",
         "Carrefour Grands Vins": "case_studies/Carrefour-logo.png"}
TEAM = {"François Koessler": "profile-francois.jpg", "Antoine Henry": "profile-antoine.webp"}
KINDS = {
    "coûts": ("work", {"fr": "Réduction des coûts", "en": "Lower costs"}),
    "fiabilité": ("work", {"fr": "Fiabilité", "en": "Reliability"}),
    "rapidité": ("work", {"fr": "Rapidité", "en": "Speed"}),
    "nouveau canal": ("work", {"fr": "Nouveau canal", "en": "New channel"}),
    "avis clients": ("work", {"fr": "Avis clients", "en": "Customer reviews"}),
    "modernisation": ("work", {"fr": "Modernisation", "en": "Modernization"}),
    "volume": ("volume", {"fr": "Volume", "en": "Volume"}),
    "croissance du client": ("client", {"fr": "Croissance du client", "en": "Client's growth"}),
}
GRID = {"door-grid", "door-card", "case-grid", "case-card", "use-case-grid", "offer-card-grid", "offer-card",
        "project-card", "team-grid", "person-card"}

used_images = set()
missing_images = set()


def image(rel):
    if (IMAGES / rel).exists():
        used_images.add(rel)
        return "/assets/img/" + rel
    missing_images.add(rel)
    return None


def brand_svg(name):
    return (BRAND / f"{name}.svg").read_text().strip()


def is_home(page):
    return page["slug"] in ("/", "/en/")


def is_error(page):
    return page["slug"] in ("/404", "/en/404")


def typo_fr(text):
    text = re.sub(r" ([:;?!%»])", NB + r"\1", text)
    text = text.replace("« ", "«" + NB)
    text = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", NB, text)
    return re.sub(r"(?<=\d) (?=(?:M€|€|ms\b|s\b))", NB, text)


def keep_together(markup):
    return re.sub(r"(?<![\w/-])([Ee]-commer\w+)(?![\w-])(?![^<]*>)", r'<span class="nb">\1</span>', markup)


def inline(text, lang):
    kept = []

    def keep(match):
        kept.append(match.group(0))
        return f"\x00{len(kept) - 1}\x00"

    text = html.escape(PLACEHOLDER.sub(keep, text), quote=False)
    if lang == "fr":
        text = typo_fr(text)
    text = LINK.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = keep_together(re.sub(r"`([^`]+)`", r"<code>\1</code>", text))
    return re.sub(r"\x00(\d+)\x00",
                  lambda m: '<mark class="ph">' + html.escape(kept[int(m.group(1))], quote=False) + "</mark>", text)


def tokenize(body):
    lines = body.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            out.append({"t": "h", "n": level, "text": line[level:].strip()})
            i += 1
        elif line.startswith(">"):
            group = []
            while i < len(lines) and lines[i].startswith(">"):
                group.append(lines[i][1:].strip())
                i += 1
            notes = [g for g in group if g.startswith("Composant")]
            quote = [g for g in group if g not in notes and g]
            if quote:
                out.append({"t": "quote", "lines": quote})
            out.extend({"t": "note", "text": g} for g in notes)
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append({"t": "table", "head": rows[0], "rows": rows[2:]})
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:].strip())
                i += 1
            out.append({"t": "list", "items": items})
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", ">", "|", "- ")):
                buf.append(lines[i].strip())
                i += 1
            out.append({"t": "p", "text": " ".join(buf)})
    for j, block in enumerate(out[:-1]):
        nxt = out[j + 1]
        if (block["t"] == "quote" and nxt["t"] == "p" and len(nxt["text"]) <= 90
                and not nxt["text"].endswith(".") and not nxt["text"].startswith("[")):
            block["by"] = nxt["text"]
            nxt["t"] = "skip"
    return [b for b in out if b["t"] != "skip"]


def load(path, lang):
    text = path.read_text()
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = dict(line.split(": ", 1) for line in match.group(1).splitlines() if ": " in line)
    blocks = tokenize(text[match.end():])
    hero, sections, current = [], [], None
    for block in blocks:
        if block["t"] == "h" and block["n"] == 2:
            current = {"title": block["text"], "blocks": []}
            sections.append(current)
        elif current is None:
            hero.append(block)
        else:
            current["blocks"].append(block)
    slug = fm["slug_fr"] if lang == "fr" else fm["slug_en"]
    return {"lang": lang, "slug": slug, "fm": fm, "hero": hero, "sections": sections,
            "src": str(path.relative_to(CONTENT)), "placeholders": PLACEHOLDER.findall(text)}


def components(blocks):
    names = []
    for block in blocks:
        if block["t"] == "note":
            names += re.findall(r"`([a-z-]+)`", block["text"])
    return names


def component(names):
    return "" if FINAL else f' data-component="{names}"'


def is_links(block):
    return block["t"] == "p" and LINKS_ONLY.fullmatch(block["text"]) is not None


def split_cards(blocks):
    intro, cards, current = [], [], None
    for block in blocks:
        if block["t"] == "h" and block["n"] == 3:
            current = {"title": block["text"], "blocks": []}
            cards.append(current)
        elif current is None:
            intro.append(block)
        else:
            current["blocks"].append(block)
    trailing = []
    if cards:
        last = cards[-1]["blocks"]
        others_link = len(cards) > 1 and all(any(is_links(b) for b in c["blocks"]) for c in cards[:-1])
        cut = len(last)
        for k, block in enumerate(last):
            if block["t"] == "note":
                cut = k
                break
            if is_links(block):
                cut = k + 1 if others_link else k
                break
        cards[-1]["blocks"], trailing = last[:cut], last[cut:]
    return intro, cards, trailing


def links_html(text, lang, style, about=None):
    parts = []
    for label, url in LINK.findall(text):
        cls = "btn btn--primary" if style == "button" and url.endswith("/contact") else "textlink"
        name = ""
        if about:
            full = typo_fr(f"{label} : {about}") if lang == "fr" else f"{label}: {about}"
            name = f' aria-label="{html.escape(full)}"'
        parts.append(f'<a class="{cls}"{name} href="{url}">{inline(label, lang)}</a>')
    return '<p class="links">' + " ".join(parts) + "</p>"


def stats_html(table, lang):
    tiles = []
    for row in table["rows"]:
        figure, caption, detail, kind = (row + ["", "", "", ""])[:4]
        figure = re.sub(r"^([-+]) ", lambda m: ("−" if m.group(1) == "-" else "+") + NB, figure).replace(" ", NB)
        look, labels = KINDS.get(kind, ("volume", None))
        label = f'<p class="stat__kind">{labels[lang]}</p>' if labels else ""
        tiles.append(
            f'<div class="stat stat--{look}">{label}'
            f'<p class="stat__figure">{html.escape(figure, quote=False)}</p>'
            f'<p class="stat__caption">{inline(caption, lang)}</p>'
            f'<p class="stat__detail">{inline(detail, lang)}</p></div>')
    return f'<div class="stats stats--{min(len(tiles), 4)}">' + "".join(tiles) + "</div>"


def quote_html(block):
    lines = "".join(f"<p>{keep_together(html.escape(l, quote=False))}</p>" for l in block["lines"])
    caption = ""
    if block.get("by"):
        name = block["by"].split(",")[0].strip()
        photo = image(f"testimonials/testimonials-{PHOTOS[name]}.jpg") if name in PHOTOS else None
        img = f'<img src="{photo}" alt="" width="56" height="56" loading="lazy">' if photo else ""
        caption = f'<figcaption>{img}<span>{keep_together(html.escape(block["by"], quote=False))}</span></figcaption>'
    return f'<figure class="testimonial"><blockquote>{lines}</blockquote>{caption}</figure>'


def blocks_html(blocks, lang, style="text", tags=False, callout=False, about=None):
    out, quotes = [], []

    def flush():
        if quotes:
            out.append(f'<div class="testimonials testimonials--{min(len(quotes), 3)}">' + "".join(quotes) + "</div>")
            quotes.clear()

    for block in blocks:
        kind = block["t"]
        if kind == "quote":
            quotes.append(quote_html(block))
            continue
        flush()
        if kind == "p":
            status = re.match(r"((?:Statut|Status) ?: ?)(\[[^\]]*\]|[^,.]+)(.*)", block["text"])
            if is_links(block):
                out.append(links_html(block["text"], lang, style, about))
            elif status:
                out.append(f'<p class="status">{inline(status.group(1), lang)}<span class="badge">'
                           f'{inline(status.group(2), lang)}</span>{inline(status.group(3), lang)}</p>')
            elif callout:
                out.append(f'<p class="callout">{inline(block["text"], lang)}</p>')
            else:
                out.append(f'<p>{inline(block["text"], lang)}</p>')
        elif kind == "list":
            cls = ' class="tags" role="list"' if tags else ""
            out.append(f"<ul{cls}>" + "".join(f"<li>{inline(i, lang)}</li>" for i in block["items"]) + "</ul>")
        elif kind == "table":
            if block["head"][0] == "Repère":
                out.append(stats_html(block, lang))
            else:
                rows = "".join(f"<div><dt>{inline(r[0], lang)}</dt><dd>{inline(r[1], lang)}</dd></div>"
                               for r in block["rows"] if len(r) > 1)
                out.append(f'<dl class="facts">{rows}</dl>')
        elif kind == "h":
            out.append(f'<h{min(block["n"] + 1, 5)}>{inline(block["text"], lang)}</h{min(block["n"] + 1, 5)}>')
    flush()
    return "".join(out)


def card_html(card, lang, comps):
    title, blocks, media, role = card["title"], list(card["blocks"]), "", ""
    case = "case-card" in comps or "case-grid" in comps
    if case:
        logo = image(LOGOS[title]) if title in LOGOS else None
        if logo:
            media = f'<div class="card__logo"><img src="{logo}" alt="" loading="lazy"></div>'
    if "person-card" in comps or "team-grid" in comps:
        photo = image(TEAM[title]) if title in TEAM else None
        if photo:
            media = f'<img class="card__photo" src="{photo}" alt="" width="120" height="120" loading="lazy">'
        if blocks and blocks[0]["t"] == "p" and " · " in blocks[0]["text"] and len(blocks[0]["text"]) < 110:
            role = f'<p class="card__role">{inline(blocks.pop(0)["text"], lang)}</p>'
    hook = ""
    if case:
        first = blocks[0] if blocks and blocks[0]["t"] == "p" and not is_links(blocks[0]) else None
        cut = re.match(r"(.+?[.!?])\s+(?=[A-ZÀ-ÖØ-Þ])", first["text"]) if first else None
        if first and (cut is None or cut.group(1).count("[") == cut.group(1).count("]")):
            head = cut.group(1) if cut else first["text"]
            tail = first["text"][cut.end():] if cut else ""
            hook = f'<p><strong class="hook">{inline(head, lang)}</strong> {inline(tail, lang)}</p>'
            blocks = blocks[1:]
    return (f'<article class="card">{media}<h3>{inline(title, lang)}</h3>{role}{hook}'
            f'{blocks_html(blocks, lang, about=plain(title) if case else None)}</article>')


# The mountains drawn at each step, by stroke of summit.svg and reflection.svg: summit, right, middle, foot of the middle, left.
STEP_STROKES = {1: (0, 0, 1, 1, 0), 2: (0, 1, 0, 0, 1), 3: (0, 1, 1, 1, 1), 4: (1, 1, 1, 1, 1)}
COLS = {"door": 2, "case": 3, "use": 3, "offer": 1, "project": 2, "team": 2, "person": 2}
BOOKING = {"fr": "Choisir un créneau sur Calendly", "en": "Pick a time slot on Calendly"}
FORM = {
    "fr": {"name": "Nom", "email": "E-mail", "phone": "Téléphone (facultatif)", "subject": "Sujet",
           "message": "Message", "send": "Envoyer le message"},
    "en": {"name": "Name", "email": "Email", "phone": "Phone (optional)", "subject": "Subject",
           "message": "Message", "send": "Send message"},
}


def form_html(lang):
    labels = FORM[lang]

    def field(name, control):
        return f'<p class="form__field"><label for="contact-{name}">{labels[name]}</label>{control}</p>'

    return (
        f'<form class="form" method="POST" action="{FORM_ACTION}">'
        + field("name", '<input id="contact-name" name="name" type="text" autocomplete="name" required>')
        + field("email", '<input id="contact-email" name="email" type="email" autocomplete="email" maxlength="254" required>')
        + field("phone", '<input id="contact-phone" name="phone" type="tel" autocomplete="tel">')
        + field("subject", '<input id="contact-subject" name="subject" type="text" required>')
        + field("message", '<textarea id="contact-message" name="message" rows="6" required></textarea>')
        + f'<button class="btn btn--primary" type="submit">{labels["send"]}</button></form>')


def step_mark(step):
    def half(name):
        paths = re.findall(r' d="([^"]+)"', brand_svg(name))
        return "".join(f'<path class="{"on" if on else "off"}" d="{d}"/>' for on, d in zip(STEP_STROKES[min(step, 4)], paths))

    return (f'<svg class="steps__mark" viewBox="0 0 196.3 274.5" aria-hidden="true">{half("summit")}'
            f'<g transform="translate(0 24)">{half("reflection")}</g><text x="98.3" y="165">{step}</text></svg>')


def section_html(section, lang, home=False):
    comps = components(section["blocks"])
    names = " + ".join(dict.fromkeys(comps)) or "prose-section"
    title = f'<h2>{inline(section["title"], lang)}</h2>'
    if "cta-banner" in comps:
        half, cls = (brand_svg("reflection"), " section--home") if home else ("", "")
        return (f'<section class="section section--cta{cls}"{component(names)}>{half}<div class="wrap">{title}'
                f'{blocks_html(section["blocks"], lang, style="button")}</div></section>')
    intro, cards, trailing = split_cards(section["blocks"])
    texts = [k for k, b in enumerate(intro) if b["t"] == "p" and not is_links(b)]
    if "callout" in comps and not cards and len(comps) > 1 and texts:
        k = texts[-1]
        body = (blocks_html(intro[:k], lang) + blocks_html(intro[k:k + 1], lang, callout=True)
                + blocks_html(intro[k + 1:], lang))
    else:
        body = blocks_html(intro, lang, tags="tag-list" in comps)
    if "contact-block" in comps:
        body += f'<p class="links"><a class="btn btn--primary" href="{BOOKING_URL}">{BOOKING[lang]}</a></p>'
    if cards and "faq-accordion" in comps:
        body += '<div class="faq">' + "".join(
            f'<details open><summary><h3>{inline(c["title"], lang)}</h3></summary>'
            f'<div class="faq__answer">{blocks_html(c["blocks"], lang)}</div></details>' for c in cards) + "</div>"
    elif cards and all(re.match(r"\d+\. ", c["title"]) for c in cards):
        items = "".join(
            f'<li>{step_mark(k)}<div>'
            f'<h3>{inline(re.sub(r"^[0-9]+[.] ", "", c["title"]), lang)}</h3>{blocks_html(c["blocks"], lang)}</div></li>'
            for k, c in enumerate(cards, 1))
        long = any(sum(b["t"] == "p" for b in c["blocks"]) > 1 for c in cards)
        body += f'<ol class="steps{" steps--long" if long else ""}" role="list">{items}</ol>'
    elif cards:
        kind = next((c.split("-")[0] for c in comps if c in GRID), None)
        if kind:
            cols = min(COLS[kind], 2 if len(cards) == 4 else len(cards))
            body += (f'<div class="cards cards--{cols} cards--{kind}">'
                     + "".join(card_html(c, lang, comps) for c in cards) + "</div>")
        else:
            body += "".join(f'<div class="sub"><h3>{inline(c["title"], lang)}</h3>'
                            f'{blocks_html(c["blocks"], lang)}</div>' for c in cards)
    if "contact-block" in comps:
        body += form_html(lang)
    body += blocks_html(trailing, lang, callout="callout" in comps and bool(cards))
    if "team-grid" in comps and not cards:
        photos = "".join(f'<img src="{src}" alt="{html.escape(name)}" width="88" height="88" loading="lazy">'
                         for name, src in ((n, image(f)) for n, f in TEAM.items()) if src)
        body = f'<div class="duo">{photos}</div>' + body
    cls = "section"
    if comps == ["callout"]:
        cls += " section--callout"
    if {"testimonial-list", "door-grid", "use-case-grid"} & set(comps):
        cls += " section--tint"
    return f'<section class="{cls}"{component(names)}><div class="wrap">{title}{body}</div></section>'


FACTS = {"secteur": {"fr": "Secteur", "en": "Sector"}, "periode": {"fr": "Période", "en": "Period"},
         "role": {"fr": "Notre rôle", "en": "Our role"}}


def hero_html(page):
    lang, blocks = page["lang"], page["hero"]
    comps = components(blocks)
    parts, shown, extra = [], 0, ""
    for block in blocks:
        if block["t"] == "h":
            parts.append(f'<h1>{inline(block["text"], lang)}</h1>')
        elif block["t"] == "p" and not is_links(block):
            shown += 1
            parts.append(f'<p class="{"lead" if shown == 1 else "hero__more"}">{inline(block["text"], lang)}</p>')
        elif block["t"] == "table":
            extra += f'<section class="section"><div class="wrap">{stats_html(block, lang)}</div></section>'
        else:
            parts.append(blocks_html([block], lang, style="button"))
    logo = ""
    if "case-hero" in comps:
        name = page["fm"]["title"].split(" · ")[0]
        src = image(LOGOS[name]) if name in LOGOS else None
        logo = f'<div class="hero__logo"><img src="{src}" alt="{html.escape(name)}"></div>' if src else ""
        rows = [(label[lang], page["fm"][key]) for key, label in FACTS.items() if key in page["fm"]]
        if rows:
            parts.insert(1, '<dl class="hero__facts">' + "".join(
                f"<div><dt>{k}</dt><dd>{inline(v[0].upper() + v[1:], lang)}</dd></div>" for k, v in rows) + "</dl>")
    cls, half = ("hero hero--home", brand_svg("summit")) if is_home(page) else ("hero", "")
    return (f'<section class="{cls}"{component(" + ".join(dict.fromkeys(comps)) or "hero")}>'
            f'{half}<div class="wrap"><div class="hero__in">{logo}{"".join(parts)}</div></div></section>{extra}')


def nav_html(page, other):
    lang, slug, ui = page["lang"], page["slug"], UI[page["lang"]]
    home = "/" if lang == "fr" else "/en/"

    def link(label, url):
        current = ' aria-current="page"' if url == slug else ""
        return f'<a href="{url}"{current}>{keep_together(html.escape(label, quote=False))}</a>'

    groups = "".join(
        f'<details class="menu"><summary>{html.escape(name, quote=False)}</summary><div class="menu__panel">'
        + "".join(link(l, u) for l, u in items) + "</div></details>" for name, items in ui["groups"])
    links = "".join(link(l, u) for l, u in ui["links"])
    there = ("/en/" if lang == "fr" else "/") if is_error(page) else other["slug"]
    switch = (f'<a class="lang" href="{there}" hreflang="{ui["other"][1]}" lang="{ui["other"][1]}">'
              f'{ui["other"][0]}</a>')
    return (f'<header class="header"><div class="wrap header__in"><a class="brand" href="{home}">{brand_svg("logo")}</a>'
            f'<button class="burger" type="button" aria-expanded="false" aria-controls="nav">{ui["menu"]}</button>'
            f'<nav id="nav" class="nav" aria-label="{ui["menu"]}">{groups}{links}{switch}</nav>'
            f'<a class="btn btn--primary btn--small" href="{ui["cta"][1]}">{ui["cta"][0]}</a>'
            f'</div></header>')


def trail(page):
    lang, slug, ui = page["lang"], page["slug"], UI[page["lang"]]
    home = "/" if lang == "fr" else "/en/"
    if slug == home or is_error(page):
        return []
    labels = {u: l for _, items in ui["groups"] for l, u in items}
    labels.update({u: l for l, u in ui["links"] + ui["footer"]})
    here = labels.get(slug, page["fm"]["title"].split(" · ")[0])
    cases = [ui["cases"]] if slug.startswith(ui["cases"][1] + "/") else []
    return [(ui["home"], home), *cases, (here, slug)]


def crumb_html(page):
    steps = trail(page)
    if not steps:
        return ""
    links = [f'<a href="{url}">{keep_together(html.escape(label, quote=False))}</a>' for label, url in steps[:-1]]
    links.append(f'<span aria-current="page">{keep_together(html.escape(steps[-1][0], quote=False))}</span>')
    return (f'<nav class="crumb" aria-label="{html.escape(UI[page["lang"]]["crumb"])}"><div class="wrap">'
            + ' <span aria-hidden="true">›</span> '.join(links) + "</div></nav>")


ORG_ID = ORIGIN + "/#organization"
WEBSITE_ID = ORIGIN + "/#website"
PAGE_TYPES = {"WebPage", "AboutPage", "ContactPage", "CollectionPage"}
FOUNDERS = {name: f"{ORIGIN}/equipe#{name.split()[0].lower().replace('ç', 'c')}" for name in TEAM}


def organization():
    return {
        "@type": ["Organization", "ProfessionalService"], "@id": ORG_ID, "name": "Khawa Technology", "url": ORIGIN + "/",
        "logo": ORIGIN + image("logo/Khawa_logo_master_colorful_cropped_300x400.png"), "image": ORIGIN + OG_IMAGE,
        "email": "contact@khawa.tech", "foundingDate": "2016-09-01", "vatID": "FR08822507166",
        "address": {"@type": "PostalAddress", "streetAddress": "6 rue de l'école", "postalCode": "67460",
                    "addressLocality": "Souffelweyersheim", "addressCountry": "FR"},
        "areaServed": [{"@type": "Country", "name": "France"}, {"@type": "Place", "name": "Worldwide"}],
        "founder": [{"@type": "Person", "@id": key, "name": name} for name, key in FOUNDERS.items()],
        "sameAs": ["https://github.com/khawatechnology", "https://www.francenum.gouv.fr/activateurs/khawa-technology"],
    }


def questions(page):
    for section in page["sections"]:
        if "faq-accordion" in components(section["blocks"]):
            for card in split_cards(section["blocks"])[1]:
                answer = " ".join(plain(b["text"]) for b in card["blocks"] if b["t"] == "p" and not is_links(b))
                yield {"@type": "Question", "name": plain(card["title"]),
                       "acceptedAnswer": {"@type": "Answer", "text": answer}}


def people(page):
    for section in page["sections"]:
        for card in split_cards(section["blocks"])[1]:
            if card["title"] in TEAM:
                role = card["blocks"][0]["text"].split(" · ")[0]
                yield {"@type": "Person", "@id": FOUNDERS[card["title"]], "name": card["title"], "jobTitle": role,
                       "image": ORIGIN + image(TEAM[card["title"]]), "worksFor": {"@id": ORG_ID}}


def structured_data(page):
    fm, lang, url = page["fm"], page["lang"], ORIGIN + page["slug"]
    kinds = set(re.findall(r"\w+", fm["schema"]))
    about = {"name": plain(fm["h1"]), "description": fm["description"], "url": url}
    graph = [organization()]
    web = {"@type": next(iter(kinds & PAGE_TYPES), "WebPage"), "@id": url + "#webpage", **about, "inLanguage": lang,
           "isPartOf": {"@id": WEBSITE_ID}, "about": {"@id": ORG_ID}}
    graph.append(web)
    graph.append({"@type": "WebSite", "@id": WEBSITE_ID, "name": "Khawa Technology", "url": ORIGIN + "/",
                  "inLanguage": ["fr", "en"], "publisher": {"@id": ORG_ID}})
    if "Service" in kinds:
        graph.append({"@type": "Service", "@id": url + "#service", **about, "provider": {"@id": ORG_ID}})
    if "Article" in kinds:
        graph.append({"@type": "Article", "@id": url + "#article", "headline": plain(fm["h1"]),
                      "description": fm["description"], "image": ORIGIN + OG_IMAGE, "inLanguage": lang,
                      "mainEntityOfPage": {"@id": web["@id"]}, "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}})
    if "Person" in kinds:
        graph += people(page)
    if "FAQPage" in kinds:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "inLanguage": lang, "mainEntity": list(questions(page))})
    if trail(page):
        web["breadcrumb"] = {"@id": url + "#breadcrumb"}
        graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": k, "name": label, "item": ORIGIN + slug}
            for k, (label, slug) in enumerate(trail(page), 1)]})
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return '<script type="application/ld+json">' + data.replace("<", "\\u003c") + "</script>"


def social_html(page):
    fm, lang = page["fm"], page["lang"]
    locales = {"fr": "fr_FR", "en": "en_US"}
    tags = [("og:type", "article" if "Article" in fm["schema"] else "website"), ("og:site_name", "Khawa Technology"),
            ("og:title", fm["title"]), ("og:description", fm["description"]), ("og:url", ORIGIN + page["slug"]),
            ("og:locale", locales[lang]), ("og:locale:alternate", locales["en" if lang == "fr" else "fr"]),
            ("og:image", ORIGIN + OG_IMAGE), ("og:image:width", "1200"), ("og:image:height", "630"),
            ("og:image:alt", "Khawa Technology")]
    return "\n".join([f'<meta property="{name}" content="{html.escape(value)}">' for name, value in tags]
                     + ['<meta name="twitter:card" content="summary_large_image">'])


def main_html(page):
    return hero_html(page) + "".join(section_html(s, page["lang"], is_home(page)) for s in page["sections"])


def page_html(page, other, before, after, main=None):
    lang, fm, ui = page["lang"], page["fm"], UI[page["lang"]]
    foot_links = "".join(f'<a href="{u}">{html.escape(l, quote=False)}</a>' for l, u in ui["footer"])
    count = len(page["placeholders"])
    step = "".join(f'<a href="{p["slug"]}" rel="{rel}">{label}</a>'
                   for p, rel, label in ((before, "prev", "← Page précédente"), (after, "next", "Page suivante →")) if p)
    bar = (f'<div class="bar"><div class="wrap bar__in"><span>Aperçu de relecture · <code>{page["src"]}</code></span>'
           f'<span class="bar__ph" data-count="{count}">{count} repère{"s" if count != 1 else ""} à compléter</span>'
           f'<span class="bar__links"><a href="/relecture/">Toutes les pages</a><a href="/composants/">Composants</a>{step}</span></div></div>')
    robots = '<meta name="robots" content="noindex, nofollow">\n'
    style = '<link rel="stylesheet" href="/assets/preview.css">\n'
    error = is_error(page)
    if FINAL:
        bar = style = ""
    if FINAL and not error:
        robots = ""
    address = data = ""
    if not error:
        address = f"""<link rel="canonical" href="{ORIGIN}{page["slug"]}">
<link rel="alternate" hreflang="fr" href="{ORIGIN}{fm["slug_fr"]}">
<link rel="alternate" hreflang="en" href="{ORIGIN}{fm["slug_en"]}">
<link rel="alternate" hreflang="x-default" href="{ORIGIN}{fm["slug_fr"]}">
{social_html(page)}
"""
        data = structured_data(page)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{html.escape(fm["title"], quote=False)}</title>
<meta name="description" content="{html.escape(fm["description"])}">
{address}<link rel="icon" href="/favicon.png" sizes="32x32">
<link rel="icon" href="/favicon-196.png" sizes="196x196">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script>document.documentElement.classList.add("js")</script>
<link rel="preload" href="/assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/atkinson.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
{style}{data}
</head>
<body>
<a class="skip" href="#main">{ui["skip"]}</a>
{bar}
{nav_html(page, other)}
{crumb_html(page)}
<main id="main">{main or main_html(page)}</main>
<footer class="footer"><div class="wrap footer__in"><p class="footer__id">{keep_together(html.escape(ui["identity"], quote=False))}</p>
<nav aria-label="{ui["foot"]}">{foot_links}</nav></div></footer>
<script src="/assets/site.js" onerror="document.documentElement.classList.remove('js')"></script>
</body>
</html>
"""


def review_html(pairs):
    rows, missing = [], {}
    for fr, en in pairs:
        cells = []
        for page in (fr, en):
            fm = page["fm"]
            if page["lang"] == "fr":
                for ph in page["placeholders"]:
                    missing.setdefault(ph, []).append(page)
            count = len(page["placeholders"])
            cells.append(
                f'<td><a class="rv__slug" href="{page["slug"]}">{html.escape(page["slug"])}</a>'
                f'<p class="rv__title">{html.escape(fm["title"], quote=False)} <small>{len(fm["title"])} car.</small></p>'
                f'<p>{html.escape(fm["description"], quote=False)} <small>{len(fm["description"])} car.</small></p>'
                f'<p><small>{count} repère{"s" if count != 1 else ""} · <code>{page["src"]}</code></small></p></td>')
        rows.append("<tr>" + "".join(cells) + "</tr>")
    todo = "".join(
        f'<tr><td><mark class="ph">{html.escape(ph, quote=False)}</mark></td><td>'
        + ", ".join(f'<a href="{p["slug"]}">{html.escape(p["slug"])}</a>' for p in pages) + "</td></tr>"
        for ph, pages in sorted(missing.items()))
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Relecture · aperçu khawa.tech</title>
<link rel="stylesheet" href="/assets/site.css"><link rel="stylesheet" href="/assets/preview.css"></head>
<body class="rv"><main class="wrap">
<h1>Relecture du contenu</h1>
<p>Cet aperçu est construit à partir des fichiers Markdown de <code>content/</code>. Chaque page indique
en haut le fichier dont elle vient et le nombre de repères qui lui restent. Les textes surlignés sont les repères à
compléter : ils ne doivent pas partir en ligne.</p>
<p><a href="/composants/">Les composants du site</a>, avec un exemple de chacun.</p>
<h2>Pages, titres et descriptions</h2>
<table class="rv__table"><thead><tr><th>Français</th><th>English</th></tr></thead><tbody>{"".join(rows)}</tbody></table>
<h2>Repères à compléter ({len(missing)})</h2>
<table class="rv__table"><thead><tr><th>Repère</th><th>Pages</th></tr></thead><tbody>{todo}</tbody></table>
</main></body></html>
"""


CATALOGUE = (
    (("hero",), "Ouverture, accueil", "accueil.md", None),
    (("hero",), "Ouverture, page", "methode.md", None),
    (("case-hero",), "Ouverture, étude de cas", "realisations/or-du-monde.md", None),
    (("stat-row",), "Chiffres", "accueil.md", "Quelques résultats chez nos clients"),
    (("door-grid", "door-card"), "Deux portes", "accueil.md", "Votre projet"),
    (("case-grid", "case-card"), "Études de cas", "accueil.md", "Quelques réalisations"),
    (("offer-card-grid", "offer-card"), "Prestations", "accueil.md", "Ce que nous prenons en charge"),
    (("use-case-grid",), "Exemples", "accueil.md", "Vos règles métier, traduites en logiciel"),
    (("process-steps",), "Étapes, courtes", "contact.md", "Ce qui se passe après l'appel"),
    (("process-steps",), "Étapes, détaillées", "methode.md", "Les quatre étapes d'une prestation"),
    (("testimonial-list",), "Témoignages, liste", "accueil.md", "Ce que nos clients en disent"),
    (("testimonial",), "Témoignage, seul", "realisations/or-du-monde.md", "Ce que notre client en dit"),
    (("team-grid",), "Équipe, compacte", "accueil.md", "L'équipe"),
    (("team-grid", "person-card"), "Équipe, complète", "equipe.md", "Les deux fondateurs"),
    (("company-facts",), "Fiche", "equipe.md", "La société"),
    (("project-card", "status-badge"), "Projets", "labo.md", "Nos projets"),
    (("tag-list",), "Technologies", "realisations/or-du-monde.md", "Technologies"),
    (("callout",), "Encadré", "workflow-agentique.md", "Votre code et vos données"),
    (("prose-section",), "Texte", "equipe.md", "D'où vient le nom Khawa"),
    (("legal-text",), "Texte légal", "mentions-legales.md", "Éditeur du site"),
    (("contact-block",), "Contact", "contact.md", "Réserver votre appel"),
    (("faq-accordion",), "Questions", "accueil.md", "Questions fréquentes"),
    (("cta-banner",), "Appel final, accueil", "accueil.md", "Un premier appel gratuit"),
    (("cta-banner",), "Appel final, page", "methode.md", "Un premier appel gratuit"),
)
NOT_BUILT = ("handoff-diagram", "media-figure", "audio-embed")
COLOURS = (
    ("night", "#0A2240", "textes, titres, ouverture de l'accueil, pied de page"),
    ("deep", "#24548F", "liens, chiffres de notre travail, appel final"),
    ("brand", "#336FB6", "contour du focus, filet des encadrés"),
    ("teal", "#67C8D3", "filet des menus, jamais un texte"),
    ("sun", "#E9C319", "bouton et sommet de l'accueil, rien d'autre"),
    ("sun-deep", "#D6B00E", "bouton au survol"),
    ("snow", "#F1F6FA", "sections alternées, ouverture des pages"),
    ("line", "#BFD0E0", "contours, séparateurs"),
    ("soft", "#4A5D73", "textes secondaires"),
    ("mist", "#D5E1EE", "textes secondaires sur fond nuit, statuts"),
)
TYPE = (
    ("h1", "", "Titre de page", "Jost 500"), ("h2", "", "Titre de section", "Jost 500"),
    ("h3", "", "Titre de carte", "Jost 500"), ("p", "stat__figure", "− 72 %", "Jost 400, 600 pour notre travail"),
    ("p", "lead", "Premier paragraphe d'une page", "Atkinson Hyperlegible Next 400"),
    ("p", "", "Texte courant, 0123456789", "Atkinson Hyperlegible Next 400"),
    ("p", "stat__detail", "Détail d'un chiffre", "Atkinson Hyperlegible Next 400"),
)


def sample(pages, names, src, title):
    page = next((p for p in pages if p["src"] == f"fr/{src}"), None)
    if page is None:
        return None
    if title is None:
        return (page, None) if set(names) <= set(components(page["hero"])) else None
    section = next((s for s in page["sections"] if s["title"] == title), None)
    return (page, section) if section and set(names) <= set(components(section["blocks"])) else None


def check_components(pages):
    known = {name for names, *_ in CATALOGUE for name in names} | set(NOT_BUILT)
    for page in pages:
        used = components(page["hero"] + [b for s in page["sections"] for b in s["blocks"]])
        for name in dict.fromkeys(used):
            if name not in known:
                yield f"{page['src']} · composant absent du catalogue : {name}"
    for names, _, src, title in CATALOGUE:
        if sample(pages, names, src, title) is None:
            yield f"catalogue · exemple introuvable : {src} · {title or 'ouverture'}"


def components_html(pages):
    menu, entries, seen = [], [], {}
    for names, label, src, title in CATALOGUE:
        seen[names[0]] = seen.get(names[0], 0) + 1
        anchor = names[0] if seen[names[0]] == 1 else f"{names[0]}-{seen[names[0]]}"
        menu.append(f'<a href="#{anchor}">{label}</a>')
        found = sample(pages, names, src, title)
        if found is None:
            markup = f'<section class="section"><div class="wrap"><p>Exemple introuvable : {title or "ouverture"}</p></div></section>'
        else:
            page, section = found
            markup = section_html(section, "fr", is_home(page)) if section else hero_html(page)
        codes = " ".join(f"<code>{name}</code>" for name in names)
        entries.append(f'<div class="cat" id="{anchor}"><div class="wrap">{codes} <span>{label} · {src}</span></div></div>{markup}')
    samples = "".join(entries).replace(f'<form class="form" method="POST" action="{FORM_ACTION}">',
                                       '<form class="form"><fieldset disabled>').replace("</form>", "</fieldset></form>")
    colours = "".join(f'<li><i style="background:var(--{name})"></i><b>{name}</b><code>{value}</code><span>{use}</span></li>'
                      for name, value, use in COLOURS)
    scale = "".join(f'<div><dt>{note}</dt><dd><{tag} class="{cls}">{text}</{tag}></dd></div>' for tag, cls, text, note in TYPE)
    missing = "".join(f"<li><code>{name}</code></li>" for name in NOT_BUILT)
    logo = brand_svg("logo").replace('id="lt"', 'id="lt-sample"').replace("url(#lt)", "url(#lt-sample)")
    return (f'<section class="section"><div class="wrap"><h1>Composants</h1><p class="links">{" ".join(menu)}</p></div></section>'
            f'<section class="section"><div class="wrap"><h2>Couleurs</h2><ul class="swatches">{colours}</ul></div></section>'
            f'<section class="section"><div class="wrap"><h2>Typographie</h2><dl class="scale">{scale}</dl></div></section>'
            f'<section class="section"><div class="wrap"><h2>Logo</h2><div>{logo}</div>'
            '<p><code>site/brand/logo.svg</code></p></div></section>'
            '<section class="section"><div class="wrap"><h2>Boutons et liens</h2><p class="links">'
            '<a class="btn btn--primary" href="/contact">Réserver un appel</a>'
            '<a class="btn btn--primary btn--small" href="/contact">Réserver un appel</a>'
            f'<a class="textlink" href="/methode">Notre méthode</a></p></div></section>{samples}'
            f'<section class="section"><div class="wrap"><h2>Pas encore construits</h2><ul>{missing}</ul></div></section>')


def norm(text):
    text = html.unescape(text).replace(NB, " ").replace("−", "-")
    return re.sub(r"\s+", " ", text).strip()


def visible(markup):
    markup = re.sub(r"</?(?:a|strong|code|mark|span)\b[^>]*>", "", markup)
    return norm(re.sub(r"<[^>]+>", " ", markup))


def plain(text):
    return norm(re.sub(r"[*`]", "", LINK.sub(r"\1", text)))


def expected(page):
    for block in page["hero"] + [b for s in page["sections"] for b in [{"t": "h", "n": 2, "text": s["title"]}] + s["blocks"]]:
        kind = block["t"]
        if kind == "h":
            yield plain(re.sub(r"^\d+\. ", "", block["text"]))
        elif kind == "p":
            yield from (plain(part) for part in block["text"].split(" · ")) if is_links(block) else [plain(block["text"])]
        elif kind == "list":
            yield from (plain(i) for i in block["items"])
        elif kind == "quote":
            yield from (norm(l) for l in block["lines"])
            if block.get("by"):
                yield norm(block["by"])
        elif kind == "table":
            keep = 3 if block["head"][0] == "Repère" else 2
            yield from (plain(c) for row in block["rows"] for c in row[:keep])


def check(page, markup, known):
    problems = []
    seen = visible(markup)
    for text in expected(page):
        if text and text not in seen:
            problems.append(f"texte absent du rendu : {text[:90]}")
    if "Notes pour le design" in seen or "Composant :" in seen:
        problems.append("une consigne de design apparaît dans le texte")
    for block in page["hero"] + [b for s in page["sections"] for b in s["blocks"]]:
        if block["t"] == "table" and block["head"][0] == "Repère":
            for row in block["rows"]:
                kind = row[3] if len(row) > 3 else ""
                if kind not in KINDS:
                    problems.append(f"nature de chiffre inconnue : {kind or 'aucune'} ({row[0]})")
    marks = len(re.findall(r'<mark class="ph">', markup))
    if marks != len(page["placeholders"]):
        problems.append(f"repères : {len(page['placeholders'])} dans la source, {marks} dans le rendu")
    for url in re.findall(r'href="(/[^"#]*)', markup):
        if url not in known and not url.startswith("/assets/"):
            problems.append(f"lien sans page : {url}")
    return [f"{page['src']} · {p}" for p in problems]


def check_redirects(known):
    for line in REDIRECTS.read_text().splitlines():
        if not line.startswith("/"):
            continue
        source, target, _ = line.split()
        if source in known:
            yield f"{REDIRECTS.name} · redirection depuis une page du site : {source}"
        if target not in known and not (target.endswith("/404.html") and target[:-5] in known):
            yield f"{REDIRECTS.name} · redirection sans page : {target}"


def check_final(page):
    for ph in page["placeholders"]:
        yield f"{page['src']} · repère à compléter : {ph}"


def sitemap(pairs):
    urls = []
    for fr, en in pairs:
        links = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{lang}" href="{ORIGIN}{page["slug"]}"/>'
                        for lang, page in (("fr", fr), ("en", en), ("x-default", fr)))
        urls += [f'  <url>\n    <loc>{ORIGIN}{page["slug"]}</loc>{links}\n  </url>\n' for page in (fr, en)]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(urls) + "</urlset>\n")


ROBOTS = f"User-agent: *\nAllow: /\n\nSitemap: {ORIGIN}/sitemap.xml\n"


def out_path(slug):
    # Netlify serves 404.html for an address it does not know; the preview keeps a folder so that /404 opens there.
    if FINAL and slug.endswith("/404"):
        return Path(slug.strip("/") + ".html")
    return Path(slug.strip("/")) / "index.html"


def build():
    used_images.clear()
    missing_images.clear()
    pages = {lang: [load(p, lang) for p in sorted((CONTENT / lang).rglob("*.md"))] for lang in ("fr", "en")}
    by_fr = {p["fm"]["slug_fr"]: p for p in pages["en"]}
    pairs = [(p, by_fr[p["fm"]["slug_fr"]]) for p in pages["fr"] if p["fm"]["slug_fr"] in by_fr]
    menu = [u for _, items in UI["fr"]["groups"] for _, u in items] + [u for _, u in UI["fr"]["links"] + UI["fr"]["footer"]]
    rank = {slug: k for k, slug in enumerate(["/"] + menu)}
    pairs.sort(key=lambda pair: (rank.get(pair[0]["slug"], len(rank)), pair[0]["slug"]))
    known = {p["slug"] for pair in pairs for p in pair}
    rendered, problems = {}, []
    if len(pairs) != len(pages["fr"]) or len(pairs) != len(pages["en"]):
        problems.append(f"pages sans paire : {len(pages['fr'])} en français, {len(pages['en'])} en anglais")
    for k, (fr, en) in enumerate(pairs):
        for page, other, col in ((fr, en, 0), (en, fr, 1)):
            before = pairs[k - 1][col] if k else None
            after = pairs[k + 1][col] if k + 1 < len(pairs) else None
            markup = page_html(page, other, before, after)
            rendered[out_path(page["slug"])] = markup
            problems += check(page, markup[markup.index("<main"):markup.index("</main>")], known)
            if FINAL:
                problems += check_final(page)
    if not FINAL:
        rendered[out_path("/relecture/")] = review_html(pairs)
        home, other = pairs[0]
        shell = {**home, "slug": "/composants/", "src": "site/build.py", "fm": {**home["fm"], "title": "Composants"}}
        rendered[out_path("/composants/")] = page_html(shell, other, None, None, components_html(pages["fr"]))
    count = len(rendered)
    rendered[Path("sitemap.xml")] = sitemap([pair for pair in pairs if not is_error(pair[0])])
    rendered[Path("robots.txt")] = ROBOTS
    problems += check_components(pages["fr"] + pages["en"])
    problems += check_redirects(known)
    problems += [f"image absente de {IMAGES} : {rel}" for rel in sorted(missing_images)]
    if FINAL and problems:
        return 0, problems
    out = PUBLIC if FINAL else DIST
    if out.exists():
        shutil.rmtree(out)
    for path, content in rendered.items():
        (out / path).parent.mkdir(parents=True, exist_ok=True)
        (out / path).write_text(content)
    for folder in [STATIC] if FINAL else [STATIC, PREVIEW]:
        shutil.copytree(folder, out / "assets", dirs_exist_ok=True)
    for rel in sorted(used_images):
        target = out / "assets" / "img" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(IMAGES / rel, target)
    shutil.copy(CONTENT / "llms.txt", out / "llms.txt")
    shutil.copy(REDIRECTS, out / REDIRECTS.name)
    for name, source in ICONS.items():
        shutil.copy(REPO / "assets" / "icon" / source, out / name)
    return count, problems


def sources_mtime():
    files = [Path(__file__), REDIRECTS, CONTENT / "llms.txt", *BRAND.iterdir(), *STATIC.rglob("*"), *PREVIEW.rglob("*"),
             *(CONTENT / "fr").rglob("*.md"), *(CONTENT / "en").rglob("*.md")]
    return max(f.stat().st_mtime for f in files)


def report(count, problems):
    refused = FINAL and problems
    print(f"{PUBLIC} : rien n'a été écrit" if refused else f"{count} pages → {PUBLIC if FINAL else DIST}", flush=True)
    for problem in problems:
        print("  ! " + problem, flush=True)
    print(f"{len(problems)} écart(s) entre les fichiers et le rendu", flush=True)


def serve(port):
    state = {"built": sources_mtime(), "lock": threading.Lock()}

    class Handler(SimpleHTTPRequestHandler):
        def do_GET(self):
            with state["lock"]:
                latest = sources_mtime()
                if latest > state["built"]:
                    state["built"] = latest
                    # A child process, so that an edit to this file is picked up too.
                    subprocess.run([sys.executable, "-I", __file__])
            super().do_GET()

        def end_headers(self):
            self.send_header("Cache-Control", "no-store")
            super().end_headers()

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", port), partial(Handler, directory=str(DIST)))
    print(f"http://127.0.0.1:{port}/  ·  relecture : http://127.0.0.1:{port}/relecture/", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build khawa.tech from content/.")
    parser.add_argument("--serve", nargs="?", const=4105, type=int, metavar="PORT",
                        help="serve the build on 127.0.0.1 and rebuild when a source changes (default port: 4105)")
    parser.add_argument("--final", action="store_true",
                        help="write the site to publish into public/; writes nothing while a placeholder or a gap remains")
    args = parser.parse_args()
    if args.final and args.serve:
        parser.error("--final and --serve cannot be used together")
    FINAL = args.final
    count, problems = build()
    report(count, problems)
    if args.serve:
        serve(args.serve)
    elif problems:
        sys.exit(1)
