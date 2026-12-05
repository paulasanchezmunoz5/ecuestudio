// Lo llama capturas.py. Fotografía la app de pedidos traducida (puerto 8811) y los paneles de ejemplos de en/ y fr/ (puerto 8765).
const { default: puppeteer } = await import(process.env.PUPPETEER);
const OUT = process.env.OUT;
const T0 = new Date(2026, 11, 1, 22, 23, 10).getTime(); // misma hora que las capturas en castellano
const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', args: ['--hide-scrollbars'] });
let falta = false;
async function app(lang, q, w, h, dpr, file) {
  const p = await b.newPage();
  await p.evaluateOnNewDocument(T0 => {
    const R = Date, start = R.now();
    class D extends R { constructor(...a) { if (a.length) super(...a); else super(T0 + (R.now() - start)); } static now() { return T0 + (R.now() - start); } }
    window.Date = D;
  }, T0);
  await p.setViewport({ width: w, height: h, deviceScaleFactor: dpr, isMobile: w < 500, hasTouch: w < 500 });
  await p.goto(`http://127.0.0.1:8811/app-${lang}/index.html?nocapa=1&${q}`, { waitUntil: 'networkidle0' });
  await p.addStyleTag({ content: '.idioma{display:none!important}' });
  await new Promise(r => setTimeout(r, 1500));
  await p.screenshot({ path: `${OUT}/${lang}-${file}.png` });
  const miss = await p.evaluate(() => [...(window.__miss || [])]);
  if (miss.length) { falta = true; console.log(`Faltan textos (${lang}, ${file}) en i18n-${lang}.js:`, miss.join(', ')); }
  await p.close();
}
async function paneles(lang) {
  const p = await b.newPage();
  await p.setViewport({ width: 1440, height: 1000, deviceScaleFactor: 2 });
  await p.goto(`http://127.0.0.1:8765/${lang}/?yo=1`, { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 4000));
  const names = ['turnos', 'averias', 'stock', 'encargos'];
  for (let i = 1; i <= 4; i++) {
    await p.evaluate(i => { document.getElementById('t' + i).click(); document.getElementById('p' + i).scrollIntoView({ block: 'center' }); document.querySelectorAll('.rv').forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; }); }, i);
    await new Promise(r => setTimeout(r, 2500));
    await (await p.$(`#p${i} .mk`)).screenshot({ path: `${OUT}/${lang}-ejemplo-${names[i - 1]}.png` });
  }
  await p.close();
}
for (const lang of ['en', 'fr']) {
  await app(lang, 'rol=obrador', 1440, 900, 5 / 3, 'obrador');
  await app(lang, 'rol=direccio', 1440, 900, 5 / 3, 'direccio');
  await app(lang, 'rol=botiga&punt=01', 390, 844, 647 / 390, 'tienda');
  await paneles(lang);
}
await b.close();
if (falta) process.exit(1);
