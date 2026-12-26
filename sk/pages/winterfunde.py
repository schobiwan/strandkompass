# -*- coding: utf-8 -*-
"""„Winterfunde im Spülsaum“: Maskenkrebs, Kammstern, Herzigel und Laichballen der Wellhornschnecke (Quellen unten), Stand Dezember 2026."""
from ..core import *
from ..layout import *
from ..components import ext_link, byline, card

PATH = "ratgeber/winterfunde/index.html"
TITLE = "Winterfunde im Spülsaum"
DESC = "Maskenkrebs, Kammstern, Herzigel und Laichballen der Wellhornschnecke: woran du vier Winterfunde am Nordseestrand erkennst."

FINDS = [
    ("maske", "Maskenkrebs", "Ein kleiner, meist bräunlicher Krebs mit länglichem Panzer von bis zu 4 cm. Die Furchen auf dem Rücken können wie ein Gesicht aussehen, daher der Name. Er lebt im flachen Wasser, oft mit Algen oder Schwämmen getarnt."),
    ("kamm", "Nordischer Kammstern", "Ein flacher Seestern mit fünf spitz zulaufenden Armen, deren Ränder eine Reihe kurzer Stacheln tragen wie ein Kamm. Meist 10 bis 12 cm groß, oben hellorange, beige oder rötlich. Er lebt ab etwa 10 Metern Tiefe: Am Strand ist er ein Gast von weiter draußen."),
    ("herz", "Herzigel (Herzseeigel)", "Ein herzförmiges, hauchdünnes Gehäuse, am Strand meist schon ohne Stacheln und hell. Nach Winterstürmen liegen manchmal sehr viele davon an den Stränden des Wattenmeers."),
    ("laich", "Laichballen der Wellhornschnecke", "Leichte, schaumstoffartige Klumpen aus vielen Eikapseln, weißlich bis orange und oft faustgroß. Vom großen Tier selbst findest du meist nur diese leeren Ballen."),
]

SOURCES = [
    ("Universität Oldenburg: Corystes cassivelaunus (englisch)", "https://uol.de/en/icbm/umweltbiochemie/lehre/giglioexkursion/die-marinen-arten/artensteckbriefe/crustacea/corystes-cassivelaunus"),
    ("MarLIN: Masked crab (englisch)", "https://www.marlin.ac.uk/species/detail/1608"),
    ("Wikipedia: Nordischer Kammstern", "https://de.wikipedia.org/wiki/Nordischer_Kammstern"),
    ("Schutzstation Wattenmeer: Winterliche Strandfunde (2018)", "https://www.schutzstation-wattenmeer.de/aktuelles/news-beitrag/seeigel-einwegrasierer-seebaelle-isolierschaum/"),
    ("Schutzstation Wattenmeer: Die Wellhornschnecke", "https://www.schutzstation-wattenmeer.de/wissen/tiere/schnecken/wellhornschnecke/"),
]

def build_winterfunde():
    R = "../../"
    secs = "".join(f'<section class="block" id="{i}" aria-labelledby="h-{i}"><div class="wrap prose"><h2 id="h-{i}">{n}</h2><p>{t}</p></div></section>' for i, n, t in FINDS)
    toc = "".join(f'<a href="#{i}">{n.split(" (")[0]}</a>' for i, n, _ in FINDS)
    src = '<h3 class="srchead">Quellen</h3><ul class="srclist">' + "".join(f"<li>{ext_link(esc(u), esc(t))}</li>" for t, u in SOURCES) + "</ul>"
    cards = "".join(card(R, BY[k], i) for i, k in enumerate(("herzigel", "wellhornschnecke")))
    body = f'''<section class="block page"> <div class="wrap"> <h1>{TITLE}</h1>
<p class="intro">Winterstürme holen Dinge an den Strand, die man im Sommer selten sieht. Vier Funde, für die sich an der Nordsee ein zweiter Blick in den Spülsaum lohnt.</p>
<nav class="toc" aria-label="Auf dieser Seite">{toc}</nav> </div> </section>
{secs}
<section class="block" aria-labelledby="h-arten"><div class="wrap"><h2 id="h-arten">Mit Foto im Steckbrief</h2><ul class="grid">{cards}</ul></div></section>
<section class="block" aria-labelledby="h-gut"><div class="wrap"><h2 id="h-gut">Lebt es noch?</h2><p class="intro">Bewegt sich ein Krebs oder Seestern, setz ihn vorsichtig ins Wasser zurück. Leere Schalen darfst du in der Regel mitnehmen, in Schutzgebieten bleibt alles liegen.</p>
<p class="intro">Nach dem Sturm lohnt auch die Suche nach <a href="{R}ratgeber/bernstein-finden/index.html">Bernstein</a>. Was sonst los ist, zeigt die <a href="{R}strandjahr/januar/index.html">Küste im Januar</a>.</p>
{src}{byline(R, TITLE, "Dezember 2026")}</div></section>'''
    ld_all = ld({"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "inLanguage": "de-DE", "author": AUTHOR, "publisher": {"@id": ORG_ID},
                 "datePublished": "2026-12-26", "dateModified": "2026-12-26", "mainEntityOfPage": f"{DOMAIN}/ratgeber/winterfunde/"})
    write(PATH, page(PATH, TITLE, DESC, body, active="strandjahr", crumbs=[("Küstenjahr", "strandjahr/index.html"), (TITLE, "")], seafilter=False, extra_ld=ld_all))
