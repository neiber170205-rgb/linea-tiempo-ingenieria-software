# -*- coding: utf-8 -*-
"""Contenido de la linea de tiempo. Todos los datos duros estan verificados
contra fuentes primarias (ver referencias.md)."""

AUTOR = {
    "nombre": "Neiber Danilo Araque",
    "programa": "Ingeniería de Software",
    "institucion": "Fundación de Estudios Superiores Comfanorte — FESC",
    "modulo": "Introducción a la Ingeniería de Software",
    "unidad": "Unidad 1 — Evolución",
    "actividad": "Actividad 1.2 — Línea de tiempo digital",
    "docente": "Wilder Julián Arias Hernández",
    "fecha": "Agosto de 2026",
}

# URL publica de GitHub Pages. Cambiala y vuelve a generar el PDF.
URL_PUBLICA = "https://neiber170205.github.io/linea-tiempo-ingenieria-software/"

HITOS = [
    {
        "n": 1,
        "años": "1945 — 1955",
        "titulo": "El software nace atado al hardware",
        "gancho": "No existían los programas. Existían los cables.",
        "color": "#FF9E2C",
        "color2": "#FF5E3A",
        "contexto": (
            "En las primeras máquinas el software no era un producto: era una propiedad física "
            "de la máquina. Programar el ENIAC significaba reconfigurar a mano cables e "
            "interruptores, y un cambio de programa podía tomar días de trabajo."
        ),
        "puntos": [
            "El 14 de febrero de 1946 se presenta públicamente el ENIAC en la Universidad de "
            "Pensilvania: cerca de 18.000 válvulas de vacío, 30 toneladas y 150 kW de consumo.",
            "Un cálculo balístico que a mano tomaba 12 horas bajaba a 30 segundos; pero preparar "
            "la máquina para ese cálculo tomaba días.",
            "Las seis primeras programadoras —Kathleen McNulty, Jean Jennings, Betty Snyder, "
            "Marlyn Wescoff, Frances Bilas y Ruth Lichterman— trabajaron sin lenguajes, sin "
            "manuales y sin depuradores.",
            "Todo el costo estaba en el hardware. El software no se compraba, no se vendía y no "
            "se podía mover a otra máquina: portabilidad nula.",
        ],
        "importa": (
            "Aquí nace el problema que la disciplina lleva 80 años resolviendo: cuando el "
            "conocimiento vive solo en la cabeza de quien construyó el sistema, ese sistema no "
            "se puede mantener, escalar ni heredar."
        ),
        "chips": ["18.000 válvulas", "30 toneladas", "Portabilidad: 0"],
        "fuente": "Penn Engineering · IEEE ETHW Milestone n.º 12 · Light (1999)",
    },
    {
        "n": 2,
        "años": "1952 — 1959",
        "titulo": "La abstracción: compiladores y lenguajes de alto nivel",
        "gancho": "Grace Hopper convenció al mundo de que una máquina podía traducir por nosotros.",
        "color": "#4ADE80",
        "color2": "#22D3EE",
        "contexto": (
            "Escribir en lenguaje máquina era lento, caro y propenso a errores. La idea de que un "
            "programa pudiera escribir otro programa se consideraba casi una herejía técnica: "
            "«las computadoras solo hacen aritmética»."
        ),
        "puntos": [
            "En 1952 Grace Hopper presenta «The education of a computer» en el ACM National "
            "Meeting (pp. 243-249): la idea formal del compilador.",
            "En 1957 John Backus y doce colegas de IBM publican el sistema FORTRAN, el primer "
            "lenguaje de alto nivel de uso masivo, orientado a cálculo científico.",
            "En 1959 se define COBOL para aplicaciones administrativas: saca la computación del "
            "laboratorio y la mete en la empresa, la banca y el Estado.",
            "Por primera vez un mismo programa puede correr en máquinas distintas. Nace el "
            "software como producto separable del equipo.",
        ],
        "importa": (
            "Cada capa de abstracción que usas hoy —frameworks, contenedores, incluso una IA que "
            "escribe código por ti— es descendiente directa de esta decisión: delegar en la "
            "máquina la traducción para que el humano piense en el problema."
        ),
        "chips": ["1952 compilador", "1957 FORTRAN", "1959 COBOL"],
        "fuente": "Software Preservation Group · Computer History Museum · Smithsonian NMAH",
    },
    {
        "n": 3,
        "años": "1960 — 1968",
        "titulo": "La crisis del software",
        "gancho": "Los proyectos crecieron más rápido que nuestra forma de hacerlos.",
        "color": "#FF3B5C",
        "color2": "#FF8A3D",
        "contexto": (
            "El hardware se abarataba de forma exponencial y los sistemas se volvieron enormes. "
            "Los proyectos empezaron a fallar de manera sistemática: tarde, por encima del "
            "presupuesto, llenos de errores y sin resolver lo que el usuario necesitaba."
        ),
        "puntos": [
            "Los sistemas pasaron de miles a millones de instrucciones sin que existiera ningún "
            "método reconocido para planificarlos, dividirlos ni estimarlos.",
            "Cada corrección introducía errores nuevos: mantener el software empezó a costar más "
            "que construirlo desde cero.",
            "En marzo de 1968 Dijkstra publica «Go To Statement Considered Harmful» "
            "(CACM 11(3), 147-148) y detona el movimiento de programación estructurada.",
            "El diagnóstico incómodo: el problema no era de talento técnico, era de gestión, "
            "comunicación, requisitos y método.",
        ],
        "importa": (
            "Es exactamente el mismo patrón que hoy llamamos deuda técnica. Cambió la escala y "
            "cambiaron las herramientas; la enfermedad es la misma."
        ),
        "chips": ["Retrasos", "Sobrecostos", "Mantenimiento imposible"],
        "fuente": "Naur & Randell (1969) · Dijkstra (1968) · Randell (2018)",
    },
    {
        "n": 4,
        "años": "1968 — 1969",
        "titulo": "Nace la Ingeniería de Software",
        "gancho": "El nombre se escogió a propósito, para provocar.",
        "color": "#22D3EE",
        "color2": "#6366F1",
        "contexto": (
            "La OTAN convocó a los mejores especialistas del mundo a discutir el desastre. El "
            "término «software engineering» se eligió deliberadamente como una provocación: "
            "proponer que el software se construyera con el rigor de las ingenierías "
            "establecidas, en lugar de improvisarse."
        ),
        "puntos": [
            "Del 7 al 11 de octubre de 1968, en Garmisch (Alemania), se celebra la conferencia "
            "presidida por F. L. Bauer. El informe, editado por Peter Naur y Brian Randell, se "
            "publica en enero de 1969 con 231 páginas.",
            "Del 27 al 31 de octubre de 1969, en Roma, se realiza la segunda conferencia "
            "(Buxton y Randell, 164 páginas): mucho más tensa y desencantada que la primera.",
            "Se instala la idea de ciclo de vida: análisis → diseño → construcción → pruebas → "
            "documentación → mantenimiento.",
            "La calidad, la confiabilidad y la documentación dejan de ser un extra y pasan a ser "
            "objetivos explícitos de ingeniería.",
        ],
        "importa": (
            "Tu carrera se llama como se llama por esas dos semanas. Y el debate que abrieron "
            "—¿es esto realmente ingeniería?— sigue abierto hoy."
        ),
        "chips": ["7-11 oct 1968", "231 páginas", "Garmisch"],
        "fuente": "Randell, NATO Reports (Newcastle University) · Naur & Randell (1969)",
    },
    {
        "n": 5,
        "años": "1969 — 1975",
        "titulo": "Proceso, rigor y la primera red",
        "gancho": "El código que llegó a la Luna y el que conectó cuatro computadores.",
        "color": "#A78BFA",
        "color2": "#F0ABFC",
        "contexto": (
            "En cuestión de meses la disciplina demostró de qué era capaz y qué le faltaba: un "
            "software impecable llevó humanos a la Luna, mientras la industria seguía sin saber "
            "cómo planificar un proyecto grande."
        ),
        "puntos": [
            "En julio de 1969 el software de guiado del Apollo 11, desarrollado por el equipo que "
            "lideraba Margaret Hamilton (32 años) en el MIT, prioriza tareas críticas y permite "
            "completar el alunizaje pese a una sobrecarga del computador.",
            "Hamilton dirigía formalmente la Software Engineering Division del MIT Instrumentation "
            "Laboratory y popularizó el término frente a quienes lo consideraban pretencioso.",
            "El 29 de octubre de 1969, a las 22:30, se envía el primer mensaje de ARPANET entre "
            "UCLA y SRI. Se intentaba escribir «login»; el sistema cayó tras dos letras: «lo».",
            "En 1970 Winston Royce publica «Managing the Development of Large Software Systems», "
            "origen del modelo en cascada — aunque el propio texto advierte que aplicarlo sin "
            "iteración es arriesgado.",
            "En 1975 Fred Brooks publica The Mythical Man-Month: añadir gente a un proyecto "
            "retrasado lo retrasa todavía más.",
        ],
        "importa": (
            "Dos verdades que ninguna herramienta ha derogado: la comunicación crece de forma "
            "cuadrática con el tamaño del equipo, y un proceso sin iteración se rompe."
        ),
        "chips": ["«lo» · 29 oct 1969", "Apollo 11", "Ley de Brooks"],
        "fuente": "Kleinrock (UCLA) · MIT News · Royce (1970) · Brooks (1995)",
    },
    {
        "n": 6,
        "años": "1975 — 1985",
        "titulo": "La computadora personal democratiza el software",
        "gancho": "El usuario dejó de ser ingeniero, y eso lo cambió todo.",
        "color": "#FF6B35",
        "color2": "#FFD166",
        "contexto": (
            "El microprocesador hizo posible un computador pequeño y barato. De golpe el software "
            "dejó de escribirse para especialistas en una sala refrigerada y pasó a escribirse "
            "para gente común en su casa y en su oficina."
        ),
        "puntos": [
            "En enero de 1975 el Altair 8800 aparece en portada de Popular Electronics a US$395. "
            "Su creador esperaba 200 pedidos: recibió 4.000 en tres meses.",
            "En 1977 llega el Apple II y en 1979 VisiCalc, la primera «aplicación asesina»: la "
            "gente compraba el computador para poder usar un programa concreto.",
            "El 12 de agosto de 1981 IBM anuncia el PC 5150 (US$1.565, 16 KB de RAM, Intel 8088). "
            "La placa madre se diseñó en 40 días y el prototipo estuvo en cuatro meses.",
            "El Xerox Alto ya había demostrado la interfaz gráfica: ventanas, iconos y ratón "
            "eliminan la necesidad de memorizar comandos.",
        ],
        "importa": (
            "El software se convierte en producto de consumo masivo. Aparecen la usabilidad, el "
            "soporte, el versionado y las licencias como problemas de ingeniería."
        ),
        "chips": ["US$395", "4.000 pedidos", "Nace la GUI"],
        "fuente": "Smithsonian NMAH · IBM History · Computer History Museum",
    },
    {
        "n": 7,
        "años": "1986 — 1997",
        "titulo": "La disciplina madura: riesgo, objetos y calidad medible",
        "gancho": "Dejamos de improvisar y empezamos a medir.",
        "color": "#5B9BFF",
        "color2": "#38BDF8",
        "contexto": (
            "Con el software ya instalado en el centro de bancos, fábricas y hospitales, la "
            "pregunta cambió: ya no bastaba con que funcionara, había que poder demostrar que "
            "estaba bien hecho."
        ),
        "puntos": [
            "En 1988 Barry Boehm publica el modelo en espiral (IEEE Computer 21(5), 61-72): el "
            "desarrollo se guía por análisis de riesgos, no por fases rígidas.",
            "En 1993 el Software Engineering Institute de Carnegie Mellon publica el CMM v1.1 "
            "(CMU/SEI-93-TR-024): cinco niveles de madurez para evaluar procesos.",
            "En 1994 el «Gang of Four» publica Design Patterns: catálogo de soluciones "
            "reutilizables a problemas recurrentes de diseño orientado a objetos.",
            "En diciembre de 1997 se adopta UML 1.1 como estándar del OMG: por fin un lenguaje "
            "visual común para modelar sistemas entre equipos distintos.",
        ],
        "importa": (
            "Nace la idea de que la calidad se puede definir, medir y auditar. De ahí vienen "
            "ISO/IEC 25010, las métricas y las revisiones por pares que hoy das por sentadas."
        ),
        "chips": ["Espiral 1988", "CMM niveles 1-5", "UML 1997"],
        "fuente": "Boehm (1988) · SEI/CMU · Gamma et al. (1994) · OMG",
    },
    {
        "n": 8,
        "años": "1989 — 2000",
        "titulo": "La Web y el software libre conectan el mundo",
        "gancho": "Dos decisiones lo cambiaron todo: el hipertexto y liberar el código.",
        "color": "#2DD4BF",
        "color2": "#34D399",
        "contexto": (
            "Hasta aquí el software se desarrollaba en un edificio y se distribuía en una caja. "
            "En una década pasó a construirse entre desconocidos de distintos continentes y a "
            "entregarse por una red."
        ),
        "puntos": [
            "En marzo de 1989 Tim Berners-Lee entrega en el CERN «Information Management: A "
            "Proposal». Su jefe anota en la portada: «Vague but exciting». El proyecto se "
            "llamaba provisionalmente «Mesh».",
            "El 30 de abril de 1993 el CERN pone la Web en el dominio público. Sin ese documento, "
            "la Web sería propiedad privada de alguien.",
            "El 5 de octubre de 1991 Linus Torvalds publica el kernel Linux 0.01 con 10.239 "
            "líneas de código. Hoy lo mantienen miles de desarrolladores de más de mil empresas.",
            "El 3 de febrero de 1998, en Palo Alto, Christine Peterson propone el término «open "
            "source»; ese mismo mes nace la Open Source Initiative.",
        ],
        "importa": (
            "El desarrollo deja de ser local y se vuelve colaborativo, distribuido y global. "
            "Cliente-servidor, HTML, CSS y JavaScript se vuelven el sustrato de la industria."
        ),
        "chips": ["Propuesta 1989", "Dominio público 30/04/1993", "Linux 10.239 líneas"],
        "fuente": "W3C · CERN · The Linux Foundation · Open Source Initiative",
    },
    {
        "n": 9,
        "años": "2001 — 2015",
        "titulo": "Ágil, nube y DevOps: del proyecto al flujo continuo",
        "gancho": "Diecisiete personas en una montaña de Utah reescribieron cómo trabajamos.",
        "color": "#FF2D95",
        "color2": "#C084FC",
        "contexto": (
            "La rigidez de los procesos pesados chocó con un mercado que cambiaba cada semana. "
            "La respuesta no fue una herramienta nueva, fue un cambio de valores."
        ),
        "puntos": [
            "Del 11 al 13 de febrero de 2001, en The Lodge at Snowbird (Utah), diecisiete personas "
            "firman el Manifiesto Ágil: cuatro valores y doce principios.",
            "El 7 de abril de 2005 se registra el primer commit auto-alojado de Git, creado por "
            "Linus Torvalds en unos diez días tras la ruptura con BitKeeper.",
            "En septiembre de 2011 el NIST publica SP 800-145, la definición canónica de "
            "computación en la nube: 5 características, 3 modelos de servicio y 4 de despliegue.",
            "El 25 de marzo de 2014 Lewis y Fowler definen «microservicios» con nueve "
            "características. DevOps une desarrollo y operaciones mediante CI/CD.",
        ],
        "importa": (
            "El ciclo de entrega pasa de años a minutos. La arquitectura y la cultura del equipo "
            "empiezan a pesar tanto como la calidad del código."
        ),
        "chips": ["17 firmantes", "Git · 2005", "CI/CD y nube"],
        "fuente": "agilemanifesto.org · Pro Git · NIST SP 800-145 · martinfowler.com",
    },
    {
        "n": 10,
        "años": "2016 — 2026 y más allá",
        "titulo": "Inteligencia artificial, agentes y responsabilidad",
        "gancho": "Por primera vez la máquina también escribe el código. La responsabilidad sigue siendo humana.",
        "color": "#C77DFF",
        "color2": "#00F5D4",
        "contexto": (
            "El software dejó de ser una herramienta para volverse infraestructura crítica de la "
            "sociedad. Y justo ahora aparece un colaborador nuevo que genera código, pruebas y "
            "documentación a una velocidad que ningún equipo humano alcanza."
        ),
        "puntos": [
            "El 7 de julio de 2021 se publica el artículo de Codex, el modelo detrás de GitHub "
            "Copilot, junto con HumanEval, el punto de referencia para evaluar generación de código.",
            "En febrero de 2023 un experimento controlado mide que los desarrolladores con Copilot "
            "completaron la tarea asignada un 55,8 % más rápido que el grupo de control.",
            "En febrero de 2022 el NIST publica SP 800-218 (SSDF) y formaliza DevSecOps: la "
            "seguridad se integra desde el primer commit, no al final.",
            "En abril de 2024 la métrica Software Carbon Intensity se convierte en ISO/IEC "
            "21031:2024: la huella de carbono del software ya se puede medir y exigir.",
            "En 2024 el SWEBOK v4.0 (IEEE) reorganiza la disciplina en 18 áreas de conocimiento e "
            "incorpora «Seguridad del software» como área propia.",
            "El informe DORA de 2025 concluye que la IA actúa como amplificador: multiplica las "
            "fortalezas y también las debilidades que la organización ya tenía.",
        ],
        "importa": (
            "El cuello de botella se desplaza de escribir código a decidir qué construir, "
            "verificarlo y responder por él. La ética, la seguridad y la sostenibilidad dejan de "
            "ser el último capítulo del libro y pasan a ser requisitos del sistema."
        ),
        "chips": ["+55,8 % velocidad", "ISO/IEC 21031", "SWEBOK v4 · 18 áreas"],
        "fuente": "arXiv 2107.03374 y 2302.06590 · NIST SP 800-218 · GSF · IEEE CS · DORA 2025",
    },
]

CIERRE = {
    "titulo": "La historia como brújula",
    "texto": (
        "Ochenta años de historia dejan un patrón que se repite: cada vez que la capacidad de "
        "construir superó a la capacidad de organizar, apareció una crisis; y cada crisis se "
        "resolvió inventando una nueva forma de disciplina, no una herramienta más rápida. "
        "Las válvulas se volvieron compiladores, el caos se volvió ciclo de vida, la rigidez se "
        "volvió agilidad y hoy la generación automática de código nos devuelve la misma pregunta "
        "de 1968: ¿cómo garantizamos que esto es confiable?"
    ),
    "pregunta": (
        "¿Cuál será la próxima «crisis del software» que a esta generación le tocará resolver?"
    ),
    "respuesta": (
        "Todo indica que será una crisis de verificación y de responsabilidad: sistemas que "
        "producen más código del que cualquier equipo humano alcanza a revisar, en un mundo que "
        "depende de ellos para funcionar. La respuesta, otra vez, no será escribir más rápido "
        "sino demostrar que lo escrito es correcto, seguro y sostenible."
    ),
}
