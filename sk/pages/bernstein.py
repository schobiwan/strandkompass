# -*- coding: utf-8 -*-
"""Ratgeber „Bernstein finden: wann, wo, womit“. Zeiten, Wind, Ausrüstung und Schutzgebiet nach Nordkurier-Berichten
von der Insel Usedom (Quellen unten), Stand Dezember 2026. Werbelinks erst am Seitenende: Ratgeber vor Produkt."""
from ..core import *
from ..layout import *
from ..components import ext_link, byline
from ..products import gear_block

PATH = "ratgeber/bernstein-finden/index.html"
TITLE = "Bernstein finden: wann, wo, womit"

FAQ = [
    ("Wann findet man am meisten Bernstein?", "Im Herbst und Winter, vor allem ein bis zwei Tage nach einem Sturm, wenn der Wind nachlässt und sich die Wellen legen. Auf Usedom gilt Wind aus Nordost als besonders günstig, Januar und Februar gelten als ergiebige Monate."),
    ("Welche Wellenlänge soll die UV-Lampe haben?", "Bei den Bernsteinführungen in Koserow auf Usedom wird mit 395 Nanometern gesucht. Bernstein leuchtet darunter meist gelb bis orange, Muschelschalen und Zigarettenfilter eher weißlich."),
    ("Erkennt die UV-Lampe auch Phosphor?", "Nein, verlass dich nicht darauf. Weißer Phosphor lässt sich auch unter UV-Licht mit Bernstein verwechseln. Im Zweifel bleibt das Stück am Strand liegen."),
    ("Darf ich überall nach Bernstein suchen?", "Nein. Vogelschutzgebiete sind tabu, auch im Winter. In Naturschutzgebieten und Nationalparks gelten eigene Betretungsregeln, die Schilder vor Ort gehen vor."),
]

SOURCES = [
    ("Nordkurier: So finden Sie Bernsteine auf Usedom und Rügen (2024, aktualisiert 2025)", "https://www.nordkurier.de/regional/usedom/die-jagd-nach-dem-gold-der-ostsee-so-finden-sie-bernsteine-auf-usedom-und-ruegen-2765410"),
    ("Nordkurier: Wind aus Nordost bringt Bernstein-Wochenende für Usedom (2021)", "https://www.nordkurier.de/regional/usedom/wind-aus-nordost-bringt-bernstein-wochenende-fur-usedom-1143248"),
    ("Nordkurier: Mit UV-Lampe und Kescher auf Usedom (2025)", "https://www.nordkurier.de/regional/usedom/mystische-lichter-an-der-ostsee-wie-auf-einem-fremden-planeten-4040393"),
    ("Nordkurier: Wer das Gold der Ostsee sucht, hat jetzt beste Chancen (2026)", "https://www.nordkurier.de/regional/anklam/anklam/wer-das-gold-der-ostsee-sucht-hat-jetzt-beste-chancen-4947535"),
    ("Nordkurier: Gefahr durch Phosphor im Ostsee-Strand (2026)", "https://www.nordkurier.de/regional/usedom/im-ostsee-strand-lauert-eine-heimliche-gefahr-die-im-ersten-moment-harmlos-aussieht-4625943"),
]

def build_bernstein():
    R = "../../"
    tips = lambda xs: '<ul class="tips">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in xs) + "</ul>"
    faq = '<div class="faq">' + "".join(f'<details class="fold faqitem" open data-fold><summary><h3>{esc(q)}</h3></summary><p>{esc(a)}</p></details>' for q, a in FAQ) + "</div>"
    src = '<h3 class="srchead">Quellen</h3><ul class="srclist">' + "".join(f"<li>{ext_link(esc(u), esc(t))}</li>" for t, u in SOURCES) + "</ul>"
    body = f'''<section class="block page"> <div class="wrap"> <h1>{TITLE}</h1>
<p class="intro">Im Herbst und Winter stehen die Chancen am besten: Stürme wühlen den Meeresboden auf und tragen Bernstein zusammen mit Tang und Holz an den Strand. Wer den richtigen Tag erwischt, braucht nur wenig Ausrüstung.</p>
<p><b>Kurz gesagt:</b> Geh <b>ein bis zwei Tage nach einem Sturm aus Nordost</b> an die Ostsee, such im frischen Tangsaum mit Kescher oder UV-Lampe und sammle in einer <b>Metalldose</b>. Vogelschutzgebiete sind tabu.</p>
<nav class="toc" aria-label="Auf dieser Seite"><a href="#wann">Wann</a><a href="#wo">Wo</a><a href="#womit">Womit</a><a href="#sicherheit">Phosphor</a><a href="#fragen">Fragen</a></nav> </div> </section>
<section class="block" id="wann" aria-labelledby="h-wann"><div class="wrap"><h2 id="h-wann">Wann: nach dem Sturm</h2>{tips([
    ("Herbst und Winter", "Die stürmische Jahreshälfte ist Bernsteinzeit. Auf Usedom gelten Januar und Februar als besonders ergiebig, weil Bernstein im kalten Wasser fast schwebt und leichter bewegt wird."),
    ("Ein bis zwei Tage nach dem Sturm", "Wenn der Wind nachlässt und die See ruhiger wird, bleiben die Funde am Strand liegen. Während des Sturms ist die Suche zu gefährlich."),
    ("Wind aus Nordost", "Er drückt an Usedoms Küste das Wasser auf den Strand und gilt dort als idealer Bernsteinwind. Auch Oststürme sind günstig."),
    ("Früh am Morgen", "Sei da, bevor andere den Spülsaum abgesucht haben. Mit der UV-Lampe geht es auch nach Einbruch der Dunkelheit.")])}</div></section>
<section class="block" id="wo" aria-labelledby="h-wo"><div class="wrap"><h2 id="h-wo">Wo: im frischen Tangsaum</h2>{tips([
    ("Zwischen Tang und dunklem Holz", "Bernstein ist leicht und landet dort, wo auch Tang, Holz und schwarze Kohlestückchen liegen."),
    ("Ostsee", "Usedom, Rügen und der Darß sind bekannte Fundküsten."),
    ("Nordsee", f'Auch hier gibt es Bernstein, etwa auf Sylt, Amrum und in St. Peter-Ording. An dieser Westküste weht Nordost vom Land weg, günstig ist dort Sturm aus West.'),
    ("Nicht in Vogelschutzgebieten", "Rastende Vögel brauchen gerade im Winter Ruhe. Das Vogelschutzgebiet bei Peenemünde darf auch zum Bernsteinsuchen nicht betreten werden. Beachte überall Absperrungen und Schilder.")])}
<p class="intro">Mehr zu den Küsten: <a href="{R}ostsee/index.html">Funde an der Ostsee</a> und <a href="{R}nordsee-ostsee/index.html">Nordsee und Ostsee im Vergleich</a>.</p></div></section>
<section class="block" id="womit" aria-labelledby="h-womit"><div class="wrap"><h2 id="h-womit">Womit: Kescher, UV-Lampe, Dose</h2>{tips([
    ("Kescher", "Damit holst du Tang und Treibgut aus dem flachen Wasser und schaust es am Strand in Ruhe durch."),
    ("UV-Lampe mit 395 nm", "Im Dunkeln leuchtet Bernstein darunter meist gelb bis orange. Nie in die Augen leuchten."),
    ("Verschließbare Metalldose", "Für alle Funde. Nichts kommt in die Hosen- oder Jackentasche."),
    ("Warme Kleidung und Stiefel", "Gummistiefel oder Wathose, dazu eine normale Taschenlampe mit Ersatzbatterien für den Rückweg.")])}
<p class="intro">Ob dein Fund wirklich Bernstein ist, zeigen die Proben unter <a href="{R}unterscheiden/bernstein-oder-stein/index.html">Bernstein oder Stein</a>. Fotos und Merkmale stehen im <a href="{R}arten/bernstein/index.html">Steckbrief Bernstein</a>, andere auffällige Steine unter <a href="{R}aussehen/stein-am-strand/index.html">Besonderer Stein am Strand</a>.</p></div></section>
<section class="block" id="sicherheit" aria-labelledby="h-phos"><div class="wrap"><div class="warnbox"><h2 id="h-phos">Vorsicht: weißer Phosphor</h2><p>Aus Munition des Zweiten Weltkriegs wird an der Ostsee, vor allem auf Usedom, manchmal weißer Phosphor angespült. Er sieht Bernstein zum Verwechseln ähnlich und kann sich beim Trocknen ab etwa 20 °C selbst entzünden.</p><ul><li>Funde nie am Körper tragen, sondern in der Metalldose sammeln.</li><li>Auch die UV-Lampe schließt Phosphor nicht aus. Im Zweifel liegen lassen und die Polizei unter 110 verständigen.</li><li>Bei Verbrennungen den Notruf 112 wählen.</li></ul></div></div></section>
<section class="block" id="fragen" aria-labelledby="h-faq"><div class="wrap"><h2 id="h-faq">Häufige Fragen</h2>{faq}
<p class="intro">Was im Winter sonst an der Küste los ist, zeigt die <a href="{R}strandjahr/januar/index.html">Küste im Januar</a>, was noch im Spülsaum liegt, die Seite <a href="{R}ratgeber/winterfunde/index.html">Winterfunde im Spülsaum</a>.</p>
{src}{byline(R, "Bernstein finden", "Dezember 2026")}</div></section>''' + gear_block(("uvlampe", "bernsteinkescher"), "Lampe und Kescher", "h-gear")
    ld_all = ld({"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "inLanguage": "de-DE", "author": AUTHOR, "publisher": {"@id": ORG_ID},
                 "datePublished": "2026-12-26", "dateModified": "2026-12-26", "mainEntityOfPage": f"{DOMAIN}/ratgeber/bernstein-finden/"}) + \
             ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    write(PATH, page(PATH, TITLE, "Bernstein an der Ostsee finden: ein bis zwei Tage nach einem Sturm aus Nordost, mit Kescher und UV-Lampe (395 nm). Mit Schutzgebieten und Phosphor-Warnung.",
          body, active="ausruestung", crumbs=[("Ausrüstung", "ausruestung/index.html"), ("Bernstein finden", "")], seafilter=False, extra_ld=ld_all))
