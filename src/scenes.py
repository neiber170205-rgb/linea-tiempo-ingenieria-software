# -*- coding: utf-8 -*-
"""Ilustraciones SVG originales, estilo neon, para la linea de tiempo FESC.
Todas son obra original -> sin restricciones de licencia para publicar en GitHub.
Cada escena: viewBox 0 0 640 400.
"""

W, H = 640, 400


def _defs(uid, c1, c2):
    """Filtros y gradientes compartidos por escena."""
    return f"""
  <defs>
    <linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c1}"/>
      <stop offset="100%" stop-color="{c2}"/>
    </linearGradient>
    <radialGradient id="halo{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{c1}" stop-opacity=".38"/>
      <stop offset="70%" stop-color="{c1}" stop-opacity=".06"/>
      <stop offset="100%" stop-color="{c1}" stop-opacity="0"/>
    </radialGradient>
    <filter id="glow{uid}" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="4.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="soft{uid}" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <pattern id="grid{uid}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="{c1}" stroke-opacity=".10" stroke-width="1"/>
    </pattern>
  </defs>"""


def _frame(uid, c1):
    return f"""
  <rect width="{W}" height="{H}" rx="22" fill="#080a18"/>
  <rect width="{W}" height="{H}" rx="22" fill="url(#grid{uid})"/>
  <ellipse cx="320" cy="200" rx="300" ry="200" fill="url(#halo{uid})"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="21" fill="none"
        stroke="{c1}" stroke-opacity=".30" stroke-width="1.5"/>"""


def _wrap(uid, c1, c2, body, title=""):
    t = ""
    if title:
        t = (f'<text x="320" y="378" text-anchor="middle" fill="{c1}" fill-opacity=".65" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="13" '
             f'letter-spacing="3.5">{title}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="{title}">'
            f'{_defs(uid, c1, c2)}{_frame(uid, c1)}{body}{t}</svg>')


# ---------------------------------------------------------------- 1. ENIAC
def escena_1():
    uid, c1, c2 = "1", "#FF9E2C", "#FF5E3A"
    b = ['<g filter="url(#glow1)">']
    # tres gabinetes de valvulas
    for i, x in enumerate((70, 250, 430)):
        b.append(f'<rect x="{x}" y="70" width="140" height="215" rx="8" fill="#0d1024" '
                 f'stroke="url(#g1)" stroke-width="2.4"/>')
        for r in range(5):
            for c in range(6):
                cx = x + 20 + c * 20
                cy = 96 + r * 30
                op = [.95, .35, .75, .25, .9, .45][(r * 6 + c + i * 5) % 6]
                b.append(f'<circle cx="{cx}" cy="{cy}" r="5.2" fill="{c1}" fill-opacity="{op}"/>')
                b.append(f'<rect x="{cx-2}" y="{cy+6}" width="4" height="7" fill="{c1}" fill-opacity=".3"/>')
        b.append(f'<rect x="{x+16}" y="255" width="108" height="16" rx="3" fill="none" '
                 f'stroke="{c1}" stroke-opacity=".45" stroke-width="1.4"/>')
    b.append('</g>')
    # cables de parcheo
    cables = [(210, 120, 250, 175), (210, 200, 250, 105), (390, 150, 430, 210),
              (390, 230, 430, 130), (210, 250, 250, 240)]
    for i, (x1, y1, x2, y2) in enumerate(cables):
        b.append(f'<path d="M{x1} {y1} C {x1+35} {y1}, {x2-35} {y2}, {x2} {y2}" fill="none" '
                 f'stroke="{c2}" stroke-width="3" stroke-opacity=".85" stroke-linecap="round" '
                 f'filter="url(#soft1)"/>')
        b.append(f'<circle cx="{x1}" cy="{y1}" r="4" fill="{c2}"/>'
                 f'<circle cx="{x2}" cy="{y2}" r="4" fill="{c2}"/>')
    # etiquetas hardware / software fundidos
    b.append(f'<rect x="196" y="300" width="248" height="34" rx="17" fill="#0d1024" '
             f'stroke="{c1}" stroke-opacity=".55" stroke-width="1.6"/>')
    b.append(f'<text x="320" y="322" text-anchor="middle" fill="{c1}" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="13" font-weight="bold">'
             f'HARDWARE = SOFTWARE</text>')
    b.append(f'<text x="70" y="52" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="12">18.000 valvulas</text>')
    b.append(f'<text x="570" y="52" text-anchor="end" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="12">30 toneladas</text>')
    return _wrap(uid, c1, c2, "".join(b), "PROGRAMAR ERA RECABLEAR")


# -------------------------------------------------- 2. Compiladores / lenguajes
def escena_2():
    uid, c1, c2 = "2", "#4ADE80", "#22D3EE"
    b = []
    # tarjeta perforada
    b.append(f'<g filter="url(#soft2)"><path d="M40 130 h150 v140 h-150 z" fill="#0d1024" '
             f'stroke="{c1}" stroke-width="2.2" stroke-opacity=".8"/>')
    b.append(f'<path d="M40 130 l18 -16 h150 l-18 16" fill="#0d1024" stroke="{c1}" '
             f'stroke-width="2.2" stroke-opacity=".45"/></g>')
    for r in range(6):
        for c in range(9):
            if (r * 9 + c * 3) % 5 in (0, 3):
                b.append(f'<rect x="{52+c*15}" y="{144+r*20}" width="8" height="11" rx="2" '
                         f'fill="{c1}" fill-opacity=".85"/>')
            else:
                b.append(f'<rect x="{52+c*15}" y="{144+r*20}" width="8" height="11" rx="2" '
                         f'fill="none" stroke="{c1}" stroke-opacity=".22"/>')
    b.append(f'<text x="115" y="292" text-anchor="middle" fill="{c1}" fill-opacity=".75" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">LENGUAJE MAQUINA</text>')
    # prisma compilador
    b.append(f'<g filter="url(#glow2)">'
             f'<path d="M320 120 L392 260 L248 260 Z" fill="#0d1024" stroke="url(#g2)" stroke-width="2.8"/>'
             f'</g>')
    b.append(f'<text x="320" y="238" text-anchor="middle" fill="{c1}" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="12" font-weight="bold">'
             f'COMPILADOR</text>')
    # engranaje dentro
    b.append(f'<circle cx="320" cy="196" r="20" fill="none" stroke="{c2}" stroke-width="2.4" '
             f'stroke-dasharray="6 5" filter="url(#soft2)"/>')
    b.append(f'<circle cx="320" cy="196" r="7" fill="{c2}" fill-opacity=".8"/>')
    # flechas de entrada
    b.append(f'<path d="M196 200 H246" stroke="{c1}" stroke-width="3" stroke-linecap="round" '
             f'marker-end="url(#ar2)"/>')
    b.append(f'<defs><marker id="ar2" markerWidth="9" markerHeight="9" refX="7" refY="4.5" '
             f'orient="auto"><path d="M0 0 L9 4.5 L0 9 z" fill="{c1}"/></marker></defs>')
    # codigo de alto nivel a la derecha
    b.append(f'<rect x="418" y="118" width="182" height="164" rx="10" fill="#0d1024" '
             f'stroke="{c2}" stroke-width="2.2" stroke-opacity=".85" filter="url(#soft2)"/>')
    lineas = [("DO", 92), ("  READ", 128), ("  SUM =", 140), ("  WRITE", 116), ("END", 70)]
    for i, (txt, wd) in enumerate(lineas):
        y = 146 + i * 28
        b.append(f'<rect x="434" y="{y-11}" width="{wd}" height="9" rx="4.5" fill="{c2}" '
                 f'fill-opacity="{0.85 - i*0.11:.2f}"/>')
        b.append(f'<text x="{440+wd+8}" y="{y-2}" fill="{c1}" fill-opacity=".45" '
                 f'font-family="monospace" font-size="10">{txt}</text>')
    b.append(f'<text x="509" y="300" text-anchor="middle" fill="{c2}" fill-opacity=".85" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">FORTRAN / COBOL</text>')
    b.append(f'<path d="M394 200 H414" stroke="{c2}" stroke-width="3" stroke-linecap="round"/>')
    return _wrap(uid, c1, c2, "".join(b), "NACE LA ABSTRACCION")


# -------------------------------------------------------- 3. Crisis del software
def escena_3():
    uid, c1, c2 = "3", "#FF3B5C", "#FF8A3D"
    b = []
    # torre de bloques inclinada
    bloques = [(240, 300, 170, 30, 0), (250, 268, 150, 30, -2), (238, 236, 158, 30, 3),
               (262, 204, 132, 30, -5), (246, 172, 128, 30, 7), (276, 140, 96, 30, -11),
               (258, 108, 88, 30, 15)]
    for i, (x, y, w, h, rot) in enumerate(bloques):
        cx, cy = x + w / 2, y + h / 2
        op = .95 - i * .05
        b.append(f'<g transform="rotate({rot} {cx} {cy})">'
                 f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#0d1024" '
                 f'stroke="{c1}" stroke-width="2.2" stroke-opacity="{op:.2f}"/>'
                 f'<rect x="{x+9}" y="{y+11}" width="{w*0.4:.0f}" height="7" rx="3.5" '
                 f'fill="{c1}" fill-opacity=".45"/></g>')
    # bloques cayendo
    for (x, y, r, s) in ((432, 96, 24, 22), (468, 148, -18, 17), (150, 128, 30, 19), (120, 190, -25, 15)):
        b.append(f'<g transform="rotate({r} {x} {y})"><rect x="{x}" y="{y}" width="{s+14}" '
                 f'height="{s}" rx="4" fill="#0d1024" stroke="{c2}" stroke-width="2" '
                 f'stroke-opacity=".8"/></g>')
    # chispas de error
    for (x, y, s) in ((196, 96, 13), (452, 214, 16), (168, 252, 11), (486, 108, 10)):
        b.append(f'<g filter="url(#glow3)" stroke="{c2}" stroke-width="2.4" stroke-linecap="round">'
                 f'<path d="M{x-s} {y} H{x+s} M{x} {y-s} V{y+s} '
                 f'M{x-s*0.7:.0f} {y-s*0.7:.0f} L{x+s*0.7:.0f} {y+s*0.7:.0f} '
                 f'M{x+s*0.7:.0f} {y-s*0.7:.0f} L{x-s*0.7:.0f} {y+s*0.7:.0f}"/></g>')
    # linea de presupuesto que se dispara
    b.append(f'<path d="M56 330 C 140 330, 190 320, 250 292 S 380 210, 592 62" fill="none" '
             f'stroke="{c2}" stroke-width="3" stroke-dasharray="8 6" stroke-opacity=".85" '
             f'filter="url(#soft3)"/>')
    b.append(f'<text x="588" y="50" text-anchor="end" fill="{c2}" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="12" font-weight="bold">'
             f'COSTO + RETRASOS</text>')
    b.append(f'<text x="56" y="60" fill="{c1}" fill-opacity=".85" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="12">ERROR</text>')
    b.append(f'<text x="56" y="80" fill="{c1}" fill-opacity=".55" '
             f'font-family="monospace" font-size="11">ERROR</text>')
    b.append(f'<text x="56" y="99" fill="{c1}" fill-opacity=".3" '
             f'font-family="monospace" font-size="11">ERROR</text>')
    return _wrap(uid, c1, c2, "".join(b), "LA CRISIS DEL SOFTWARE")


# ------------------------------------------------------------- 4. OTAN Garmisch
def escena_4():
    uid, c1, c2 = "4", "#22D3EE", "#6366F1"
    b = []
    # plano / blueprint
    b.append(f'<g stroke="{c1}" stroke-opacity=".18" stroke-width="1">')
    for x in range(60, 600, 40):
        b.append(f'<path d="M{x} 60 V330"/>')
    b.append('</g>')
    # dintel superior
    b.append(f'<g filter="url(#glow4)">'
             f'<rect x="78" y="96" width="484" height="22" rx="5" fill="#0d1024" '
             f'stroke="url(#g4)" stroke-width="2.6"/>'
             f'<rect x="96" y="118" width="448" height="12" rx="3" fill="#0d1024" '
             f'stroke="{c1}" stroke-opacity=".5" stroke-width="1.6"/></g>')
    # tres columnas
    cols = [(150, "ANALISIS"), (320, "DISENO"), (490, "PRUEBAS")]
    for cx, lbl in cols:
        b.append(f'<g filter="url(#soft4)">'
                 f'<rect x="{cx-34}" y="130" width="68" height="14" rx="3" fill="#0d1024" '
                 f'stroke="{c1}" stroke-width="2"/>'
                 f'<rect x="{cx-26}" y="144" width="52" height="126" fill="#0d1024" '
                 f'stroke="{c1}" stroke-width="2.2"/>')
        for i in range(5):
            b.append(f'<path d="M{cx-18+i*9} 150 V264" stroke="{c1}" stroke-opacity=".35" '
                     f'stroke-width="1.4"/>')
        b.append(f'<rect x="{cx-36}" y="270" width="72" height="16" rx="3" fill="#0d1024" '
                 f'stroke="{c1}" stroke-width="2"/></g>')
        b.append(f'<text x="{cx}" y="306" text-anchor="middle" fill="{c1}" '
                 f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11.5" '
                 f'font-weight="bold" letter-spacing="1">{lbl}</text>')
    # cinta 1968
    b.append(f'<g filter="url(#glow4)">'
             f'<path d="M44 196 h552 l-16 17 16 17 h-552 l16-17 z" fill="{c2}" fill-opacity=".16" '
             f'stroke="{c2}" stroke-width="2"/></g>')
    b.append(f'<text x="320" y="219" text-anchor="middle" fill="#e8fbff" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="17" font-weight="bold" '
             f'letter-spacing="8">1968</text>')
    b.append(f'<text x="320" y="82" text-anchor="middle" fill="{c1}" fill-opacity=".85" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="12.5" letter-spacing="1.5">'
             f'CONFERENCIA OTAN &#183; GARMISCH</text>')
    return _wrap(uid, c1, c2, "".join(b), "NACE LA INGENIERIA DE SOFTWARE")


# ------------------------------------------------ 5. Apollo + ARPANET + cascada
def escena_5():
    uid, c1, c2 = "5", "#A78BFA", "#F0ABFC"
    b = []
    # modulo lunar
    b.append(f'<g filter="url(#soft5)" fill="#0d1024" stroke="{c1}" stroke-width="2.2">'
             f'<path d="M96 150 h108 l16 30 h-140 z"/>'
             f'<path d="M104 180 h92 v46 h-92 z"/>'
             f'<path d="M112 226 l-26 44 M188 226 l26 44" stroke-linecap="round"/>'
             f'<path d="M74 270 h26 M200 270 h26" stroke-linecap="round"/>'
             f'<path d="M132 118 h36 v32 h-36 z"/></g>')
    b.append(f'<circle cx="150" cy="202" r="9" fill="{c2}" fill-opacity=".8" filter="url(#glow5)"/>')
    # superficie lunar
    b.append(f'<path d="M40 292 q 60 -14 118 -2 q 52 10 106 -4" fill="none" stroke="{c1}" '
             f'stroke-opacity=".45" stroke-width="2"/>')
    b.append(f'<text x="150" y="322" text-anchor="middle" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">APOLLO 11 &#183; 1969</text>')
    # nodos ARPANET
    nodos = [(430, 104, "UCLA", 0, -20), (556, 150, "SRI", 24, 4),
             (410, 210, "UCSB", -28, 4), (532, 248, "UTAH", 0, 26)]
    b.append(f'<g stroke="{c2}" stroke-width="2" stroke-opacity=".7" filter="url(#soft5)">')
    for i in range(len(nodos)):
        for j in range(i + 1, len(nodos)):
            b.append(f'<path d="M{nodos[i][0]} {nodos[i][1]} L{nodos[j][0]} {nodos[j][1]}"/>')
    b.append('</g>')
    for (x, y, lbl, lx, ly) in nodos:
        b.append(f'<circle cx="{x}" cy="{y}" r="11" fill="#0d1024" stroke="{c1}" '
                 f'stroke-width="2.6" filter="url(#glow5)"/>')
        b.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c2}"/>')
        anchor = "middle" if lx == 0 else ("start" if lx > 0 else "end")
        b.append(f'<text x="{x+lx}" y="{y+ly}" text-anchor="{anchor}" fill="{c1}" fill-opacity=".85" '
                 f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="9.5">{lbl}</text>')
    b.append(f'<text x="474" y="296" text-anchor="middle" fill="{c2}" fill-opacity=".9" '
             f'font-family="monospace" font-size="14">&gt; lo_</text>')
    b.append(f'<text x="474" y="322" text-anchor="middle" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">ARPANET &#183; 29 OCT 1969</text>')
    # escalones de cascada al centro
    b.append(f'<g stroke="{c1}" stroke-width="2" stroke-opacity=".55" fill="none">')
    for i in range(4):
        x, y = 268 + i * 22, 132 + i * 30
        b.append(f'<path d="M{x} {y} h30 v30"/>')
    b.append('</g>')
    b.append(f'<text x="316" y="272" text-anchor="middle" fill="{c1}" fill-opacity=".6" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="10">CASCADA 1970</text>')
    return _wrap(uid, c1, c2, "".join(b), "PROCESO, RIGOR Y RED")


# ------------------------------------------------------------------- 6. La PC
def escena_6():
    uid, c1, c2 = "6", "#FF6B35", "#FFD166"
    b = []
    # monitor CRT
    b.append(f'<g filter="url(#soft6)">'
             f'<rect x="128" y="72" width="384" height="228" rx="18" fill="#0d1024" '
             f'stroke="url(#g6)" stroke-width="2.8"/>'
             f'<rect x="150" y="92" width="340" height="176" rx="8" fill="#070917" '
             f'stroke="{c1}" stroke-opacity=".45" stroke-width="1.6"/></g>')
    # ventana GUI
    b.append(f'<rect x="176" y="114" width="200" height="130" rx="6" fill="#0d1024" '
             f'stroke="{c2}" stroke-width="2" filter="url(#soft6)"/>')
    b.append(f'<path d="M176 132 h200" stroke="{c2}" stroke-width="2"/>')
    for i, cc in enumerate((c1, c2, c1)):
        b.append(f'<circle cx="{188+i*14}" cy="123" r="4" fill="{cc}" fill-opacity=".85"/>')
    for i in range(4):
        b.append(f'<rect x="190" y="{148+i*20}" width="{150-i*26}" height="7" rx="3.5" '
                 f'fill="{c2}" fill-opacity="{0.75-i*0.14:.2f}"/>')
    # segunda ventana / iconos
    b.append(f'<rect x="392" y="150" width="82" height="94" rx="6" fill="#0d1024" '
             f'stroke="{c1}" stroke-width="1.8" stroke-opacity=".8"/>')
    for r in range(3):
        for c in range(2):
            b.append(f'<rect x="{404+c*34}" y="{162+r*30}" width="20" height="16" rx="3" '
                     f'fill="none" stroke="{c1}" stroke-opacity=".6" stroke-width="1.5"/>')
    # base y teclado
    b.append(f'<path d="M290 300 h60 v20 h-60 z" fill="#0d1024" stroke="{c1}" stroke-width="2.2"/>')
    b.append(f'<rect x="196" y="322" width="248" height="34" rx="7" fill="#0d1024" '
             f'stroke="{c1}" stroke-width="2.2" filter="url(#soft6)"/>')
    for r in range(2):
        for c in range(14):
            b.append(f'<rect x="{208+c*16}" y="{329+r*12}" width="11" height="8" rx="2" '
                     f'fill="{c1}" fill-opacity=".35"/>')
    # mouse
    b.append(f'<g filter="url(#soft6)"><rect x="474" y="322" width="34" height="46" rx="16" '
             f'fill="#0d1024" stroke="{c2}" stroke-width="2"/>'
             f'<path d="M491 322 v18" stroke="{c2}" stroke-width="1.8"/></g>')
    # diskette
    b.append(f'<g filter="url(#soft6)"><rect x="60" y="200" width="52" height="52" rx="4" '
             f'fill="#0d1024" stroke="{c1}" stroke-width="2"/>'
             f'<rect x="74" y="200" width="24" height="20" fill="#0d1024" stroke="{c1}" stroke-width="1.6"/>'
             f'<rect x="70" y="228" width="32" height="24" rx="2" fill="none" stroke="{c1}" '
             f'stroke-opacity=".55" stroke-width="1.5"/></g>')
    b.append(f'<text x="86" y="278" text-anchor="middle" fill="{c1}" fill-opacity=".7" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="10">SOFTWARE</text>')
    b.append(f'<text x="86" y="292" text-anchor="middle" fill="{c1}" fill-opacity=".7" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="10">EN CAJA</text>')
    return _wrap(uid, c1, c2, "".join(b), "EL SOFTWARE LLEGA A TODOS")


# ------------------------------------------- 7. Madurez: espiral, objetos, calidad
def escena_7():
    uid, c1, c2 = "7", "#5B9BFF", "#38BDF8"
    b = []
    # espiral de Boehm
    import math
    pts = []
    for i in range(0, 460):
        t = i / 460 * 4.2 * math.pi
        r = 8 + t * 8.2
        pts.append(f"{170 + r*math.cos(t):.1f},{196 + r*math.sin(t):.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="url(#g7)" '
             f'stroke-width="2.6" filter="url(#soft7)"/>')
    b.append(f'<circle cx="170" cy="196" r="5" fill="{c2}" filter="url(#glow7)"/>')
    b.append(f'<path d="M56 92 H284 M170 82 V310" stroke="{c1}" stroke-opacity=".25" stroke-width="1.4"/>')
    b.append(f'<text x="170" y="330" text-anchor="middle" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">ESPIRAL &#183; RIESGO</text>')
    # clases UML
    clases = [(330, 96), (330, 190), (466, 143), (466, 238)]
    for (x, y) in clases:
        b.append(f'<g filter="url(#soft7)">'
                 f'<rect x="{x}" y="{y}" width="112" height="62" rx="5" fill="#0d1024" '
                 f'stroke="{c1}" stroke-width="2.1"/>'
                 f'<path d="M{x} {y+18} h112" stroke="{c1}" stroke-width="1.8"/></g>')
        b.append(f'<rect x="{x+9}" y="{y+6}" width="48" height="7" rx="3.5" fill="{c2}" fill-opacity=".9"/>')
        for i in range(2):
            b.append(f'<rect x="{x+9}" y="{y+28+i*13}" width="{78-i*24}" height="5.5" rx="2.7" '
                     f'fill="{c1}" fill-opacity=".4"/>')
    b.append(f'<g stroke="{c1}" stroke-width="2" stroke-opacity=".6" fill="none">'
             f'<path d="M386 158 V190"/><path d="M442 127 H466"/>'
             f'<path d="M442 221 H466"/><path d="M522 205 V238"/></g>')
    b.append(f'<text x="452" y="330" text-anchor="middle" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">'
             f'OBJETOS &#183; UML &#183; PATRONES</text>')
    # escalera CMM arriba a la derecha
    b.append(f'<g stroke="{c2}" stroke-width="2.2" fill="none" stroke-opacity=".75">')
    for i in range(5):
        b.append(f'<rect x="{330+i*24}" y="{68-i*0}" width="18" height="{6+i*0}" rx="2" '
                 f'fill="{c2}" fill-opacity="{0.25+i*0.15:.2f}" stroke="none"/>')
    b.append('</g>')
    b.append(f'<text x="446" y="60" text-anchor="middle" fill="{c2}" fill-opacity=".7" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="10">CMM 1..5</text>')
    return _wrap(uid, c1, c2, "".join(b), "LA DISCIPLINA MADURA")


# ---------------------------------------------------------- 8. Web y software libre
def escena_8():
    uid, c1, c2 = "8", "#2DD4BF", "#34D399"
    b = []
    import math
    cx, cy, R = 236, 194, 104
    b.append(f'<g filter="url(#soft8)" fill="none" stroke="{c1}" stroke-width="2.2">'
             f'<circle cx="{cx}" cy="{cy}" r="{R}"/>')
    for k in (0.34, 0.68):
        b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{R*k:.0f}" ry="{R}"/>')
    b.append(f'<path d="M{cx-R} {cy} H{cx+R}"/>')
    for dy in (-56, 56):
        rr = math.sqrt(max(R * R - dy * dy, 1))
        b.append(f'<path d="M{cx-rr:.0f} {cy+dy} H{cx+rr:.0f}" stroke-opacity=".55"/>')
    b.append('</g>')
    # nodos e hipervinculos sobre el globo
    puntos = [(196, 146), (280, 168), (214, 240), (292, 236), (250, 116)]
    for (x, y) in puntos:
        b.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{c2}" filter="url(#glow8)"/>')
    b.append(f'<g stroke="{c2}" stroke-width="1.8" stroke-opacity=".8" fill="none" '
             f'stroke-dasharray="5 4">'
             f'<path d="M196 146 L280 168 L292 236 M214 240 L280 168 M250 116 L196 146"/></g>')
    # etiqueta http
    b.append(f'<rect x="140" y="308" width="192" height="30" rx="15" fill="#0d1024" '
             f'stroke="{c1}" stroke-width="1.8" filter="url(#soft8)"/>')
    b.append(f'<text x="236" y="328" text-anchor="middle" fill="{c1}" '
             f'font-family="monospace" font-size="12">http://info.cern.ch</text>')
    # candado abierto = software libre
    b.append(f'<g filter="url(#soft8)">'
             f'<rect x="414" y="180" width="104" height="84" rx="12" fill="#0d1024" '
             f'stroke="{c2}" stroke-width="2.6"/>'
             f'<path d="M436 180 v-22 a30 30 0 0 1 60 0" fill="none" stroke="{c2}" '
             f'stroke-width="2.6" stroke-linecap="round" transform="rotate(-24 436 180)"/></g>')
    b.append(f'<circle cx="466" cy="214" r="9" fill="none" stroke="{c1}" stroke-width="2.4"/>')
    b.append(f'<path d="M466 223 v16" stroke="{c1}" stroke-width="2.4" stroke-linecap="round"/>')
    b.append(f'<text x="466" y="288" text-anchor="middle" fill="{c2}" fill-opacity=".9" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11" font-weight="bold">'
             f'CODIGO ABIERTO</text>')
    b.append(f'<text x="466" y="306" text-anchor="middle" fill="{c1}" fill-opacity=".6" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="10">LINUX &#183; 1991</text>')
    b.append(f'<text x="546" y="64" text-anchor="end" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="12">'
             f'&lt;html&gt; &#183; 1989</text>')
    return _wrap(uid, c1, c2, "".join(b), "EL MUNDO SE CONECTA")


# ------------------------------------------------------ 9. Agil, nube y DevOps
def escena_9():
    uid, c1, c2 = "9", "#FF2D95", "#C084FC"
    b = []
    # infinito DevOps
    b.append(f'<path d="M200 200 C200 150 250 150 280 185 C310 220 340 250 400 250 '
             f'C450 250 460 200 460 200 C460 150 410 150 380 185 '
             f'C350 220 320 250 260 250 C210 250 200 200 200 200 Z" '
             f'fill="none" stroke="url(#g9)" stroke-width="3.4" filter="url(#glow9)"/>')
    b.append(f'<circle cx="228" cy="176" r="6" fill="{c1}"/><circle cx="432" cy="224" r="6" fill="{c2}"/>')
    b.append(f'<text x="238" y="150" text-anchor="middle" fill="{c1}" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11.5" font-weight="bold">DEV</text>')
    b.append(f'<text x="424" y="284" text-anchor="middle" fill="{c2}" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11.5" font-weight="bold">OPS</text>')
    # tablero kanban a la izquierda
    b.append(f'<g filter="url(#soft9)"><rect x="42" y="104" width="128" height="192" rx="9" '
             f'fill="#0d1024" stroke="{c1}" stroke-width="2" stroke-opacity=".8"/></g>')
    for c in range(3):
        b.append(f'<path d="M{42+(c+1)*32} 104 V296" stroke="{c1}" stroke-opacity=".22" stroke-width="1.2"/>')
    tarjetas = [(0, 0), (0, 1), (1, 0), (1, 2), (2, 1), (3, 0), (3, 1), (3, 2)]
    for (c, r) in tarjetas:
        b.append(f'<rect x="{48+c*32}" y="{116+r*30}" width="20" height="20" rx="4" fill="{c1}" '
                 f'fill-opacity="{0.3+c*0.18:.2f}"/>')
    b.append(f'<text x="106" y="318" text-anchor="middle" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="10.5">SPRINT / KANBAN</text>')
    # nube a la derecha
    b.append(f'<g filter="url(#soft9)"><path d="M512 168 a30 30 0 0 1 56 -14 a26 26 0 0 1 22 40 '
             f'h-84 a24 24 0 0 1 6 -26 z" fill="#0d1024" stroke="{c2}" stroke-width="2.4"/></g>')
    for i in range(3):
        b.append(f'<path d="M{524+i*22} 196 V222" stroke="{c2}" stroke-width="2" '
                 f'stroke-opacity=".7" stroke-linecap="round" stroke-dasharray="4 4"/>')
        b.append(f'<rect x="{516+i*22}" y="222" width="17" height="13" rx="3" fill="#0d1024" '
                 f'stroke="{c2}" stroke-width="1.6" stroke-opacity=".8"/>')
    b.append(f'<text x="552" y="266" text-anchor="middle" fill="{c2}" fill-opacity=".85" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="10.5">NUBE / CI-CD</text>')
    b.append(f'<text x="320" y="80" text-anchor="middle" fill="{c1}" fill-opacity=".85" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="12.5" letter-spacing="1.5">'
             f'MANIFIESTO AGIL &#183; 2001</text>')
    return _wrap(uid, c1, c2, "".join(b), "ENTREGA CONTINUA DE VALOR")


# --------------------------------------------------------- 10. IA y agentes
def escena_10():
    uid, c1, c2 = "10", "#C77DFF", "#00F5D4"
    b = []
    import math
    # nucleo neuronal
    cx, cy = 300, 190
    capas = [(-118, 4), (-46, 5), (26, 5), (98, 3)]
    coords = []
    for (dx, n) in capas:
        col = []
        for i in range(n):
            y = cy - (n - 1) * 21 + i * 42
            col.append((cx + dx, y))
        coords.append(col)
    b.append(f'<g stroke="{c1}" stroke-width="1.3" stroke-opacity=".35">')
    for a in range(len(coords) - 1):
        for (x1, y1) in coords[a]:
            for (x2, y2) in coords[a + 1]:
                b.append(f'<path d="M{x1} {y1} L{x2} {y2}"/>')
    b.append('</g>')
    for li, col in enumerate(coords):
        for (x, y) in col:
            cc = c2 if li in (0, 3) else c1
            b.append(f'<circle cx="{x}" cy="{y}" r="8.5" fill="#0d1024" stroke="{cc}" '
                     f'stroke-width="2.4" filter="url(#soft10)"/>')
            b.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{cc}" fill-opacity=".9"/>')
    # prompt de entrada
    b.append(f'<rect x="36" y="168" width="116" height="44" rx="10" fill="#0d1024" '
             f'stroke="{c2}" stroke-width="2" filter="url(#soft10)"/>')
    b.append(f'<text x="94" y="195" text-anchor="middle" fill="{c2}" '
             f'font-family="monospace" font-size="12">&gt; prompt</text>')
    b.append(f'<path d="M154 190 H172" stroke="{c2}" stroke-width="2.4" stroke-linecap="round"/>')
    # salida de codigo
    b.append(f'<rect x="426" y="128" width="176" height="126" rx="10" fill="#0d1024" '
             f'stroke="{c1}" stroke-width="2.2" filter="url(#soft10)"/>')
    for i in range(5):
        b.append(f'<rect x="442" y="{146+i*21}" width="{136-i*20}" height="7" rx="3.5" '
                 f'fill="{c1}" fill-opacity="{0.85-i*0.12:.2f}"/>')
    b.append(f'<path d="M406 190 H422" stroke="{c1}" stroke-width="2.4" stroke-linecap="round"/>')
    # agentes orbitando
    for (ax, ay) in ((196, 92), (300, 68), (404, 92)):
        b.append(f'<g filter="url(#glow10)"><rect x="{ax-15}" y="{ay-15}" width="30" height="30" '
                 f'rx="8" fill="#0d1024" stroke="{c2}" stroke-width="2"/>'
                 f'<circle cx="{ax-5}" cy="{ay-3}" r="2.6" fill="{c2}"/>'
                 f'<circle cx="{ax+5}" cy="{ay-3}" r="2.6" fill="{c2}"/>'
                 f'<path d="M{ax-6} {ay+7} h12" stroke="{c2}" stroke-width="2" stroke-linecap="round"/></g>')
    b.append(f'<text x="300" y="42" text-anchor="middle" fill="{c2}" fill-opacity=".85" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11.5" letter-spacing="1.5">'
             f'AGENTES AUTONOMOS</text>')
    # humano en el bucle
    b.append(f'<g filter="url(#soft10)"><circle cx="300" cy="304" r="15" fill="#0d1024" '
             f'stroke="{c1}" stroke-width="2.2"/>'
             f'<circle cx="300" cy="299" r="4.6" fill="{c1}" fill-opacity=".85"/>'
             f'<path d="M292 313 a10 8 0 0 1 16 0" fill="none" stroke="{c1}" stroke-width="2"/></g>')
    b.append(f'<path d="M300 268 V286" stroke="{c1}" stroke-width="2" stroke-dasharray="4 4" '
             f'stroke-opacity=".7"/>')
    b.append(f'<text x="300" y="340" text-anchor="middle" fill="{c1}" fill-opacity=".8" '
             f'font-family="Verdana,DejaVu Sans,sans-serif" font-size="10.5">'
             f'CRITERIO HUMANO = RESPONSABILIDAD</text>')
    return _wrap(uid, c1, c2, "".join(b), "")


ESCENAS = {
    1: escena_1, 2: escena_2, 3: escena_3, 4: escena_4, 5: escena_5,
    6: escena_6, 7: escena_7, 8: escena_8, 9: escena_9, 10: escena_10,
}


def svg(n):
    return ESCENAS[n]()


if __name__ == "__main__":
    import os
    os.makedirs("assets", exist_ok=True)
    for n in ESCENAS:
        with open(f"assets/escena_{n}.svg", "w", encoding="utf-8") as f:
            f.write(svg(n))
    print("OK ->", len(ESCENAS), "escenas generadas")
