/**
 * Einheitlichkeit der Links auf der ganzen Website (Linkkonzept: siehe Skill kompass-website-pflege).
 * Öffnet alle Seiten in dist/ und fasst jeden sichtbaren Link nach seinem Aussehen zusammen
 * (Klasse, Umgebung, Farbe, Linie, Gewicht, Kapselform, Höhe, Pfeil, intern/extern).
 * Jede Kombination muss in tests/kompass/links-baseline.json als gewollt eingetragen sein; eine neue Kombination
 * ist ein neuer Linkstil und lässt den Test scheitern. Gewollt? Dann Basis neu schreiben: node tests/kompass/links.mjs --update
 * Aufruf: npm run test:links   (nach npm run build)
 */
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright-core';
import { serve, chromePath } from './serve.mjs';

const root = path.resolve(import.meta.dirname, '../..');
const baselineFile = path.join(import.meta.dirname, 'links-baseline.json');
const update = process.argv.includes('--update');

const pages = [];
(function walk(dir, url) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.isDirectory()) walk(path.join(dir, e.name), `${url}${e.name}/`);
    else if (e.name === 'index.html') pages.push(url);
  }
})(path.join(root, 'dist'), '/');

/* Läuft im Browser: ein Kennwert je sichtbarem Link (Kopfzeile und Suchtreffer gehören zur Navigation und zählen nicht) */
function describeLinks() {
  const parentClass = el => {
    for (let p = el.parentElement, i = 0; p && i < 4; p = p.parentElement, i++) {
      const c = typeof p.className === 'string' && p.className.split(' ')[0];
      if (c) return `${p.tagName.toLowerCase()}.${c}`;
    }
    return '';
  };
  return [...document.querySelectorAll('a[href]')]
    .filter(a => a.offsetParent && !a.closest('header, .sresults, .mpanel'))
    .map(a => {
      const s = getComputedStyle(a);
      const after = getComputedStyle(a, '::after').content;
      const pill = parseFloat(s.borderTopLeftRadius) > 50;
      return {
        sig: [
          a.className, parentClass(a), s.color, s.textDecorationLine, s.fontWeight,
          pill ? `kapsel-${Math.round(parseFloat(s.height))}px` : '-',
          after === 'none' || after === 'normal' || after === '""' ? '-' : after,
          a.target === '_blank' ? 'extern' : 'intern',
        ].join(' | '),
        text: a.textContent.trim().slice(0, 40),
      };
    });
}

const server = await serve(path.join(root, 'dist'));
const browser = await chromium.launch({ executablePath: chromePath() });
const context = await browser.newContext({ viewport: { width: 1100, height: 900 } });
const found = new Map();
for (const url of pages) {
  const page = await context.newPage();
  await page.goto(server.url + url, { waitUntil: 'domcontentloaded' });
  for (const { sig, text } of await page.evaluate(describeLinks)) {
    if (!found.has(sig)) found.set(sig, { text, url });
  }
  await page.close();
}
await browser.close();
server.close();

if (update) {
  fs.writeFileSync(baselineFile, JSON.stringify([...found.keys()].sort(), null, 1) + '\n');
  console.log(`Basis geschrieben: ${found.size} Linkstile aus ${pages.length} Seiten`);
  process.exit(0);
}

const known = new Set(JSON.parse(fs.readFileSync(baselineFile, 'utf8')));
const added = [...found].filter(([sig]) => !known.has(sig));
const gone = [...known].filter(sig => !found.has(sig));
for (const [sig, { text, url }] of added) console.log(`✗ neuer Linkstil: ${sig}\n    z. B. „${text}“ auf ${url}`);
for (const sig of gone) console.log(`– nicht mehr vorhanden (Basis aufräumen): ${sig}`);
console.log(added.length ? `\n${added.length} neue Linkstile: einem der fünf Linkarten zuordnen oder bewusst aufnehmen (--update)` : `✓ Linkstile einheitlich (${found.size} bekannte Kombinationen auf ${pages.length} Seiten)`);
process.exit(added.length ? 1 : 0);
