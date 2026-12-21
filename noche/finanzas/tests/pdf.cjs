// Genera dist/guia-finanzas-espana-2027.pdf a partir del HTML (sin calculadoras)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(__dirname, '../dist/guia-finanzas-espana-2027.html'));
  await p.evaluate(() => { document.querySelectorAll('details').forEach(d => d.open = true); document.documentElement.style.scrollBehavior = 'auto'; });
  await p.emulateMedia({ media: 'print', colorScheme: 'light' });
  await p.pdf({ path: path.resolve(__dirname, '../dist/guia-finanzas-espana-2027.pdf'), format: 'A4', printBackground: true,
    margin: { top: '18mm', bottom: '18mm', left: '16mm', right: '16mm' }, displayHeaderFooter: true,
    headerTemplate: '<div></div>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#777">Cuentas Claras · Guía de finanzas personales en España 2027 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' });
  await b.close(); console.log('PDF OK');
})();
