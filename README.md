# Evolución de la Ingeniería de Software — Línea de tiempo interactiva

Línea de tiempo digital sobre los hitos de la Ingeniería de Software, de 1945 a 2026, con transiciones al desplazar y diez ilustraciones vectoriales originales.

**Ver en vivo:** https://neiber170205-rgb.github.io/linea-tiempo-ingenieria-software/

---

## Sobre este trabajo

| | |
|---|---|
| **Estudiante** | Neiber Danilo Araque |
| **Programa** | Ingeniería de Software |
| **Institución** | Fundación de Estudios Superiores Comfanorte — FESC |
| **Módulo** | Introducción a la Ingeniería de Software |
| **Unidad** | Unidad 1 — Evolución |
| **Actividad** | Actividad 1.2 — Línea de tiempo digital |
| **Docente** | Wilder Julián Arias Hernández |
| **Fecha** | Agosto de 2026 |

## Los diez hitos

| # | Periodo | Hito |
|---|---|---|
| 01 | 1945-1955 | El software nace atado al hardware |
| 02 | 1952-1959 | La abstracción: compiladores y lenguajes de alto nivel |
| 03 | 1960-1968 | La crisis del software |
| 04 | 1968-1969 | Nace la Ingeniería de Software (conferencias de la OTAN) |
| 05 | 1969-1975 | Proceso, rigor y la primera red |
| 06 | 1975-1985 | La computadora personal democratiza el software |
| 07 | 1986-1997 | La disciplina madura: riesgo, objetos y calidad medible |
| 08 | 1989-2000 | La Web y el software libre conectan el mundo |
| 09 | 2001-2015 | Ágil, nube y DevOps: del proyecto al flujo continuo |
| 10 | 2016-2026 | Inteligencia artificial, agentes y responsabilidad |

## Contenido del repositorio

```
├── index.html                  Línea de tiempo interactiva (archivo único, sin dependencias)
├── pdf/                        Documento de entrega en PDF (14 páginas, A4 horizontal)
├── docs/                       Guiones de los videos y dossier de referencias
└── src/                        Código Python que genera el HTML y el PDF
```

## Detalles técnicos

- **HTML autocontenido.** Un solo archivo, sin dependencias externas, sin CDN y sin librerías. Se abre sin conexión a internet.
- **Ilustraciones SVG originales.** Las diez escenas se generan por código en `src/scenes.py`. No se usó ninguna imagen de terceros, así que no hay restricciones de licencia.
- **Animaciones con `IntersectionObserver`** y transiciones CSS, con red de seguridad para el contenido que ya está en pantalla al cargar.
- **Barra de progreso** ligada al scroll y **espina dorsal** de la línea de tiempo que se ilumina a medida que avanzas.
- **Responsivo**, con un diseño distinto para móvil (columna única) y escritorio (tarjetas alternadas).
- **Respeta `prefers-reduced-motion`**: si el usuario tiene reducidas las animaciones en su sistema, el contenido se muestra sin transiciones.
- **PDF generado con Chromium** desde una hoja de estilos de impresión propia, así que conserva exactamente el mismo diseño.

## Regenerar los archivos

```bash
pip install playwright qrcode
playwright install chromium

cd src
python build_web.py    # genera index.html
python build_pdf.py    # genera el PDF
```

Todo el contenido (textos, fechas, colores, datos del autor y URL pública) está centralizado en `src/data.py`.

## Verificación de datos

Todas las fechas y cifras fueron contrastadas contra fuentes primarias: el informe original de la OTAN de 1968, el archivo del CERN, la NASA, el IEEE, el NIST, el SEI de Carnegie Mellon, el Smithsonian y el Computer History Museum. El detalle completo, incluidas las advertencias sobre cifras que circulan sin fuente confiable, está en `docs/Referencias_para_estudiar.md`.

---

*Trabajo académico. Las marcas e instituciones mencionadas pertenecen a sus respectivos titulares.*
