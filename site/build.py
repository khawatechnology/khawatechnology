#!/usr/bin/env python3
"""The new khawa.tech, built from the Markdown pages of a content folder (fr/, en/, llms.txt).

usage (from the repository root):
    python3 site/build.py --content DIR               build into site/dist/
    python3 site/build.py --content DIR --serve       build, serve on http://127.0.0.1:4105/, rebuild when a source changes
    python3 site/build.py --content DIR --serve 8000  same, on another port
    python3 site/build.py --content DIR --final       write the site to publish into public/, or nothing if it is not ready

KHAWA_CONTENT can replace --content.
"""
import argparse
import html
import json
import os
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
REDIRECTS = SITE / "_redirects"
IMAGES = REPO / "images"
FAVICON = REPO / "assets" / "icon" / "favicon-32x32.png"
CONTENT = None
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
        "identity": "Khawa Technology, SARL fondée en 2016 · Souffelweyersheim, près de Strasbourg, et La Rochelle",
        "cases": ("Réalisations", "/realisations"),
        "menu": "Menu",
        "skip": "Aller au contenu",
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
        "identity": "Khawa Technology, a SARL founded in 2016 · Souffelweyersheim near Strasbourg, and La Rochelle, France",
        "cases": ("Case studies", "/en/case-studies"),
        "menu": "Menu",
        "skip": "Skip to content",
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
KINDS = {"notre travail": "work", "volume": "volume", "croissance du client": "client"}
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


def typo_fr(text):
    text = re.sub(r" ([:;?!%»])", NB + r"\1", text)
    text = text.replace("« ", "«" + NB)
    text = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", NB, text)
    return re.sub(r"(?<=\d) (?=(?:M€|€|ms\b|s\b))", NB, text)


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
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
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
            notes = [g for g in group if g.startswith(("Composant", "Notes pour le design"))]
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


def heading(text, lang):
    return inline(text, lang).replace("e-commerce", '<span class="nb">e-commerce</span>')


def components(blocks):
    names = []
    for block in blocks:
        if block["t"] == "note" and block["text"].startswith("Composant"):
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


def links_html(text, lang, style):
    parts = []
    for label, url in LINK.findall(text):
        cls = "btn btn--primary" if style == "button" and url.endswith("/contact") else "textlink"
        parts.append(f'<a class="{cls}" href="{url}">{inline(label, lang)}</a>')
    return '<p class="links">' + " ".join(parts) + "</p>"


def stats_html(table, lang):
    tiles = []
    for row in table["rows"]:
        figure, caption, detail, kind = (row + ["", "", "", ""])[:4]
        figure = re.sub(r"^([-+]) ", lambda m: ("−" if m.group(1) == "-" else "+") + NB, figure).replace(" ", NB)
        tiles.append(
            f'<div class="stat stat--{KINDS.get(kind, "work")}">'
            f'<p class="stat__figure">{html.escape(figure, quote=False)}</p>'
            f'<p class="stat__caption">{inline(caption, lang)}</p>'
            f'<p class="stat__detail">{inline(detail, lang)}</p></div>')
    return f'<div class="stats stats--{min(len(tiles), 4)}">' + "".join(tiles) + "</div>"


def quote_html(block):
    lines = "".join(f"<p>{html.escape(l, quote=False)}</p>" for l in block["lines"])
    caption = ""
    if block.get("by"):
        name = block["by"].split(",")[0].strip()
        photo = image(f"testimonials/testimonials-{PHOTOS[name]}.jpg") if name in PHOTOS else None
        img = f'<img src="{photo}" alt="" width="56" height="56" loading="lazy">' if photo else ""
        caption = f'<figcaption>{img}<span>{html.escape(block["by"], quote=False)}</span></figcaption>'
    return f'<figure class="testimonial"><blockquote>{lines}</blockquote>{caption}</figure>'


def blocks_html(blocks, lang, style="text", tags=False, callout=False):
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
                out.append(links_html(block["text"], lang, style))
            elif status:
                out.append(f'<p class="status">{inline(status.group(1), lang)}<span class="badge">'
                           f'{inline(status.group(2), lang)}</span>{inline(status.group(3), lang)}</p>')
            elif callout:
                out.append(f'<p class="callout">{inline(block["text"], lang)}</p>')
            else:
                out.append(f'<p>{inline(block["text"], lang)}</p>')
        elif kind == "list":
            cls = ' class="tags"' if tags else ""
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
        elif kind == "note" and not FINAL:
            out.append(f'<aside class="note" hidden>{inline(block["text"], lang)}</aside>')
    flush()
    return "".join(out)


def card_html(card, lang, comps):
    title, blocks, media, role = card["title"], list(card["blocks"]), "", ""
    if "case-card" in comps or "case-grid" in comps:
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
    if "case-card" in comps or "case-grid" in comps:
        first = blocks[0] if blocks and blocks[0]["t"] == "p" and not is_links(blocks[0]) else None
        cut = re.match(r"(.+?[.!?])\s+(?=[A-ZÀ-ÖØ-Þ])", first["text"]) if first else None
        if first and (cut is None or cut.group(1).count("[") == cut.group(1).count("]")):
            head = cut.group(1) if cut else first["text"]
            tail = first["text"][cut.end():] if cut else ""
            hook = f'<p><strong class="hook">{inline(head, lang)}</strong> {inline(tail, lang)}</p>'
            blocks = blocks[1:]
    return (f'<article class="card">{media}<h3>{inline(title, lang)}</h3>{role}{hook}'
            f'{blocks_html(blocks, lang)}</article>')


COLS = {"door": 2, "case": 3, "use": 3, "offer": 2, "project": 2, "team": 2, "person": 2}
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


def section_html(section, lang):
    comps = components(section["blocks"])
    names = " + ".join(dict.fromkeys(comps)) or "prose-section"
    title = f'<h2>{heading(section["title"], lang)}</h2>'
    if "cta-banner" in comps:
        return (f'<section class="section section--cta"{component(names)}><div class="wrap">{title}'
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
            f'<li><span class="steps__n" aria-hidden="true"><span>{k}</span></span><div>'
            f'<h3>{inline(re.sub(r"^[0-9]+[.] ", "", c["title"]), lang)}</h3>{blocks_html(c["blocks"], lang)}</div></li>'
            for k, c in enumerate(cards, 1))
        long = any(sum(b["t"] == "p" for b in c["blocks"]) > 1 for c in cards)
        body += f'<ol class="steps{" steps--long" if long else ""}">{items}</ol>'
    elif cards:
        kind = next((c.split("-")[0] for c in comps if c in GRID), None)
        if kind:
            cols = 3 if kind == "offer" and len(cards) == 3 else min(COLS[kind], len(cards))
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
    if "testimonial-list" in comps:
        cls += " section--tint"
    return f'<section class="{cls}"{component(names)}><div class="wrap">{title}{body}</div></section>'


FACTS = re.compile(r"secteur, (.+?) ; période, (.+?) ; (?:notre )?rôle, (.+?)\. ")


def hero_html(page):
    lang, blocks = page["lang"], page["hero"]
    comps = components(blocks)
    parts, shown, extra = [], 0, ""
    for block in blocks:
        if block["t"] == "h":
            parts.append(f'<h1>{heading(block["text"], lang)}</h1>')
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
        note = next((b["text"] for b in blocks if b["t"] == "note" and "secteur" in b["text"]), "")
        facts = FACTS.search(note)
        if facts and lang == "fr":
            rows = zip(("Secteur", "Période", "Notre rôle"), facts.groups())
            parts.insert(1, '<dl class="hero__facts">' + "".join(
                f"<div><dt>{k}</dt><dd>{inline(v[0].upper() + v[1:], lang)}</dd></div>" for k, v in rows) + "</dl>")
    cls = "hero hero--home" if page["slug"] in ("/", "/en/") else "hero"
    return (f'<section class="{cls}"{component(" + ".join(dict.fromkeys(comps)) or "hero")}>'
            f'<div class="wrap"><div class="hero__in">{logo}{"".join(parts)}</div></div></section>{extra}')


def nav_html(page, other):
    lang, slug, ui = page["lang"], page["slug"], UI[page["lang"]]
    home = "/" if lang == "fr" else "/en/"

    def link(label, url):
        current = ' aria-current="page"' if url == slug else ""
        return f'<a href="{url}"{current}>{html.escape(label, quote=False)}</a>'

    groups = "".join(
        f'<details class="menu"><summary>{html.escape(name, quote=False)}</summary><div class="menu__panel">'
        + "".join(link(l, u) for l, u in items) + "</div></details>" for name, items in ui["groups"])
    links = "".join(link(l, u) for l, u in ui["links"])
    logo = image("logo/Khawa_logo_master_colorful_cropped_300x400.png")
    brand = f'<img src="{logo}" alt="Khawa Technology" width="80" height="60">' if logo else "Khawa Technology"
    switch = (f'<a class="lang" href="{other["slug"]}" hreflang="{ui["other"][1]}" lang="{ui["other"][1]}">'
              f'{ui["other"][0]}</a>')
    return (f'<header class="header"><div class="wrap header__in"><a class="brand" href="{home}">{brand}</a>'
            f'<nav id="nav" class="nav" aria-label="{ui["menu"]}">{groups}{links}{switch}</nav>'
            f'<a class="btn btn--primary btn--small" href="{ui["cta"][1]}">{ui["cta"][0]}</a>'
            f'<button class="burger" type="button" aria-expanded="false" aria-controls="nav">{ui["menu"]}</button>'
            f'</div></header>')


def trail(page):
    lang, slug, ui = page["lang"], page["slug"], UI[page["lang"]]
    home = "/" if lang == "fr" else "/en/"
    if slug == home:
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
    links = [f'<a href="{url}">{html.escape(label, quote=False)}</a>' for label, url in steps[:-1]]
    links.append(f'<span aria-current="page">{html.escape(steps[-1][0], quote=False)}</span>')
    return ('<nav class="crumb" aria-label="Fil d\'Ariane"><div class="wrap">'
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
    return hero_html(page) + "".join(section_html(s, page["lang"]) for s in page["sections"])


def page_html(page, other, before, after):
    lang, fm, ui = page["lang"], page["fm"], UI[page["lang"]]
    white = image("logo/Khawa_logo_white_92x92.png")
    foot_brand = f'<img src="{white}" alt="Khawa Technology" width="72" height="72">' if white else "Khawa Technology"
    foot_links = "".join(f'<a href="{u}">{html.escape(l, quote=False)}</a>' for l, u in ui["footer"])
    count = len(page["placeholders"])
    step = "".join(f'<a href="{p["slug"]}" rel="{rel}">{label}</a>'
                   for p, rel, label in ((before, "prev", "← Page précédente"), (after, "next", "Page suivante →")) if p)
    bar = (f'<div class="bar"><div class="wrap bar__in"><span>Aperçu de relecture · <code>{page["src"]}</code></span>'
           f'<span class="bar__ph" data-count="{count}">{count} repère{"s" if count != 1 else ""} à compléter</span>'
           f'<span class="bar__links"><a href="/relecture/">Toutes les pages</a>{step}'
           f'<button type="button" id="notes-toggle" aria-pressed="false">Consignes de design</button></span></div></div>')
    robots = '<meta name="robots" content="noindex, nofollow">\n'
    style = '<link rel="stylesheet" href="/assets/preview.css">\n'
    script = '<script src="/assets/preview.js"></script>\n'
    if FINAL:
        bar = robots = style = script = ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{html.escape(fm["title"], quote=False)}</title>
<meta name="description" content="{html.escape(fm["description"])}">
<link rel="canonical" href="{ORIGIN}{page["slug"]}">
<link rel="alternate" hreflang="fr" href="{ORIGIN}{fm["slug_fr"]}">
<link rel="alternate" hreflang="en" href="{ORIGIN}{fm["slug_en"]}">
<link rel="alternate" hreflang="x-default" href="{ORIGIN}{fm["slug_fr"]}">
{social_html(page)}
<link rel="icon" href="/favicon.png">
<link rel="stylesheet" href="/assets/site.css">
{style}{structured_data(page)}
</head>
<body>
<a class="skip" href="#main">{ui["skip"]}</a>
{bar}
{nav_html(page, other)}
{crumb_html(page)}
<main id="main">{main_html(page)}</main>
<footer class="footer"><div class="wrap footer__in"><div class="footer__id">{foot_brand}
<p>{html.escape(ui["identity"], quote=False)}</p></div>
<nav aria-label="Pied de page">{foot_links}</nav></div></footer>
<script src="/assets/site.js"></script>
{script}</body>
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
<p>Cet aperçu est construit à partir des fichiers Markdown de <code>fr/</code> et <code>en/</code>. Chaque page indique
en haut le fichier dont elle vient et le nombre de repères qui lui restent. Les textes surlignés sont les repères à
compléter : ils ne doivent pas partir en ligne. Le bouton « Consignes de design » affiche les consignes laissées au
design, qui ne font pas partie du texte du site.</p>
<h2>Pages, titres et descriptions</h2>
<table class="rv__table"><thead><tr><th>Français</th><th>English</th></tr></thead><tbody>{"".join(rows)}</tbody></table>
<h2>Repères à compléter ({len(missing)})</h2>
<table class="rv__table"><thead><tr><th>Repère</th><th>Pages</th></tr></thead><tbody>{todo}</tbody></table>
</main></body></html>
"""


def norm(text):
    text = html.unescape(text).replace(NB, " ").replace("−", "-")
    return re.sub(r"\s+", " ", text).strip()


def visible(markup):
    markup = re.sub(r'<aside class="note" hidden>.*?</aside>', " ", markup, flags=re.S)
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
        if target not in known:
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
    count = len(rendered)
    rendered[Path("sitemap.xml")] = sitemap(pairs)
    rendered[Path("robots.txt")] = ROBOTS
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
    if FAVICON.exists():
        shutil.copy(FAVICON, out / "favicon.png")
    return count, problems


def sources_mtime():
    files = [Path(__file__), REDIRECTS, CONTENT / "llms.txt", *STATIC.rglob("*"), *PREVIEW.rglob("*"),
             *(CONTENT / "fr").rglob("*.md"), *(CONTENT / "en").rglob("*.md")]
    return max(f.stat().st_mtime for f in files)


def report(count, problems):
    refused = FINAL and problems
    print(f"{PUBLIC} : rien n'a été écrit" if refused else f"{count} pages → {PUBLIC if FINAL else DIST}", flush=True)
    for problem in problems:
        print("  ! " + problem, flush=True)
    print(f"{len(problems)} écart(s) entre les fichiers et le rendu", flush=True)


def content_root(given):
    if not given:
        sys.exit("Dossier de contenu manquant : passez --content DOSSIER ou définissez KHAWA_CONTENT.")
    root = Path(given).expanduser().resolve()
    missing = [name for name in ("fr", "en", "llms.txt") if not (root / name).exists()]
    if missing:
        sys.exit(f"{root} n'est pas un dossier de contenu : il manque {', '.join(missing)}.")
    return root


def serve(port):
    state = {"built": sources_mtime(), "lock": threading.Lock()}

    class Handler(SimpleHTTPRequestHandler):
        def do_GET(self):
            with state["lock"]:
                latest = sources_mtime()
                if latest > state["built"]:
                    state["built"] = latest
                    # A child process, so that an edit to this file is picked up too.
                    subprocess.run([sys.executable, "-I", __file__, "--content", str(CONTENT)])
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
    parser = argparse.ArgumentParser(description="Build the new khawa.tech from a content folder.")
    parser.add_argument("--content", default=os.environ.get("KHAWA_CONTENT"), metavar="DIR",
                        help="folder that holds fr/, en/ and llms.txt (default: $KHAWA_CONTENT)")
    parser.add_argument("--serve", nargs="?", const=4105, type=int, metavar="PORT",
                        help="serve the build on 127.0.0.1 and rebuild when a source changes (default port: 4105)")
    parser.add_argument("--final", action="store_true",
                        help="write the site to publish into public/; writes nothing while a placeholder or a gap remains")
    args = parser.parse_args()
    if args.final and args.serve:
        parser.error("--final and --serve cannot be used together")
    FINAL = args.final
    CONTENT = content_root(args.content)
    count, problems = build()
    report(count, problems)
    if args.serve:
        serve(args.serve)
    elif problems:
        sys.exit(1)
