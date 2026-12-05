# EcueStudio · web (especialistas optimizando procesos y creando sistemas desde cero)

## Cómo diseñar aquí
Diseña como un **diseñador UI senior de una agencia premiada** (nivel Awwwards / Apple / Linear):
- Cada pantalla tiene una sola idea y un punto focal claro. Mucho aire, jerarquía evidente.
- Tipografía con carácter: **Bricolage Grotesque** (títulos, un solo estilo, sin cursivas de adorno) + **Inter** (texto). Tono profesional y con carácter.
- Estética **cinematográfica y oscura**: fondo verde tinta (#0B1612), marfil (#EEF0E8) y acento verde lima (#C6F36B); nada de dorado, luz y profundidad. Nada de violeta "de IA".
- El 3D (Three.js) cuenta la historia del negocio: **caos (papel, WhatsApp, Excel) → orden → automatización (engranajes) → conexión (red)**. Nunca 3D decorativo sin significado.
- Animación con intención: la cámara avanza con el scroll (GSAP ScrollTrigger + Lenis). Hover en todo lo que se pulsa (elevar, brillo, flecha que se mueve). Curvas ease-out, nunca lineales.
- Rendimiento: 60 fps; en móvil menos objetos y sin bloom; con "reducir movimiento", sin scroll suave ni deriva.
- Accesible: contraste 4.5:1 en texto, foco visible, textos reales en HTML (el 3D nunca lleva texto que no esté también en la página).

## Reglas de contenido
- Sección «Un sistema real»: capturas reales de la herramienta de pedidos tienda→obrador (motor de `productos/pedidos-internos/`, datos de demo en castellano «Horno de Ejemplo» (config generada aparte, sin tocar las demos)). Nunca usar capturas con nombres de negocios reales visitados (Casanovas, Sanmartí…).
- Feedback 1-12-2026: titular en un solo estilo, sin cápsula arriba, sin dorado; mantener los papeles volando del hero.
- Mensaje principal: **Especialistas optimizando procesos** (y creando sistemas desde cero). No presentarse como "software a medida para pymes" (hay demasiados).
- **Castellano como idioma principal, nada en catalán**, también nombres de ejemplo y capturas. Desde 05-12-2026 toda la web está también en **inglés (`en/`) y francés (`fr/`)**: portada, las 7 páginas de soluciones y el aviso legal, con selector ES·EN·FR en todas las páginas (ver «Idiomas» en Técnico). No poner «trabajamos en toda España» ni nada parecido (ni «Based in Spain»): la web es multilingüe (decisión de Paula, 05-12-2026). No mencionar el formato de las reuniones (ni videollamada ni presencial).
- Copia en castellano, clara, sin palabras huecas ("innovador", "soluciones integrales", "potenciar"...).
- No inventar clientes, testimonios ni cifras de resultados. Los ejemplos son "ejemplos de lo que construimos".
- La marca es **EcueStudio** (dominio ecuestudio.com). Logo: propuesta A «Punto» (desde 05-12-2026): «e» gruesa marfil con corte recto y punto lima + «EcueStudio» de un color con el punto de la i lima (`logo/`; originales en `13-ecuestudio-captacion/logo-propuestas/a-punto/`).
- SEO: las páginas de soluciones salen de `generador/paginas.py` (no tocar sus `index.html` a mano, en ningún idioma). El titular de la portada es «Especialistas optimizando procesos» (exactamente así, decidido por Paula); las palabras de búsqueda (CRM a medida, aplicación de pedidos, control de stock…) van en las páginas de soluciones, la sección #soluciones, el título y la descripción.

## Técnico
- Página estática: `index.html` + `vendor/` (three, gsap, lenis descargados). Se ve con servidor local:
  `python3 -m http.server 8765` → http://127.0.0.1:8765
- Revisar siempre con capturas a 1440x900 y 390x844 antes de dar algo por terminado.
- `version-2.html` es la versión anterior (kit de la skill Taste), por si se quiere volver.

## Idiomas (desde 05-12-2026)
- El castellano es la fuente. Nada de `en/` ni `fr/` (ni las páginas de soluciones o el aviso legal en ningún idioma) se toca a mano: todo sale de los generadores.
- Después de cualquier cambio, regenerar siempre los tres, en este orden:
  `python3 generador/paginas.py && python3 generador/legales.py && python3 generador/idiomas.py`
- `generador/paginas.py`: páginas de soluciones en castellano (textos en `PAGES`) + inglés y francés (textos en `generador/paginas_i18n.py`: `PAGES_TR`, textos comunes de cabecera y pie en `UI`, direcciones traducidas en `SLUGS`). También escribe `sitemap.xml` (las 3 portadas y las 21 páginas de soluciones, con sus alternativas hreflang) y `robots.txt`. Si cambias un texto en castellano, cambia su traducción en `paginas_i18n.py`.
- `generador/legales.py`: aviso legal en `aviso-legal/`, `en/legal-notice/` y `fr/mentions-legales/` (noindex; la traducción dice que vale la versión en castellano). Cabecera y pie salen de `paginas.py`.
- `generador/idiomas.py`: portada `en/index.html` y `fr/index.html` a partir de `index.html` con la tabla de traducciones `T`; si un texto en castellano cambia, se para y dice cuál. Cambia los enlaces a soluciones y aviso legal por los del mismo idioma y las capturas por las de `img/en/` e `img/fr/`.
- Direcciones: `/optimizacion-de-procesos/` = `/en/process-optimisation/` = `/fr/optimisation-des-processus/`, etc. (tabla `SLUGS`). Cada página lleva canonical propio, hreflang a sus dos equivalentes y x-default al castellano, y el selector ES·EN·FR (`.lang`) enlaza a la página equivalente con `aria-current` en la actual.
- Francés: espacio antes de ? ! : ; (los generadores ponen espacios que no se cortan) y apóstrofo ’. Inglés británico.
- Capturas traducidas (`img/en/`, `img/fr/`, mismas medidas que las de `img/`): `python3 generador/capturas/capturas.py` (con el servidor de 8765 en marcha y `en/` `fr/` ya generados). Monta en una carpeta temporal la herramienta de pedidos (motor de `productos/pedidos-internos/`, sin tocarlo) con los datos de `generador/capturas/demo-es/` traducidos y fotografía obrador, dirección y tienda; los cuatro ejemplos son los paneles de #ejemplos de `en/` y `fr/`. Textos de la app en `capturas/i18n-en.js` e `i18n-fr.js`; si falta alguno, el programa lo dice.
