// Aviso de visitas a Telegram (canal «EcueStudio · Visitas», vía el cartero de Cloudflare).
// Sin cookies ni datos personales: página, de dónde viene y si es móvil u ordenador. Con ?yo=1 este navegador deja de avisar; ?yo=0 lo reactiva.
(function () {
  var URL_AVISOS = 'https://avisos.mideshumidificador.es/';
  function leer(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  if (/[?&]yo=1/.test(location.search)) try { localStorage.setItem('ecue-yo', '1'); } catch (e) {}
  if (/[?&]yo=0/.test(location.search)) try { localStorage.removeItem('ecue-yo'); } catch (e) {}
  var activo = navigator.sendBeacon && !navigator.webdriver && leer('ecue-yo') !== '1' && /ecuestudio\.com$/.test(location.hostname);
  var aparato = /Mobi|Android|iPhone/i.test(navigator.userAgent) ? 'm' : 'o';
  function avisa(d) {
    if (!activo) return;
    d.p = location.pathname; d.d = aparato;
    try { navigator.sendBeacon(URL_AVISOS, JSON.stringify(d)); } catch (e) {}
  }
  window.ecueAviso = avisa;
  var deFuera = '';
  try { deFuera = document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, '') : ''; } catch (e) {}
  if (deFuera !== location.hostname.replace(/^www\./, '')) avisa({ t: 'v', r: deFuera });
})();
