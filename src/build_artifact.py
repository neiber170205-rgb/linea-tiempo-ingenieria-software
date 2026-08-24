# -*- coding: utf-8 -*-
"""Version publicable en claude.ai (Artifact): sin doctype/html/head/body."""
import html as H
from data import HITOS, AUTOR, CIERRE
from scenes import svg

CSS = """
*,*::before,*::after{box-sizing:border-box}
:root{
  --ground:#05060F; --surface:#0C1024; --surface-2:#11162E;
  --ink:#E9EDFF; --ink-dim:#A6B3DD; --ink-faint:#6C7BA8;
  --line:rgba(150,180,255,.14); --line-strong:rgba(150,180,255,.28);
  --display:'Chakra Petch','Segoe UI',system-ui,sans-serif;
  --body:'IBM Plex Sans','Segoe UI',system-ui,sans-serif;
  --mono:'IBM Plex Mono',ui-monospace,Consolas,monospace;
  --step--1:.8rem; --step-0:.945rem; --step-1:1.06rem;
  --step-2:clamp(1.25rem,2.4vw,1.7rem); --step-3:clamp(1.7rem,4vw,2.6rem);
  --step-4:clamp(2.4rem,7.2vw,5.2rem);
}
html{scroll-behavior:smooth}
body{
  margin:0;background:var(--ground);color:var(--ink);
  font-family:var(--body);font-size:var(--step-0);line-height:1.68;
  -webkit-font-smoothing:antialiased;overflow-x:hidden;
}
.atmos{position:fixed;inset:0;z-index:0;pointer-events:none}
.atmos::before{content:'';position:absolute;inset:0;
  background:
    radial-gradient(1100px 700px at 10% -6%,rgba(199,125,255,.15),transparent 62%),
    radial-gradient(880px 600px at 94% 6%,rgba(34,211,238,.12),transparent 62%),
    radial-gradient(920px 700px at 48% 104%,rgba(255,45,149,.10),transparent 62%)}
.atmos::after{content:'';position:absolute;inset:0;opacity:.4;
  background-image:
    linear-gradient(rgba(120,160,255,.04) 1px,transparent 1px),
    linear-gradient(90deg,rgba(120,160,255,.04) 1px,transparent 1px);
  background-size:58px 58px;
  mask-image:radial-gradient(ellipse 92% 72% at 50% 38%,#000 28%,transparent 100%);
  -webkit-mask-image:radial-gradient(ellipse 92% 72% at 50% 38%,#000 28%,transparent 100%)}
.wrap{position:relative;z-index:1;max-width:1150px;margin:0 auto;padding:0 24px}

#bar{position:fixed;top:0;left:0;height:3px;width:100%;z-index:60;background:rgba(255,255,255,.05)}
#bar i{display:block;height:100%;width:0;
  background:linear-gradient(90deg,#FF9E2C,#4ADE80,#FF3B5C,#22D3EE,#A78BFA,#FF6B35,#5B9BFF,#2DD4BF,#FF2D95,#C77DFF);
  box-shadow:0 0 15px rgba(120,200,255,.7)}

/* ---------------- hero ---------------- */
.hero{min-height:100svh;display:flex;flex-direction:column;justify-content:center;
  gap:clamp(28px,5vh,54px);padding:96px 0 56px;text-align:center;align-items:center}
.eyebrow{font-family:var(--mono);font-size:var(--step--1);letter-spacing:.34em;
  text-transform:uppercase;color:var(--ink-faint);margin:0}
.hero h1{font-family:var(--display);font-weight:700;font-size:var(--step-4);
  line-height:.98;letter-spacing:-.022em;margin:0;text-wrap:balance;
  background:linear-gradient(114deg,#fff 6%,#8BE9FF 32%,#C77DFF 62%,#FF6FB5 92%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 8px 38px rgba(150,120,255,.32))}
.hero .lede{max-width:60ch;margin:0;color:var(--ink-dim);font-size:var(--step-1);
  line-height:1.66;text-wrap:pretty}
.hero .lede strong{color:var(--ink);font-weight:600}

/* indice espectral: los 10 colores = el arco completo de un vistazo */
.index{width:100%;max-width:900px;display:grid;
  grid-template-columns:repeat(10,1fr);gap:6px}
.index a{display:block;text-decoration:none;padding-top:9px;
  border-top:3px solid var(--k);transition:.25s;color:var(--ink-faint)}
.index a:hover,.index a:focus-visible{color:var(--ink);transform:translateY(-3px)}
.index a:focus-visible{outline:2px solid var(--k);outline-offset:4px}
.index b{display:block;font-family:var(--mono);font-size:.72rem;color:var(--k);
  font-weight:600;letter-spacing:.04em}
.index span{display:block;font-family:var(--mono);font-size:.62rem;letter-spacing:.06em;
  margin-top:2px}
@media(max-width:700px){.index{grid-template-columns:repeat(5,1fr);row-gap:14px}}

.meta{display:flex;flex-wrap:wrap;gap:9px;justify-content:center;margin:0}
.meta span{font-family:var(--mono);font-size:.7rem;letter-spacing:.04em;padding:7px 14px;
  border-radius:999px;border:1px solid var(--line-strong);background:rgba(255,255,255,.03);
  color:var(--ink-dim)}

/* ---------------- linea de tiempo ---------------- */
.tl{position:relative;padding:30px 0 60px}
.spine{position:absolute;left:50%;top:0;bottom:0;width:2px;transform:translateX(-50%);
  background:rgba(140,170,255,.12)}
.spine i{position:absolute;top:0;left:0;width:100%;height:0;
  background:linear-gradient(180deg,#FF9E2C,#4ADE80,#FF3B5C,#22D3EE,#A78BFA,#FF6B35,#5B9BFF,#2DD4BF,#FF2D95,#C77DFF);
  box-shadow:0 0 18px rgba(140,190,255,.55)}

.era{position:relative;display:grid;grid-template-columns:1fr 96px 1fr;
  align-items:start;margin:0 0 118px}
.era .card{grid-column:1;grid-row:1}
.era .art{grid-column:3;grid-row:1;align-self:stretch}
.era.alt .card{grid-column:3;grid-row:1}
.era.alt .art{grid-column:1;grid-row:1}
/* la ilustracion acompana el scroll de principio a fin del hito */
.art-stick{position:sticky;top:max(76px,calc(50vh - 170px))}
.era .card,.art-in{opacity:0;filter:blur(7px);
  transform:translateY(54px) scale(.968);
  transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1),
             filter .9s ease}
.art-in{transition-delay:.11s}
.era.in .card,.era.in .art-in{opacity:1;transform:none;filter:blur(0)}

.nodewrap{grid-column:2;grid-row:1;align-self:stretch;display:flex;
  justify-content:center;align-items:flex-start}
.node{position:sticky;top:max(76px,calc(50vh - 31px));z-index:3;
  width:62px;height:62px;border-radius:50%;display:grid;place-items:center;
  background:var(--ground);border:2px solid var(--c);color:var(--c);
  font-family:var(--mono);font-weight:600;font-size:1.02rem;letter-spacing:.02em;
  opacity:0;transition:opacity .8s ease,box-shadow .7s ease,transform .7s ease}
.era.in .node{opacity:1;transform:scale(1.05);
  box-shadow:0 0 0 8px rgba(255,255,255,.022),0 0 30px var(--c),inset 0 0 18px rgba(255,255,255,.06)}
.node::after{content:'';position:absolute;inset:-18px;border-radius:50%;
  border:1px solid var(--c);opacity:0;transition:.8s}
.era.in .node::after{opacity:.26;inset:-12px}

.card{position:relative;overflow:hidden;border-radius:18px;padding:30px 32px;
  background:linear-gradient(158deg,rgba(17,22,46,.92),rgba(9,11,26,.88));
  border:1px solid var(--line)}
.card::after{content:'';position:absolute;width:250px;height:250px;right:-118px;top:-118px;
  border-radius:50%;background:var(--c);opacity:.10;filter:blur(52px)}
.card>*{position:relative}
.yr{display:inline-block;font-family:var(--mono);font-size:.74rem;font-weight:600;
  letter-spacing:.16em;color:var(--c);border:1px solid var(--c);border-radius:999px;
  padding:5px 14px;margin-bottom:16px;background:rgba(255,255,255,.03)}
.card h2{font-family:var(--display);font-weight:700;font-size:var(--step-2);
  line-height:1.16;letter-spacing:-.012em;margin:0 0 13px;color:var(--ink);text-wrap:balance}
.hook{margin:0 0 19px;color:var(--c);font-weight:600;font-style:italic;line-height:1.5;
  font-size:var(--step-1)}
.ctx{margin:0 0 19px;color:var(--ink-dim);line-height:1.72}
.card ul{margin:0 0 19px;padding:0;list-style:none;display:flex;flex-direction:column;gap:11px}
.card li{position:relative;padding-left:25px;color:#C4CFF0;line-height:1.64}
.card li::before{content:'';position:absolute;left:2px;top:.64em;width:8px;height:8px;
  border-radius:2px;background:var(--c);transform:rotate(45deg);box-shadow:0 0 10px var(--c)}
.why{background:rgba(255,255,255,.035);border-left:3px solid var(--c);
  border-radius:0 12px 12px 0;padding:15px 19px;margin:0 0 19px}
.why b{display:block;font-family:var(--mono);font-size:.66rem;letter-spacing:.2em;
  text-transform:uppercase;color:var(--c);margin-bottom:7px;font-weight:600}
.why span{color:#CBD5F5;line-height:1.66}
.figs{display:flex;flex-wrap:wrap;gap:9px;margin-bottom:18px}
.figs b{font-family:var(--mono);font-size:.74rem;font-weight:600;letter-spacing:.02em;
  padding:6px 13px;border-radius:7px;color:#07101F;
  background:linear-gradient(122deg,var(--c),var(--c2))}
.src{font-family:var(--mono);font-size:.68rem;line-height:1.6;color:var(--ink-faint);
  border-top:1px solid var(--line);padding-top:13px;margin:0}
.art svg{width:100%;height:auto;display:block;border-radius:20px;
  box-shadow:0 24px 64px rgba(0,0,0,.55)}

@media(max-width:900px){
  .tl{padding-left:2px}
  .spine{left:24px;transform:none}
  .era{grid-template-columns:56px 1fr;margin-bottom:78px;align-items:start;row-gap:16px}
  .era .card,.era.alt .card{grid-column:2;grid-row:1}
  .era .art,.era.alt .art{grid-column:2;grid-row:2}
  .art-stick{position:static}
  .nodewrap{grid-column:1;grid-row:1;align-self:start;justify-content:flex-start}
  .node{position:static;width:44px;height:44px;font-size:.9rem}
  .card{padding:24px 21px;border-radius:15px}
  .art svg{border-radius:15px}
}

/* ---------------- cierre ---------------- */
.end{padding:60px 0 30px}
.end .box{position:relative;overflow:hidden;border-radius:22px;padding:clamp(32px,5vw,52px);
  border:1px solid var(--line);text-align:center;
  background:linear-gradient(158deg,rgba(19,24,54,.92),rgba(9,11,26,.9));
  opacity:0;filter:blur(7px);transform:translateY(44px);
  transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1),filter .9s}
.end.in .box{opacity:1;transform:none;filter:blur(0)}
.end h2{font-family:var(--display);font-weight:700;font-size:var(--step-3);margin:0 0 20px;
  letter-spacing:-.015em;
  background:linear-gradient(112deg,#fff,#8BE9FF,#C77DFF);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.end p{color:var(--ink-dim);line-height:1.78;max-width:66ch;margin:0 auto 20px;text-wrap:pretty}
.q{font-family:var(--display);font-size:var(--step-2);font-weight:600;color:#00F5D4;
  line-height:1.42;margin:28px auto 22px;max-width:24ch;text-wrap:balance}
.top{display:inline-block;margin-top:14px;color:#8BE9FF;text-decoration:none;
  font-family:var(--mono);font-size:.76rem;letter-spacing:.08em;
  border:1px solid rgba(139,233,255,.34);border-radius:999px;padding:10px 22px;transition:.25s}
.top:hover,.top:focus-visible{background:rgba(139,233,255,.11);color:#fff}
.top:focus-visible{outline:2px solid #8BE9FF;outline-offset:3px}

footer{position:relative;z-index:1;text-align:center;padding:34px 24px 64px;
  font-family:var(--mono);font-size:.7rem;line-height:2;color:var(--ink-faint);
  letter-spacing:.03em}
footer b{color:var(--ink-dim);font-weight:500}

@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  .era .card,.art-in,.node,.end .box{opacity:1!important;transform:none!important;
    filter:none!important;transition:none!important}
  #bar i,.spine i{transition:none!important}
}
"""

JS = """
(function(){
  var bar=document.querySelector('#bar i'),
      spine=document.querySelector('.spine i'),
      tl=document.querySelector('.tl');
  function tick(){
    var h=document.documentElement,max=h.scrollHeight-h.clientHeight;
    bar.style.width=(max>0?h.scrollTop/max*100:0)+'%';
    var r=tl.getBoundingClientRect(),
        p=Math.max(0,Math.min(1,(innerHeight*0.62-r.top)/r.height));
    spine.style.height=(p*100)+'%';
  }
  addEventListener('scroll',function(){requestAnimationFrame(tick)},{passive:true});
  addEventListener('resize',tick); tick();

  var io=new IntersectionObserver(function(es){
    es.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}
    })
  },{threshold:0,rootMargin:'0px 0px -12% 0px'});
  var all=document.querySelectorAll('.era,.end');
  all.forEach(function(el){io.observe(el)});
  // red de seguridad para lo que ya esta en pantalla al cargar
  all.forEach(function(el){
    var r=el.getBoundingClientRect();
    if(r.top<innerHeight&&r.bottom>0)el.classList.add('in');
  });
})();
"""


def build():
    a = AUTOR
    eras, idx = [], []
    for i, h in enumerate(HITOS):
        lis = "".join(f"<li>{H.escape(p)}</li>" for p in h["puntos"])
        figs = "".join(f"<b>{H.escape(c)}</b>" for c in h["chips"])
        eras.append(f"""
    <section class="era{' alt' if i % 2 else ''}" id="e{h['n']}"
             style="--c:{h['color']};--c2:{h['color2']}">
      <article class="card">
        <span class="yr">{H.escape(h['años'])}</span>
        <h2>{H.escape(h['titulo'])}</h2>
        <p class="hook">&ldquo;{H.escape(h['gancho'])}&rdquo;</p>
        <p class="ctx">{H.escape(h['contexto'])}</p>
        <ul>{lis}</ul>
        <div class="why"><b>Por qué importa hoy</b><span>{H.escape(h['importa'])}</span></div>
        <div class="figs">{figs}</div>
        <p class="src">Fuentes: {H.escape(h['fuente'])}</p>
      </article>
      <div class="nodewrap"><div class="node">{h['n']:02d}</div></div>
      <div class="art"><div class="art-stick"><div class="art-in">{svg(h['n'])}</div></div></div>
    </section>""")
        idx.append(
            f'<a href="#e{h["n"]}" style="--k:{h["color"]}" '
            f'aria-label="Hito {h["n"]}: {H.escape(h["titulo"])}">'
            f'<b>{h["n"]:02d}</b><span>{H.escape(h["años"].split("—")[0].strip())}</span></a>')

    return f"""<title>Del Cable al Agente</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>{CSS}</style>

<div class="atmos"></div>
<div id="bar"><i></i></div>

<header class="hero wrap">
  <p class="eyebrow">{H.escape(a['institucion'])}</p>
  <h1>Evolución de la<br>Ingeniería de Software</h1>
  <p class="lede">De recablear a mano una máquina de <strong>30 toneladas</strong> a supervisar
  agentes que escriben código solos. Diez hitos, ochenta años y un patrón que se repite.</p>
  <nav class="index" aria-label="Índice de hitos">{''.join(idx)}</nav>
  <div class="meta">
    <span>{H.escape(a['nombre'])}</span>
    <span>{H.escape(a['unidad'])}</span>
    <span>{H.escape(a['actividad'])}</span>
    <span>Docente: {H.escape(a['docente'])}</span>
  </div>
</header>

<main class="wrap">
  <div class="tl">
    <div class="spine"><i></i></div>
    {''.join(eras)}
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
  {H.escape(a['modulo'])} &#183; {H.escape(a['unidad'])} &#183; {H.escape(a['fecha'])}<br>
  Ilustraciones SVG originales &#183; datos verificados contra fuentes primarias
</footer>

<script>{JS}</script>"""


if __name__ == "__main__":
    with open("artifact.html", "w", encoding="utf-8") as f:
        f.write(build())
    print("artifact.html generado")
