# Orquesta Studio · web (especialistas en optimización de procesos y sistemas desde cero)

## Cómo diseñar aquí
Diseña como un **diseñador UI senior de una agencia premiada** (nivel Awwwards / Apple / Linear):
- Cada pantalla tiene una sola idea y un punto focal claro. Mucho aire, jerarquía evidente.
- Tipografía con carácter: **Instrument Serif** (títulos, con una palabra en cursiva) + **Inter** (texto). Tono elegante y formal, de despacho de alto nivel.
- Estética **cinematográfica y oscura**: fondo casi negro, negro, marfil y dorado champán solo en detalles; colores apagados, luz y profundidad. Nada de violeta "de IA".
- El 3D (Three.js) cuenta la historia del negocio: **caos (papel, WhatsApp, Excel) → orden → automatización (engranajes) → conexión (red)**. Nunca 3D decorativo sin significado.
- Animación con intención: la cámara avanza con el scroll (GSAP ScrollTrigger + Lenis). Hover en todo lo que se pulsa (elevar, brillo, flecha que se mueve). Curvas ease-out, nunca lineales.
- Rendimiento: 60 fps; en móvil menos objetos y sin bloom; con "reducir movimiento", sin scroll suave ni deriva.
- Accesible: contraste 4.5:1 en texto, foco visible, textos reales en HTML (el 3D nunca lleva texto que no esté también en la página).

## Reglas de contenido
- Mensaje principal: **especialistas en optimizar procesos y en crear sistemas desde cero**. No presentarse como "software a medida para pymes" (hay demasiados).
- Copia en castellano, clara, sin palabras huecas ("innovador", "soluciones integrales", "potenciar"...).
- No inventar clientes, testimonios ni cifras de resultados. Los ejemplos son "ejemplos de lo que construimos".
- La marca es **Orquesta Studio** (dominio aún sin comprar).

## Técnico
- Página estática: `index.html` + `vendor/` (three, gsap, lenis descargados). Se ve con servidor local:
  `python3 -m http.server 8765` → http://127.0.0.1:8765
- Revisar siempre con capturas a 1440x900 y 390x844 antes de dar algo por terminado.
- `version-2.html` es la versión anterior (kit de la skill Taste), por si se quiere volver.
