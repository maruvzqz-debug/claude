#!/usr/bin/env node
// KEYMEX Caribe — Portadas del calendario con la estética Bordó + vista previa de la grilla.
//   node feed.mjs [--desde 2026-12-28] [--hasta 2027-01-31] [--n 12]
// Fotos: contenido/fotos/<fecha>.jpg (o .png/.webp). Sin foto, la placa sale con un fondo de reserva rayado.
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");

const ROOT = path.dirname(new URL(import.meta.url).pathname);
const APP = path.join(ROOT, "app", "dist", "index.html");
const arg = (k) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const { CALENDARIO } = await import(pathToFileURL(path.join(ROOT, "contenido", "calendario-q1-2027.js")).href);
const office = JSON.parse(fs.readFileSync(path.join(ROOT, "oficina.json"), "utf8"));
const script = ["SloopScriptPro.woff2", "SloopScriptPro.otf", "SloopScriptPro.ttf"].map((f) => path.join(ROOT, "assets", "fonts", f)).find((f) => fs.existsSync(f));

let items = CALENDARIO.filter((e) => (!arg("--desde") || e.fecha >= arg("--desde")) && (!arg("--hasta") || e.fecha <= arg("--hasta")));
if (arg("--n")) items = items.slice(0, Number(arg("--n")));

const quotes = (s) => [...String(s || "").matchAll(/'([^']+)'/g)].map((m) => m[1]);
const slug = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 40);
const fotoDe = (f) => ["jpg", "jpeg", "png", "webp"].map((x) => path.join(ROOT, "contenido", "fotos", `${f}.${x}`)).find((p) => fs.existsSync(p));

// Calendario → contenido de la portada según la plantilla
function props(e) {
  const p0 = e.placas[0] || "", q = quotes(p0), foto = fotoDe(e.fecha);
  const base = { foto: foto ? pathToFileURL(foto).href : null, script: e.script };
  switch (e.plantilla) {
    case "faq": return { ...base, titulo: p0.replace(/^Portada FAQ:\s*/i, "") };
    case "tickets": return { ...base, titulo: q[0] || e.titulo, items: (p0.split(":").pop() || "").split("·").map((s) => s.trim()).filter(Boolean) };
    case "palabra": return { ...base, texto: q.length > 1 ? q[q.length - 1] : "" };
    case "anuncio": return { ...base, script: "Próxi", resto: "MAMENTE", texto: e.titulo.split(":").pop().trim() };
    case "dos-scripts": return { ...base, titulo: q.length > 2 ? q[q.length - 1] : e.titulo };
    case "buenos-dias": return { ...base, titulo: q[0] || e.titulo, nota1: q[1], nota2: q[2] };
    case "testimonio": return { ...base, titulo: "CLIENTES", texto: "Reseña real del cliente (pendiente)", nombre: "Nombre del cliente" };
    default: return { ...base, titulo: q[0] || e.titulo };
  }
}

const out = path.join(ROOT, "contenido", "salida");
fs.mkdirSync(out, { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
await page.addInitScript(() => { window.__KX_RENDER__ = true; });
await page.goto(pathToFileURL(APP).href);
await page.waitForFunction(() => typeof window.__kxSet === "function");
if (script) {
  const b64 = fs.readFileSync(script).toString("base64");
  await page.addStyleTag({ content: `@font-face{font-family:"Sloop Script Pro";src:url(data:font/${path.extname(script).slice(1)};base64,${b64});}` });
} else console.warn("⚠ Sin assets/fonts/SloopScriptPro.*: la manuscrita sale con la fuente provisoria.");

const files = [];
for (const e of items) {
  await page.evaluate((x) => window.__kxSet(x), { kind: "bordo", tpl: e.plantilla, p: props(e), office });
  await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map((i) => i.decode().catch(() => {}))); });
  await page.waitForTimeout(200);
  const f = path.join(out, `${e.fecha}-${slug(e.titulo)}.png`);
  await (await page.$("#kx-render .kx")).screenshot({ path: f });
  files.push({ f, e });
  if (!fotoDe(e.fecha) && !["faq", "palabra"].includes(e.plantilla)) console.warn(`⚠ ${e.fecha} sin foto (contenido/fotos/${e.fecha}.jpg · buscar: "${e.foto || "-"}")`);
}

// Vista previa de la grilla de Instagram (más reciente arriba a la izquierda), en 3:4 como el perfil
const grid = await browser.newPage({ viewport: { width: 1080, height: 400 } });
const cells = [...files].reverse().map(({ f }) => `<div style="background:url('${pathToFileURL(f).href}') center/cover"></div>`).join("");
const gridHtml = path.join(out, "grilla.html");
fs.writeFileSync(gridHtml, `<html><body style="margin:0;background:#fff"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4px;width:1080px">${cells}</div>
<style>div>div{aspect-ratio:3/4}</style></body></html>`);
await grid.goto(pathToFileURL(gridHtml).href);
await grid.waitForTimeout(500);
await grid.screenshot({ path: path.join(out, "grilla.png"), fullPage: true });
await browser.close();
console.log(`✓ ${files.length} portadas Bordó + grilla → ${out}`);
