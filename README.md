# Orquesta Studio · web (versión 3, 30-11-2026)

Hecha siguiendo el TikTok de los 8 pasos (referencia de estilo: web cinematográfica 3D tipo "Vela Armon"):
1. Referencia: el vídeo 2 (vuelo de cámara continuo, capítulos a pantalla completa, textos gigantes).
2. `CLAUDE.md` con instrucciones de diseñador UI senior.
3. Librerías en vez de código a pelo: Three.js (3D), GSAP + ScrollTrigger (animación con scroll), Lenis (scroll suave), en `vendor/`.
4. Degradados propios: cielo 3D que cambia de color por capítulo + brillos en las secciones.
5. Animaciones y hover: titular que entra palabra a palabra, tarjetas con foco de luz que sigue al ratón, botones que se rellenan, marquesina de sectores.
6. 3D: papeles/pósits/WhatsApp/Excel en caos → pared ordenada → engranajes metálicos → red conectada.
7. Dos fuentes de Google: Instrument Serif (títulos, elegante) + Inter (texto). Paleta negro, marfil y dorado champán.
8. Revisado con capturas a 1440x900 y 390x844.

`version-2.html` = versión anterior (kit Taste + efecto caos→orden).

## Logo
Carpeta `logo/`: horizontal (oscuro y claro), vertical (oscuro y claro), símbolo e icono de app, en SVG (letras convertidas a trazos). Hoja de muestra: `logo/index.html` (en la web: /logo/). Colores: negro #0A0A0B, marfil #F2EFE8, dorado #C8A96A (sobre claro #9A7B3F). Fuentes: Instrument Serif + Inter.

## Para revisar con Nil antes de publicar
- [ ] Mensaje: «Especialistas en optimizar procesos» + «Sistemas desde cero». ¿Se entiende en 5 segundos?
- [ ] Logo (símbolo de tres arcos) y nombre Orquesta Studio.
- [ ] Textos de servicios, método (Diagnóstico → Propuesta cerrada → Implantación) y compromisos: ¿podemos cumplir todo? (presupuesto cerrado, el sistema es vuestro, interlocutor único, RGPD).
- [ ] Ejemplos (carnicería, restaurantes, servicio técnico, pastelería): ¿añadir/quitar alguno?
- [ ] Preguntas frecuentes.
- [ ] Datos que faltan: teléfono, email, envío real del formulario, datos legales (aviso legal, privacidad, cookies).
- [ ] Después: comprar dominio (orquestastudio.com / .es) y conectarlo.

## Enlace público (para enseñarla)
https://paulasanchezmunoz5.github.io/orquesta-studio/ · repo público `paulasanchezmunoz5/orquesta-studio` (GitHub Pages, rama `main`).
Para actualizarla: `git add -A && git commit -m "..." && git push` desde esta carpeta; en 1-2 minutos se ve el cambio.

## Cómo verla en local
`cd "productos/web-orquesta" && python3 -m http.server 8765` → http://127.0.0.1:8765 (con doble clic no funciona).

## Falta
- [ ] Comprar el dominio cuando la web esté terminada (nombre decidido: Orquesta Studio).
- [ ] Teléfono, email y envío real del formulario (ahora mailto a hola@orquestastudio.example).
- [ ] Revisar promesas ("primera reunión sin coste", "precio cerrado").
- [x] El kit de la v2 queda fuera del repositorio (`.gitignore`).
