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
- **Castellano como idioma principal, nada en catalán** (la verán empresas de toda España), también nombres de ejemplo y capturas. Desde 05-12-2026 la portada también está en **inglés (`en/`) y francés (`fr/`)**: salen de `index.html` con `python3 generador/idiomas.py` (traducciones dentro). No tocar `en/` ni `fr/` a mano: tras cambiar un texto de la portada, actualizar su traducción en `idiomas.py` y volver a ejecutarlo (si falta alguna, el programa se para y dice cuál). Las páginas de soluciones y el aviso legal siguen solo en castellano. No mencionar el formato de las reuniones (ni videollamada ni presencial).
- Copia en castellano, clara, sin palabras huecas ("innovador", "soluciones integrales", "potenciar"...).
- No inventar clientes, testimonios ni cifras de resultados. Los ejemplos son "ejemplos de lo que construimos".
- La marca es **EcueStudio** (dominio ecuestudio.com). Logo: «e» de un trazo con punto (`logo/`).
- SEO: las páginas de soluciones salen de `generador/paginas.py` (no tocar sus `index.html` a mano). El titular de la portada es «Especialistas optimizando procesos» (exactamente así, decidido por Paula); las palabras de búsqueda (CRM a medida, aplicación de pedidos, control de stock…) van en las páginas de soluciones, la sección #soluciones, el título y la descripción.

## Técnico
- Página estática: `index.html` + `vendor/` (three, gsap, lenis descargados). Se ve con servidor local:
  `python3 -m http.server 8765` → http://127.0.0.1:8765
- Revisar siempre con capturas a 1440x900 y 390x844 antes de dar algo por terminado.
- `version-2.html` es la versión anterior (kit de la skill Taste), por si se quiere volver.
