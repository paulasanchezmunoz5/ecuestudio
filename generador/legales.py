"""Páginas legales de ecuestudio.com: aviso legal, privacidad y cookies.

1. Rellena DATOS con los datos reales del titular (quien factura: hoy, Nil como autónomo).
2. python3 generador/legales.py
   - Si falta algún dato: solo genera una vista previa en /tmp para revisar (no toca la web).
   - Si están todos: crea aviso-legal/, privacidad/ y cookies/, enlaza el pie de todas las páginas
     y la casilla del formulario, y añade las URLs al sitemap. Después: git add/commit/push.
"""
import html, os, re, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://ecuestudio.com/"
ACTUALIZADO = "3 de diciembre de 2026"

DATOS = {
    "titular": "Global Properties Ecue SL",   # igual que en las webs de afiliados (decisión de Paula, 03-12-2026)
    "nif": "B22899124",                       # CIF
    "domicilio": "",    # opcional: dirección completa (la LSSI la pide; en afiliados tampoco está todavía)
    "email": "info@ecuestudio.com",
}

def e(s): return html.escape(s, quote=True)
D = {k: e(v) if v else f'<mark>[{k.upper()}]</mark>' for k, v in DATOS.items()}
COMPLETO = bool(DATOS['titular'] and DATOS['nif'])
DOM_LI = f"<li><b>Domicilio:</b> {D['domicilio']}</li>" if DATOS['domicilio'] else ''
DOM_TXT = f", {D['domicilio']}" if DATOS['domicilio'] else ''

PAGES = [
dict(slug="aviso-legal", title="Aviso legal · EcueStudio", h1="Aviso legal", body=f"""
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
dict(slug="privacidad", title="Política de privacidad · EcueStudio", h1="Política de privacidad", body=f"""
<p>Te explicamos de forma sencilla qué datos recogemos, para qué y qué derechos tienes, según el Reglamento General de Protección de Datos (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).</p>
<h2>Responsable</h2>
<p>{D['titular']} (EcueStudio), CIF {D['nif']}{DOM_TXT}. Email: <a href="mailto:{DATOS['email']}">{D['email']}</a>.</p>
<h2>Qué datos recogemos</h2>
<p>Solo los que nos das en el formulario de contacto: nombre, empresa, cargo (opcional), teléfono, email y lo que nos cuentas sobre vuestra empresa y vuestros procesos. También guardamos la fecha en que aceptas esta política. Si nos escribes por email, los datos de ese mensaje.</p>
<h2>Para qué los usamos</h2>
<ul>
<li>Responder a tu solicitud, llamarte para concertar la reunión y prepararla.</li>
<li>Si después nos contratáis, gestionar la relación con vuestra empresa.</li>
</ul>
<p>No te enviaremos publicidad por email ni por WhatsApp sin tu permiso, y no tomamos decisiones automatizadas sobre ti.</p>
<h2>Por qué podemos usarlos (base legal)</h2>
<p>Tu consentimiento, que das al marcar la casilla del formulario, y la aplicación de medidas precontractuales que nos pides (art. 6.1.a y 6.1.b del RGPD). Puedes retirar el consentimiento cuando quieras.</p>
<h2>Cuánto tiempo los guardamos</h2>
<p>Mientras tratemos tu solicitud y, si no llegamos a trabajar juntos, como máximo 12 meses. Si sois clientes, durante la relación y los plazos que exige la ley (por ejemplo, los fiscales).</p>
<h2>Con quién los compartimos</h2>
<p>No vendemos ni cedemos tus datos. Para funcionar usamos estos proveedores, que solo los tratan por cuenta nuestra:</p>
<ul>
<li><b>Google</b> (Google Workspace / Hojas de cálculo de Google): donde se guardan las solicitudes del formulario.</li>
<li><b>Zoho</b> (correo electrónico): donde recibimos los avisos y los emails.</li>
<li><b>GitHub</b> (alojamiento de la web): registra datos técnicos de la visita, como la dirección IP, por seguridad.</li>
</ul>
<p>Algunos de estos proveedores pueden tratar datos fuera del Espacio Económico Europeo (por ejemplo, en Estados Unidos). Lo hacen con las garantías del RGPD: el Marco de Privacidad de Datos UE-EE. UU. o las cláusulas contractuales tipo de la Comisión Europea.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir ver tus datos, corregirlos, borrarlos, limitar su uso, oponerte o llevártelos, escribiendo a <a href="mailto:{DATOS['email']}">{D['email']}</a>. Si crees que no los tratamos bien, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener">aepd.es</a>).</p>
"""),
dict(slug="cookies", title="Política de cookies · EcueStudio", h1="Política de cookies", body=f"""
<h2>Esta web no usa cookies</h2>
<p>ecuestudio.com no instala cookies propias ni de terceros: no usamos herramientas de analítica, publicidad ni seguimiento. Por eso no te mostramos ningún aviso de cookies.</p>
<h2>Servicios externos que carga la web</h2>
<ul>
<li><b>Google Fonts</b> (tipografías): tu navegador las descarga de los servidores de Google, que reciben tu dirección IP para poder enviarlas. No instala cookies.</li>
<li><b>Google Apps Script</b>: solo cuando envías el formulario, para guardar tu solicitud (más detalles en la <a href="../privacidad/">política de privacidad</a>).</li>
</ul>
<h2>Si algún día cambia</h2>
<p>Si en el futuro añadimos cookies que no sean imprescindibles (por ejemplo, de analítica), te pediremos permiso antes de instalarlas y actualizaremos esta página.</p>
"""),
]

CSS = """.legal{max-width:760px;margin:0 auto;padding:clamp(120px,14vw,170px) 24px 90px}
.legal h1{font:600 clamp(36px,6vw,58px)/1.05 "Bricolage Grotesque",system-ui,sans-serif;letter-spacing:-.02em;margin:0 0 10px}
.legal .upd{color:#8f9a92;margin:0 0 40px;font-size:14px}
.legal h2{font:600 22px/1.25 "Bricolage Grotesque",system-ui,sans-serif;margin:42px 0 12px}
.legal p,.legal li{color:#c9cfc6;line-height:1.7;font-size:16.5px}
.legal ul{padding-left:20px}.legal li{margin:6px 0}
.legal a{color:#C6F36B}
.legal mark{background:#C6F36B;color:#0B1612;padding:0 4px;border-radius:3px}"""

def page(p):
    url = BASE + p["slug"] + "/"
    head = open(os.path.join(ROOT, "crm-a-medida", "index.html"), encoding="utf-8").read()
    nav = re.search(r'<a class="skip".*?</header>', head, re.S).group(0)
    foot = re.search(r'<footer class="foot">.*?</footer>', head, re.S).group(0)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p["title"])}</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b1612">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/paginas.css">
<style>{CSS}</style>
</head>
<body>
{nav}
<main id="main" class="legal">
<h1>{e(p["h1"])}</h1>
<p class="upd">Última actualización: {ACTUALIZADO}</p>
{p["body"].strip()}
</main>
{foot}
</body>
</html>
'''

LINKS_OLD = "Aviso legal · Privacidad · Cookies"
def links(prefix): return (f'<a href="{prefix}aviso-legal/">Aviso legal</a> · <a href="{prefix}privacidad/">Privacidad</a> · '
                           f'<a href="{prefix}cookies/">Cookies</a>')

if not COMPLETO:
    out = os.path.join(tempfile.gettempdir(), "ecuestudio-legales")
    for p in PAGES:
        d = os.path.join(out, p["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(p))
    faltan = [k for k in ('titular', 'nif') if not DATOS[k]]
    print("VISTA PREVIA (no se ha tocado la web). Faltan:", ", ".join(faltan), "→", out)
    sys.exit(0)

for p in PAGES:
    d = os.path.join(ROOT, p["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(p))

# pie con enlaces: portada, generador de soluciones y páginas ya generadas
f = os.path.join(ROOT, "index.html"); s = open(f, encoding="utf-8").read()
s = s.replace(LINKS_OLD, links(""))
s = s.replace('<span>Acepto que EcueStudio use estos datos solo para responder a mi solicitud.</span>',
              '<span>Acepto que EcueStudio use estos datos solo para responder a mi solicitud, según la <a href="privacidad/" target="_blank">política de privacidad</a>.</span>')
open(f, "w", encoding="utf-8").write(s)
g = os.path.join(ROOT, "generador", "paginas.py"); s = open(g, encoding="utf-8").read()
if LINKS_OLD in s:
    s = s.replace(LINKS_OLD, '<a href="{prefix}aviso-legal/">Aviso legal</a> · <a href="{prefix}privacidad/">Privacidad</a> · <a href="{prefix}cookies/">Cookies</a>')
    open(g, "w", encoding="utf-8").write(s)
os.system(f'cd "{ROOT}" && python3 generador/paginas.py')
for p in PAGES:  # regenerar con el pie ya enlazado
    open(os.path.join(ROOT, p["slug"], "index.html"), "w", encoding="utf-8").write(page(p))
print("ok: páginas legales creadas y enlazadas")
