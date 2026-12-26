# -*- coding: utf-8 -*-
"""Produktempfehlungen als Text mit Amazon-Werbelinks (ohne Produktbilder)."""
from .core import *
from .components import *

PRODUCTS = {
 "uvlampe": dict(name="UV-Taschenlampe 395 nm",
   why="Bernstein leuchtet unter 395 nm meist gelb bis orange und fällt so im Tangsaum auf. Phosphor schließt die Lampe nicht aus. Nicht in die Augen leuchten.",
   url="https://www.amazon.de/s?k=uv+taschenlampe+395nm&tag=" + TAG),
 "buch": dict(name="Bestimmungsbuch Strand und Küste",
   why="Ein handliches Bestimmungsbuch für Muscheln, Schnecken, Quallen und Strandfunde an Nord- und Ostsee passt in jede Strandtasche.",
   url="https://www.amazon.de/s?k=bestimmungsbuch+strand+k%C3%BCste+nordsee+ostsee&tag=" + TAG),
 "becherlupe": dict(name="Becherlupe",
   why="Krabbe, Garnele oder Seestachelbeere kurz in Meerwasser setzen und von allen Seiten vergrößert anschauen. Danach zurück ins Wasser.",
   url="https://www.amazon.de/s?k=becherlupe+kinder&tag=" + TAG),
 "kescher": dict(name="Kescher mit Teleskopstiel",
   why="Für Garnelen und kleine Krebse im Priel. Ein feines Netz schont die Tiere.",
   url="https://www.amazon.de/s?k=kescher+teleskop+kinder&tag=" + TAG),
 "bernsteinkescher": dict(name="Kescher mit Teleskopstiel",
   why="Holt Tang und Treibgut aus dem flachen Wasser, ohne dass du tief hineinwaten musst.",
   url="https://www.amazon.de/s?k=kescher+teleskopstiel&tag=" + TAG),
 "forscherset": dict(name="Eimer-Set für Strandforscher",
   why="Eimer, Schaufel und Sieb für Sandburgen und zum kurzen Anschauen von Strandfunden.",
   url="https://www.amazon.de/s?k=strandspielzeug+set+eimer+sieb&tag=" + TAG),
 "wattschuhe": dict(name="Wattschuhe",
   why="Schützen im Watt vor scharfen Austern, Seepocken und Muschelschalen und sitzen auch im Schlick fest am Fuß.",
   url="https://www.amazon.de/s?k=wattschuhe&tag=" + TAG),
 "fernglas": dict(name="Celestron Nature DX 8x42",
   why="Für Seevögel im Watt und Robben auf der Sandbank, aus sicherem Abstand. 8-fache Vergrößerung, wasserdicht und leicht.",
   url="https://www.amazon.de/dp/B00B73JONS?tag=" + TAG),
 "vogelbuch": dict(name="Vogelführer für Küste und Meer",
   why="Möwen, Watvögel und Seeschwalben ähneln sich oft. Ein Vogelführer mit Bildern der Jugend- und Winterkleider hilft beim Bestimmen.",
   url="https://www.amazon.de/s?k=vogelf%C3%BChrer+k%C3%BCste+seev%C3%B6gel&tag=" + TAG),
 "sammelbox": dict(name="Sortierbox für Muscheln und Steine",
   why="Mit vielen kleinen Fächern, damit zerbrechliche Funde wie Herzigel und Plattmuscheln heil nach Hause kommen.",
   url="https://www.amazon.de/s?k=sortierbox+f%C3%A4cher+klein&tag=" + TAG),
 "strandmuschel": dict(name="Strandmuschel mit UV-Schutz",
   why="Schützt an windigen Tagen vor Sonne und Sand. Achte auf einfachen Aufbau und ein kleines Packmaß.",
   url="https://www.amazon.de/s?k=strandmuschel+uv+schutz&tag=" + TAG),
}

# Je Artseite ein dezenter Text-Werbelink unter „Mehr erfahren“, passend zur Gruppe
SPECIES_PICK = {"Seevögel": "vogelbuch", "Robben": "fernglas", "Wale & Delfine": "fernglas"}
SPECIES_PICK_FOR = {"bernstein": "uvlampe"}

def species_pick(s):
    return SPECIES_PICK_FOR.get(s["k"]) or SPECIES_PICK.get(s["grp"], "buch")

def gear_inline(key):
    """Ein einzelner Werbelink als Pille, mit Sternchen (Hinweis AD_SHORT darunter)."""
    return ad_link(PRODUCTS[key]["url"], esc(PRODUCTS[key]["name"]))

AD_SHORT = '<p class="adshort"><span aria-hidden="true">*</span> Werbelink zu Amazon: Kaufst du darüber, erhält der Meereskompass eine kleine Provision. Für dich ändert sich am Preis nichts.</p>'

def gear_list(keys):
    """Empfehlungen als schlichte Textliste: Name als Werbelink, darunter kurz, wofür."""
    li = "".join(f'<li>{ad_link(PRODUCTS[k]["url"], esc(PRODUCTS[k]["name"]))}<span>{esc(PRODUCTS[k]["why"])}</span></li>' for k in keys)
    return f'<ul class="gearlist">{li}</ul>'

ADNOTE = '<p class="adnote"><span aria-hidden="true">*</span> Werbelink: Wenn du über diesen Link etwas kaufst, erhält der Meereskompass eine kleine Provision von Amazon. Für dich ändert sich am Preis nichts. Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.</p>'

AMAZON_NOTICE = "Als Amazon-Partner verdiene ich an qualifizierten Verkäufen"
def adbanner(extra=""):
    """Werbehinweis als schlanke Zeile direkt unter der Überschrift, vor dem ersten Werbelink (wie beim Vogelkompass)."""
    return (f'<p class="adbanner"><b>Werbung</b> · Links mit <span aria-hidden="true">*</span><span class="sr-only">Sternchen</span> führen zu Amazon. '
            f'{AMAZON_NOTICE}, für dich ändert sich am Preis nichts.{(" " + extra) if extra else ""}</p>')
ADLABEL = '<p class="adlabel">Werbung</p>'


def gear_block(keys, title="Passende Ausrüstung", hid="h-gear"):
    """Abschnitt mit Text-Werbelinks am Ende einer Seite: Kennzeichnung, kurze Liste, Hinweis."""
    return (f'<section class="block adsec" aria-labelledby="{hid}"><div class="wrap">{ADLABEL}<h2 id="{hid}">{title}</h2>'
            f'{gear_list(keys)}{ADNOTE}</div></section>')

# Je Tiergruppe passende Ausrüstung (Seiten zu Gruppen, Vergleichen und Merkmalen)
GROUP_GEAR = {"Seevögel": ("vogelbuch", "fernglas"), "Robben": ("fernglas", "vogelbuch"), "Wale & Delfine": ("fernglas", "vogelbuch"),
              "Quallen": ("buch", "becherlupe"), "Krebse & Würmer": ("becherlupe", "kescher", "buch"),
              "Strandfunde": ("uvlampe", "sammelbox", "buch")}

def gear_for_group(grp):
    return GROUP_GEAR.get(grp, ("buch", "sammelbox"))

def gear_for_month(m):
    """Je Jahreszeit: im Sommer Watt und Strandtag, sonst Vögel, Robben und Bernstein nach dem Sturm."""
    if 5 <= m <= 9:
        return ("wattschuhe", "becherlupe", "strandmuschel", "buch")
    if m == 4:
        return ("fernglas", "vogelbuch", "buch")
    return ("fernglas", "vogelbuch", "uvlampe")
