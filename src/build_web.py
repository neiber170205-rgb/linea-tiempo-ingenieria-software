# -*- coding: utf-8 -*-
"""Genera index.html: linea de tiempo interactiva con transiciones al scroll."""
import html as H
from data import HITOS, AUTOR, CIERRE, URL_PUBLICA
from scenes import svg

CSS = """
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;background:#04050f;color:#e8ecff;
  font-family:'Segoe UI',Roboto,Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased;overflow-x:hidden;
}
body::before{
  content:'';position:fixed;inset:0;z-index:0;pointer-events:none;
  background:
    radial-gradient(1100px 700px at 12% -5%,rgba(199,125,255,.16),transparent 60%),
    radial-gradient(900px 600px at 92% 8%,rgba(0,229,255,.13),transparent 60%),
    radial-gradient(900px 700px at 50% 105%,rgba(255,45,149,.11),transparent 60%);
}
body::after{
  content:'';position:fixed;inset:0;z-index:0;pointer-events:none;opacity:.35;
  background-image:
    linear-gradient(rgba(120,160,255,.045) 1px,transparent 1px),
    linear-gradient(90deg,rgba(120,160,255,.045) 1px,transparent 1px);
  background-size:56px 56px;
  mask-image:radial-gradient(ellipse 90% 70% at 50% 40%,#000 30%,transparent 100%);
  -webkit-mask-image:radial-gradient(ellipse 90% 70% at 50% 40%,#000 30%,transparent 100%);
}
.wrap{position:relative;z-index:1;max-width:1160px;margin:0 auto;padding:0 22px}

/* ---------- barra de progreso ---------- */
#bar{position:fixed;top:0;left:0;height:3px;width:100%;z-index:60;
  background:rgba(255,255,255,.06)}
#bar i{display:block;height:100%;width:0%;
  background:linear-gradient(90deg,#FF9E2C,#4ADE80,#22D3EE,#A78BFA,#FF2D95,#00F5D4);
  box-shadow:0 0 14px rgba(120,200,255,.75);transition:width .08s linear}

/* ---------- hero ---------- */
.hero{min-height:100svh;display:flex;flex-direction:column;justify-content:center;
  align-items:center;text-align:center;padding:90px 22px 60px;position:relative}
.eyebrow{font-size:.7rem;letter-spacing:.42em;text-transform:uppercase;
  color:#8fa4d8;margin-bottom:26px}
.hero h1{
  font-size:clamp(2.5rem,7.4vw,5.4rem);line-height:1.02;margin:0 0 20px;
  font-weight:800;letter-spacing:-.028em;
  background:linear-gradient(115deg,#fff 8%,#8be9ff 34%,#c77dff 62%,#ff6fb5 90%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 6px 34px rgba(140,120,255,.34))}
.hero h2{font-size:clamp(.95rem,2.1vw,1.28rem);font-weight:400;color:#a9b8e6;
  max-width:660px;margin:0 auto 34px;line-height:1.62}
.hero h2 b{color:#e8ecff;font-weight:600}
.meta{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-bottom:44px}
.meta span{font-size:.76rem;padding:8px 15px;border-radius:999px;
  border:1px solid rgba(150,180,255,.24);background:rgba(255,255,255,.035);
  color:#c3cff0;backdrop-filter:blur(6px)}
.cue{display:flex;flex-direction:column;align-items:center;gap:9px;
  color:#7f92c4;font-size:.7rem;letter-spacing:.28em;text-transform:uppercase}
.cue i{width:22px;height:36px;border:2px solid rgba(150,180,255,.38);border-radius:12px;
  position:relative;display:block}
.cue i::after{content:'';position:absolute;left:50%;top:7px;width:3px;height:7px;
  border-radius:2px;background:#8be9ff;transform:translateX(-50%);
  animation:drop 1.7s ease-in-out infinite}
@keyframes drop{0%{opacity:0;transform:translate(-50%,0)}
  35%{opacity:1}100%{opacity:0;transform:translate(-50%,13px)}}

/* ---------- navegacion lateral ---------- */
#dots{position:fixed;right:20px;top:50%;transform:translateY(-50%);z-index:55;
  display:flex;flex-direction:column;gap:12px}
#dots a{width:11px;height:11px;border-radius:50%;border:1.5px solid rgba(160,190,255,.4);
  position:relative;transition:.28s;display:block}
#dots a:hover{transform:scale(1.35)}
#dots a.on{border-color:transparent;transform:scale(1.28)}
#dots a::after{content:attr(data-y);position:absolute;right:22px;top:50%;
  transform:translateY(-50%);white-space:nowrap;font-size:.66rem;color:#c3cff0;
  background:rgba(10,14,32,.94);border:1px solid rgba(150,180,255,.24);
  padding:4px 9px;border-radius:7px;opacity:0;pointer-events:none;transition:.22s}
#dots a:hover::after{opacity:1}
@media(max-width:900px){#dots{display:none}}

/* ---------- linea de tiempo ---------- */
.tl{position:relative;padding:40px 0 60px}
.spine{position:absolute;left:50%;top:0;bottom:0;width:2px;transform:translateX(-50%);
  background:rgba(140,170,255,.14)}
.spine i{position:absolute;top:0;left:0;width:100%;height:0%;
  background:linear-gradient(180deg,#FF9E2C,#4ADE80,#22D3EE,#A78BFA,#FF6B35,#5B9BFF,#2DD4BF,#FF2D95,#C77DFF);
  box-shadow:0 0 16px rgba(140,190,255,.6)}

.hito{position:relative;margin:0 0 120px;display:grid;
  grid-template-columns:1fr 92px 1fr;align-items:start}
.hito .card{grid-column:1;grid-row:1;opacity:0;transform:translateY(58px) scale(.965);
  filter:blur(6px);transition:opacity .85s cubic-bezier(.16,1,.3,1),
  transform .85s cubic-bezier(.16,1,.3,1),filter .85s ease}
.hito .art{grid-column:3;grid-row:1;align-self:stretch}
.hito.alt .card{grid-column:3;grid-row:1}
.hito.alt .art{grid-column:1;grid-row:1}
/* la ilustracion viaja con el scroll durante todo el hito */
.art-stick{position:sticky;top:max(76px,calc(50vh - 168px))}
.art-in{opacity:0;transform:translateY(58px) scale(.95);filter:blur(8px);
  transition:opacity .95s cubic-bezier(.16,1,.3,1) .12s,
  transform .95s cubic-bezier(.16,1,.3,1) .12s,filter .95s ease .12s}
.hito.in .card,.hito.in .art-in{opacity:1;transform:none;filter:blur(0)}

.nodewrap{grid-column:2;grid-row:1;align-self:stretch;display:flex;
  justify-content:center;align-items:flex-start}
.node{position:sticky;top:max(76px,calc(50vh - 30px));width:60px;height:60px;
  border-radius:50%;display:grid;place-items:center;background:#080b1c;
  border:2px solid var(--c);font-weight:800;font-size:1.12rem;color:var(--c);
  opacity:0;transition:opacity .7s ease,box-shadow .6s ease,transform .6s ease;z-index:3}
.hito.in .node{opacity:1;box-shadow:0 0 0 7px rgba(255,255,255,.03),0 0 28px var(--c),
  inset 0 0 16px rgba(255,255,255,.07);transform:scale(1.06)}
.node::before{content:'';position:absolute;inset:-16px;border-radius:50%;
  border:1px solid var(--c);opacity:0;transition:.7s}
.hito.in .node::before{opacity:.28;inset:-11px}

.card{background:linear-gradient(160deg,rgba(16,20,44,.94),rgba(9,11,26,.9));
  border:1px solid rgba(150,180,255,.14);border-radius:20px;padding:28px 30px;
  position:relative;overflow:hidden;backdrop-filter:blur(10px)}
.card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;
  background:linear-gradient(90deg,var(--c),var(--c2))}
.card::after{content:'';position:absolute;width:240px;height:240px;right:-110px;top:-110px;
  border-radius:50%;background:var(--c);opacity:.09;filter:blur(48px)}
.yr{display:inline-block;font-size:.73rem;font-weight:700;letter-spacing:.2em;
  color:var(--c);border:1px solid var(--c);border-radius:999px;padding:5px 13px;
  margin-bottom:15px;background:rgba(255,255,255,.03)}
.card h3{margin:0 0 12px;font-size:clamp(1.22rem,2.5vw,1.68rem);line-height:1.2;
  letter-spacing:-.018em;color:#f2f5ff}
.hook{margin:0 0 18px;font-size:1rem;line-height:1.5;color:var(--c);
  font-weight:600;font-style:italic}
.card p.ctx{margin:0 0 18px;color:#b3c0e6;line-height:1.72;font-size:.93rem}
.card ul{margin:0 0 18px;padding:0;list-style:none}
.card li{position:relative;padding-left:24px;margin-bottom:11px;color:#c6d1f0;
  line-height:1.62;font-size:.9rem}
.card li::before{content:'';position:absolute;left:2px;top:.62em;width:8px;height:8px;
  border-radius:2px;background:var(--c);transform:rotate(45deg);
  box-shadow:0 0 9px var(--c)}
.why{border-left:3px solid var(--c);background:rgba(255,255,255,.035);
  padding:14px 18px;border-radius:0 12px 12px 0;margin:0 0 18px}
.why b{display:block;font-size:.66rem;letter-spacing:.24em;text-transform:uppercase;
  color:var(--c);margin-bottom:7px}
.why span{color:#cdd7f5;line-height:1.65;font-size:.9rem}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}
.chips b{font-size:.74rem;font-weight:700;padding:6px 13px;border-radius:8px;
  color:#08101f;background:linear-gradient(120deg,var(--c),var(--c2))}
.src{font-size:.71rem;color:#7f8db8;line-height:1.5;border-top:1px solid rgba(150,180,255,.1);
  padding-top:12px}
.art svg{width:100%;height:auto;display:block;border-radius:22px;
  box-shadow:0 22px 60px rgba(0,0,0,.55)}

@media(max-width:900px){
  .tl{padding-left:4px}
  .spine{left:25px;transform:none}
  .hito{grid-template-columns:58px 1fr;margin-bottom:76px;align-items:start;row-gap:16px}
  .hito .card,.hito.alt .card{grid-column:2;grid-row:1}
  .hito .art,.hito.alt .art{grid-column:2;grid-row:2}
  .art-stick{position:static}
  .nodewrap{grid-column:1;grid-row:1;align-self:start;justify-content:flex-start}
  .node{position:static;width:44px;height:44px;font-size:.95rem;margin-left:3px}
  .card{padding:22px 20px;border-radius:16px}
  .art svg{border-radius:16px}
}

/* ---------- cierre ---------- */
.end{padding:70px 0 40px;text-align:center}
.end .box{background:linear-gradient(160deg,rgba(18,22,50,.94),rgba(9,11,26,.92));
  border:1px solid rgba(150,180,255,.16);border-radius:24px;padding:44px 36px;
  position:relative;overflow:hidden;opacity:0;transform:translateY(46px);filter:blur(6px);
  transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1),filter .9s}
.end.in .box{opacity:1;transform:none;filter:blur(0)}
.end .box::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;
  background:linear-gradient(90deg,#FF9E2C,#22D3EE,#C77DFF,#00F5D4)}
.end h2{font-size:clamp(1.6rem,4vw,2.5rem);margin:0 0 18px;
  background:linear-gradient(110deg,#fff,#8be9ff,#c77dff);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.end p{color:#b3c0e6;line-height:1.78;max-width:760px;margin:0 auto 20px;font-size:.98rem}
.q{font-size:clamp(1.05rem,2.4vw,1.4rem);color:#00F5D4;font-weight:600;
  line-height:1.5;margin:26px auto 16px;max-width:700px}
footer{text-align:center;padding:36px 22px 60px;color:#6b7ba6;font-size:.78rem;
  line-height:1.9;position:relative;z-index:1}
footer b{color:#a9b8e6}
.top{display:inline-block;margin-top:18px;color:#8be9ff;text-decoration:none;
  border:1px solid rgba(139,233,255,.35);border-radius:999px;padding:9px 20px;
  font-size:.76rem;transition:.25s}
.top:hover{background:rgba(139,233,255,.1)}

@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  .hito .card,.art-in,.node,.end .box{opacity:1!important;transform:none!important;
    filter:none!important;transition:none!important}
}
@media print{body{background:#04050f}#dots,#bar,.cue{display:none}}
"""

JS = """
const bar=document.querySelector('#bar i'),spine=document.querySelector('.spine i'),
      tl=document.querySelector('.tl'),dots=[...document.querySelectorAll('#dots a')],
      hitos=[...document.querySelectorAll('.hito')];
function raf(){
  const h=document.documentElement,max=h.scrollHeight-h.clientHeight;
  bar.style.width=(max>0?h.scrollTop/max*100:0)+'%';
  const r=tl.getBoundingClientRect(),vh=innerHeight;
  let p=(vh*0.62-r.top)/r.height;p=Math.max(0,Math.min(1,p));
  spine.style.height=(p*100)+'%';
}
addEventListener('scroll',()=>requestAnimationFrame(raf),{passive:true});
addEventListener('resize',raf);raf();

const io=new IntersectionObserver(es=>{
  es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})
},{threshold:0,rootMargin:'0px 0px -12% 0px'});
document.querySelectorAll('.hito,.end').forEach(el=>io.observe(el));
// red de seguridad: si algo quedo visible y sin animar, se muestra igual
addEventListener('load',()=>{
  document.querySelectorAll('.hito,.end').forEach(el=>{
    const r=el.getBoundingClientRect();
    if(r.top<innerHeight&&r.bottom>0)el.classList.add('in');
  });
});

const spy=new IntersectionObserver(es=>{
  es.forEach(e=>{
    if(e.isIntersecting){
      const i=hitos.indexOf(e.target);
      dots.forEach((d,j)=>{
        d.classList.toggle('on',j===i);
        d.style.background=j===i?d.dataset.c:'transparent';
        d.style.boxShadow=j===i?'0 0 14px '+d.dataset.c:'none';
      });
    }
  })
},{threshold:.5});
hitos.forEach(h=>spy.observe(h));
"""


def card(h):
    lis = "".join(f"<li>{H.escape(p)}</li>" for p in h["puntos"])
    chips = "".join(f"<b>{H.escape(c)}</b>" for c in h["chips"])
    return f"""
      <article class="card">
        <span class="yr">{H.escape(h['años'])}</span>
        <h3>{H.escape(h['titulo'])}</h3>
        <p class="hook">&ldquo;{H.escape(h['gancho'])}&rdquo;</p>
        <p class="ctx">{H.escape(h['contexto'])}</p>
        <ul>{lis}</ul>
        <div class="why"><b>Por qué importa hoy</b><span>{H.escape(h['importa'])}</span></div>
        <div class="chips">{chips}</div>
        <p class="src">Fuentes: {H.escape(h['fuente'])}</p>
      </article>"""


def build():
    secciones, dots = [], []
    for i, h in enumerate(HITOS):
        alt = " alt" if i % 2 else ""
        secciones.append(f"""
    <section class="hito{alt}" id="h{h['n']}" style="--c:{h['color']};--c2:{h['color2']}">
      {card(h)}
      <div class="nodewrap"><div class="node">{h['n']}</div></div>
      <div class="art"><div class="art-stick"><div class="art-in">{svg(h['n'])}</div></div></div>
    </section>""")
        dots.append(f'<a href="#h{h["n"]}" data-y="{H.escape(h["años"])}" '
                    f'data-c="{h["color"]}"></a>')

    a = AUTOR
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Línea de tiempo · Evolución de la Ingeniería de Software</title>
<meta name="description" content="Línea de tiempo interactiva de los hitos de la Ingeniería de Software, de 1945 a 2026. {H.escape(a['institucion'])}.">
<meta name="author" content="{H.escape(a['nombre'])}">
<meta property="og:title" content="Evolución de la Ingeniería de Software · Línea de tiempo interactiva">
<meta property="og:description" content="Diez hitos que explican cómo pasamos de recablear máquinas a que la IA escriba código.">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#9203;</text></svg>">
<style>{CSS}</style>
</head>
<body>
<div id="bar"><i></i></div>
<nav id="dots" aria-label="Navegación de hitos">{''.join(dots)}</nav>

<header class="hero">
  <p class="eyebrow">{H.escape(a['institucion'])}</p>
  <h1>Evolución de la<br>Ingeniería de Software</h1>
  <h2>De recablear una máquina de <b>30 toneladas</b> a supervisar agentes que escriben código solos.
  Diez hitos, ochenta años y un patrón que se repite.</h2>
  <div class="meta">
    <span>{H.escape(a['nombre'])}</span>
    <span>{H.escape(a['modulo'])}</span>
    <span>{H.escape(a['unidad'])}</span>
    <span>{H.escape(a['actividad'])}</span>
    <span>Docente: {H.escape(a['docente'])}</span>
  </div>
  <div class="cue"><i></i><span>Desplázate</span></div>
</header>

<main class="wrap">
  <div class="tl">
    <div class="spine"><i></i></div>
    {''.join(secciones)}
  </div>

  <section class="end">
    <div class="box">
      <h2>{H.escape(CIERRE['titulo'])}</h2>
      <p>{H.escape(CIERRE['texto'])}</p>
      <p class="q">{H.escape(CIERRE['pregunta'])}</p>
      <p>{H.escape(CIERRE['respuesta'])}</p>
      <a class="top" href="#">Volver al inicio &#8593;</a>
    </div>
  </section>
</main>

<footer>
  <b>{H.escape(a['nombre'])}</b> &#183; {H.escape(a['programa'])} &#183; {H.escape(a['institucion'])}<br>
  {H.escape(a['modulo'])} &#183; {H.escape(a['unidad'])} &#183; {H.escape(a['actividad'])}<br>
  Docente: {H.escape(a['docente'])} &#183; {H.escape(a['fecha'])}<br>
  Ilustraciones SVG originales. Datos verificados contra fuentes primarias (ver <b>referencias.md</b>).
</footer>

<script>{JS}</script>
</body>
</html>"""


if __name__ == "__main__":
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(build())
    print("index.html generado")
