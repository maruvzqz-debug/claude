#!/usr/bin/env node
// Genera contenido/plan/index.html (página del plan Q1 2027) a partir del calendario y la capa SEO.
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
const DIR = path.dirname(new URL(import.meta.url).pathname);
const { CALENDARIO, PILARES } = await import(pathToFileURL(path.join(DIR, "calendario-q1-2027.js")).href);
const { SEO, TAGS_PILAR, REDDIT, SEMRUSH } = await import(pathToFileURL(path.join(DIR, "seo.js")).href);
const imgs = new Set(fs.readdirSync(path.join(DIR, "plan", "img")));

const data = CALENDARIO.map((e) => ({
  f: e.fecha, p: e.pilar, fo: e.formato, t: e.titulo, pl: e.plantilla, s: e.script || "", pc: e.placas, c: e.copy, cta: e.cta,
  v: e.verificar || "", es: e.especial || "", kw: SEO[e.fecha]?.kw || "", tg: SEO[e.fecha]?.tags || TAGS_PILAR[e.pilar],
  rd: REDDIT.includes(e.fecha), img: imgs.has(`${e.fecha}.jpg`) ? `img/${e.fecha}.jpg` : "",
}));
const kws = Object.entries(SEMRUSH).flatMap(([db, o]) => Object.entries(o).map(([k, v]) => ({ db, k, v }))).sort((a, b) => b.v - a.v);

const html = `<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Plan de contenido KEYMEX Caribe</title>
<meta name="claude:search" content="Plan de contenido de Instagram para una inmobiliaria del Caribe, de diciembre a marzo, con cuatro pilares. Calendario filtrable por pilar y mes con el guion de cada publicación, vista previa de la grilla en estética bordó, revisión de palabras clave y estrategia para buscadores con IA y Reddit. Parecido a un calendario editorial o content plan.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300&family=Great+Vibes&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fbf8f3,#1a0c0e);--card:light-dark(#fff,#24120f);--ink:light-dark(#2a1416,#f5ebe6);--mute:light-dark(#7d6668,#c3aaa7);
--wine:light-dark(#7a141c,#c9474f);--red:#ad1d28;--cream:#f6f1e7;--line:light-dark(#eadfd6,#3d2422)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Montserrat,system-ui,sans-serif;overflow-x:clip}
a{color:var(--wine)}h1,h2,h3{line-height:1.05;margin:0;font-weight:300}
.wrap{max-width:1240px;margin:0 auto;padding:0 max(16px,env(safe-area-inset-left))}
.hero{background:#7a141c;color:#fff}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:40px;padding-block:48px;align-items:center}
.hero h1{font-size:clamp(34px,5vw,52px);text-transform:uppercase;letter-spacing:.03em}
.hero .sc{font:400 clamp(48px,6vw,76px)/1 'Great Vibes',cursive;color:var(--cream);display:block;margin-top:10px;text-transform:none;letter-spacing:0}
.hero p{max-width:60ch;opacity:.92}
.hero img{width:100%;max-height:78vh;object-fit:cover;object-position:top;border-radius:4px;display:block;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.stats{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin-top:28px}
.stats div{border-top:1px solid rgba(255,255,255,.4);padding-top:10px}.stats b{display:block;font-size:34px;font-weight:300}.stats span{font-size:13px;opacity:.85}
section{padding-block:44px;border-bottom:1px solid var(--line)}
section h2{font-size:clamp(30px,4vw,44px);color:var(--wine);margin-bottom:8px}
.lead{color:var(--mute);max-width:70ch;margin:0 0 22px}
.scroll{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px}
.nav{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}
.nav .scroll{padding-block:10px}.nav a{flex:none;text-decoration:none;font-weight:500;font-size:14px;padding:8px 12px;border-radius:999px;color:var(--ink)}.nav a:hover{background:var(--line)}
@media(max-width:900px){.nav{position:static}.hero .wrap{grid-template-columns:1fr}.stats{grid-template-columns:repeat(2,minmax(0,1fr))}}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px}
button{font:inherit;font-size:14px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
button[aria-pressed=true]{background:var(--wine);border-color:var(--wine);color:#fff}
button:focus-visible{outline:3px solid var(--red);outline-offset:2px}
.week{margin-bottom:28px}.week h3{font-size:15px;font-weight:600;color:var(--mute);margin-bottom:10px}
.posts{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:14px}
.post{background:var(--card);border:1px solid var(--line);border-radius:8px;overflow:hidden;display:grid;grid-template-columns:110px minmax(0,1fr)}
.post .th{background:#7a141c center/cover;min-height:140px;display:flex;align-items:center;justify-content:center;color:var(--cream);font:400 26px/1 'Great Vibes',cursive;text-align:center;padding:6px}
.post .bd{padding:12px 14px}
.meta{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:13px;color:var(--mute)}
.chip{font-size:12px;font-weight:600;padding:2px 9px;border-radius:999px;color:#fff}
.edu{background:#7a141c}.tur{background:#1f6f78}.ven{background:#ad1d28}.cul{background:#6b4b3e}
.post h4{margin:6px 0 4px;font-size:17px;font-weight:600}
.post details{font-size:14px}.post summary{cursor:pointer;color:var(--wine);font-weight:500;min-height:32px;display:flex;align-items:center}
.post ol{margin:6px 0;padding-left:20px}.kv{margin:4px 0;font-size:14px}.kv b{font-weight:600}
.warn{background:light-dark(#fff3d6,#3a2c10);border-radius:6px;padding:6px 8px;font-size:13px;margin-top:6px}
.tags{color:var(--wine);font-size:13px}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:18px}
.box{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px}
.box h3{font-size:22px;color:var(--wine);margin-bottom:8px}
.bars div{display:grid;grid-template-columns:minmax(0,16em) minmax(0,1fr) 5em;gap:10px;align-items:center;font-size:14px;margin:6px 0}
.bars i{display:block;height:12px;background:var(--wine);border-radius:3px}.bars em{font-style:normal;text-align:right;font-variant-numeric:tabular-nums}
.bars small{color:var(--mute)}
@media(max-width:600px){.bars div{grid-template-columns:minmax(0,1fr) 4.5em}.bars i{grid-column:1/-1;order:3}}
ul.clean{padding-left:20px;margin:6px 0}
.pend li{margin:6px 0}
footer{padding-block:30px;color:var(--mute);font-size:13px}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto}}
</style></head><body>
<header class="hero"><div class="wrap">
 <div>
  <h1>Plan de contenido<br>28 dic – 31 mar<span class="sc">KEYMEX Caribe</span></h1>
  <p>Cuatro pilares, una publicación cada lunes, miércoles, jueves y viernes, más las fechas dominicanas del trimestre. Estética nueva: feed bordó editorial con Montserrat y letra manuscrita.</p>
  <div class="stats" id="stats"></div>
 </div>
 <img src="img/grilla.jpg" alt="Vista previa de la grilla de Instagram con las primeras 12 portadas en estética bordó">
</div></header>
<nav class="nav"><div class="wrap scroll"><a href="#calendario">Calendario</a><a href="#estetica">Estética</a><a href="#seo">Búsqueda y SEO</a><a href="#ia">IA y Reddit</a><a href="#pendientes">Pendientes</a></div></nav>
<main>
<section id="calendario"><div class="wrap">
 <h2>Calendario</h2>
 <p class="lead">Cada tarjeta trae el guion de placas, la idea del copy, la palabra clave para la primera línea y los hashtags. Lo marcado en amarillo hay que confirmarlo antes de publicar. Las portadas que se ven ya están producidas; el resto se genera con el mismo sistema.</p>
 <div class="filters" id="fp"></div><div class="filters" id="fm"></div>
 <div id="cal"></div>
</div></section>
<section id="estetica"><div class="wrap">
 <h2>Estética bordó</h2>
 <p class="lead">Basada en tu referencia y adaptada al manual KEYMEX: rojo KEYMEX y blanco como base, bordó y crema como tonos de apoyo, Montserrat fina en mayúsculas y una manuscrita para el acento emocional. El logo oficial va en todas las placas.</p>
 <div class="grid2">
  <div class="box"><h3>Tipografía</h3><p><b>Montserrat</b> Light en mayúsculas para títulos, Regular para textos.</p><p><b>Sloop Script Pro</b> para la palabra manuscrita. Es una fuente comercial: hasta que me pases el archivo uso una provisoria parecida. El manual de marca nombra CHANTAL como fuente decorativa; este cambio necesita el visto bueno de Marketing América.</p></div>
  <div class="box"><h3>Color</h3><p>Bordó #7A141C para velos y fondos, rojo KEYMEX #AD1D28 para tarjetas y acentos, crema #F6F1E7 para placas tipográficas, blanco para textos sobre foto.</p></div>
  <div class="box"><h3>11 plantillas</h3><ul class="clean" id="tpls"></ul></div>
 </div>
</div></section>
<section id="seo"><div class="wrap">
 <h2>Qué busca la gente</h2>
 <p class="lead">Volumen mensual en Google según Semrush, en las bases de República Dominicana, Estados Unidos y Argentina. Los destinos turísticos concentran la demanda; en lo inmobiliario ganan el Bono Primera Vivienda y CONFOTUR. Desde Argentina se busca el viaje, no la inversión: el turismo es la puerta de entrada al inversor del sur.</p>
 <div class="box bars" id="bars"></div>
 <div class="grid2" style="margin-top:18px">
  <div class="box"><h3>Cambios aplicados al calendario</h3><ul class="clean">
   <li>Nuevo carrusel <b>Bono Primera Vivienda</b> (19 ene): 1.000 búsquedas al mes en RD, reutiliza el carrusel ya producido.</li>
   <li>El post de tips de viaje se enfoca en el <b>e-Ticket</b> (17 feb): 1.300 al mes en RD y 1.300 en EE.UU.</li>
   <li>Nueva <b>guía de Punta Cana</b> (31 mar): 90.500 al mes en Argentina.</li>
   <li>Residencia por inversión queda como FAQ de baja prioridad (casi sin búsquedas).</li>
   <li>En venta, sumar términos en inglés en el copy: <i>dominican republic real estate</i> (1.900 en EE.UU.) y <i>punta cana real estate</i> (880).</li></ul></div>
  <div class="box"><h3>Instagram como buscador</h3><ul class="clean">
   <li><b>Primera frase del copy</b> con la palabra clave de cada tarjeta, escrita natural.</li>
   <li><b>3 a 5 hashtags</b> como etiquetas, no 12.</li>
   <li><b>Texto alternativo</b> que describa la foto con la misma palabra clave.</li>
   <li>En reels, decir la palabra clave en los <b>primeros 3 segundos</b> y activar subtítulos.</li>
   <li>Campo nombre del perfil: <b>KEYMEX Caribe | Bienes raíces en RD</b>. Bio con zonas (Punta Cana, Santo Domingo, Samaná) y alquiler temporal.</li></ul></div>
 </div>
</div></section>
<section id="ia"><div class="wrap">
 <h2>Buscadores con IA y Reddit</h2>
 <p class="lead">ChatGPT, Perplexity y Gemini arman sus respuestas con fuentes de comunidad, sobre todo hilos de Reddit, más que con páginas de marcas. El objetivo es que KEYMEX aparezca bien representado en esas conversaciones, sin publicidad encubierta.</p>
 <div class="grid2">
  <div class="box"><h3>Auditoría mensual</h3><p>Hacer estas preguntas en ChatGPT, Perplexity y Gemini, en sesiones nuevas, y anotar si aparece KEYMEX, cómo lo describen y qué fuentes citan:</p><ol id="prompts"></ol></div>
  <div class="box"><h3>Plan para Reddit</h3><ul class="clean">
   <li>Una persona real del equipo, con su cuenta, aporta <b>una respuesta útil por semana</b> en r/Dominican, r/DominicanRepublic, r/PuntaCana o r/expats, después de leer las reglas de cada una.</li>
   <li>Responde preguntas reales sobre comprar, CONFOTUR, títulos o el e-Ticket con datos y fuentes. Las tarjetas marcadas <b>Reddit</b> en el calendario sirven de base.</li>
   <li>Dice siempre que trabaja en KEYMEX Caribe. Nueve aportes por cada mención propia; links solo si la comunidad los permite.</li>
   <li>Nunca: cuentas falsas, votos comprados, comentarios coordinados ni textos generados en serie. Es baneable y destruye la confianza.</li></ul></div>
 </div>
</div></section>
<section id="pendientes"><div class="wrap">
 <h2>Qué necesito para producir el resto</h2>
 <ul class="pend">
  <li><b>Desarrollos y productos de KEYMEX Caribe</b>: nombres, zonas, fichas y fotos. Los posts de venta tienen espacios marcados como [Desarrollo 1] y [Desarrollo 2].</li>
  <li><b>Archivo de Sloop Script Pro</b> (.otf o .woff2).</li>
  <li><b>Testimonios reales</b> de clientes y agentes, con permiso para publicarlos.</li>
  <li><b>Agentes que protagonicen</b> los reels de cultura y la presentación del equipo.</li>
  <li><b>Datos legales a confirmar</b> con un abogado o fuente oficial: impuestos, IPI, requisitos para extranjeros y del bono.</li>
  <li><b>Visto bueno de Marketing América</b> para la estética nueva y la fuente manuscrita.</li>
 </ul>
</div></section>
</main>
<footer class="wrap">Fotos de stock: Unsplash (créditos en contenido/fotos/CREDITOS.txt). Volúmenes de búsqueda: Semrush, diciembre de 2026.</footer>
<script>
{
const D=${JSON.stringify(data)};
const P=${JSON.stringify(Object.fromEntries(Object.entries(PILARES).map(([k, v]) => [k, v.nombre])))};
const K=${JSON.stringify(kws.slice(0, 18))};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const dias=['dom','lun','mar','mié','jue','vie','sáb'],meses=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'];
const dt=f=>{const [y,m,d]=f.split('-').map(Number);return new Date(y,m-1,d)};
const cnt=k=>D.filter(x=>x.p===k).length;
document.getElementById('stats').innerHTML=[['Publicaciones',D.length],...Object.keys(P).map(k=>[P[k],cnt(k)])].map(([a,b])=>'<div><b>'+b+'</b><span>'+esc(a)+'</span></div>').join('');
let fp='todos',fm='todos';
const months=[...new Set(D.map(x=>x.f.slice(0,7)))];
const btns=(el,items,cur,set)=>{el.innerHTML=items.map(([k,l])=>'<button data-k="'+k+'" aria-pressed="'+(k===cur)+'">'+esc(l)+'</button>').join('');el.onclick=e=>{const b=e.target.closest('button');if(b){set(b.dataset.k);draw()}}};
function draw(){
 btns(document.getElementById('fp'),[['todos','Todos los pilares'],...Object.entries(P)],fp,v=>fp=v);
 btns(document.getElementById('fm'),[['todos','Todo el trimestre'],...months.map(m=>[m,meses[+m.slice(5)-1]+' '+m.slice(0,4)])],fm,v=>fm=v);
 const rows=D.filter(x=>(fp==='todos'||x.p===fp)&&(fm==='todos'||x.f.startsWith(fm)));
 const wk={};rows.forEach(x=>{const d=dt(x.f),m=new Date(d);m.setDate(d.getDate()-((d.getDay()+6)%7));const k=m.getFullYear()+'-'+(m.getMonth()+1)+'-'+m.getDate();(wk[k]=wk[k]||{m,i:[]}).i.push(x)});
 document.getElementById('cal').innerHTML=Object.values(wk).map(w=>'<div class="week"><h3>Semana del '+w.m.getDate()+' '+meses[w.m.getMonth()]+'</h3><div class="posts">'+w.i.map(card).join('')+'</div></div>').join('')||'<p>No hay publicaciones con ese filtro.</p>';
}
function card(x){const d=dt(x.f);
 return '<article class="post"><div class="th" style="'+(x.img?'background-image:url('+x.img+')':'')+'">'+(x.img?'':esc(x.s||x.t))+'</div><div class="bd">'+
 '<div class="meta"><b>'+dias[d.getDay()]+' '+d.getDate()+' '+meses[d.getMonth()]+'</b><span class="chip '+x.p+'">'+esc(P[x.p])+'</span><span>'+esc(x.fo)+'</span>'+(x.es?'<span>· '+esc(x.es)+'</span>':'')+(x.rd?'<span>· Reddit</span>':'')+'</div>'+
 '<h4>'+esc(x.t)+'</h4><div class="tags">'+x.tg.map(esc).join(' ')+'</div>'+
 '<details><summary>Guion y copy</summary><ol>'+x.pc.map(p=>'<li>'+esc(p)+'</li>').join('')+'</ol>'+
 '<p class="kv"><b>Copy:</b> '+esc(x.c)+'</p><p class="kv"><b>CTA:</b> '+esc(x.cta)+'</p>'+(x.kw?'<p class="kv"><b>Palabra clave:</b> '+esc(x.kw)+'</p>':'')+'<p class="kv"><b>Plantilla:</b> '+esc(x.pl)+'</p></details>'+
 (x.v?'<div class="warn">Confirmar: '+esc(x.v)+'</div>':'')+'</div></article>'}
draw();
document.getElementById('tpls').innerHTML=[['titulo-foto','Título sobre foto'],['texto-velo','Velo bordó con texto'],['faq','FAQ en letras grandes'],['tickets','Tiras para arrancar'],['arco','Texto en arco'],['about','Sobre nosotros'],['palabra','Una palabra manuscrita'],['anuncio','Próximamente'],['dos-scripts','Dos palabras manuscritas'],['buenos-dias','Buenos días'],['testimonio','Clientes felices']].map(([k,l])=>'<li>'+esc(l)+' <small>('+D.filter(x=>x.pl===k).length+' usos)</small></li>').join('');
const flag={do:'RD',us:'EE.UU.',ar:'Argentina'},mx=Math.max(...K.map(k=>k.v));
document.getElementById('bars').innerHTML=K.map(k=>'<div><span>'+esc(k.k)+' <small>'+flag[k.db]+'</small></span><i style="width:'+Math.max(2,k.v/mx*100)+'%"></i><em>'+k.v.toLocaleString('es')+'</em></div>').join('');
document.getElementById('prompts').innerHTML=['¿Cómo compro una propiedad en República Dominicana siendo extranjero?','¿Qué inmobiliaria me recomiendas en Punta Cana?','¿Qué es CONFOTUR y qué beneficios tiene?','¿Conviene invertir en Punta Cana desde Argentina?','¿Dónde alquilar una villa por temporada en República Dominicana?','¿Cuáles son los requisitos del Bono Primera Vivienda?','¿Cuánto cuesta cerrar la compra de una casa en RD?','¿Qué franquicias inmobiliarias hay en República Dominicana?','¿Cómo ser agente inmobiliario en República Dominicana?','KEYMEX Caribe opiniones'].map(q=>'<li>'+esc(q)+'</li>').join('');
}
</script></body></html>`;
fs.writeFileSync(path.join(DIR, "plan", "index.html"), html);
console.log("✓ contenido/plan/index.html", data.length, "publicaciones");
