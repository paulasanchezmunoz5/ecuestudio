"""Aviso legal de ecuestudio.com (solo el aviso legal de la LSSI: Paula no quiere privacidad ni cookies, 03-12-2026).

1. Rellena DATOS con los datos del titular.
2. python3 generador/paginas.py && python3 generador/legales.py && python3 generador/idiomas.py
   - Si falta algún dato: solo genera una vista previa en /tmp para revisar (no toca la web).
   - Si están todos: crea aviso-legal/ (castellano), en/legal-notice/ y fr/mentions-legales/.
     Cabecera, selector de idioma y pie salen de generador/paginas.py (mismos que en las soluciones).
   El aviso legal no va en el sitemap (noindex). La versión en castellano es la que vale (lo dice la traducción).
"""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paginas import nav, footer, hreflang_links, assets, e, BASE
from paginas_i18n import LANGS, slug as slug_of, path as path_of, frtypo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACTUALIZADO = {"es": "3 de diciembre de 2026", "en": "3 December 2026", "fr": "3 décembre 2026"}

DATOS = {
    "titular": "Global Properties Ecue SL",   # igual que en las webs de afiliados (decisión de Paula, 03-12-2026)
    "nif": "B22899124",                       # CIF
    "domicilio": "",    # opcional: dirección completa (la LSSI la pide; en afiliados tampoco está todavía)
    "email": "info@ecuestudio.com",
}

D = {k: e(v) if v else f'<mark>[{k.upper()}]</mark>' for k, v in DATOS.items()}
COMPLETO = bool(DATOS['titular'] and DATOS['nif'])
DOM_LI = f"<li><b>Domicilio:</b> {D['domicilio']}</li>" if DATOS['domicilio'] else ''
DOM_TXT = f", {D['domicilio']}" if DATOS['domicilio'] else ''

PAGES = {
"es": dict(title="Aviso legal · EcueStudio", h1="Aviso legal", upd="Última actualización", body=f"""
<h2>Quién está detrás de esta web</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI), estos son los datos del titular de <b>ecuestudio.com</b>:</p>
<ul>
<li><b>Titular:</b> {D['titular']}</li>
<li><b>CIF:</b> {D['nif']}</li>
{DOM_LI}
<li><b>Email:</b> <a href="mailto:{DATOS['email']}">{D['email']}</a></li>
<li><b>Nombre comercial:</b> EcueStudio</li>
</ul>
<h2>Para qué sirve esta web</h2>
<p>Explicar los servicios de EcueStudio (optimización de procesos y creación de sistemas a medida para empresas) y permitir que las empresas interesadas pidan una reunión.</p>
<h2>Condiciones de uso</h2>
<p>Al navegar por la web aceptas usarla de forma lícita y sin dañarla ni impedir su funcionamiento. Los ejemplos que aparecen son ejemplos de lo que construimos, con datos inventados: no son clientes reales.</p>
<h2>Propiedad intelectual</h2>
<p>Los textos, el diseño, el logotipo y las imágenes propias de la web pertenecen a su titular. No se pueden copiar ni reutilizar sin permiso. SAP y el resto de marcas citadas pertenecen a sus propietarios y se mencionan solo para explicar con qué programas nos podemos conectar.</p>
<h2>Responsabilidad</h2>
<p>Intentamos que la información de la web sea correcta y esté al día, pero puede contener errores o cambiar sin aviso. Los precios y condiciones de cada proyecto son siempre los de la propuesta firmada.</p>
<h2>Ley aplicable</h2>
<p>Esta web se rige por la ley española.</p>
"""),
"en": dict(title="Legal notice · EcueStudio", h1="Legal notice", upd="Last updated", body=f"""
<p><i>This is a translation provided for information only. In case of any discrepancy, the <a href="/aviso-legal/" hreflang="es" lang="es">Spanish version</a> prevails.</i></p>
<h2>Who is behind this website</h2>
<p>In accordance with article 10 of Spanish Law 34/2002 on information society services and electronic commerce (LSSI), these are the details of the owner of <b>ecuestudio.com</b>:</p>
<ul>
<li><b>Owner:</b> {D['titular']}</li>
<li><b>Tax ID (CIF):</b> {D['nif']}</li>
{DOM_LI.replace('Domicilio', 'Registered address')}
<li><b>Email:</b> <a href="mailto:{DATOS['email']}">{D['email']}</a></li>
<li><b>Trading name:</b> EcueStudio</li>
</ul>
<h2>What this website is for</h2>
<p>To explain EcueStudio’s services (process optimisation and custom systems for businesses) and to let interested businesses request a meeting.</p>
<h2>Terms of use</h2>
<p>By browsing this website you agree to use it lawfully and not to damage it or prevent it from working. The examples shown are examples of what we build, with made-up data: they are not real clients.</p>
<h2>Intellectual property</h2>
<p>The texts, design, logo and original images on this website belong to its owner. They may not be copied or reused without permission. SAP and all other brands mentioned belong to their owners and are mentioned only to explain which software we can connect to.</p>
<h2>Liability</h2>
<p>We try to keep the information on this website accurate and up to date, but it may contain errors or change without notice. The prices and terms of each project are always those of the signed proposal.</p>
<h2>Applicable law</h2>
<p>This website is governed by Spanish law.</p>
"""),
"fr": dict(title="Mentions légales · EcueStudio", h1="Mentions légales", upd="Dernière mise à jour", body=f"""
<p><i>Ceci est une traduction fournie à titre informatif. En cas de divergence, la <a href="/aviso-legal/" hreflang="es" lang="es">version espagnole</a> fait foi.</i></p>
<h2>Qui est derrière ce site</h2>
<p>Conformément à l’article 10 de la loi espagnole 34/2002 sur les services de la société de l’information et le commerce électronique (LSSI), voici les informations sur le titulaire de <b>ecuestudio.com</b> :</p>
<ul>
<li><b>Titulaire :</b> {D['titular']}</li>
<li><b>Numéro d’identification fiscale (CIF) :</b> {D['nif']}</li>
{DOM_LI.replace('Domicilio:', 'Siège social :')}
<li><b>E-mail :</b> <a href="mailto:{DATOS['email']}">{D['email']}</a></li>
<li><b>Nom commercial :</b> EcueStudio</li>
</ul>
<h2>À quoi sert ce site</h2>
<p>Présenter les services d’EcueStudio (optimisation des processus et création de systèmes sur mesure pour les entreprises) et permettre aux entreprises intéressées de demander un rendez-vous.</p>
<h2>Conditions d’utilisation</h2>
<p>En naviguant sur ce site, vous acceptez de l’utiliser de manière licite, sans l’endommager ni empêcher son fonctionnement. Les exemples présentés sont des exemples de ce que nous créons, avec des données inventées : ce ne sont pas de vrais clients.</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, le design, le logo et les images propres au site appartiennent à son titulaire. Ils ne peuvent pas être copiés ni réutilisés sans autorisation. SAP et les autres marques citées appartiennent à leurs propriétaires et ne sont mentionnées que pour expliquer à quels logiciels nous pouvons nous connecter.</p>
<h2>Responsabilité</h2>
<p>Nous faisons en sorte que les informations du site soient exactes et à jour, mais elles peuvent contenir des erreurs ou changer sans préavis. Les prix et conditions de chaque projet sont toujours ceux de la proposition signée.</p>
<h2>Droit applicable</h2>
<p>Ce site est régi par le droit espagnol.</p>
"""),
}

CSS = """.legal{max-width:760px;margin:0 auto;padding:clamp(120px,14vw,170px) 24px 90px}
.legal h1{font:600 clamp(36px,6vw,58px)/1.05 "Bricolage Grotesque",system-ui,sans-serif;letter-spacing:-.02em;margin:0 0 10px}
.legal .upd{color:#8f9a92;margin:0 0 40px;font-size:14px}
.legal h2{font:600 22px/1.25 "Bricolage Grotesque",system-ui,sans-serif;margin:42px 0 12px}
.legal p,.legal li{color:#c9cfc6;line-height:1.7;font-size:16.5px}
.legal ul{padding-left:20px}.legal li{margin:6px 0}
.legal a{color:#C6F36B}
.legal mark{background:#C6F36B;color:#0B1612;padding:0 4px;border-radius:3px}"""

def page(lang):
    p, key, A = PAGES[lang], "aviso-legal", assets(lang)
    url = BASE + path_of(key, lang)[1:]
    body = p["body"].strip()
    sep = "\u00a0:" if lang == "fr" else ":"
    if lang == "fr":  # tipografía francesa solo en el texto, no en las etiquetas
        import re
        body = re.sub(r">([^<]+)<", lambda m: ">" + frtypo(m.group(1)) + "<", body)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p["title"])}</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{url}">
{hreflang_links(key)}
<meta name="theme-color" content="#0b1612">
<link rel="icon" href="{A}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{A}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}css/paginas.css">
<style>{CSS}</style>
</head>
<body>
{nav(lang, key)}
<main id="main" class="legal">
<h1>{e(p["h1"])}</h1>
<p class="upd">{p["upd"]}{sep} {ACTUALIZADO[lang]}</p>
{body}
</main>
{footer(lang)}
<script src="{A}avisos.js" defer></script>
</body>
</html>
'''

def dest(root, lang):
    return os.path.join(root, *([] if lang == "es" else [lang]), slug_of("aviso-legal", lang))

if not COMPLETO:
    out = os.path.join(tempfile.gettempdir(), "ecuestudio-legales")
    for lang in LANGS:
        d = dest(out, lang); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(lang))
    faltan = [k for k in ('titular', 'nif') if not DATOS[k]]
    print("VISTA PREVIA (no se ha tocado la web). Faltan:", ", ".join(faltan), "→", out)
    sys.exit(0)

for lang in LANGS:
    d = dest(ROOT, lang); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(lang))
print("ok: aviso legal en", ", ".join(LANGS))
