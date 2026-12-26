// Hauptnavigation mit Aufklappmenüs (wie beim Vogelkompass):
// Am Computer klappen „Bestimmen“, „Nord- & Ostsee“ und „Unterwegs“ unter der Leiste auf,
// auf dem Handy als Fenster über der unteren Leiste. Ohne JavaScript sind die Reiter normale Links.
import { $, $$ } from "./util.js";

const backdrop = $("mbackdrop");
const triggers = $$("[data-menu]");
const panelOf = (t) => $(`menu-${t.dataset.menu}`);
const mobile = () => matchMedia("(max-width: 960px)").matches;
const canHover = () => matchMedia("(hover: hover) and (pointer: fine)").matches;

triggers.forEach((t) => {
  t.setAttribute("role", "button");
  t.setAttribute("aria-expanded", "false");
  t.setAttribute("aria-controls", `menu-${t.dataset.menu}`);
});

// Menü, das durch Hinzeigen aufging: Der erste Klick lässt es offen, erst der nächste schließt es
let hovered = null;
function closeAll(except) {
  hovered = null;
  triggers.forEach((t) => {
    if (t === except) return;
    t.setAttribute("aria-expanded", "false");
    panelOf(t).hidden = true;
  });
  if (!except && backdrop) backdrop.hidden = true;
}
function open(t, focusFirst = false) {
  closeAll(t);
  t.setAttribute("aria-expanded", "true");
  panelOf(t).hidden = false;
  if (backdrop) backdrop.hidden = !mobile();
  if (focusFirst) panelOf(t).querySelector("a")?.focus();
}
const isOpen = (t) => t.getAttribute("aria-expanded") === "true";

let hoverTimer = 0;
triggers.forEach((t) => {
  const li = t.parentElement;
  t.addEventListener("click", (e) => {
    e.preventDefault();
    if (isOpen(t) && hovered !== t) closeAll(); else open(t);
  });
  t.addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown" || ((e.key === "Enter" || e.key === " ") && !isOpen(t))) { e.preventDefault(); open(t, true); }
    else if (e.key === " ") { e.preventDefault(); closeAll(); } // Leertaste schließt, statt die Seite zu scrollen
  });
  li.addEventListener("mouseenter", () => {
    if (!canHover() || mobile()) return;
    clearTimeout(hoverTimer); hoverTimer = window.setTimeout(() => { if (!isOpen(t)) { open(t); hovered = t; } }, 80);
  });
  li.addEventListener("mouseleave", () => {
    if (!canHover() || mobile()) return;
    clearTimeout(hoverTimer); hoverTimer = window.setTimeout(() => { if (!li.matches(":focus-within")) closeAll(); }, 220);
  });
  li.addEventListener("focusout", (e) => {
    if (li.contains(e.relatedTarget)) return;
    t.setAttribute("aria-expanded", "false"); panelOf(t).hidden = true;
    if (backdrop) backdrop.hidden = true;
  });
});
document.addEventListener("keydown", (e) => {
  if (e.key !== "Escape") return;
  const t = triggers.find(isOpen);
  if (!t) return;
  closeAll(); t.focus();
});
document.addEventListener("click", (e) => { if (!e.target.closest(".has-menu")) closeAll(); });
backdrop?.addEventListener("click", () => closeAll());
// Ein Klick auf einen Eintrag mit Sprungmarke auf derselben Seite schließt das Menü
$$(".mpanel a").forEach((a) => a.addEventListener("click", () => closeAll()));

export { closeAll };
