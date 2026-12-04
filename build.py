#!/usr/bin/env python3
"""Genera index.html y sitemap.xml de la web del libro «Inteligencia Artificial».

  python3 build.py

Los textos están en los diccionarios y listas de abajo: edítalos y vuelve a ejecutar el script.
index.html y sitemap.xml se generan; no los edites a mano.
"""
import html
import json
import os

BASE = 'https://intelligentroboticslab.gsyc.urjc.es/book_ia_web/'
AUTHOR_URL = 'https://servicios.urjc.es/pdi/ver/francisco.rico'
LAB_URL = 'https://intelligentroboticslab.gsyc.urjc.es/'
LICENSE_URL = 'https://creativecommons.org/licenses/by-nc-nd/4.0/'
PRACTICAS_URL = 'https://github.com/Docencia-fmrico/Practicas_IA_2026_enunciados'
AIMA_URL = 'https://aima.cs.berkeley.edu/3rd-ed/'
VERSION = '0.1.0'
UPDATED = '2026-12-04'
PAGES = 426

BOOK_TITLE = 'Inteligencia Artificial'
SUBTITLE = 'Libro de texto universitario de Inteligencia Artificial'
PDF = 'pdf/inteligencia-artificial-libro.pdf'
PDF_NAME = 'inteligencia-artificial-libro.pdf'
COVER = 'img/portada.jpg'

TITLE = 'Inteligencia Artificial — Libro de texto universitario, diapositivas y prácticas'
DESCRIPTION = ('Inteligencia Artificial es un libro de texto universitario gratuito, en español, que '
               'recorre agentes, búsqueda, heurísticas, lógica, representación del conocimiento, '
               'razonamiento probabilístico, redes bayesianas, HMM, decisión y MDP, y llega a los '
               'modelos fundacionales, los LLM y los agentes modernos. Con diapositivas y prácticas.')
KEYWORDS = ('inteligencia artificial, libro inteligencia artificial, libro IA, IA en español, '
            'agentes inteligentes, búsqueda, A*, heurísticas, lógica proposicional, lógica de primer '
            'orden, grafos de conocimiento, razonamiento probabilístico, redes bayesianas, HMM, '
            'filtrado, MDP, value iteration, utilidad, modelos fundacionales, LLM, Transformers, RAG, '
            'agentes basados en LLM, world models, diapositivas, prácticas, robótica')

AUTHORS = [('Francisco Martín Rico', AUTHOR_URL), ('Esther Aguado González', 'https://servicios.urjc.es/pdi/ver/esther.aguado')]

INTRO = ('Un libro de texto para una asignatura introductoria de Inteligencia Artificial que no '
         'presenta la disciplina como una colección de algoritmos históricos, ni solo como los '
         'desarrollos más recientes, sino como los <strong>problemas fundamentales</strong> que '
         'debe resolver cualquier sistema inteligente: percibir, representar, razonar, predecir, '
         'decidir y actuar. Desde la búsqueda y la lógica hasta la probabilidad, los procesos de '
         'decisión de Markov y los <strong>modelos fundacionales</strong>, cada técnica se presenta '
         'como una forma distinta de responder a las mismas preguntas. Gratuito, en español, con '
         'diapositivas para cada tema y prácticas en Python.')

ABOUT_H = '¿De qué trata este libro?'
ABOUT = ('<p>La Inteligencia Artificial es una disciplina difícil de presentar de forma '
         'equilibrada. Sus fundamentos están en problemas clásicos de representación, búsqueda, '
         'razonamiento, planificación y toma de decisiones, pero su imagen pública actual la '
         'dominan el aprendizaje profundo, los modelos generativos y los grandes modelos de '
         'lenguaje. Entre ambos extremos hay una continuidad conceptual que se pierde cuando la '
         'materia se enseña como una sucesión de técnicas independientes.</p>'
         '<p>Este libro nace para mostrar esa continuidad. Su hilo conductor es la idea de '
         '<strong>agente</strong>: un sistema que recibe información de un entorno, mantiene una '
         'representación de él y selecciona acciones para alcanzar sus objetivos. Un mismo ejemplo, '
         'un robot móvil que se desenvuelve en una casa, reaparece a lo largo del libro para mostrar '
         'cómo distintas técnicas resuelven partes distintas del mismo problema.</p>'
         '<p>Está pensado para una asignatura de Inteligencia Artificial en estudios universitarios '
         'de informática, ingeniería o robótica. Presupone programación, algoritmos y estructuras de '
         'datos, e introduce progresivamente el formalismo matemático de cada tema. El aprendizaje '
         'automático aparece como uno de los mecanismos de un sistema inteligente, sin desarrollar '
         'los algoritmos de entrenamiento, que corresponden a una asignatura de <em>machine '
         'learning</em>.</p>')

THREAD_H = 'Un hilo conductor: el agente'
THREAD_INTRO = ('Cada bloque del libro aporta una pieza al mismo agente. Las técnicas cambian; las '
                'preguntas que responden, no.')
THREAD = [
    ('B', 'Búsqueda', 'Explorar futuros posibles: de BFS y A* a la búsqueda local, los juegos y la '
     'generación de secuencias.'),
    ('L', 'Lógica', 'Expresar explícitamente lo que se sabe del mundo y razonar con ello: lógica '
     'proposicional, primer orden y grafos de conocimiento.'),
    ('P', 'Probabilidad', 'Razonar cuando la información es incompleta: redes bayesianas, modelos '
     'temporales y filtrado.'),
    ('D', 'Decisión', 'Elegir qué hacer: utilidad esperada, procesos de decisión de Markov, value '
     'iteration y políticas.'),
    ('A', 'Aprendizaje', 'Obtener los modelos a partir de datos: redes neuronales, modelos '
     'fundacionales, LLM y world models.'),
]

CONTENTS_H = 'Contenido'
CONTENTS_INTRO = ('Once capítulos en siete bloques, pensados para una asignatura cuatrimestral. '
                  'Cada capítulo termina con lecturas complementarias y ejercicios; las soluciones '
                  'están en un apéndice.')
PARTS = [
    ('Bloque I — ¿Qué significa construir un sistema inteligente?',
     ['1. Inteligencia Artificial: sistemas que perciben, razonan y actúan']),
    ('Bloque II — Agentes inteligentes', ['2. Agentes, entornos y toma de decisiones']),
    ('Bloque III — Búsqueda', ['3. Resolver problemas mediante búsqueda',
                               '4. Búsqueda informada y heurísticas',
                               '5. Más allá de A*: optimización, restricciones y exploración']),
    ('Bloque IV — Lógica y representación del conocimiento',
     ['6. Representación del conocimiento', '7. Lógica de primer orden y grafos de conocimiento']),
    ('Bloque V — Incertidumbre', ['8. Razonamiento bajo incertidumbre',
                                  '9. Modelos probabilísticos del mundo']),
    ('Bloque VI — Decisión', ['10. Decidir qué hacer']),
    ('Bloque VII — Modelos fundacionales y agentes modernos',
     ['11. IA moderna: modelos fundacionales, agentes y límites']),
    ('Apéndices', ['A. El escenario común: CasaRobot', 'B–F. Prácticas 0 a 4 de la asignatura',
                   'G. Soluciones a los ejercicios']),
]

GALLERY_H = 'El libro por dentro'
GALLERY_INTRO = ('Cada sección se apoya en ilustraciones que explican una idea o un ejemplo '
                 'concreto. Algunas de ellas:')
GALLERY = [
    ('img/figuras/ch9-sec_1_a.webp', 'De una distribución conjunta completa, con 2ⁿ entradas, a un '
     'modelo estructurado de piezas locales.', 'Capítulo 9'),
    ('img/figuras/ch9-sec_3_a.webp', 'Condicionar solo sobre los padres: de 15 a 8 parámetros en '
     'una red bayesiana.', 'Capítulo 9'),
    ('img/figuras/ch10-sec_4_a.webp', 'Máxima utilidad esperada: la mejor acción puede salir mal y '
     'seguir siendo la mejor elección.', 'Capítulo 10'),
    ('img/figuras/ch10-sec_5_b.webp', 'Un plan es una secuencia fija; una política dice qué hacer '
     'en cada estado.', 'Capítulo 10'),
    ('img/figuras/ch11-sec_7_b.webp', 'Tool calling: el modelo propone una acción, pero otro '
     'componente la valida y la ejecuta.', 'Capítulo 11'),
    ('img/figuras/ch11-sec_14_a.webp', 'La arquitectura completa de un agente inteligente, '
     'simbólico, probabilístico o aprendido.', 'Capítulo 11'),
]

SLIDES_H = 'Diapositivas'
SLIDES_INTRO = ('Una presentación por tema, con las mismas ilustraciones del libro. Haz clic en una '
                'diapositiva para descargar su PDF.')
SLIDES = ['Presentación de la asignatura',
          'Inteligencia Artificial: sistemas que perciben, razonan y actúan',
          'Agentes, entornos y toma de decisiones',
          'Resolver problemas mediante búsqueda',
          'Búsqueda informada y heurísticas',
          'Más allá de A*: optimización, restricciones y exploración',
          'Representación del conocimiento',
          'Lógica de primer orden y grafos de conocimiento',
          'Razonamiento bajo incertidumbre',
          'Modelos probabilísticos del mundo',
          'Decidir qué hacer',
          'IA moderna: modelos fundacionales, agentes y límites']
SLIDE_PDF = 'pdf/diapositivas/ia-tema-{nn}.pdf'
SLIDE_IMG = 'img/diapositivas/ia-tema-{nn}.png'

PRACT_H = 'Prácticas'
PRACT_INTRO = ('Cinco prácticas en Python sobre un mismo escenario, <strong>CasaRobot</strong>: una '
               'casa generada con habitaciones, pasillos y objetos, en la que un robot se mueve, '
               'detecta objetos y choca contra las paredes. Cada práctica trabaja un tipo de '
               'razonamiento distinto sobre el mismo robot, y el libro dedica un apéndice a cada '
               'una. Los enunciados y el código de partida están en GitHub.')
PRACT = [
    ('0', 'Familiarización con CasaRobot', 'Aprender la API del escenario: la casa, el robot y '
     'sus sensores.', 'Preparación'),
    ('1', 'Planificación de rutas y cobertura', 'Planificar rutas y rondas de inspección con DFS, '
     'BFS, coste uniforme y A*.', 'Búsqueda'),
    ('2', 'El robot lógico', 'Planificar por inferencia lógica con un solver SAT (DPLL) propio, en '
     'lugar de con búsqueda.', 'Lógica y SAT'),
    ('3', '¿Qué habitación es esta?', 'Inferir el tipo de habitación a partir de un detector de '
     'objetos ruidoso con una red bayesiana.', 'Redes bayesianas'),
    ('4', 'Localización con HMM y decisión', 'Localizarse con un sensor ruidoso y llegar a un '
     'objetivo con value iteration, decidiendo sobre la creencia.', 'HMM y MDP'),
]
PRACT_BTN = 'Enunciados y código en GitHub'

AIMA_H = 'Lecturas complementarias'
AIMA = ('<p>Cada capítulo termina con una sección de lecturas que remite a secciones concretas de '
        '<a href="' + AIMA_URL + '" target="_blank" rel="noopener"><em>Artificial Intelligence: A '
        'Modern Approach</em></a>, de Stuart Russell y Peter Norvig, en su <strong>tercera '
        'edición</strong> (Prentice Hall, 2010). Las referencias indican qué conceptos ampliar, qué '
        'tratamiento más formal consultar y qué estudiar con más profundidad, y se clasifican en '
        'lecturas <em>indispensables</em>, <em>de ampliación</em> y <em>opcionales</em>. Los '
        'números de sección corresponden a la tercera edición: otras ediciones, incluida la cuarta, '
        'los numeran de otra forma.</p>')

FAQ_H = 'Preguntas frecuentes'
FAQ = [
    ('¿A quién va dirigido el libro?', 'A estudiantes de una asignatura introductoria de '
     'Inteligencia Artificial en grados de informática, ingeniería o robótica, y a cualquiera que '
     'quiera entender los fundamentos de la IA más allá de una tecnología concreta.'),
    ('¿Qué conocimientos previos necesito?', 'Programación, algoritmos y estructuras de datos. El '
     'formalismo matemático (lógica, probabilidad, decisión) se introduce progresivamente en cada '
     'tema.'),
    ('¿Se puede descargar el libro?', 'Sí. El PDF del libro y las diapositivas se descargan '
     'gratuitamente desde esta página y se pueden compartir bajo la licencia CC BY-NC-ND 4.0.'),
    ('¿Hay diapositivas y prácticas?', 'Sí. Hay una presentación por tema, con las ilustraciones '
     'del libro, y cinco prácticas en Python sobre el escenario CasaRobot, con enunciados, código '
     'de partida y autograder.'),
    ('¿Trata los modelos de lenguaje y la IA generativa?', 'Sí. El último capítulo cubre redes '
     'neuronales, representaciones aprendidas, modelos fundacionales, Transformers, RAG, tool '
     'calling, agentes basados en LLM y world models, y los conecta con los fundamentos del resto '
     'del libro.'),
    ('¿Es un libro de machine learning?', 'No. El aprendizaje automático aparece como uno de los '
     'mecanismos de un sistema inteligente: qué puede aprender un sistema y cómo se integra lo '
     'aprendido con el razonamiento, la búsqueda o la decisión. Los algoritmos de entrenamiento '
     'corresponden a una asignatura específica.'),
    ('¿Qué relación tiene con el libro de Russell y Norvig?', 'Es un libro independiente. Cada '
     'capítulo indica qué secciones de la tercera edición de Artificial Intelligence: A Modern '
     'Approach sirven para ampliar lo estudiado.'),
]

BIBTEX = """@book{martinrico2026ia,
  author    = {Mart{\\'{i}}n Rico, Francisco and Aguado Gonz{\\'{a}}lez, Esther},
  title     = {Inteligencia Artificial},
  subtitle  = {Libro de texto universitario de Inteligencia Artificial},
  publisher = {Intelligent Robotics Lab, Universidad Rey Juan Carlos},
  year      = {2026},
  note      = {v0.1.0},
  url       = {https://intelligentroboticslab.gsyc.urjc.es/book_ia_web/},
  license   = {CC BY-NC-ND 4.0}
}"""


def esc(s):
    return html.escape(s, quote=False)


def attr(s):
    return html.escape(s, quote=True)


def authors_html():
    out = []
    for name, url in AUTHORS:
        out.append(f'<a class="author-link" href="{url}" target="_blank" rel="noopener">{name}</a>'
                   if url else f'<span class="author-name">{name}</span>')
    return ' y '.join(out)


def page():
    graph = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'WebSite', '@id': BASE + '#website', 'url': BASE, 'name': BOOK_TITLE,
             'inLanguage': 'es'},
            {'@type': 'Book', '@id': BASE + '#book', 'name': BOOK_TITLE, 'headline': SUBTITLE,
             'url': BASE, 'image': BASE + COVER, 'description': DESCRIPTION, 'inLanguage': 'es',
             'bookFormat': 'https://schema.org/EBook', 'numberOfPages': PAGES,
             'version': VERSION, 'datePublished': '2026', 'dateModified': UPDATED,
             'isAccessibleForFree': True, 'license': LICENSE_URL,
             'encodingFormat': 'application/pdf', 'keywords': KEYWORDS,
             'author': [{'@type': 'Person', 'name': n, **({'url': u} if u else {}),
                         'affiliation': {'@type': 'Organization',
                                         'name': 'Universidad Rey Juan Carlos'}}
                        for n, u in AUTHORS],
             'publisher': {'@type': 'Organization', 'name': 'Intelligent Robotics Lab',
                           'url': LAB_URL},
             'about': [{'@type': 'Thing', 'name': n} for n in
                       ('Inteligencia artificial', 'Agentes inteligentes', 'Búsqueda',
                        'Razonamiento probabilístico', 'Procesos de decisión de Markov',
                        'Modelos fundacionales')]},
            {'@type': 'FAQPage', '@id': BASE + '#faq', 'inLanguage': 'es',
             'mainEntity': [{'@type': 'Question', 'name': q,
                             'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
        ],
    }
    meta = [('Autores', authors_html()), ('Versión', 'v' + VERSION),
            ('Editorial', 'Intelligent Robotics Lab, URJC'), ('Idioma', 'Español'),
            ('Páginas', str(PAGES)),
            ('Licencia', f'<a href="{LICENSE_URL}" target="_blank" rel="noopener">CC BY-NC-ND 4.0</a>')]
    meta_rows = '\n'.join(f'        <dt>{k}</dt>\n        <dd>{v}</dd>' for k, v in meta)
    thread = '\n'.join(
        f'      <li class="card"><span class="letter">{l}</span><strong>{esc(t)}</strong>'
        f'<p>{esc(d)}</p></li>' for l, t, d in THREAD)
    parts = '\n'.join(
        '      <div class="card">\n        <h3>' + esc(t) + '</h3>\n        <ul>\n' +
        '\n'.join(f'          <li>{esc(c)}</li>' for c in cs) + '\n        </ul>\n      </div>'
        for t, cs in PARTS)
    gallery = '\n'.join(f'''      <figure class="card figure-card">
        <a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{attr(cap)}" loading="lazy" width="960" height="640" /></a>
        <figcaption><span class="fig-chapter">{ch}</span>{esc(cap)}</figcaption>
      </figure>''' for src, cap, ch in GALLERY)
    slides = []
    for n, t in enumerate(SLIDES):
        nn = f'{n:02d}'
        pdf, img = SLIDE_PDF.format(nn=nn), SLIDE_IMG.format(nn=nn)
        label = 'Presentación' if n == 0 else f'Tema {n}'
        slides.append(f'''      <div class="slide-card">
        <a href="{pdf}" download="{os.path.basename(pdf)}">
          <img class="slide-thumbnail" src="{img}" alt="{attr(f'Primera diapositiva: {t}')}" loading="lazy" width="640" height="361" />
          <div class="slide-info">
            <span class="slide-label">{label}</span>
            <p class="slide-title">{esc(t)}</p>
            <span class="slide-dl">&#8595; Descargar PDF</span>
          </div>
        </a>
      </div>''')
    pract = '\n'.join(f'''      <li class="card practica">
        <span class="practica-num">P{n}</span>
        <div><strong>{esc(t)}</strong> <span class="tag">{esc(tag)}</span>
        <p>{esc(d)}</p></div>
      </li>''' for n, t, d, tag in PRACT)
    faq = '\n'.join(f'    <details>\n      <summary>{esc(q)}</summary>\n      <p>{esc(a)}</p>\n'
                    '    </details>' for q, a in FAQ)
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(TITLE)}</title>
  <meta name="description" content="{attr(DESCRIPTION)}" />
  <meta name="keywords" content="{attr(KEYWORDS)}" />
  <meta name="author" content="Francisco Martín Rico, Esther Aguado González" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#0b1f38" />

  <link rel="canonical" href="{BASE}" />
  <link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png" />
  <link rel="apple-touch-icon" href="img/favicon-180.png" />

  <meta property="og:type" content="book" />
  <meta property="og:site_name" content="{BOOK_TITLE}" />
  <meta property="og:locale" content="es_ES" />
  <meta property="og:title" content="{attr(TITLE)}" />
  <meta property="og:description" content="{attr(DESCRIPTION)}" />
  <meta property="og:url" content="{BASE}" />
  <meta property="og:image" content="{BASE}img/social-card.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Portada del libro Inteligencia Artificial" />
  <meta property="book:author" content="Francisco Martín Rico" />
  <meta property="book:author" content="Esther Aguado González" />
  <meta property="book:release_date" content="2026" />

  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{attr(TITLE)}" />
  <meta name="twitter:description" content="{attr(DESCRIPTION)}" />
  <meta name="twitter:image" content="{BASE}img/social-card.jpg" />

  <script type="application/ld+json">
{json.dumps(graph, ensure_ascii=False, indent=2)}
  </script>

  <link rel="stylesheet" href="styles.css" />
</head>
<body>

<header>
  <div class="header-inner">
    <div class="header-brand">
      <img src="img/logo_book.jpg" alt="" width="96" height="64" />
      <div>
        <div class="header-title">{BOOK_TITLE}</div>
        <div class="header-subtitle">Libro de texto universitario · Intelligent Robotics Lab · URJC</div>
      </div>
    </div>
    <nav class="header-nav" aria-label="Secciones">
      <a href="#contenido">Contenido</a>
      <a href="#diapositivas">Diapositivas</a>
      <a href="#practicas">Prácticas</a>
    </nav>
  </div>
</header>

<main>

  <div class="hero">
    <div class="book-cover-wrapper">
      <a class="book-cover-link" href="{PDF}" download="{PDF_NAME}">
        <img src="{COVER}" alt="Portada del libro Inteligencia Artificial" width="600" height="849" />
      </a>
      <p class="book-cover-hint">&#8595; Haz clic en la portada para descargar el PDF</p>
    </div>

    <div class="hero-info">
      <h1>{BOOK_TITLE}</h1>
      <p class="subtitle">{SUBTITLE}</p>
      <dl class="book-meta">
{meta_rows}
      </dl>
      <p class="hero-desc">{INTRO}</p>
      <div class="hero-actions">
        <a class="button" href="{PDF}" download="{PDF_NAME}">&#8595;&nbsp; Descargar el libro (PDF)</a>
        <a class="button button-secondary" href="#diapositivas">Diapositivas</a>
        <a class="button button-secondary" href="#practicas">Prácticas</a>
      </div>
    </div>
  </div>

  <section id="sobre">
    <h2>{ABOUT_H}</h2>
    {ABOUT}
  </section>

  <section id="hilo">
    <h2>{THREAD_H}</h2>
    <p class="section-intro">{esc(THREAD_INTRO)}</p>
    <ol class="method-steps">
{thread}
    </ol>
  </section>

  <section id="contenido">
    <h2>{CONTENTS_H}</h2>
    <p class="section-intro">{esc(CONTENTS_INTRO)}</p>
    <div class="parts-grid">
{parts}
    </div>
  </section>

  <section id="ilustraciones">
    <h2>{GALLERY_H}</h2>
    <p class="section-intro">{esc(GALLERY_INTRO)}</p>
    <div class="figures-grid">
{gallery}
    </div>
  </section>

  <section id="diapositivas">
    <h2>{SLIDES_H}</h2>
    <p class="section-intro">{esc(SLIDES_INTRO)}</p>
    <div class="slides-grid">
{chr(10).join(slides)}
    </div>
  </section>

  <section id="practicas">
    <h2>{PRACT_H}</h2>
    <p class="section-intro">{PRACT_INTRO}</p>
    <ul class="practicas">
{pract}
    </ul>
    <p><a class="button button-gold" href="{PRACTICAS_URL}" target="_blank" rel="noopener">{PRACT_BTN} &#8599;</a></p>
  </section>

  <section id="lecturas">
    <h2>{AIMA_H}</h2>
    {AIMA}
  </section>

  <section id="faq" class="faq">
    <h2>{FAQ_H}</h2>
{faq}
  </section>

  <section id="citar">
    <h2>Cómo citar</h2>
    <p class="section-intro">Si usas este libro en tu docencia o investigación, puedes citarlo así:</p>
    <div class="bibtex-wrapper">
      <button class="bibtex-copy" type="button" onclick="copyBibtex()">Copiar</button>
      <pre class="bibtex-block" id="bibtex-entry">{esc(BIBTEX)}</pre>
    </div>
  </section>

</main>

<footer>
  <div class="footer-inner">
    <p>&copy; 2026 {authors_html()} &mdash;
      distribuido bajo la licencia <a href="{LICENSE_URL}" target="_blank" rel="noopener">CC BY-NC-ND 4.0</a>.</p>
    <p><a href="{LAB_URL}" target="_blank" rel="noopener">Intelligent Robotics Lab</a> — Universidad Rey Juan Carlos (URJC)</p>
  </div>
</footer>

<script>
function copyBibtex() {{
  const text = document.getElementById('bibtex-entry').textContent;
  navigator.clipboard.writeText(text).then(function () {{
    const btn = document.querySelector('.bibtex-copy');
    btn.innerHTML = '&#10003; Copiado';
    btn.classList.add('copied');
    setTimeout(function () {{ btn.textContent = 'Copiar'; btn.classList.remove('copied'); }}, 2000);
  }});
}}
</script>
</body>
</html>
'''


def sitemap():
    files = [PDF] + [SLIDE_PDF.format(nn=f'{n:02d}') for n in range(len(SLIDES))]
    urls = [f'  <url>\n    <loc>{BASE}</loc>\n    <lastmod>{UPDATED}</lastmod>\n  </url>']
    urls += [f'  <url>\n    <loc>{BASE}{p}</loc>\n    <lastmod>{UPDATED}</lastmod>\n  </url>'
             for p in files]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(urls) +
            '\n</urlset>\n')


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page())
    with open(os.path.join(here, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(sitemap())
    print('index.html, sitemap.xml')
