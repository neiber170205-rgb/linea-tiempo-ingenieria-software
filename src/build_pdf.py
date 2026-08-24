# -*- coding: utf-8 -*-
"""Genera el PDF de entrega (A4 horizontal) con Chromium."""
import asyncio, html as H, os, sys
import qrcode
from data import HITOS, AUTOR, CIERRE, URL_PUBLICA
from scenes import svg


def qr_svg(url, size=132):
    q = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_M,
                      box_size=1, border=2)
    q.add_data(url)
    q.make(fit=True)
    m = q.get_matrix()
    n = len(m)
    s = size / n
    mods = "".join(
        f'<rect x="{c*s:.3f}" y="{r*s:.3f}" width="{s:.3f}" height="{s:.3f}"/>'
        for r in range(n) for c in range(n) if m[r][c]
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 {size} {size}"><rect width="{size}" height="{size}" fill="#fff"/>'
            f'<g fill="#0a0d1e">{mods}</g></svg>')


CSS = """
@page{size:A4 landscape;margin:0}
*,*::before,*::after{box-sizing:border-box}
body{margin:0;background:#04050f;color:#e8ecff;
  font-family:'Segoe UI',Roboto,Helvetica,Arial,sans-serif;-webkit-print-color-adjust:exact;
  print-color-adjust:exact}
.pg{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;
  background:#04050f;padding:13mm 15mm 11mm}
.pg:last-child{page-break-after:auto}
.pg::before{content:'';position:absolute;inset:0;
  background-image:
    linear-gradient(rgba(120,160,255,.028) 1px,transparent 1px),
    linear-gradient(90deg,rgba(120,160,255,.028) 1px,transparent 1px);
  background-size:14mm 14mm}
.pg::after{content:'';position:absolute;inset:0;
  background:radial-gradient(58% 78% at 84% 6%,var(--c,#22D3EE)22,transparent 62%),
             radial-gradient(52% 70% at 4% 96%,var(--c2,#C77DFF)1c,transparent 62%)}
.z{position:relative;z-index:2;height:100%;display:flex;flex-direction:column}

/* ------------- portada ------------- */
.cov{align-items:center;justify-content:center;text-align:center}
.cov .brand{font-size:9pt;letter-spacing:.44em;text-transform:uppercase;color:#8fa4d8;
  margin-bottom:9mm}
.cov h1{font-size:44pt;line-height:1.02;margin:0 0 6mm;font-weight:800;letter-spacing:-.02em;
  background:linear-gradient(112deg,#fff 6%,#8be9ff 32%,#c77dff 62%,#ff6fb5 92%);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.cov .sub{font-size:12.5pt;color:#a9b8e6;max-width:190mm;line-height:1.6;margin:0 0 8mm}
.cov .rule{width:120mm;height:2px;margin:0 0 8mm;
  background:linear-gradient(90deg,transparent,#22D3EE,#C77DFF,#FF2D95,transparent)}
.cov table{border-collapse:collapse;font-size:10pt;margin:0 auto}
.cov td{padding:2.6mm 7mm;color:#c6d1f0;text-align:left}
.cov td.k{color:#7f92c4;text-transform:uppercase;letter-spacing:.16em;font-size:7.6pt;
  text-align:right}
.cov .foot{margin-top:9mm;font-size:8.6pt;color:#6b7ba6}

/* ------------- mapa ------------- */
.h-t{font-size:22pt;font-weight:800;margin:0 0 2mm;letter-spacing:-.015em;
  background:linear-gradient(105deg,#fff,#8be9ff,#c77dff);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.h-s{font-size:9.6pt;color:#9fb0dd;margin:0 0 6mm;line-height:1.55;max-width:215mm}
.map{display:grid;grid-template-columns:repeat(5,1fr);gap:4.4mm;margin-bottom:5mm}
.mi{border:1px solid rgba(150,180,255,.2);border-radius:4mm;padding:4mm 4mm 4.5mm;
  background:rgba(255,255,255,.032);position:relative;overflow:hidden}
.mi::before{content:'';position:absolute;top:0;left:0;right:0;height:2.4px;background:var(--k)}
.mi b{display:block;font-size:15pt;color:var(--k);line-height:1;margin-bottom:2.5mm}
.mi u{display:block;text-decoration:none;font-size:7.4pt;letter-spacing:.1em;color:#8fa4d8;
  margin-bottom:2mm}
.mi span{display:block;font-size:8.4pt;color:#dae2ff;line-height:1.42;font-weight:600}
.band{margin:0 0 5mm}
.band .lbl{font-size:7.4pt;letter-spacing:.24em;text-transform:uppercase;color:#7f92c4;
  margin:0 0 3mm}
.band .track{height:3mm;border-radius:99px;margin-bottom:3mm;
  background:linear-gradient(90deg,#FF9E2C,#4ADE80,#FF3B5C,#22D3EE,#A78BFA,#FF6B35,
  #5B9BFF,#2DD4BF,#FF2D95,#C77DFF)}
.band .row{display:grid;grid-template-columns:repeat(6,1fr);gap:4mm}
.band .row div{text-align:center}
.band .row b{display:block;font-size:9pt;color:#dae2ff;margin-bottom:1.2mm}
.band .row span{display:block;font-size:7.6pt;color:#8fa4d8;line-height:1.4}
.qrow{display:flex;gap:8mm;align-items:center;border:1px solid rgba(150,180,255,.22);
  border-radius:4mm;padding:6mm 7mm;background:rgba(255,255,255,.03);margin-top:auto}
.qrow .qr{background:#fff;padding:3mm;border-radius:2.5mm;line-height:0;flex:0 0 auto}
.qrow h4{margin:0 0 2mm;font-size:11pt;color:#00F5D4;letter-spacing:.02em}
.qrow p{margin:0 0 2.5mm;font-size:9pt;color:#b3c0e6;line-height:1.55}
.qrow code{font-family:Consolas,monospace;font-size:9.4pt;color:#8be9ff;word-break:break-all;
  background:rgba(139,233,255,.09);padding:1.6mm 3mm;border-radius:2mm;
  border:1px solid rgba(139,233,255,.26);display:inline-block}

/* ------------- hito ------------- */
.top{display:flex;align-items:flex-start;gap:6mm;margin-bottom:5mm}
.num{flex:0 0 auto;width:17mm;height:17mm;border-radius:50%;border:2px solid var(--c);
  color:var(--c);display:flex;align-items:center;justify-content:center;font-size:17pt;
  font-weight:800;background:rgba(255,255,255,.035)}
.hd{flex:1}
.yr{display:inline-block;font-size:8pt;font-weight:700;letter-spacing:.2em;color:var(--c);
  border:1px solid var(--c);border-radius:99px;padding:1.3mm 3.6mm;margin-bottom:2.2mm}
.hd h2{margin:0 0 1.8mm;font-size:19.5pt;line-height:1.16;color:#f2f5ff;letter-spacing:-.015em}
.hd .hook{margin:0;font-size:10.4pt;font-style:italic;font-weight:600;color:var(--c);
  line-height:1.4}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:9mm;flex:1;min-height:0}
.lft{display:flex;flex-direction:column;min-width:0}
.lft p.ctx{margin:0 0 3.8mm;font-size:9.3pt;line-height:1.62;color:#b3c0e6}
.lft ul{margin:0;padding:0;list-style:none}
.lft li{position:relative;padding-left:5.4mm;margin-bottom:2.8mm;font-size:9.1pt;
  line-height:1.55;color:#c6d1f0}
.lft li::before{content:'';position:absolute;left:0;top:1.25mm;width:2.3mm;height:2.3mm;
  background:var(--c);transform:rotate(45deg);border-radius:.4mm}
.rgt{display:flex;flex-direction:column;min-width:0}
.rgt svg{width:100%;height:auto;display:block;border-radius:3.5mm}
.figwrap{margin-top:auto;padding-top:5mm}
.figwrap>p{margin:0 0 2.6mm;font-size:6.8pt;letter-spacing:.24em;text-transform:uppercase;
  color:#7f92c4}
.figures{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.figures div{border:1px solid var(--c);border-radius:2.6mm;padding:3.6mm 3mm;
  background:rgba(255,255,255,.035);text-align:center}
.figures b{display:block;font-size:9.8pt;font-weight:800;color:var(--c);line-height:1.3}
.why{border-left:2.5px solid var(--c);background:rgba(255,255,255,.04);padding:4mm 4.4mm;
  border-radius:0 2.5mm 2.5mm 0;margin-top:auto}
.why b{display:block;font-size:7.2pt;letter-spacing:.22em;text-transform:uppercase;
  color:var(--c);margin-bottom:1.6mm}
.why span{font-size:8.8pt;color:#cdd7f5;line-height:1.55}
.pfoot{display:flex;justify-content:space-between;align-items:flex-end;gap:8mm;
  border-top:1px solid rgba(150,180,255,.14);padding-top:2.6mm;margin-top:auto;
  font-size:7.4pt;color:#7f8db8;line-height:1.45}
.pfoot em{font-style:normal;color:#5f6d96;white-space:nowrap}
.dense .lft li,.dense .lft p.ctx{font-size:8.4pt;line-height:1.5;margin-bottom:2.3mm}
.dense .hd h2{font-size:18pt}
.dense .figwrap{padding-top:3.5mm}
.dense .why span{font-size:8.4pt;line-height:1.5}

/* ------------- cierre ------------- */
.recap{display:grid;grid-template-columns:repeat(10,1fr);gap:2.4mm;margin:1mm 0 8mm}
.recap div{text-align:center;border-top:2.4px solid var(--k);padding-top:2.6mm}
.recap b{display:block;font-size:11pt;font-weight:800;color:var(--k);line-height:1}
.recap span{display:block;font-size:6.4pt;color:#8fa4d8;margin-top:1.4mm;letter-spacing:.06em}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center;max-width:215mm;
  margin:0 auto;text-align:center}
.mid p{font-size:10.4pt;line-height:1.75;color:#b3c0e6;margin:0 0 5mm}
.qq{font-size:15pt;font-weight:700;color:#00F5D4;line-height:1.45;margin:6mm 0 5mm;
  padding:5mm 7mm;border:1px solid rgba(0,245,212,.3);border-radius:4mm;
  background:rgba(0,245,212,.06)}
.refs{columns:2;column-gap:9mm;font-size:8.2pt;line-height:1.5;color:#a9b8e6}
.refs div{break-inside:avoid;margin-bottom:3.2mm;padding-left:4mm;text-indent:-4mm}
.refs b{color:#dae2ff;font-weight:600}
"""


def page_hito(h):
    dense = " dense" if len(h["puntos"]) > 4 else ""
    lis = "".join(f"<li>{H.escape(p)}</li>" for p in h["puntos"])
    chips = "".join(f"<div><b>{H.escape(c)}</b></div>" for c in h["chips"])
    return f"""
<section class="pg{dense}" style="--c:{h['color']};--c2:{h['color2']}">
 <div class="z">
  <div class="top">
    <div class="num">{h['n']}</div>
    <div class="hd">
      <span class="yr">{H.escape(h['años'])}</span>
      <h2>{H.escape(h['titulo'])}</h2>
      <p class="hook">&ldquo;{H.escape(h['gancho'])}&rdquo;</p>
    </div>
  </div>
  <div class="cols">
    <div class="lft">
      <p class="ctx">{H.escape(h['contexto'])}</p>
      <ul>{lis}</ul>
      <div class="figwrap"><p>Cifras clave de este hito</p>
        <div class="figures">{chips}</div></div>
    </div>
    <div class="rgt">
      {svg(h['n'])}
      <div class="why"><b>Por qué importa hoy</b><span>{H.escape(h['importa'])}</span></div>
    </div>
  </div>
  <div class="pfoot">
    <span>Fuentes: {H.escape(h['fuente'])}</span>
    <em>Hito {h['n']} de 10 &#183; {H.escape(AUTOR['nombre'])}</em>
  </div>
 </div>
</section>"""


REFS_CORTAS = [
    ("Naur, P., &amp; Randell, B. (Eds.). (1969).", "Software engineering: Report on a conference "
     "sponsored by the NATO Science Committee, Garmisch, Germany, 7th to 11th October 1968. NATO."),
    ("Buxton, J. N., &amp; Randell, B. (Eds.). (1970).", "Software engineering techniques: Report on "
     "a conference sponsored by the NATO Science Committee, Rome, Italy. NATO."),
    ("Royce, W. W. (1970).", "Managing the development of large software systems. "
     "Proceedings of IEEE WESCON."),
    ("Brooks, F. P. (1995).", "The mythical man-month: Essays on software engineering "
     "(Ed. aniversario). Addison-Wesley."),
    ("Dijkstra, E. W. (1968).", "Go to statement considered harmful. Communications of the ACM, "
     "11(3), 147-148."),
    ("Boehm, B. W. (1988).", "A spiral model of software development and enhancement. "
     "Computer, 21(5), 61-72."),
    ("Paulk, M. C., et al. (1993).", "Capability maturity model for software (Version 1.1) "
     "(CMU/SEI-93-TR-024). Software Engineering Institute."),
    ("Gamma, E., Helm, R., Johnson, R., &amp; Vlissides, J. (1994).", "Design patterns: Elements of "
     "reusable object-oriented software. Addison-Wesley."),
    ("Berners-Lee, T. (1989).", "Information management: A proposal. CERN."),
    ("Beck, K., et al. (2001).", "Manifiesto por el desarrollo ágil de software. agilemanifesto.org"),
    ("Mell, P., &amp; Grance, T. (2011).", "The NIST definition of cloud computing "
     "(NIST SP 800-145)."),
    ("Chen, M., et al. (2021).", "Evaluating large language models trained on code "
     "(arXiv:2107.03374)."),
    ("Peng, S., et al. (2023).", "The impact of AI on developer productivity: Evidence from GitHub "
     "Copilot (arXiv:2302.06590)."),
    ("Washizaki, H. (Ed.). (2024).", "Guide to the software engineering body of knowledge "
     "(SWEBOK Guide), Version 4.0. IEEE Computer Society."),
    ("Sommerville, I. (2011).", "Ingeniería de software (9.ª ed.). Pearson Educación."),
    ("Pressman, R. S., &amp; Maxim, B. R. (2021).", "Ingeniería del software: un enfoque práctico "
     "(9.ª ed.). McGraw-Hill."),
]


def build():
    a = AUTOR
    filas = [("Estudiante", a["nombre"]), ("Programa", a["programa"]),
             ("Módulo", a["modulo"]), ("Unidad", a["unidad"]),
             ("Actividad", a["actividad"]), ("Docente", a["docente"]),
             ("Institución", a["institucion"]), ("Fecha", a["fecha"])]
    tabla = "".join(f'<tr><td class="k">{H.escape(k)}</td><td>{H.escape(v)}</td></tr>'
                    for k, v in filas)

    mapa = "".join(
        f'<div class="mi" style="--k:{h["color"]}"><b>{h["n"]:02d}</b>'
        f'<u>{H.escape(h["años"])}</u><span>{H.escape(h["titulo"])}</span></div>'
        for h in HITOS)

    refs = "".join(f"<div><b>{k}</b> {v}</div>" for k, v in REFS_CORTAS)

    recap = "".join(
        f'<div style="--k:{h["color"]}"><b>{h["n"]:02d}</b>'
        f'<span>{H.escape(h["años"].split("—")[0].strip())}</span></div>' for h in HITOS)

    paginas = [f"""
<section class="pg" style="--c:#22D3EE;--c2:#C77DFF">
 <div class="z cov">
  <p class="brand">{H.escape(a['institucion'])}</p>
  <h1>Evolución de la<br>Ingeniería de Software</h1>
  <div class="rule"></div>
  <p class="sub">Línea de tiempo digital: diez hitos que explican cómo pasamos de recablear
  a mano una máquina de 30 toneladas a supervisar agentes de inteligencia artificial que
  escriben código por nosotros.</p>
  <table>{tabla}</table>
  <p class="foot">Documento de entrega &#183; Actividad tipo producto, objeto de evaluación</p>
 </div>
</section>

<section class="pg" style="--c:#C77DFF;--c2:#22D3EE">
 <div class="z">
  <h3 class="h-t">Mapa de la línea de tiempo</h3>
  <p class="h-s">Ochenta años en diez hitos. Cada uno resuelve el cuello de botella que dejó
  el anterior: primero la máquina, luego el lenguaje, luego el método, luego la escala,
  luego la velocidad y hoy la verificación. Cada hito de este documento tiene además un
  video corto tipo TikTok que lo explica.</p>
  <div class="map">{mapa}</div>
  <div class="band">
    <p class="lbl">El cuello de botella de cada era</p>
    <div class="track"></div>
    <div class="row">
      <div><b>La máquina</b><span>El software no se puede separar del equipo</span></div>
      <div><b>El lenguaje</b><span>Traducir a mano es lento y lleno de errores</span></div>
      <div><b>El método</b><span>Nadie sabe planificar un sistema grande</span></div>
      <div><b>La escala</b><span>Millones de usuarios, equipos repartidos</span></div>
      <div><b>La velocidad</b><span>Entregar en semanas y no en años</span></div>
      <div><b>La verificación</b><span>Más código del que alcanzamos a revisar</span></div>
    </div>
  </div>
  <div class="qrow">
    <div class="qr">{qr_svg(URL_PUBLICA, 118)}</div>
    <div>
      <h4>Versión interactiva con transiciones al desplazar</h4>
      <p>Escanea el código o abre el enlace. La línea de tiempo se despliega con animaciones
      a medida que bajas por la página; funciona en computador y en celular.</p>
      <code>{H.escape(URL_PUBLICA)}</code>
    </div>
  </div>
 </div>
</section>"""]

    paginas += [page_hito(h) for h in HITOS]

    paginas.append(f"""
<section class="pg" style="--c:#00F5D4;--c2:#C77DFF">
 <div class="z">
  <h3 class="h-t">{H.escape(CIERRE['titulo'])}</h3>
  <p class="h-s">Diez hitos, un mismo mecanismo repitiéndose.</p>
  <div class="recap">{recap}</div>
  <div class="mid">
    <p>{H.escape(CIERRE['texto'])}</p>
    <p class="qq">{H.escape(CIERRE['pregunta'])}</p>
    <p>{H.escape(CIERRE['respuesta'])}</p>
  </div>
  <div class="pfoot"><span>Reflexión de cierre &#183; {H.escape(a['unidad'])}</span>
  <em>{H.escape(a['nombre'])}</em></div>
 </div>
</section>

<section class="pg" style="--c:#5B9BFF;--c2:#2DD4BF">
 <div class="z">
  <h3 class="h-t">Referencias</h3>
  <p class="h-s">Formato APA 7.ª edición. Todas las fechas y cifras citadas en esta línea de
  tiempo fueron verificadas contra estas fuentes. El listado ampliado y comentado, organizado
  hito por hito, se entrega en el documento <b>referencias.md</b>.</p>
  <div class="refs">{refs}</div>
  <div class="pfoot"><span>{H.escape(a['institucion'])} &#183; {H.escape(a['modulo'])}</span>
  <em>{H.escape(a['fecha'])}</em></div>
 </div>
</section>""")

    return (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Línea de tiempo · Evolución de la Ingeniería de Software</title>'
            f'<style>{CSS}</style></head><body>{"".join(paginas)}</body></html>')


async def render(out):
    from playwright.async_api import async_playwright
    with open("_print.html", "w", encoding="utf-8") as f:
        f.write(build())
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.goto("file://" + os.path.abspath("_print.html"))
        await pg.wait_for_timeout(1400)
        # aviso si alguna pagina desborda
        ov = await pg.evaluate("""()=>[...document.querySelectorAll('.pg')]
            .map((e,i)=>e.scrollHeight>e.clientHeight+2?i+1:0).filter(Boolean)""")
        if ov:
            print("!! desbordan las paginas:", ov)
        await pg.pdf(path=out, format="A4", landscape=True, print_background=True,
                     margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        await b.close()
    print("PDF ->", out)


if __name__ == "__main__":
    asyncio.run(render(sys.argv[1] if len(sys.argv) > 1
                       else "entrega/Linea_de_tiempo_Ingenieria_de_Software.pdf"))
