// Estética BORDÓ (feed rojo editorial) · 1080×1350
// Montserrat (principal) + "Sloop Script Pro" (manuscrita; provisoria hasta cargar el archivo oficial).
import { Logo } from "./common.jsx";

const Ph = ({ src, veil = 0.28, tint = "0,0,0" }) => (
  <>
    {src ? <div className="b-ph" style={{ backgroundImage: `url("${src}")` }} /> : <div className="b-ph b-noph" />}
    {veil ? <div className="b-veil" style={{ background: `rgba(${tint},${veil})` }} /> : null}
  </>
);
const Marca = ({ dark }) => <div className="b-logo"><Logo variant={dark ? "rojo" : "blanco"} height={34} /></div>;
// tamaño de letra para que el texto entre en el arco (largo ≈ 1035 px; espaciado .16em)
const arcSize = (t, max) => Math.min(max, Math.floor(1000 / (Math.max(String(t || "").length, 1) * 0.86)));
const Lines = ({ t }) => String(t || "").split("/").map((s, i) => <span key={i} className={`l${i}`}>{s.trim()}</span>);

function TituloFoto({ p }) {
  return (<><Ph src={p.foto} veil={0.4} />
    <div className="b-water script">{(p.script || "K").slice(0, 1)}</div>
    <h1 className="b-tf"><Lines t={p.titulo} /></h1>
    {p.bajada ? <p className="b-tf-sub">{p.bajada}</p> : null}
    <Marca /></>);
}
function TextoVelo({ p }) {
  return (<><Ph src={p.foto} veil={0.86} tint="122,20,28" />
    <div className="b-tv">
      <h1><Lines t={p.titulo} /></h1>
      {p.script ? <div className="script b-tv-s">{p.script}</div> : null}
      {p.texto ? <p>{p.texto}</p> : null}
    </div><Marca /></>);
}
function Faq({ p }) {
  return (<div className="b-cream">
    <div className="b-faq-l"><span>F</span><span>A</span><span>Q</span></div>
    <div className="b-faq-q">{p.titulo}</div>
    {p.script ? <div className="script b-faq-s">{p.script}</div> : null}
    <Marca dark /></div>);
}
function Tickets({ p }) {
  return (<><Ph src={p.foto} veil={0.55} tint="173,29,40" />
    <div className="b-tk">
      <div className="b-tk-h">{p.titulo}</div>
      <div className="b-tk-row">{(p.items || []).slice(0, 7).map((w, i) => <div key={i}><span>{w}</span></div>)}</div>
    </div><Marca /></>);
}
function Arco({ p }) {
  return (<><Ph src={p.foto} veil={0.42} />
    <svg className="b-arc" viewBox="0 0 1080 700"><defs><path id="arcU" d="M 120 560 A 470 470 0 0 1 960 560" /></defs>
      <text style={{ fontSize: arcSize(p.titulo, 66) }}><textPath href="#arcU" startOffset="50%" textAnchor="middle">{String(p.titulo).toUpperCase()}</textPath></text></svg>
    {p.script ? <div className="script b-arc-s">{p.script}</div> : null}
    <Marca /></>);
}
function About({ p }) {
  return (<><Ph src={p.foto} veil={0.42} />
    <div className="b-ab"><h1><Lines t={p.titulo} /></h1>{p.texto ? <p>{p.texto}</p> : null}</div>
    {p.script ? <div className="script b-ab-s">{p.script}</div> : null}
    <Marca /></>);
}
function Palabra({ p }) {
  return (<div className="b-cream">
    <div className="script b-pal">{p.script}</div>
    {p.texto ? <div className="b-pal-t">{p.texto}</div> : null}
    <Marca dark /></div>);
}
function Anuncio({ p }) {
  return (<><Ph src={p.foto} veil={0.32} />
    <div className="b-an"><div className="script b-an-s">{p.script || "Próxi"}</div><div className="b-an-m">{p.resto || "MAMENTE"}</div>
      {p.texto ? <div className="b-an-t">{p.texto}</div> : null}</div><Marca /></>);
}
function DosScripts({ p }) {
  const [a, b] = String(p.script || "").split("·").map((s) => s.trim());
  return (<><Ph src={p.foto} veil={0.3} />
    <div className="script b-ds-a">{a}</div><div className="script b-ds-b">{b}</div>
    {p.titulo ? <div className="b-ds-t">{p.titulo}</div> : null}<Marca /></>);
}
function BuenosDias({ p }) {
  return (<><Ph src={p.foto} veil={0.9} tint="122,20,28" />
    <svg className="b-bd" viewBox="0 0 1080 600"><defs><path id="arcD" d="M 90 180 Q 540 470 990 180" /></defs>
      <text style={{ fontSize: arcSize(p.titulo, 76) }}><textPath href="#arcD" startOffset="50%" textAnchor="middle">{String(p.titulo).toUpperCase()}</textPath></text></svg>
    {p.nota1 ? <div className="b-note n1"><span>{p.nota1}</span><i /><b>♥</b></div> : null}
    {p.nota2 ? <div className="b-note n2"><b>♥</b><i /><span>{p.nota2}</span></div> : null}
    <Marca /></>);
}
function Testimonio({ p }) {
  return (<><Ph src={p.foto} veil={0.3} />
    <div className="b-te"><div className="b-te-m">{p.titulo || "CLIENTES"}</div><div className="script b-te-s">{p.script || "felices"}</div></div>
    <div className="b-te-card">
      <div className="b-te-av">{p.avatar ? <img src={p.avatar} alt="" /> : (p.nombre || "K").slice(0, 1)}</div>
      <p>“{p.texto || "Reseña del cliente"}”</p><span>{p.nombre || "Nombre del cliente"}</span>
    </div><Marca /></>);
}

export const BORDO = { "titulo-foto": TituloFoto, "texto-velo": TextoVelo, faq: Faq, tickets: Tickets, arco: Arco, about: About,
  palabra: Palabra, anuncio: Anuncio, "dos-scripts": DosScripts, "buenos-dias": BuenosDias, testimonio: Testimonio };

export default function BordoSlide({ tpl, p }) {
  const C = BORDO[tpl] || TituloFoto;
  return <div className={`kx bd bd-${tpl}`} style={{ width: 1080, height: 1350 }}><C p={p} /></div>;
}
