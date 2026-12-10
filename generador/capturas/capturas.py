# Capturas traducidas (inglés y francés) para la web: img/en/ e img/fr/.
#   - sistema-obrador/direccion/tienda.jpg: la herramienta de pedidos real (motor de productos/pedidos-internos/)
#     con los datos de demo «Horno de Ejemplo» (demo-es/), traducida en una copia temporal.
#   - ejemplo-turnos/averias/stock/encargos.jpg: los paneles de #ejemplos de en/index.html y fr/index.html.
# No toca pedidos-internos (construir.py --datos/--sortida escribe en una carpeta temporal) ni las demos de clientes.
# Uso (desde la carpeta de la web, con `python3 -m http.server 8765` en marcha y en/ fr/ ya generados):
#   python3 generador/capturas/capturas.py
# Necesita Google Chrome y Node con puppeteer-core (rutas abajo). Textos de la app: i18n-en.js / i18n-fr.js;
# nombres de productos, tiendas…: tabla M de aquí. La fecha de las capturas se fija (martes 1-12-2026 22:23)
# para que los números salgan iguales que en las capturas en castellano.
import json, os, re, shutil, subprocess, sys, tempfile, time
AQUI = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(AQUI))
MOTOR = os.path.join(os.path.dirname(WEB), "pedidos-internos", "_motor", "construir.py")
NODE_DIR = os.path.expanduser("~/.local/node/bin")
PUPPETEER = os.path.join(os.path.dirname(os.path.dirname(WEB)), "13-ecuestudio-captacion", "tiktok", "v2", "node_modules", "puppeteer-core", "lib", "esm", "puppeteer", "puppeteer-core.js")
TMP = os.path.join(tempfile.gettempdir(), "ecuestudio-capturas")

M = {  # es -> (en, fr)
 "Horno de Ejemplo": ("Example Bakery", "Boulangerie Exemple"),
 "Panadería y pastelería de prueba": ("Demo bakery and cake shop", "Boulangerie-pâtisserie de démonstration"),
 "Tienda": ("Shop", "Boutique"), "Tiendas": ("Shops", "Boutiques"), "Obrador": ("Production", "Atelier"),
 "Dirección": ("Management", "Direction"), "Encargos": ("Pre-orders", "Commandes clients"),
 "Mañana · 6:30": ("Morning · 6:30", "Matin · 6 h 30"), "Mediodía · 12:00": ("Midday · 12:00", "Midi · 12 h"),
 "Tienda Centro": ("Centre Shop", "Boutique Centre"), "Tienda Plaza Mayor": ("Market Square Shop", "Boutique Grand-Place"),
 "Tienda Estación": ("Station Shop", "Boutique Gare"), "Obrador central": ("Central bakehouse", "Atelier central"),
 "C. Mayor, 12": ("12 High Street", "12, rue Principale"), "Pl. Mayor, 3": ("3 Market Square", "3, Grand-Place"),
 "Av. de la Estación, 45": ("45 Station Road", "45, avenue de la Gare"), "Pol. Ind. Norte, nave 4": ("Unit 4, North Industrial Estate", "ZI Nord, bâtiment 4"),
 "L-S 7-14 y 17-20:30 · D 8-14": ("Mon-Sat 7-14 and 17-20:30 · Sun 8-14", "Lun-sam 7 h-14 h et 17 h-20 h 30 · dim 8 h-14 h"),
 "L-S 7-14": ("Mon-Sat 7-14", "Lun-sam 7 h-14 h"), "L-D 6:30-20": ("Mon-Sun 6:30-20", "Lun-dim 6 h 30-20 h"),
 "Pan": ("Bread", "Pain"), "Bollería": ("Pastries", "Viennoiserie"), "Cocas": ("Flatbreads", "Fougasses"), "Pastelería": ("Cakes", "Pâtisserie"),
 "Barra de cuarto": ("Small baguette", "Baguette"), "Barra de medio": ("Large baguette", "Pain parisien"),
 "Pan de payés 1 kg": ("Country loaf 1 kg", "Pain de campagne 1 kg"), "Pan integral": ("Wholemeal loaf", "Pain complet"),
 "Pan de centeno": ("Rye bread", "Pain de seigle"), "Pan de molde": ("Sandwich loaf", "Pain de mie"), "Chapata": ("Ciabatta", "Ciabatta"),
 "Panecillo": ("Bread roll", "Petit pain"), "Cruasán de mantequilla": ("Butter croissant", "Croissant au beurre"),
 "Napolitana de chocolate": ("Pain au chocolat", "Pain au chocolat"), "Caracola de pasas": ("Pain aux raisins", "Pain aux raisins"),
 "Ensaimada": ("Ensaimada", "Ensaïmada"), "Magdalena": ("Muffin", "Madeleine"),
 "Coca de recapte": ("Roast vegetable flatbread", "Fougasse aux légumes"), "Coca de chicharrones": ("Crackling flatbread", "Fougasse aux grattons"),
 "Coca de vidrio": ("Sugar flatbread", "Fougasse au sucre"), "Lionesa de crema": ("Cream puff", "Chou à la crème"),
 "Brazo de gitano": ("Swiss roll", "Gâteau roulé"), "Roscón": ("Ring cake", "Couronne briochée"), "Tarta de queso": ("Cheesecake", "Cheesecake"),
 "Tarta de chocolate": ("Chocolate cake", "Gâteau au chocolat"), "Tarta de nata y fresas": ("Strawberries and cream cake", "Fraisier"),
 "Sara": ("Almond cake", "Gâteau aux amandes"),
 "6 raciones": ("6 servings", "6 parts"), "8 raciones": ("8 servings", "8 parts"), "10 raciones": ("10 servings", "10 parts"), "12 raciones": ("12 servings", "12 parts"),
 "Bien cocido": ("Well baked", "Bien cuit"), "Poco cocido": ("Lightly baked", "Peu cuit"), "Cortado en rebanadas": ("Sliced", "Tranché"),
 "Ha llegado aplastado": ("Arrived squashed", "Arrivé écrasé"), "Faltaba una bandeja": ("One tray missing", "Il manquait un plateau"),
 "Ha llegado tarde": ("Arrived late", "Arrivé en retard"),
 "u.": ("pcs", "pcs"), "caja": ("box", "caisse"), "bandeja": ("tray", "plateau"),
}
SKIP = {'id', 'codi', 'color', 'colors', 'logo', 'icona', 'tipus', 'canal', 'seccio', 'unitat', 'unitats', 'sector', 'idiomaDefecte', 'horaLimit'}
def tr(o, i, key=None):
    if isinstance(o, dict): return {k: (v if k in SKIP and not isinstance(v, dict) or k == 'colors' else tr(v, i, k)) for k, v in o.items()}
    if isinstance(o, list): return [tr(v, i, key) for v in o]
    if isinstance(o, str) and o in M: return M[o][i]
    return o


def tr(o, i, key=None):
    if isinstance(o, dict): return {k: (v if k in SKIP and not isinstance(v, dict) or k == 'colors' else tr(v, i, k)) for k, v in o.items()}
    if isinstance(o, list): return [tr(v, i, key) for v in o]
    if isinstance(o, str) and o in M: return M[o][i]
    return o

def sub(path, a, b, n=1):
    s = open(path, encoding="utf-8").read()
    assert s.count(a) == n, (path, a[:60])
    open(path, "w", encoding="utf-8").write(s.replace(a, b))

def preparar():
    shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
    es = os.path.join(TMP, "app-es")
    subprocess.run([sys.executable, MOTOR, "--datos", os.path.join(AQUI, "demo-es"), "--sortida", es], check=True)
    # Copia con ganchos para inglés y francés (solo en esta carpeta temporal)
    xx = os.path.join(TMP, "app-xx"); shutil.copytree(es, xx)
    sub(os.path.join(xx, "js/i18n.js"), "idioma = (p === 'ca' || p === 'es')", "idioma = (window.FORCE_LANG) || ((p === 'ca' || p === 'es')")
    sub(os.path.join(xx, "js/i18n.js"), "(defecte === 'es' ? 'es' : 'ca');", "(defecte === 'es' ? 'es' : 'ca'));")
    sub(os.path.join(xx, "js/i18n.js"), "    if (s === undefined) s = TEXTOS.ca[clau];",
        "    if (s === undefined && (idioma === 'en' || idioma === 'fr')) { (window.__miss = window.__miss || new Set()).add(clau); s = '⟦' + clau + '⟧'; }\n    if (s === undefined) s = TEXTOS.ca[clau];")
    sub(os.path.join(xx, "js/util.js"), "I18N.idioma === 'es' ? 'es-ES' : 'ca-ES'", "({es:'es-ES',en:'en-GB',fr:'fr-FR'})[I18N.idioma] || 'ca-ES'")
    sub(os.path.join(xx, "js/util.js"), "+ ' %'; }", "+ (I18N.idioma === 'en' ? '%' : ' %'); }")
    L = "({es:%s,en:%s,fr:%s})[I18N.idioma] || %s"
    d = os.path.join(xx, "js/dades.js")
    sub(d, "I18N.idioma === 'es' ? 'No queda' : 'No en queda'", L % ("'No queda'", "'None left'", "'Plus en stock'", "'No en queda'"))
    sub(d, "I18N.idioma === 'es' ? ['Si puede ser, temprano', 'Gracias!', 'Mañana tenemos más gente'] : ['Si pot ser, d’hora', 'Gràcies!', 'Demà tenim més gent']",
        L % ("['Si puede ser, temprano', 'Gracias!', 'Mañana tenemos más gente']", "['Early if possible', 'Thanks!', 'Busy day tomorrow']", "['Tôt si possible', 'Merci !', 'Demain, il y aura du monde']", "['Si pot ser, d’hora', 'Gràcies!', 'Demà tenim més gent']"))
    sub(d, "I18N.idioma === 'es' ? 'Entre semana' : 'Entre setmana'", L % ("'Entre semana'", "'Weekdays'", "'En semaine'", "'Entre setmana'"))
    sub(d, "I18N.idioma === 'es' ? 'Fin de semana' : 'Cap de setmana'", L % ("'Fin de semana'", "'Weekend'", "'Week-end'", "'Cap de setmana'"))
    ih = os.path.join(xx, "index.html"); s = open(ih, encoding="utf-8").read()
    s = re.sub(r'(<script src="js/i18n.js[^"]*"></script>)', r'\1\n<script src="i18n-extra.js"></script>', s, count=1)
    open(ih, "w", encoding="utf-8").write(s)
    cfg = json.load(open(os.path.join(AQUI, "demo-es", "config.json"), encoding="utf-8"))
    for lang, i in (("en", 0), ("fr", 1)):
        dd = os.path.join(TMP, "app-" + lang); shutil.copytree(xx, dd)
        c = tr(cfg, i)  # mismo id → mismos datos de demo
        c["unitats"] = {k: {kk: M.get(vv, (vv, vv))[i] for kk, vv in v.items()} for k, v in cfg["unitats"].items()}
        open(os.path.join(dd, "config.js"), "w", encoding="utf-8").write("window.CONFIG = " + json.dumps(c, ensure_ascii=False) + ";\n")
        svg = open(os.path.join(AQUI, "demo-es", "logo.svg"), encoding="utf-8").read().replace("Horno de Ejemplo", M["Horno de Ejemplo"][i])
        if lang == "fr": svg = svg.replace('font-size="31"', 'font-size="28"')
        open(os.path.join(dd, "logo.svg"), "w", encoding="utf-8").write(svg)
        open(os.path.join(dd, "i18n-extra.js"), "w", encoding="utf-8").write(f"window.FORCE_LANG = '{lang}';\n" + open(os.path.join(AQUI, f"i18n-{lang}.js"), encoding="utf-8").read())
        sub(os.path.join(dd, "index.html"), "Horno de Ejemplo", M["Horno de Ejemplo"][i])

if __name__ == "__main__":
    preparar()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", "8811", "--bind", "127.0.0.1"], cwd=TMP, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(1)
        env = dict(os.environ, PATH=NODE_DIR + os.pathsep + os.environ.get("PATH", ""), PUPPETEER=PUPPETEER, OUT=TMP)
        subprocess.run(["node", os.path.join(AQUI, "capturas.mjs")], check=True, env=env)
    finally:
        srv.terminate()
    for lang in ("en", "fr"):
        os.makedirs(os.path.join(WEB, "img", lang), exist_ok=True)
        for n in ("obrador", "direccio", "tienda"):
            subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", os.path.join(TMP, f"{lang}-{n}.png"), "--out", os.path.join(WEB, "img", lang, "sistema-%s.jpg" % ("direccion" if n == "direccio" else n))], check=True, stdout=subprocess.DEVNULL)
        for n in ("turnos", "averias", "stock", "encargos"):
            subprocess.run(["sips", "-z", "1204", "1292", "-s", "format", "jpeg", "-s", "formatOptions", "82", os.path.join(TMP, f"{lang}-ejemplo-{n}.png"), "--out", os.path.join(WEB, "img", lang, f"ejemplo-{n}.jpg")], check=True, stdout=subprocess.DEVNULL)
    print("ok: capturas en img/en/ e img/fr/ (revísalas antes de publicar)")
