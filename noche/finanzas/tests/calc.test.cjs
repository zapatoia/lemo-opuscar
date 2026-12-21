// Pruebas de las calculadoras: node tests/calc.test.js (requiere playwright)
const { chromium } = require('playwright');
const path = require('path');
const FILE = 'file://' + path.resolve(__dirname, '../dist/guia-finanzas-espana-2027.html');
let fails = 0, n = 0;
const near = (a, b, tol, msg) => { n++; if (Math.abs(a - b) > tol) { fails++; console.log(`FALLO ${msg}: ${a} ≠ ${b} (±${tol})`); } };
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await p.goto(FILE);
  const r = await p.evaluate(() => {
    const T = window.GUIA_test, o = {};
    // IRPF: ejemplos calculados de forma independiente en la investigación (2026, soltero, sin hijos)
    o.irpf = {};
    for (const c of ['madrid', 'cataluna', 'andalucia', 'valenciana', 'galicia']) o.irpf[c] = [17094, 25000, 40000].map(x => T.irpfTrabajo({ bruto: x, ccaa: c }).cuota);
    o.base25 = T.irpfTrabajo({ bruto: 25000, ccaa: 'madrid' }).base;
    o.hijos = T.irpfTrabajo({ bruto: 40000, ccaa: 'andalucia', hijos: 2, hijosMenores3: 1, reparto: 0.5 }).minimo;
    // Escala del ahorro: 10.000 € de ganancia = 6.000×19 % + 4.000×21 %
    o.ahorro = T.escala(10000, window.GUIA_DATA.irpf.ahorro);
    // Hipoteca: 150.000 € al 3 % a 25 años = 711,32 €/mes (fórmula francesa)
    o.cuota = T.cuotaFrancesa(150000, 3, 300);
    o.cuota0 = T.cuotaFrancesa(120000, 0, 240);
    // Deudas: la avalancha nunca paga más intereses que la bola de nieve
    const ds = [{ nombre: 'A', saldo: 4500, tae: 22, cuota: 90 }, { nombre: 'B', saldo: 9000, tae: 7.5, cuota: 220 }, { nombre: 'C', saldo: 800, tae: 12, cuota: 40 }];
    o.av = T.simDeudas(ds, 100, 'avalancha'); o.bn = T.simDeudas(ds, 100, 'bola');
    const ds2 = [{ nombre: 'A', saldo: 4500, tae: 22, cuota: 90 }, { nombre: 'C', saldo: 2000, tae: 5, cuota: 20 }];
    o.av2 = T.simDeudas(ds2, 300, 'avalancha'); o.bn2 = T.simDeudas(ds2, 300, 'bola');
    // Revolving del capítulo 7: 3.000 € al 24 % TAE pagando 60 €/mes
    o.rev = T.simDeudas([{ nombre: 'R', saldo: 3000, tae: 24, cuota: 60 }], 0, 'avalancha');
    o.reducc = [10000, 14852, 16000, 18000, 19747.5, 25000].map(x => T.interp(window.GUIA_DATA.irpf.reduccion_trabajo_puntos, x));
    // Todas las calculadoras pintan resultados
    o.vacias = Array.from(document.querySelectorAll('.calc')).filter(c => !c.querySelector('.outputs').textContent.trim()).map(c => c.id);
    return o;
  });
  const exp = { madrid: [0, 3298.37, 7204.32], cataluna: [0, 3531.38, 7936.25], andalucia: [0, 3482.75, 7704.25], valenciana: [0, 3426.22, 7648.1], galicia: [0, 3418.28, 7625.76] };
  for (const c in exp) exp[c].forEach((v, i) => near(r.irpf[c][i], v, 0.05, `IRPF ${c} ${[17094, 25000, 40000][i]}`));
  near(r.base25, 21375, 0.01, 'base liquidable 25.000 €');
  near(r.hijos, 5550 + (2400 + 2700 + 2800) / 2, 0.01, 'mínimo con 2 hijos a medias');
  near(r.ahorro, 6000 * 0.19 + 4000 * 0.21, 0.01, 'escala del ahorro');
  near(r.cuota, 711.32, 0.01, 'cuota hipoteca');
  near(r.cuota0, 500, 0.001, 'cuota a interés 0');
  n++; if (r.av.intereses > r.bn.intereses + 0.01) { fails++; console.log('FALLO avalancha paga más que bola de nieve'); }
  n++; if (r.av2.pagadas[0] !== 'A' || r.bn2.pagadas[0] !== 'C') { fails++; console.log('FALLO orden de pago', r.av2.pagadas, r.bn2.pagadas); }
  console.log(`revolving 3.000 € al 24 % con 60 €/mes: ${r.rev.mes} meses, intereses ${r.rev.intereses.toFixed(2)} €`);
  [7302, 7302, 7302 - 1.75 * 1148, 2364.34 - 1.14 * (18000 - 17673.52), 0, 0].forEach((v, i) => near(r.reducc[i], v, 0.01, `reducción trabajo ${i}`));
  n++; if (r.vacias.length) { fails++; console.log('FALLO calculadoras vacías', r.vacias); }
  n++; if (errs.length) { fails++; console.log('FALLO errores en consola', errs); }
  console.log(`${n - fails}/${n} pruebas correctas`);
  await b.close(); process.exit(fails ? 1 : 0);
})();
