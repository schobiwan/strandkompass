# -*- coding: utf-8 -*-
"""Seitengerüst: Kopf, Navigation, Fuß und Meer-Umschalter."""
import re
from .core import *
from .icons import *
from .components import feedback_href, FB_PAGE

# Strukturierte Daten (schema.org): Herausgeber und Website sind über @id verknüpft; die Startseite beschreibt sie vollständig
ORG_ID, WEBSITE_ID = DOMAIN + "/#org", DOMAIN + "/#website"
# Gemeinsame Kennung für Nico Schober auf allen Kompassseiten (Vogel-, Wald-, Meeres-, Gartentierkompass).
# Muss nicht erreichbar sein; so erkennt Google, dass dieselbe Person hinter allen Seiten steht.
PERSON_ID = "https://nicoschober.com/#person"
AUTHOR = {"@type": "Person", "@id": PERSON_ID, "name": "Nico Schober", "url": "https://www.nicoschober.com/",
          "sameAs": ["https://www.linkedin.com/in/schobernico/", "https://www.xing.com/profile/Nico_Schober/"]}
# Awin-Bestätigung der Werbefläche (nur Startseite)
AWIN_META = '<meta name="verification" content="ee293cf1f85b91260fdca62510538eb4">'

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'
LDJSON = ld({"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": ORG_ID, "name": SITE, "url": DOMAIN + "/", "logo": DOMAIN + "/icon-512.png",
     "founder": AUTHOR},
    {"@type": "WebSite", "@id": WEBSITE_ID, "name": SITE, "url": DOMAIN + "/", "inLanguage": "de-DE", "publisher": {"@id": ORG_ID},
     "description": "Seevögel, Robben und Wale an Nord- und Ostsee bestimmen, dazu Quallen, Muscheln und Strandfunde."}]})

def crumbs_ld(crumbs):
    items = [(SITE, DOMAIN + "/")] + [(lab, DOMAIN + "/" + href.replace("index.html", "")) for lab, href in crumbs[:-1]] + [(crumbs[-1][0], None)]
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": u} if u else {})} for i, (n, u) in enumerate(items)]})

# Hauptnavigation nach den Fragen der Besucher (wie beim Vogelkompass):
# Bestimmen ▾ (Wer ist das?) · Nord- & Ostsee ▾ (Was gibt es wo?) · Küstenjahr (Was ist jetzt los?) · Unterwegs ▾ (Sicher und gut ausgerüstet)
# Ohne JavaScript führen die Menü-Reiter auf ihre Übersichtsseite.
def _n(g): return sum(1 for x in SPECIES if x["grp"] in g)
NAV = [
    dict(key="bestimmen", label="Bestimmen", short="Bestimmen", icon="bino", href="index.html", intro="Wer oder was ist das?", items=[
        ("index.html#arten", "Suchen und filtern", "Nach Name oder Merkmal, z. B. „Möwe“ oder „brennt“"),
        ("arten/seevoegel/index.html", "Seevögel", f"{_n(('Seevögel',))} Arten, von der Möwe bis zum Basstölpel"),
        ("arten/index.html#robben", "Robben, Wale und Delfine", f"{_n(('Robben', 'Wale & Delfine'))} Arten, vom Seehund bis zum Pottwal"),
        ("arten/index.html#quallen", "Quallen, Muscheln und Strandfunde", f"{len(SPECIES) - _n(('Seevögel', 'Robben', 'Wale & Delfine'))} Arten und Funde am Spülsaum"),
        ("aussehen/index.html", "Nach Aussehen", "Möwe mit schwarzem Kopf, rote Qualle …"),
        ("unterscheiden/index.html", "Doppelgänger unterscheiden", f"{len(PAIRS)} ähnliche Arten im direkten Vergleich"),
        ("arten/index.html", "Alle Arten im Überblick", f"{len(SPECIES)} Steckbriefe nach Gruppen"),
    ]),
    dict(key="meere", label="Nord- & Ostsee", short="Meere", icon="seas", href="nordsee-ostsee/index.html", intro="Was gibt es wo zu sehen?", items=[
        ("nordsee/index.html", "Nordsee", "Wattenmeer, Helgoland, Seehunde und Kegelrobben"),
        ("ostsee/index.html", "Ostsee", "Bodden, Steilküsten, Eiderenten und Bernstein"),
        ("nordsee-ostsee/index.html", "Nordsee und Ostsee im Vergleich", "Gezeiten, Salz und welche Tiere wo leben"),
    ]),
    dict(key="jahr", label="Küstenjahr", short="Jahr", icon="year", href="strandjahr/index.html"),
    dict(key="unterwegs", label="Unterwegs", short="Unterwegs", icon="pack", href="am-strand/index.html", intro="Sicher, rücksichtsvoll und gut ausgerüstet an die Küste", items=[
        ("am-strand/index.html", "Sicher am Strand", "Quallen, Heuler, Phosphor und das Watt"),
        ("helfen/index.html", "Tieren helfen", "Robbe, Seevogel oder Wal gefunden? Müll sammeln, nicht stören"),
        ("ausruestung/index.html", "Ausrüstung", "Fernglas, Vogelführer, UV-Lampe und Wattschuhe"),
        ("ratgeber/fernglas/index.html", "Fernglas für die Küste", "8x42 oder 10x42? Vier Gläser im Vergleich"),
        ("ratgeber/bernstein-finden/index.html", "Bernstein finden", "Wann, wo und womit nach dem Sturm"),
    ]),
]
# Seiten-Schlüssel (active) → Bereich der Navigation
AREA = {"index": "bestimmen", "arten": "bestimmen", "unterscheiden": "bestimmen", "nordsee-ostsee": "meere", "nordsee": "meere", "ostsee": "meere",
        "strandjahr": "jahr", "am-strand": "unterwegs", "helfen": "unterwegs", "ausruestung": "unterwegs", "aussehen": "bestimmen"}

def nav_tabs(R, path, active):
    area = AREA.get(active or "", None)
    out = []
    for m in NAV:
        cur = ' aria-current="true"' if area == m["key"] else ""
        inner = f'{ICON[m["icon"]]}<span class="tl">{m["label"]}</span><span class="ts">{m["short"]}</span>'
        if "items" not in m:
            out.append(f'<li><a class="tab" href="{R}{m["href"]}"{cur.replace("true", "page")}>{inner}</a></li>')
            continue
        lis = "".join(f'<li><a href="{R}{h}"{" aria-current=\"page\"" if h == path else ""}><b>{t}</b><span>{d}</span></a></li>' for h, t, d in m["items"])
        out.append(f'<li class="has-menu"><a class="tab" href="{R}{m["href"]}" data-menu="{m["key"]}"{cur}>{inner}{ICON["chev"]}</a>'
                   f'<div class="mpanel" id="menu-{m["key"]}" hidden><p class="mintro">{m["intro"]}</p><ul>{lis}</ul></div></li>')
    return "".join(out)

# Gewähltes Meer früh setzen, damit beim Laden nichts springt
# Kopfskript: gewähltes Meer anwenden; Familienlink (?familie) blendet Werbung in diesem Browser dauerhaft aus, ?werbung=an zeigt sie wieder
SEA_BOOT = '<script>try{var s=localStorage.getItem("sk-sea");if(s==="nord"||s==="ost")document.documentElement.dataset.sea=s}catch(e){}try{var u=new URLSearchParams(location.search);if(u.has("familie"))localStorage.setItem("sk-ohnewerbung","1");if(u.get("werbung")==="an")localStorage.removeItem("sk-ohnewerbung");if(localStorage.getItem("sk-ohnewerbung"))document.documentElement.dataset.ohnewerbung=""}catch(e){}</script>'

# Unterseiten vorladen (Speculation Rules): nur interne Links, erst bei Zeigen/Antippen ("moderate"); Browser ohne Unterstützung ignorieren es
PREFETCH = ('<script type="speculationrules">{"prefetch":[{"source":"document","where":{"and":[{"href_matches":"/*"},'
            '{"not":{"selector_matches":"[rel~=nofollow], [target=_blank], [download]"}}]},"eagerness":"moderate"}]}</script>')

def seaswitch(extra=""):
    """Umschalter Beide · Nordsee · Ostsee; app.js merkt sich die Wahl."""
    b = lambda v, t: f'<button type="button" class="seabtn{"" if v else " seabtn-all"}" data-sea-set="{v}" aria-pressed="{"true" if not v else "false"}">{t}</button>'
    return (f'<div class="seasw{(" " + extra) if extra else ""}" role="group" aria-label="Meer wählen">'
            f'{b("", "Beide Meere")}{b("nord", "Nordsee")}{b("ost", "Ostsee")}</div>')

def seabar(R):
    return (f'<div class="seabar"><div class="wrap seabar-in"><span class="seabar-l">Zeige Arten von</span>{seaswitch()}'
            f'<a class="seabar-more" href="{R}nordsee-ostsee/index.html">Unterschiede ansehen<span class="sr-only"> (Nordsee und Ostsee im Vergleich)</span></a></div></div>')

# ------------------------------------------------------------------ Layout
SEARCH_DLG = ('<dialog class="sdlg" id="sdlg" aria-labelledby="sdlg-title"> <form method="get" action="{R}index.html" class="sform" id="sform">'
              '<h2 class="sr-only" id="sdlg-title">Art suchen</h2><label class="search" for="sq">' + ICON["find"] + '<span class="sr-only">Name oder Aussehen</span>'
              '<input type="search" id="sq" name="q" placeholder="Name oder Aussehen, z. B. roter Schnabel" autocomplete="off" enterkeyhint="search"></label>'
              '<button type="button" class="sclose" id="sclose">Schließen</button></form> <p class="sr-only" id="sstatus" role="status" aria-live="polite"></p><ul class="sresults" id="sresults" aria-label="Treffer"></ul>'
              '<p class="smore" id="smore" hidden><a id="smore-link" href="{R}index.html#arten">Alle Treffer mit Filtern ansehen</a></p> </dialog>')

def snippet(desc, limit=158):
    """Beschreibung für Suchergebnisse: passt sie nicht in rund 158 Zeichen, fallen ganze Sätze vom Ende weg,
    notfalls endet sie an einer Wortgrenze mit Auslassungspunkten. So schneidet Google nicht mitten im Satz ab."""
    desc = " ".join(desc.split())
    if len(desc) <= limit:
        return desc
    parts = re.split(r"(?<=[.!?])\s+", desc)
    while len(parts) > 1 and len(" ".join(parts)) > limit:
        parts.pop()
    out = " ".join(parts)
    if len(out) > limit or len(out) < 70:
        out = desc[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:–- ") + "…"
    return out


def page(path, title, desc, body, active=None, scripts=(), crumbs=None, data=None, is_home=False, og="og.jpg", seafilter=True, root=None, noindex=False, extra_ld=""):
    """root: fester Pfad zur Wurzel, z. B. "/" für die 404-Seite, die unter beliebigen Adressen erscheint."""
    depth = path.count("/")
    R = "../" * depth if root is None else root
    canon = DOMAIN + "/" + (path[:-len("index.html")] if path.endswith("index.html") else path)
    cr = ""
    if crumbs:
        items = [f'<li><a href="{R}index.html">Start</a></li>']
        for (lab, href) in crumbs[:-1]:
            items.append(f'<li><a href="{R}{href}">{esc(lab)}</a></li>')
        items.append(f'<li><span aria-current="page">{esc(crumbs[-1][0])}</span></li>')
        cr = f'<nav class="crumbs wrap" aria-label="Brotkrumen"><ol> {" ".join(items)} </ol></nav>'
        extra_ld += crumbs_ld(crumbs)
    dj = f'<script type="application/json" id="wk-data">{json.dumps(data, ensure_ascii=False)}</script>' if data is not None else ""
    sc = f'<script type="module" src="{R}assets/{(scripts[0] if scripts else "app.js")}"></script>'
    # Suchergebnisse zeigen rund 60 Zeichen Titel: der Seitenname hängt nur an, wenn er noch ganz hineinpasst
    full_title = title if is_home or len(f"{title} · {SITE}") > 60 else f"{title} · {SITE}"
    desc = snippet(desc)
    html = f'''<!DOCTYPE html><html lang="de" data-root="{R or './'}" data-index> <head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>{esc(full_title)}</title><meta name="description" content="{esc(desc)}">{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{canon}">'}<meta name="theme-color" content="#fbf6ea" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0c171c" media="(prefers-color-scheme: dark)"><meta name="color-scheme" content="light dark">{SEA_BOOT}<link rel="icon" href="{R}favicon.ico" sizes="48x48"><link rel="icon" href="{R}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{R}apple-touch-icon.png"><link rel="manifest" href="{R}site.webmanifest"><link rel="preload" href="{R}fonts/outfit-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{R}fonts/instrument-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin><meta property="og:type" content="website"><meta property="og:site_name" content="{SITE}"><meta property="og:locale" content="de_DE"><meta property="og:title" content="{esc(full_title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/photos/{og}"><meta name="twitter:card" content="summary_large_image">{LDJSON if is_home else ""}{AWIN_META if is_home else ""}{extra_ld}<link rel="stylesheet" href="{R}assets/site.css"></head> <body> {LOGO} <a class="skip" href="#main">Zum Inhalt springen</a> <nav class="appnav" aria-label="Hauptnavigation"> <div class="wrap"> <a class="brand" href="{R}index.html"><svg class="logo" aria-hidden="true"><use href="#logo-mark"></use></svg><span>{SITE}</span><span class="sr-only">, zur Startseite</span></a> <ul class="tabs" id="tabs"> {nav_tabs(R, path, active)} </ul> <button class="navsearch" type="button" id="navsearch" aria-haspopup="dialog" aria-controls="sdlg">{ICON["find"]}<span class="sr-only">Art suchen</span><span class="nsl" aria-hidden="true">Suchen</span></button> </div> <div class="mbackdrop" id="mbackdrop" hidden></div> </nav> {SEARCH_DLG.replace("{R}", R or "")} <main id="main" tabindex="-1"{' class="seafilter"' if seafilter else ""}> {cr} {body} </main> {footer(R)} {dj}{sc}{PREFETCH} </body> </html>'''
    from urllib.parse import quote
    return html.replace(FB_PAGE, quote(canon if not noindex else DOMAIN + '/'))

FOOT_SCENE = ('<div class="fscene" aria-hidden="true">'
    '<svg class="fs-sea" viewBox="0 0 1200 150" preserveAspectRatio="none" focusable="false"><path class="fs-band" d="M0 150V92H1200V150Z"/><path class="fs-isle" d="M40 93C120 78 260 76 360 93Z"/><path class="fs-sand" d="M700 112C800 98 960 98 1060 112Z"/><path class="fs-wave" d="M0 150V126C200 116 380 132 600 126S1000 116 1200 124V150Z"/></svg>'
    '<svg class="fs-light" viewBox="0 0 40 90" focusable="false"><path class="fs-hull" d="M13 15l7-10 7 10z"/><rect class="fs-hull" x="15" y="15" width="10" height="11"/><rect class="fs-lamp" x="17.5" y="17.5" width="5" height="6"/><rect class="fs-hull" x="10" y="26" width="20" height="4"/><path class="fs-hull" d="M13.5 30h13l4.5 58h-22z"/><path class="fs-ring" d="M12.6 42h14.8l.9 12H11.7z"/><path class="fs-ring" d="M10.8 66h18.4l.9 12H9.9z"/></svg>'
    '<svg class="fs-seals" viewBox="0 0 150 34" focusable="false"><path class="fs-seal" d="M2 31c7-1 11-7 19-11 10-5 22-5 31-1 5 2 9 1 12-3 3-4 8-4 10 0 2 4-1 8-5 10-3 2-5 5-9 5z"/><path class="fs-seal" d="M88 31c5-1 8-5 14-8 8-4 17-4 24-1 4 2 7 1 9-2 3-3 6-3 8 0 2 3-1 6-4 8-2 1-4 3-7 3z"/></svg>'
    '<svg class="fs-gulls" viewBox="0 0 120 56" focusable="false"><path class="fs-gull" d="M2 16c8-10 15-11 24-1 9-10 17-8 25 1-9-4-16-3-25 6-8-8-15-10-24-6z"/><path class="fs-gull" d="M64 38c6-7 11-8 18-1 7-7 12-6 18 1-6-3-12-2-18 4-6-5-12-6-18-4z"/><path class="fs-gull" d="M86 8c5-5 8-6 13-1 5-5 9-4 13 1-5-2-8-1-13 3-5-4-8-4-13-3z"/></svg></div>')

def footer(R):
    best = [("arten/seevoegel/index.html", "Seevögel"), ("arten/robben/index.html", "Robben"), ("arten/wale-delfine/index.html", "Wale und Delfine"),
            ("arten/quallen/index.html", "Quallen"), ("arten/muscheln/index.html", "Muscheln"), ("arten/strandfunde/index.html", "Strandfunde"),
            ("aussehen/index.html", "Nach Aussehen bestimmen"), ("unterscheiden/index.html", "Doppelgänger unterscheiden"), ("arten/index.html", "Alle Arten im Überblick")]
    ent = [("nordsee/index.html", "Nordsee"), ("ostsee/index.html", "Ostsee"), ("strandjahr/index.html", "Küstenjahr"),
           ("am-strand/index.html", "Sicher am Strand"), ("helfen/index.html", "Tieren helfen"), ("ausruestung/index.html", "Ausrüstung"), ("ratgeber/fernglas/index.html", "Fernglas für die Küste"), ("ratgeber/bernstein-finden/index.html", "Bernstein finden")]
    leg = [("ueber/index.html", "Über den Meereskompass"), ("impressum/index.html", "Impressum"), ("datenschutz/index.html", "Datenschutz"), ("bildnachweis/index.html", "Bildnachweis und Lizenzen")]
    li = lambda xs: "".join(f'<li><a href="{R}{h}">{t}</a></li>' for h, t in xs)
    return f'''<footer> {FOOT_SCENE} <div class="fblock"> <div class="wrap"> <div class="ftop"> <div> <a class="flogo" href="{R}index.html"><svg class="logo" aria-hidden="true"><use href="#logo-mark"></use></svg><span>{SITE}</span></a> <p class="ftag">Tiere an Nord- und Ostsee bestimmen, beobachten und ihnen helfen.</p> </div> <div class="fcols"> <nav aria-label="Bestimmen"><p class="fhead">Bestimmen</p><ul>{li(best)}</ul></nav> <nav aria-label="An der Küste"><p class="fhead">An der Küste</p><ul>{li(ent)}</ul></nav> <nav aria-label="Mitmachen und mehr"><p class="fhead">Mitmachen und mehr</p><ul><li><a href="{feedback_href("", "Feedback")}">Feedback und Ideen</a></li><li><a href="https://vogelkompass.de/">Vogelkompass: Vögel bestimmen</a></li><li><a href="https://waldtierkompass.de/">Waldtierkompass: Tiere im Wald</a></li><li><a href="https://gartentierkompass.de/">Gartentierkompass: Tiere im Garten</a></li></ul></nav> </div> </div> <nav class="flegal" aria-label="Rechtliches">{"".join(f'<a href="{R}{h}">{t}</a>' for h, t in leg)}</nav> <p class="fproject">Ein privates Projekt von <a href="{R}ueber/index.html">Nico Schober</a> aus Bremen.</p> <p class="footnote">Fotos: Wikimedia Commons, unter freien Lizenzen. Mit * markierte Links sind Werbelinks. Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.</p> </div> </div> </footer>'''
