# Meereskompass

Statische Website zum Bestimmen von Seevögeln, Robben und Walen an Nord- und Ostsee,
dazu Quallen, Muscheln und Strandfunde. Schwesterseite von Vogelkompass und Waldtierkompass.

Domain: meereskompass.de (frühere Arbeitsnamen: Strandkompass, Küstenkompass; das Repository heißt weiter `strandkompass`).
Reihenfolge der Gruppen überall: Seevögel, Robben, Wale & Delfine, danach die übrigen Funde.

## Bauen

```
npm ci                  # einmalig: esbuild, lightningcss, purgecss
python3 build.py        # erzeugt die fertige Seite in dist/
python3 tools/check.py  # prüft Links, Fotos, Bildnachweise und Daten
npm run perf            # Leistungsbudget (Lighthouse Handy), muss vor jedem Push grün sein
```

`dist/` wird mit ins Repository eingecheckt. statichost.eu veröffentlicht den Ordner direkt (siehe `statichost.yml`).

## Aufbau

| Pfad | Inhalt |
| --- | --- |
| `data.py` | Alle Inhalte: Funde, Doppelgänger, Strandjahr, Nordsee/Ostsee |
| `data_aussehen.py` | Seiten „Nach Aussehen“ (Merkmal → passende Arten) |
| `data_helfen.py` | Anleitungen „Tieren helfen“ (/helfen/): junge Robbe, Totfund, kranker Seevogel, Strandmüll, Spülsaum mit Kindern, Vögel nicht stören |
| `credits.json` | Bildnachweise (Urheber, Lizenz, Quelle) je Foto |
| `photos/` | Fotos als WebP und AVIF, je 720 × 576 und 400 × 320 |
| `sk/core.py` | Pfade, Konstanten, Stand der Inhalte, Helfer (Sortierung, Artikel) |
| `sk/icons.py` | Symbole, Logo, Tonne, Rippelmarken |
| `sk/layout.py` | Seitengerüst, Navigation, Fuß, Meer-Umschalter |
| `sk/components.py` | Bausteine: Fotos, Bildangaben, Fundkarten, „Kurz gesagt“, externe und Werbelinks |
| `sk/products.py` | Empfehlungen als Text-Werbelinks (Amazon), ohne Produktbilder |
| `sk/pages/` | Die Seiten: Start, Arten, Doppelgänger, Nach Aussehen, Küstenjahr, Meere, Fernglas-Ratgeber, Info, Über, 404 |
| `sk/assets.py` | Schriften, Fotos und Icons kopieren, CSS/JS bündeln, Sitemap, llms.txt, _headers |
| `src/css/` | `base.css` (Grundgerüst), `extra.css` (Meereskompass) |
| `src/js/` | `app.js` (jede Seite, mit Menü, Schnellsuche, Tönen), `home.js` (Startseite), `search.js` (Suche) |
| `icons/` | Favicon und App-Icons (aus `favicon.svg` gerendert) |
| `tools/` | Prüfskript, Foto- und Ton-Werkzeuge |

## Redaktionsregeln: Links

`python3 tools/check.py` prüft die Regeln, die sich automatisch prüfen lassen. Gleiche Regeln wie beim Gartentierkompass.

**Verhalten**
- Interne Links: im selben Fenster. Der Linktext sagt, wohin es geht („Seehund oder Kegelrobbe? Alle Unterschiede“), nie „hier“.
- Sammel-Links enden einheitlich auf „… ansehen“ („Alle Quallen ansehen“, „Alle Treffer mit Filtern ansehen“).
- Fremde Seiten (Wikipedia, Wikimedia, BSH …): neues Fenster, `rel="noopener"`, Screenreader-Hinweis „(öffnet in neuem Fenster)“. Immer über `ext_link()` in `sk/components.py`.
- Schwesterseiten (Vogel-, Waldtier-, Gartentierkompass): im selben Fenster, ohne Hinweis. `ext_link()` erkennt sie an `FAMILY`.
- Werbelinks (Amazon, GetYourGuide, Holidu): Produkt- oder Tourname als Text mit Sternchen, neues Fenster, `rel="sponsored nofollow noopener"`, Werbehinweis auf der Seite. Über `ad_link()` bzw. `trip_ad()`.
- Bild- und Tonnachweise: Urheber verlinkt auf die Commons-Seite, Lizenzkürzel auf den Lizenztext, beides wie fremde Seiten.

**Aussehen** (Abschnitt „Linktypen“ am Ende von `src/css/extra.css`; Prüfung: `npm run test:links`)
1. Textlink in Absätzen, Listen, Tabellen und Überschriften: Priel-Blau, 1 px unterstrichen, normale Schriftstärke (in Überschriften die der Überschrift); fremde Seiten und Werbelinks mit ↗; „Unterschiede ansehen“ mit →. Beim Überfahren und im Fokus dunkelrot (`--rust-text`) und 2 px unterstrichen.
2. Leiser Link (Brotkrumen, Fußzeile, Stand-Zeile, Quellen, Bildnachweise): gedämpfte oder geerbte Textfarbe, fein unterstrichen, kein ↗; beim Überfahren dunkelrot.
3. Pille (Mehr erfahren, Inhaltsverzeichnis, Nach Aussehen): überall gleiche Form, Größe (40 px) und Fläche; fremde Seiten mit ↗.
4. Schaltfläche (`.btn`, `.btn.ghost`, 44 px): Hauptweg einer Seite; fremde Seiten mit ↗.
5. Karte (Arten, Meere, Monate, Doppelgänger, Weiter entdecken, Blättern): die ganze Fläche ist der Link. Beim Überfahren und im Fokus wird der Titel dunkelrot und unterstrichen; Karten mit Schatten heben sich zusätzlich (nicht bei reduzierter Bewegung).
- Ausnahme Kalender (Monatsbuchstaben und Artnamen in `table.cal`): jede Zelle ist ein Link, die Unterstreichung erscheint erst beim Überfahren.
- Rost steht bei Text immer als `--rust-text` (erfüllt AA), `--rust` nur für Rahmen und Linien. Der Fokus ist überall eine 3-px-Linie mit Abstand.
- Neue Links einer der fünf Arten zuordnen; ein neuer Stil lässt `npm run test:links` scheitern.

## Neue Fotos

Die Fotos kommen von Wikimedia Commons. Ein GitHub-Workflow lädt sie:

1. Arten in `tools/photo_list.json` eintragen (Wikipedia-Artikel oder `File:Name.jpg`).
2. Workflow „Fotos laden“ unter *Actions* starten. Das Ergebnis landet im Zweig `fotos-eingang`.
3. Fotos zuschneiden, nach `photos/` legen und Urheber, Lizenz und Quelle in `credits.json` eintragen.
4. `node tools/make_avif.mjs` erzeugt die AVIF-Fassungen (rund ein Viertel kleiner). Die Seiten liefern AVIF über `<picture>` aus, WebP bleibt Rückfall. `tools/check.py` meldet fehlende oder veraltete AVIF-Dateien.
