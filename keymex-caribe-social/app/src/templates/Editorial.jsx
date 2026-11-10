// Carrusel estilo EDITORIAL (1080×1350): foto arriba + filete dorado + bloque de color abajo,
// o foto a pantalla completa con degradé (portada, cierre, FRASE o LAYOUT: full).
// Título en dos voces: Montserrat Black + la parte entre *asteriscos* en itálica fina dorada.
// Sin foto, el panel muestra un ícono de marca grande sobre fondo crema punteado.
import { Logo } from "./common.jsx";
import { Icon } from "../components/Icons.jsx";
import { splitScript } from "../lib/format.js";

const BLOQUES = ["#1E1E1E", "#7A141C", "#AD1D28"]; // tinta · rojo oscuro · rojo KEYMEX, en rotación

function Titulo({ t }) {
  const parts = splitScript(t);
  return (
    <h2>
      {parts.map((p, i) => p.s ? <span key={i} className="acc">{p.t.trim()}</span> : <span key={i} className="strong">{p.t.trim()}</span>)}
    </h2>
  );
}

function Panel({ src, icono, full }) {
  if (src) return <div className="e-ph" style={{ backgroundImage: `url("${src}")` }} />;
  return (
    <div className={`e-graphic ${full ? "full" : ""}`}>
      <Icon name={icono || "casa"} />
    </div>
  );
}

export default function EditorialSlide({ s, i, n, d, office, fotos = [], splitIdx = 0 }) {
  const foto = s.foto ? fotos[s.foto - 1] : s.tipo === "PORTADA" ? fotos[0] : null;
  const full = s.layout ? s.layout === "full" : ["PORTADA", "CIERRE", "FRASE"].includes(s.tipo);
  const last = i === n - 1;
  const firmaNombre = office?.nombre || "KEYMEX Caribe";
  const firmaTag = office?.tagline ? office.tagline.charAt(0) + office.tagline.slice(1).toLowerCase() : "";
  const cuerpo = (
    <div className="e-body">
      {s.kicker ? <div className="e-kicker">{s.kicker}</div> : null}
      <Titulo t={s.valor || (s.tipo === "CIERRE" ? "Guárdalo *y compártelo*" : "")} />
      {s.texto || s.bajada ? <p>{s.texto || s.bajada}</p> : null}
      {s.destacado ? <p className="dest">{s.destacado}</p> : null}
      {s.tipo === "CIERRE" && office?.instagram ? <p className="e-ig"><Icon name="instagram" />{office.instagram}</p> : null}
    </div>
  );
  return (
    <div className={`kx ed ${full ? "full" : "split"}`} style={{ width: 1080, height: 1350, "--blk": BLOQUES[splitIdx % BLOQUES.length], ...(!full && BLOQUES[splitIdx % BLOQUES.length] === "#AD1D28" ? { "--acc": "#F3D88E" } : {}) }}>
      {full ? (
        <>
          <Panel src={foto} icono={s.icono} full />
          <div className="e-shade" />
        </>
      ) : (
        <>
          <div className="e-top"><Panel src={foto} icono={s.icono} /></div>
          <div className="e-rule" />
          <div className="e-block" />
        </>
      )}
      <div className="e-chip"><Logo variant="rojo" height={46} /></div>
      <div className="e-count">{i + 1}/{n}</div>
      {cuerpo}
      <div className="e-foot">
        <b>{firmaNombre}</b><span className="sep" /><span>{firmaTag}</span>
        {!last ? <Icon name="flecha" className="icon e-arrow" /> : null}
      </div>
    </div>
  );
}
