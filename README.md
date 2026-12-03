# EcueStudio · web (versión 3, 30-11-2026)

Hecha siguiendo el TikTok de los 8 pasos (referencia de estilo: web cinematográfica 3D tipo "Vela Armon"):
1. Referencia: el vídeo 2 (vuelo de cámara continuo, capítulos a pantalla completa, textos gigantes).
2. `CLAUDE.md` con instrucciones de diseñador UI senior.
3. Librerías en vez de código a pelo: Three.js (3D), GSAP + ScrollTrigger (animación con scroll), Lenis (scroll suave), en `vendor/`.
4. Degradados propios: cielo 3D que cambia de color por capítulo + brillos en las secciones.
5. Animaciones y hover: titular que entra palabra a palabra, tarjetas con foco de luz que sigue al ratón, botones que se rellenan, marquesina de sectores.
6. 3D: papeles/pósits/WhatsApp/Excel en caos → pared ordenada → engranajes metálicos → red conectada.
7. Dos fuentes de Google: Bricolage Grotesque (títulos) + Inter (texto). Paleta verde tinta, marfil y verde lima.
8. Revisado con capturas a 1440x900 y 390x844.

`version-2.html` = versión anterior (kit Taste + efecto caos→orden).

## Logo
Carpeta `logo/` (nuevo desde 1-12-2026): una «e» de un solo trazo continuo (el proceso sin pasos de más) que acaba en un punto (el resultado) + «EcueStudio» en Bricolage Grotesque. Versiones horizontal y vertical (oscuro/claro), símbolo e icono, en SVG con letras en trazos. Muestra: `logo/index.html`.

## Para revisar con Nil antes de publicar
- [ ] Mensaje: «Especialistas optimizando procesos» + «Sistemas desde cero». ¿Se entiende en 5 segundos?
- [ ] Logo (la «e» de un trazo con punto) y nombre EcueStudio.
- [ ] Textos de servicios, método (Diagnóstico → Propuesta cerrada → Implantación) y compromisos: ¿podemos cumplir todo? (presupuesto cerrado, el sistema es vuestro, interlocutor único, RGPD).
- [ ] Ejemplos (carnicería, restaurantes, servicio técnico, pastelería): ¿añadir/quitar alguno?
- [ ] Preguntas frecuentes.
- [ ] Datos que faltan: teléfono, email, envío real del formulario, datos legales (aviso legal, privacidad, cookies).
- [ ] Después: comprar dominio (ecuestudio.com / .es) y conectarlo.

## Enlace público (para enseñarla)
https://ecuestudio.com/ (dominio propio, CNAME) · antes https://paulasanchezmunoz5.github.io/ecuestudio/ · repo público `paulasanchezmunoz5/ecuestudio` (GitHub Pages, rama `main`).
Para actualizarla: `git add -A && git commit -m "..." && git push` desde esta carpeta; en 1-2 minutos se ve el cambio.

## Cómo verla en local
`cd "productos/web-ecuestudio" && python3 -m http.server 8765` → http://127.0.0.1:8765 (con doble clic no funciona).

## Falta
- [ ] Comprar el dominio cuando la web esté terminada (nombre decidido: EcueStudio).
- [ ] Teléfono y envío real del formulario (ahora mailto a hola@ecuestudio.com, buzón en Zoho Mail).
- [ ] Revisar promesas ("primera reunión sin coste", "precio cerrado").
- [x] El kit de la v2 queda fuera del repositorio (`.gitignore`).

## SEO (desde 1-12-2026)
- 7 páginas, una por cada cosa que busca la gente en Google: `optimizacion-de-procesos/`, `crm-a-medida/`, `aplicacion-de-pedidos/`, `control-de-stock/`, `gestion-de-turnos/`, `partes-de-trabajo/`, `digitalizar-procesos/`.
- Se generan con `python3 generador/paginas.py` (textos dentro del archivo). No editar los `index.html` de esas carpetas a mano: se sobrescriben.
- Portada: título y descripción con palabras de búsqueda, sección «Sistemas que creamos a medida» con enlaces, datos estructurados (JSON-LD), `sitemap.xml` y `robots.txt`.
- **Al comprar el dominio:** cambiar `BASE` en `generador/paginas.py` y la dirección en `index.html` (canonical, og:url, og:image, JSON-LD), ejecutar el generador, dar de alta la web en Google Search Console y enviar el `sitemap.xml`.
