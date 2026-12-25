// Modo render para el generador de reels (Node + Playwright): sin interfaz, solo la pieza a tamaño real.
// El generador define window.__KX_RENDER__ = true y luego llama window.__kxSet(props) por fotograma.
import { useState } from "react";
import { flushSync } from "react-dom";
import ReelScene from "./templates/Reel.jsx";
import Ficha from "./templates/Ficha.jsx";
import Lote from "./templates/Lote.jsx";
import { FotoSlide } from "./templates/Otras.jsx";
import { captionPropiedad, captionCarrusel, REDES } from "./lib/caption.js";
import { parseCarrusel } from "./lib/carrusel.js";
import CarruselSlide from "./templates/Carrusel.jsx";
import EditorialSlide from "./templates/Editorial.jsx";
import BordoSlide from "./templates/Bordo.jsx";

window.__kxCaption = (d, office, red = "instagram") => captionPropiedad(d, office, red);
window.__kxRedes = Object.keys(REDES);
window.__kxParseCarrusel = (txt) => parseCarrusel(txt);
window.__kxCaptionCarrusel = (d, office, red = "instagram") => captionCarrusel(parseCarrusel(d.guion).slides, d, office, red);

export default function RenderHost() {
  const [props, setProps] = useState(null);
  window.__kxSet = (next) => {
    if (next?.office?.chantal && !document.getElementById("kx-chantal")) {
      const st = document.createElement("style"); st.id = "kx-chantal";
      st.textContent = `@font-face{font-family:"CHANTAL";src:url(${next.office.chantal});}`;
      document.head.appendChild(st);
    }
    flushSync(() => setProps(next));
  };
  if (!props) return null;
  const { kind, d, office, fmt = "story", scene, p } = props;
  return (
    <div id="kx-render" style={{ display: "inline-block" }} data-estilo={props.estilo || ""}>
      <style>{"html,body{background:transparent!important;margin:0}"}</style>
      {kind === "bordo" ? <BordoSlide tpl={props.tpl} p={props.p} /> : kind === "carrusel" ? (props.estilo === "editorial" ? <EditorialSlide {...props.slide} d={d} office={office} fotos={d.fotos} /> : <CarruselSlide {...props.slide} d={d} office={office} fotos={d.fotos} />) : kind === "reel" ? <ReelScene scene={scene} d={d} office={office} p={p} /> : kind === "foto" ? <FotoSlide src={props.src} fmt={fmt} /> : kind === "lote" ? <Lote d={d} office={office} fmt={fmt} /> : <Ficha d={d} office={office} fmt={fmt} />}
    </div>
  );
}
