/* Calculadoras de la Guía de finanzas personales en España.
   Todo se calcula en el navegador; ningún dato sale de la página. */
(function () {
  "use strict";
  const D = window.GUIA_DATA;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const nf0 = new Intl.NumberFormat("es-ES", { maximumFractionDigits: 0 });
  const nf2 = new Intl.NumberFormat("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const eur = (v) => (isFinite(v) ? nf0.format(Math.round(v)) + " €" : "—");
  const eur2 = (v) => (isFinite(v) ? nf2.format(v) + " €" : "—");
  const pct = (v, d = 1) => (isFinite(v) ? v.toLocaleString("es-ES", { minimumFractionDigits: d, maximumFractionDigits: d }) + " %" : "—");
  const num = (el) => { const v = parseFloat(String(el.value).replace(",", ".")); return isFinite(v) ? v : 0; };
  const compact = (v) => {
    const a = Math.abs(v);
    if (a >= 1e6) return (v / 1e6).toLocaleString("es-ES", { maximumFractionDigits: 1 }) + " M€";
    if (a >= 1e3) return (v / 1e3).toLocaleString("es-ES", { maximumFractionDigits: 0 }) + " mil €";
    return nf0.format(v) + " €";
  };
  const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();

  function stat(k, v, opts = {}) {
    return `<div class="stat${opts.hero ? " hero-stat" : ""}"><div class="k">${k}</div><div class="v">${v}</div>${opts.sub ? `<div class="sub">${opts.sub}</div>` : ""}</div>`;
  }
  function rows(list, totalIdx) {
    return `<table class="breakdown">${list.map((r, i) => `<tr${i === totalIdx ? ' class="total"' : ""}><td>${r[0]}</td><td>${r[1]}</td></tr>`).join("")}</table>`;
  }

  /* ---------------- chart: líneas con cruz y tooltip ---------------- */
  function lineChart(el, cfg) {
    // cfg: { xs:[], xLabel: fn, series:[{name, color:'--s1', values:[], dash}], yFmt }
    const W = 640, H = 300, m = { t: 14, r: 120, b: 30, l: 64 };
    const iw = W - m.l - m.r, ih = H - m.t - m.b;
    const all = cfg.series.flatMap((s) => s.values).filter(isFinite);
    let yMin = Math.min(0, ...all), yMax = Math.max(...all, 1);
    const step = niceStep((yMax - yMin) / 4);
    yMax = Math.ceil(yMax / step) * step; yMin = Math.floor(yMin / step) * step;
    const n = cfg.xs.length;
    const x = (i) => m.l + (n <= 1 ? 0 : (i / (n - 1)) * iw);
    const y = (v) => m.t + ih - ((v - yMin) / (yMax - yMin)) * ih;
    let g = "";
    for (let v = yMin; v <= yMax + 1e-9; v += step) {
      g += `<line x1="${m.l}" x2="${m.l + iw}" y1="${y(v)}" y2="${y(v)}" stroke="var(${v === 0 ? "--axis" : "--grid"})" stroke-width="1"/>`;
      g += `<text x="${m.l - 8}" y="${y(v) + 4}" text-anchor="end">${(cfg.yFmt || compact)(v)}</text>`;
    }
    const tstep = [1, 2, 5, 10, 20, 25, 50, 100].find((st) => (n - 1) / st <= 7) || Math.ceil((n - 1) / 7);
    for (let i = 0; i < n; i += tstep) {
      g += `<text x="${x(i)}" y="${H - 8}" text-anchor="middle">${cfg.xLabel ? cfg.xLabel(cfg.xs[i]) : cfg.xs[i]}</text>`;
    }
    // end labels, nudged apart
    const ends = cfg.series.map((s) => ({ s, y: y(s.values[n - 1]) })).sort((a, b) => a.y - b.y);
    for (let i = 1; i < ends.length; i++) if (ends[i].y - ends[i - 1].y < 15) ends[i].y = ends[i - 1].y + 15;
    let paths = "";
    cfg.series.forEach((s) => {
      const d = s.values.map((v, i) => `${i ? "L" : "M"}${x(i).toFixed(1)},${y(v).toFixed(1)}`).join("");
      paths += `<path d="${d}" fill="none" stroke="var(${s.color})" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"${s.dash ? ' stroke-dasharray="5 4"' : ""}/>`;
    });
    let labels = "";
    if (cfg.series.length > 1)
      ends.forEach((e) => { labels += `<text class="lbl" x="${m.l + iw + 8}" y="${e.y + 4}">${e.s.short || e.s.name}</text>`; });
    const legend = cfg.series.length > 1
      ? `<div class="legend">${cfg.series.map((s) => `<span><i style="background:var(${s.color})"></i>${s.name}</span>`).join("")}</div>` : "";
    const table = `<details class="tableview"><summary>Ver los datos en tabla</summary><div class="tableview-wrap"><table><tr><th>${cfg.xName || ""}</th>${cfg.series.map((s) => `<th>${s.name}</th>`).join("")}</tr>${cfg.xs
      .map((xv, i) => `<tr><td>${cfg.xLabel ? cfg.xLabel(xv) : xv}</td>${cfg.series.map((s) => `<td>${eur(s.values[i])}</td>`).join("")}</tr>`).join("")}</table></div></details>`;
    el.innerHTML = `<div class="chart">${legend}<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${cfg.aria || "Gráfico"}">${g}${paths}${labels}
      <line class="cross" x1="0" x2="0" y1="${m.t}" y2="${m.t + ih}" stroke="var(--axis)" stroke-width="1" opacity="0"/>
      <g class="dots"></g><rect x="${m.l}" y="${m.t}" width="${iw}" height="${ih}" fill="transparent" class="hit"/></svg><div class="tip"></div></div>${table}`;
    const svg = $("svg", el), tip = $(".tip", el), cross = $(".cross", el), dots = $(".dots", el);
    function show(evt) {
      const r = svg.getBoundingClientRect();
      const px = ((evt.clientX - r.left) / r.width) * W;
      const i = Math.max(0, Math.min(n - 1, Math.round(((px - m.l) / iw) * (n - 1))));
      cross.setAttribute("x1", x(i)); cross.setAttribute("x2", x(i)); cross.setAttribute("opacity", 1);
      dots.innerHTML = cfg.series.map((s) => `<circle cx="${x(i)}" cy="${y(s.values[i])}" r="4.5" fill="var(${s.color})" stroke="var(--surface)" stroke-width="2"/>`).join("");
      tip.innerHTML = `<b>${cfg.xLabel ? cfg.xLabel(cfg.xs[i]) : cfg.xs[i]}</b>` + cfg.series.map((s) => `<div class="r"><span><i style="background:var(${s.color})"></i>${s.name}</span><span>${eur(s.values[i])}</span></div>`).join("");
      const tx = (x(i) / W) * r.width;
      tip.style.left = Math.min(r.width - 190, Math.max(0, tx + 12)) + "px";
      tip.style.top = "30px"; tip.style.opacity = 1;
    }
    function hide() { tip.style.opacity = 0; cross.setAttribute("opacity", 0); dots.innerHTML = ""; }
    const hit = $(".hit", el);
    hit.addEventListener("pointermove", show); hit.addEventListener("pointerdown", show); hit.addEventListener("pointerleave", hide);
  }
  function niceStep(raw) {
    if (raw <= 0) return 1;
    const p = Math.pow(10, Math.floor(Math.log10(raw)));
    const f = raw / p;
    return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * p;
  }

  /* ---------------- IRPF ---------------- */
  function escala(base, tramos) {
    // tramos: [[hasta, tipo%], ...] con hasta null en el último
    let cuota = 0, prev = 0;
    for (const [hasta, tipo] of tramos) {
      const top = hasta == null ? Infinity : hasta;
      if (base > prev) cuota += (Math.min(base, top) - prev) * tipo / 100;
      prev = top;
      if (base <= top) break;
    }
    return cuota;
  }
  function marginal(base, tramos) {
    let prev = 0;
    for (const [hasta, tipo] of tramos) { const top = hasta == null ? Infinity : hasta; if (base <= top) return tipo; prev = top; }
    return tramos[tramos.length - 1][1];
  }
  function interp(points, xv) {
    if (xv <= points[0][0]) return points[0][1];
    for (let i = 1; i < points.length; i++) {
      const [x0, y0] = points[i - 1], [x1, y1] = points[i];
      if (xv <= x1) return y0 + ((xv - x0) / (x1 - x0)) * (y1 - y0);
    }
    return points[points.length - 1][1];
  }
  function irpfTrabajo({ bruto, ccaa, hijos = 0, hijosMenores3 = 0, edad = 30, ssPct, extraGastos = 0, reparto = 1 }) {
    const I = D.irpf;
    const ssBase = Math.min(bruto, I.base_max_cotizacion_anual || Infinity);
    const ss = ssBase * (ssPct != null ? ssPct : I.cotizacion_trabajador_pct) / 100;
    const rnPrevio = Math.max(0, bruto - ss);
    const otros = I.otros_gastos_trabajo + extraGastos;
    const rn = Math.max(0, rnPrevio - otros);
    const red = Math.min(rn, interp(I.reduccion_trabajo_puntos, rnPrevio));
    const base = Math.max(0, rn - red);
    const auto = I.autonomicas[ccaa] || I.autonomicas[Object.keys(I.autonomicas)[0]];
    let minimo = I.minimo_personal + (edad >= 65 ? I.minimo_mayor_65 : 0) + (edad >= 75 ? I.minimo_mayor_75 : 0);
    let minHijos = 0;
    for (let h = 0; h < hijos; h++) minHijos += I.minimo_descendientes[Math.min(h, I.minimo_descendientes.length - 1)];
    minHijos += Math.min(hijosMenores3, hijos) * I.minimo_desc_menor_3;
    minimo += minHijos * reparto;
    // Los mínimos se aplican como cuota a tipo cero en la parte baja de la escala (de cada escala).
    const minAuto = minimo - I.minimo_personal + (auto.minimo_personal || I.minimo_personal);
    const cuotaEst = Math.max(0, escala(base, I.estatal) - escala(Math.min(base, minimo), I.estatal));
    const cuotaAut = Math.max(0, escala(base, auto.escala) - escala(Math.min(base, minAuto), auto.escala));
    let cuota = cuotaEst + cuotaAut;
    // Deducción para perceptores del SMI (DA 61ª LIRPF): sobre los rendimientos íntegros del trabajo
    let dedSmi = 0;
    if (I.deduccion_smi) {
      const S = I.deduccion_smi;
      dedSmi = bruto <= S.plena_hasta ? S.max : Math.max(0, S.max - S.pendiente * (bruto - S.plena_hasta));
      dedSmi = Math.min(dedSmi, cuota);
      cuota -= dedSmi;
    }
    return { ss, rnPrevio, otros, red, base, minimo, cuotaEst, cuotaAut, cuota, dedSmi,
      tipoMedio: bruto ? (cuota / bruto) * 100 : 0,
      marginal: marginal(base, I.estatal) + marginal(base, auto.escala), auto };
  }

  function initNeto() {
    const root = $("#c-neto"); if (!root) return;
    const sel = $("[name=ccaa]", root);
    sel.innerHTML = Object.entries(D.irpf.autonomicas).map(([k, v]) => `<option value="${k}">${v.nombre}</option>`).join("");
    sel.value = D.irpf.autonomicas.madrid ? "madrid" : Object.keys(D.irpf.autonomicas)[0];
    const out = $(".outputs", root);
    function run() {
      const bruto = num($("[name=bruto]", root));
      const pagas = parseInt($("[name=pagas]", root).value, 10);
      const r = irpfTrabajo({ bruto, ccaa: sel.value, hijos: num($("[name=hijos]", root)), hijosMenores3: num($("[name=hijos3]", root)), edad: num($("[name=edad]", root)), reparto: parseFloat($("[name=reparto]", root).value) });
      const neto = bruto - r.ss - r.cuota;
      out.innerHTML = `<div class="stats">${stat(`Neto al mes (${pagas} pagas)`, eur(neto / pagas), { hero: true })}${stat("Neto al año", eur(neto))}${stat("Tipo medio de IRPF", pct(r.tipoMedio))}${stat("Tipo marginal", pct(r.marginal, 1), { sub: "lo que pagas por cada euro extra" })}</div>` +
        rows([
          ["Sueldo bruto anual", eur(bruto)],
          ["− Cotizaciones a la Seguridad Social (" + pct(D.irpf.cotizacion_trabajador_pct, 2) + ")", "−" + eur(r.ss)],
          ["− Otros gastos deducibles del trabajo", "−" + eur(r.otros)],
          ["− Reducción por rendimientos del trabajo", "−" + eur(r.red)],
          ["= Base liquidable general", eur(r.base)],
          ["Mínimo personal y familiar (tributa al 0 %)", eur(r.minimo)],
          ["Cuota estatal", eur(r.cuotaEst)],
          ["Cuota autonómica (" + r.auto.nombre + ")", eur(r.cuotaAut)],
          ...(r.dedSmi > 0 ? [["− Deducción para perceptores del SMI", "−" + eur(r.dedSmi)]] : []),
          ["IRPF total del año", eur(r.cuota)],
          ["Neto anual", eur(neto)],
        ], r.dedSmi > 0 ? 10 : 9) +
        (r.auto.aprox ? `<div class="warnbox">Tu comunidad no tiene escala propia en esta calculadora: se aproxima con una escala autonómica igual a la estatal. El resultado puede variar unos cientos de euros al año.</div>` : "") +
        `<p class="note">Estimación de la cuota anual de IRPF para un asalariado con contrato indefinido, sin otras rentas ni deducciones autonómicas. La retención de tu nómina puede ser algo distinta (la empresa aplica su propio cálculo y regulariza en la declaración). Escalas de ${D.irpf.year}. ${D.irpf.nota_calculadora || ""}</p>`;
    }
    $$("input,select", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Interés compuesto ---------------- */
  function initInteres() {
    const root = $("#c-interes"); if (!root) return;
    const out = $(".outputs", root), chart = $(".chartbox", root);
    function run() {
      const ini = num($("[name=inicial]", root)), mes = num($("[name=mensual]", root)), anos = Math.max(1, Math.min(60, Math.round(num($("[name=anos]", root)))));
      const r = num($("[name=rent]", root)) / 100, ter = num($("[name=ter]", root)) / 100, inf = num($("[name=inf]", root)) / 100;
      const subida = num($("[name=subida]", root)) / 100;
      const rm = Math.pow(1 + r - ter, 1 / 12) - 1, rm0 = Math.pow(1 + r, 1 / 12) - 1;
      let v = ini, v0 = ini, ap = ini, m = mes;
      const xs = [0], sV = [ini], sAp = [ini], sReal = [ini], s0 = [ini];
      for (let y = 1; y <= anos; y++) {
        for (let k = 0; k < 12; k++) { v = v * (1 + rm) + m; v0 = v0 * (1 + rm0) + m; ap += m; }
        m *= 1 + subida;
        xs.push(y); sV.push(v); sAp.push(ap); s0.push(v0); sReal.push(v / Math.pow(1 + inf, y));
      }
      const ganancia = v - ap;
      const impuesto = escala(Math.max(0, ganancia), D.irpf.ahorro);
      out.innerHTML = `<div class="stats">${stat(`Valor en ${anos} años`, eur(v), { hero: true })}${stat("Dinero que pones tú", eur(ap))}${stat("Ganancia", eur(ganancia))}${stat("En euros de hoy", eur(v / Math.pow(1 + inf, anos)), { sub: `descontando ${pct(inf * 100)} de inflación` })}${stat("Te cuestan las comisiones", eur(v0 - v), { sub: `${pct(ter * 100, 2)} al año` })}${stat("IRPF si vendes todo", eur(impuesto), { sub: "base del ahorro; si traspasas, se aplaza" })}</div>`;
      lineChart(chart, {
        xs, xName: "Año", xLabel: (y) => "Año " + y, aria: "Evolución de la inversión",
        series: [
          { name: "Valor de la inversión", short: "Valor", color: "--s1", values: sV },
          { name: "En euros de hoy", short: "Euros de hoy", color: "--s3", values: sReal, dash: true },
          { name: "Dinero aportado", short: "Aportado", color: "--s2", values: sAp },
        ],
      });
    }
    $$("input,select", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Hipoteca ---------------- */
  function cuotaFrancesa(P, tinAnual, meses) {
    const i = tinAnual / 100 / 12;
    if (i === 0) return P / meses;
    return (P * i) / (1 - Math.pow(1 + i, -meses));
  }
  function initHipoteca() {
    const root = $("#c-hipoteca"); if (!root) return;
    const sel = $("[name=ccaa]", root);
    const V = D.vivienda;
    sel.innerHTML = Object.entries(V.itp).map(([k, v]) => `<option value="${k}">${v.nombre}</option>`).join("");
    sel.value = V.itp.madrid ? "madrid" : Object.keys(V.itp)[0];
    const out = $(".outputs", root), chart = $(".chartbox", root);
    function run() {
      const precio = num($("[name=precio]", root)), aportacion = num($("[name=entrada]", root));
      const tin = num($("[name=tin]", root)), anos = Math.max(1, Math.round(num($("[name=anos]", root))));
      const nueva = $("[name=tipo]", root).value === "nueva";
      const ingresos = num($("[name=ingresos]", root));
      const c = V.itp[sel.value];
      const impuesto = nueva ? precio * (V.iva_vivienda_nueva / 100) + precio * ((V.ajd[sel.value] ? V.ajd[sel.value].pct : 1.5) / 100) : precio * (c.pct / 100);
      const otros = V.gastos_fijos_estimados;
      const gastos = impuesto + otros;
      const prestamo = Math.max(0, precio + gastos - aportacion);
      const ltv = (prestamo / precio) * 100;
      const meses = anos * 12;
      const cuota = cuotaFrancesa(prestamo, tin, meses);
      const totalInt = cuota * meses - prestamo;
      // curva de deuda pendiente e intereses acumulados
      const xs = [0], pend = [prestamo], intAc = [0];
      let p = prestamo, ia = 0; const i = tin / 100 / 12;
      for (let y = 1; y <= anos; y++) {
        for (let k = 0; k < 12; k++) { const int = p * i; ia += int; p = Math.max(0, p - (cuota - int)); }
        xs.push(y); pend.push(p); intAc.push(ia);
      }
      const esfuerzo = ingresos > 0 ? (cuota / ingresos) * 100 : NaN;
      let warn = "";
      if (ltv > 80) warn += `<div class="warnbox">Pides el ${pct(ltv, 0)} del valor de la vivienda. Los bancos suelen financiar como máximo el 80 % del valor de tasación (más con avales como el ICO para jóvenes). Necesitarías unos ${eur(precio * 0.2 + gastos)} ahorrados para quedarte en el 80 %.</div>`;
      if (esfuerzo > 35) warn += `<div class="warnbox">La cuota se lleva el ${pct(esfuerzo, 0)} de tus ingresos netos. Los bancos suelen poner el límite en torno al 30–35 %.</div>`;
      out.innerHTML = `<div class="stats">${stat("Cuota mensual", eur2(cuota), { hero: true })}${stat("Préstamo", eur(prestamo), { sub: `${pct(ltv, 0)} del precio` })}${stat("Intereses totales", eur(totalInt))}${stat("Gastos e impuestos de compra", eur(gastos))}${isFinite(esfuerzo) ? stat("Esfuerzo sobre ingresos", pct(esfuerzo, 0)) : ""}</div>` +
        rows([
          [nueva ? `IVA ${V.iva_vivienda_nueva} % + AJD ${pct(V.ajd[sel.value] ? V.ajd[sel.value].pct : 1.5)} (${c.nombre})` : `ITP ${pct(c.pct)} (${c.nombre}, tipo general)`, eur(impuesto)],
          ["Notaría, registro, gestoría y tasación (estimación)", eur(otros)],
          ["Total que pagas por la vivienda en " + anos + " años", eur(precio + gastos + totalInt)],
        ]) + warn +
        `<p class="note">Cuota con sistema francés (la habitual en España) y tipo fijo. ${c.nota ? c.nota + " " : ""}Desde 2019 el banco paga notaría de la hipoteca, registro y gestoría; la tasación la sueles pagar tú. Hay tipos reducidos de ITP para jóvenes, familias numerosas o viviendas baratas en muchas comunidades: revísalos en el capítulo de vivienda.</p>`;
      lineChart(chart, {
        xs, xName: "Año", xLabel: (y) => "Año " + y, aria: "Deuda pendiente e intereses pagados",
        series: [
          { name: "Deuda pendiente", short: "Deuda", color: "--s1", values: pend },
          { name: "Intereses pagados (acumulado)", short: "Intereses", color: "--s2", values: intAc },
        ],
      });
    }
    $$("input,select", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Amortización anticipada ---------------- */
  function initAmort() {
    const root = $("#c-amort"); if (!root) return;
    const out = $(".outputs", root);
    function run() {
      const P = num($("[name=pendiente]", root)), tin = num($("[name=tin]", root)), anos = num($("[name=anos]", root)), extra = Math.min(num($("[name=extra]", root)), P);
      const meses = Math.round(anos * 12);
      const c0 = cuotaFrancesa(P, tin, meses);
      const int0 = c0 * meses - P;
      const P2 = P - extra;
      const c1 = cuotaFrancesa(P2, tin, meses); // reducir cuota
      const int1 = c1 * meses - P2;
      // reducir plazo: misma cuota, menos meses
      const i = tin / 100 / 12;
      let n2 = i === 0 ? P2 / c0 : -Math.log(1 - (P2 * i) / c0) / Math.log(1 + i);
      n2 = Math.ceil(n2);
      const int2 = c0 * n2 - P2;
      out.innerHTML = `<div class="stats">${stat("Ahorro en intereses reduciendo plazo", eur(int0 - int2), { hero: true, sub: `terminas ${Math.floor((meses - n2) / 12)} años y ${(meses - n2) % 12} meses antes` })}${stat("Ahorro en intereses reduciendo cuota", eur(int0 - int1), { sub: `cuota de ${eur2(c0)} a ${eur2(c1)}` })}</div>` +
        `<p class="note">Reducir plazo ahorra más intereses; reducir cuota te da más margen cada mes. La comisión por amortizar es como máximo del 2 % del capital amortizado los 10 primeros años y 1,5 % después en hipotecas a tipo fijo, y del 0,25 % (3 primeros años) o 0,15 % (5 primeros años) en variables, según la Ley 5/2019; revisa tu escritura.</p>`;
    }
    $$("input", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Alquilar o comprar ---------------- */
  function initAlquiler() {
    const root = $("#c-alquiler"); if (!root) return;
    const out = $(".outputs", root), chart = $(".chartbox", root);
    function run() {
      const precio = num($("[name=precio]", root)), alquiler = num($("[name=alquiler]", root)), tin = num($("[name=tin]", root));
      const anos = Math.max(1, Math.min(40, Math.round(num($("[name=anos]", root)))));
      const revV = num($("[name=revV]", root)) / 100, revA = num($("[name=revA]", root)) / 100, rent = num($("[name=rent]", root)) / 100;
      const gastosPct = num($("[name=gastos]", root)) / 100, entradaPct = num($("[name=entrada]", root)) / 100, costesPct = num($("[name=costes]", root)) / 100;
      const plazo = 30;
      const entrada = precio * entradaPct, gastosCompra = precio * gastosPct;
      const prestamo = precio - entrada;
      const cuota = cuotaFrancesa(prestamo, tin, plazo * 12);
      const i = tin / 100 / 12, rm = Math.pow(1 + rent, 1 / 12) - 1;
      // Inquilino: invierte la entrada + gastos y cada mes la diferencia (si comprar cuesta más)
      let cartera = entrada + gastosCompra, deuda = prestamo, valor = precio, alq = alquiler, carteraComprador = 0;
      const xs = [0], sComp = [precio - prestamo - precio * 0.03], sAlq = [cartera];
      for (let y = 1; y <= anos; y++) {
        const costesAnuales = valor * costesPct; // IBI, comunidad, seguro, mantenimiento
        for (let k = 0; k < 12; k++) {
          const int = deuda * i;
          const pagoHip = deuda > 0 ? Math.min(cuota, deuda + int) : 0;
          deuda = Math.max(0, deuda + int - pagoHip);
          const costeComprar = pagoHip + costesAnuales / 12;
          const diff = costeComprar - alq;
          cartera = cartera * (1 + rm) + Math.max(0, diff);
          carteraComprador = carteraComprador * (1 + rm) + Math.max(0, -diff);
        }
        valor *= 1 + revV; alq *= 1 + revA;
        xs.push(y);
        sComp.push(valor * 0.97 - deuda + carteraComprador); // 3 % de costes al vender
        sAlq.push(cartera);
      }
      const dif = sComp[anos] - sAlq[anos];
      let cruce = sComp.findIndex((v, k) => k > 0 && v > sAlq[k]);
      out.innerHTML = `<div class="stats">${stat(dif >= 0 ? "Comprar sale mejor por" : "Alquilar e invertir sale mejor por", eur(Math.abs(dif)), { hero: true, sub: `a ${anos} años` })}${stat("Patrimonio si compras", eur(sComp[anos]))}${stat("Patrimonio si alquilas", eur(sAlq[anos]))}${stat("Cuota hipoteca", eur2(cuota))}${stat("Comprar compensa a partir de", cruce > 0 ? "año " + cruce : "no en este plazo")}</div>` +
        `<p class="note">Modelo simplificado: si compras pagas entrada, gastos e impuestos, hipoteca a ${plazo} años y unos costes anuales de propietario (IBI, comunidad, seguro, mantenimiento). Si alquilas, inviertes la entrada y los gastos y, cada mes, la diferencia con lo que costaría comprar (y al revés si alquilar sale más caro). Al vender se descuenta un 3 % de costes. No incluye impuestos sobre las ganancias ni la plusvalía municipal. El resultado depende mucho de la revalorización y de la rentabilidad que supongas: prueba varios escenarios.</p>`;
      lineChart(chart, {
        xs, xName: "Año", xLabel: (y) => "Año " + y, aria: "Patrimonio comprando frente a alquilando",
        series: [
          { name: "Patrimonio comprando", short: "Comprar", color: "--s1", values: sComp },
          { name: "Patrimonio alquilando e invirtiendo", short: "Alquilar", color: "--s2", values: sAlq },
        ],
      });
    }
    $$("input", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Plan de pensiones vs fondo indexado ---------------- */
  function initPlan() {
    const root = $("#c-plan"); if (!root) return;
    const out = $(".outputs", root);
    function run() {
      const A = num($("[name=aport]", root)), anos = Math.round(num($("[name=anos]", root))), r = num($("[name=rent]", root)) / 100;
      const t1 = num($("[name=t1]", root)) / 100, t2 = num($("[name=t2]", root)) / 100;
      const terPlan = num($("[name=terPlan]", root)) / 100, terFondo = num($("[name=terFondo]", root)) / 100;
      const reinv = $("[name=reinv]", root).checked;
      let plan = 0, fondoAhorro = 0, apAhorro = 0, fondo = 0, apFondo = 0;
      for (let y = 0; y < anos; y++) {
        plan = (plan + A) * (1 + r - terPlan);
        if (reinv) { fondoAhorro = (fondoAhorro + A * t1) * (1 + r - terFondo); apAhorro += A * t1; }
        fondo = (fondo + A) * (1 + r - terFondo); apFondo += A;
      }
      const planNeto = plan * (1 - t2);
      const ahorroNeto = fondoAhorro - escala(Math.max(0, fondoAhorro - apAhorro), D.irpf.ahorro);
      const totalPlan = planNeto + ahorroNeto;
      const fondoNeto = fondo - escala(Math.max(0, fondo - apFondo), D.irpf.ahorro);
      const gana = totalPlan - fondoNeto;
      out.innerHTML = `<div class="stats">${stat(gana >= 0 ? "El plan de pensiones gana por" : "El fondo indexado gana por", eur(Math.abs(gana)), { hero: true })}${stat("Plan de pensiones, neto al rescatar", eur(planNeto))}${reinv ? stat("Ahorro fiscal reinvertido, neto", eur(ahorroNeto)) : ""}${stat("Fondo indexado, neto al vender", eur(fondoNeto))}</div>` +
        `<p class="note">Ambos cuestan lo mismo de tu bolsillo (${eur(A)} al año). El plan te devuelve ${pct(t1 * 100, 0)} de lo aportado en la declaración${reinv ? ", que aquí se invierte en un fondo" : " (aquí no se reinvierte: si te lo gastas, pierdes la ventaja)"}. Al rescatarlo, todo el plan (aportaciones y ganancias) tributa como rendimiento del trabajo a tu tipo de entonces (${pct(t2 * 100, 0)} medio supuesto). El fondo solo tributa por la ganancia, en la base del ahorro. Simplificación: rescate de golpe y tipo medio constante; repartir el rescate en varios años suele bajar el tipo.</p>`;
    }
    $$("input,select", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Pensión pública estimada ---------------- */
  function initPension() {
    const root = $("#c-pension"); if (!root) return;
    const out = $(".outputs", root);
    const J = D.jubilacion;
    function run() {
      const sueldo = num($("[name=sueldo]", root)), anosCot = num($("[name=anosCot]", root));
      const baseMensual = Math.min(sueldo / 12, J.base_max_mensual);
      // Base reguladora: (suma bases de 300 meses)/350 ≈ base mensual × 12/14
      const br = baseMensual * 12 / 14;
      const porc = Math.min(100, porcentaje(anosCot));
      let pension = (br * porc) / 100;
      const topado = pension > J.pension_maxima_mensual;
      pension = Math.min(pension, J.pension_maxima_mensual);
      const repos = sueldo > 0 ? (pension * 14) / sueldo * 100 : 0;
      out.innerHTML = anosCot < 15 ? `<div class="warnbox">Con menos de 15 años cotizados no hay derecho a pensión contributiva de jubilación.</div>` :
        `<div class="stats">${stat("Pensión bruta estimada al mes", eur(pension), { hero: true, sub: "14 pagas, en euros de hoy" })}${stat("Porcentaje por años cotizados", pct(porc, 0))}${stat("Base reguladora aprox.", eur(br))}${stat("Pensión anual sobre tu sueldo medio", pct(repos, 0), { sub: "tasa de reposición bruta" })}</div>` +
          (topado ? `<div class="warnbox">Llegas a la pensión máxima (${eur(J.pension_maxima_mensual)}/mes en ${J.year}).</div>` : "") +
          `<p class="note">Estimación muy simplificada, en euros de hoy: supone que tu sueldo actual (actualizado con la inflación) es la media de los años que cuentan para la base reguladora y que te jubilas a la edad ordinaria. No incluye complementos a mínimos ni brecha de género. Para una cifra seria usa el simulador de Tu Seguridad Social con tu vida laboral.</p>`;
    }
    function porcentaje(a) {
      if (a < 15) return 0;
      // 50 % con 15 años; desde 2027: +0,19 % por cada mes entre los meses 1 y 248 y +0,18 % por los 16 siguientes (100 % con 37 años cotizados)
      const meses = Math.round((a - 15) * 12);
      const p = 50 + Math.min(meses, 248) * 0.19 + Math.max(0, Math.min(meses - 248, 16)) * 0.18;
      return Math.min(100, p);
    }
    $$("input", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Deudas: avalancha vs bola de nieve ---------------- */
  function simDeudas(debts, extra, orden) {
    let ds = debts.map((d) => ({ ...d }));
    let mes = 0, intereses = 0;
    const presupuesto = ds.reduce((s, d) => s + d.cuota, 0) + extra;
    const ordenadas = () => ds.filter((d) => d.saldo > 0.005).sort(orden === "avalancha" ? (a, b) => b.tae - a.tae : (a, b) => a.saldo - b.saldo);
    const pagadas = [];
    while (ds.some((d) => d.saldo > 0.005) && mes < 600) {
      mes++;
      ds.forEach((d) => { if (d.saldo > 0) { const int = d.saldo * (Math.pow(1 + d.tae / 100, 1 / 12) - 1); d.saldo += int; intereses += int; } });
      let disp = presupuesto;
      ds.forEach((d) => { if (d.saldo > 0) { const p = Math.min(d.cuota, d.saldo); d.saldo -= p; disp -= p; } });
      for (const d of ordenadas()) { if (disp <= 0) break; const p = Math.min(disp, d.saldo); d.saldo -= p; disp -= p; }
      ds.forEach((d) => { if (d.saldo <= 0.005 && !pagadas.includes(d.nombre)) { pagadas.push(d.nombre); d.saldo = 0; } });
    }
    return { mes, intereses, pagadas, atasco: mes >= 600 };
  }
  function initDeudas() {
    const root = $("#c-deudas"); if (!root) return;
    const list = $(".debts", root), out = $(".outputs", root);
    const ini = [["Tarjeta revolving", 4500, 22, 90], ["Préstamo coche", 9000, 7.5, 220], ["Compra a plazos", 800, 12, 40]];
    function addRow(v = ["", 1000, 10, 50]) {
      const r = document.createElement("div"); r.className = "debt-row";
      r.innerHTML = `<input type="text" value="${v[0]}" aria-label="Nombre"><input type="number" value="${v[1]}" aria-label="Saldo €"><input type="number" step="0.1" value="${v[2]}" aria-label="TAE %"><input type="number" value="${v[3]}" aria-label="Cuota mínima €"><button title="Quitar" aria-label="Quitar">×</button>`;
      $("button", r).onclick = () => { r.remove(); run(); };
      $$("input", r).forEach((i) => i.addEventListener("input", run));
      list.appendChild(r);
    }
    ini.forEach(addRow);
    $(".add", root).onclick = () => { addRow(); run(); };
    $("[name=extra]", root).addEventListener("input", run);
    function run() {
      const debts = $$(".debt-row", list).map((r) => { const i = $$("input", r); return { nombre: i[0].value || "Deuda", saldo: num(i[1]), tae: num(i[2]), cuota: num(i[3]) }; }).filter((d) => d.saldo > 0);
      const extra = num($("[name=extra]", root));
      if (!debts.length) { out.innerHTML = ""; return; }
      const sin = simDeudas(debts, 0, "avalancha");
      const av = simDeudas(debts, extra, "avalancha"), bn = simDeudas(debts, extra, "bola");
      const t = (m) => { const a = Math.floor(m / 12), r = m % 12; const pa = a ? `${a} ${a === 1 ? "año" : "años"}` : ""; const pm = r ? `${r} ${r === 1 ? "mes" : "meses"}` : ""; return [pa, pm].filter(Boolean).join(" y ") || "0 meses"; };
      if (av.atasco) { out.innerHTML = `<div class="warnbox">Con estas cuotas la deuda no se termina de pagar nunca (los intereses se comen el pago). Sube la cuota o el pago extra.</div>`; return; }
      out.innerHTML = `<div class="stats">${stat("Avalancha (primero la más cara)", eur(av.intereses), { hero: true, sub: "en intereses · libre en " + t(av.mes) })}${stat("Bola de nieve (primero la más pequeña)", eur(bn.intereses), { sub: "en intereses · libre en " + t(bn.mes) })}${stat("Solo pagando los mínimos", sin.atasco ? "nunca acabas" : eur(sin.intereses), { sub: sin.atasco ? "" : "en intereses · libre en " + t(sin.mes) })}</div>` +
        `<p class="note">Orden en que liquidas las deudas. Avalancha: ${av.pagadas.join(" → ")}. Bola de nieve: ${bn.pagadas.join(" → ")}. Cuando terminas una deuda, su cuota se suma al pago de la siguiente. La avalancha siempre paga menos intereses; la bola de nieve da victorias rápidas que ayudan a no abandonar.</p>`;
    }
    run();
  }

  /* ---------------- Presupuesto y fondo de emergencia ---------------- */
  function initPresupuesto() {
    const root = $("#c-presupuesto"); if (!root) return;
    const out = $(".outputs", root);
    function run() {
      const neto = num($("[name=neto]", root)), fijos = num($("[name=fijos]", root)), ahorrado = num($("[name=ahorrado]", root));
      const meses = num($("[name=meses]", root)), aporte = num($("[name=aporte]", root));
      const objetivo = fijos * meses;
      const falta = Math.max(0, objetivo - ahorrado);
      const mesesHasta = aporte > 0 ? Math.ceil(falta / aporte) : Infinity;
      const ratioFijos = neto > 0 ? (fijos / neto) * 100 : 0;
      out.innerHTML = `<div class="stats">${stat("Fondo de emergencia objetivo", eur(objetivo), { hero: true, sub: `${meses} meses de gastos esenciales` })}${stat("Te falta", eur(falta))}${stat("Lo completas en", falta === 0 ? "¡ya lo tienes!" : isFinite(mesesHasta) ? mesesHasta + " meses" : "—")}${stat("Gastos esenciales / ingresos", pct(ratioFijos, 0))}</div>` +
        rows([
          ["Necesidades (50 %): vivienda, comida, transporte, suministros", eur(neto * 0.5)],
          ["Deseos (30 %): ocio, viajes, caprichos", eur(neto * 0.3)],
          ["Ahorro e inversión (20 %)", eur(neto * 0.2)],
        ]) +
        (ratioFijos > 60 ? `<div class="warnbox">Tus gastos esenciales superan el 60 % de lo que ingresas. Con alquileres altos es habitual en España; en ese caso prueba un reparto 60/20/20 y busca recortar las 2–3 partidas más grandes antes que los cafés.</div>` : "") +
        `<p class="note">La regla 50/30/20 es un punto de partida, no una ley. Lo importante es que el ahorro salga primero, por transferencia automática el día que cobras.</p>`;
    }
    $$("input", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Autónomo: cuota y neto ---------------- */
  function initAutonomo() {
    const root = $("#c-autonomo"); if (!root) return;
    const out = $(".outputs", root);
    const A = D.autonomos;
    const sel = $("[name=ccaa]", root);
    sel.innerHTML = Object.entries(D.irpf.autonomicas).map(([k, v]) => `<option value="${k}">${v.nombre}</option>`).join("");
    sel.value = D.irpf.autonomicas.madrid ? "madrid" : Object.keys(D.irpf.autonomicas)[0];
    function cuotaPorRend(rendMes) {
      const t = A.tramos.find((t) => rendMes <= (t[1] == null ? Infinity : t[1])) || A.tramos[A.tramos.length - 1];
      return { tramo: t, cuota: t[4] };
    }
    function run() {
      const fact = num($("[name=fact]", root)), gastos = num($("[name=gastos]", root));
      const plana = $("[name=plana]", root).checked;
      // Rendimiento neto computable: ingresos − gastos − cuota; luego 7 % gastos difícil justificación (máx 2.000 €). Iteramos por la dependencia con la cuota.
      let cuota = 0, rendMes = 0, tr;
      for (let k = 0; k < 6; k++) {
        const rn = fact - gastos - cuota * 12;
        const dif = Math.min(Math.max(0, rn) * A.gastos_dificil_pct / 100, A.gastos_dificil_max);
        rendMes = Math.max(0, rn - dif) / 12;
        const c = cuotaPorRend(rendMes); tr = c.tramo; cuota = plana ? A.tarifa_plana : c.cuota;
      }
      const rnAnual = fact - gastos - cuota * 12;
      const dif = Math.min(Math.max(0, rnAnual) * A.gastos_dificil_pct / 100, A.gastos_dificil_max);
      const baseIrpf = Math.max(0, rnAnual - dif);
      // IRPF: reutilizamos la escala sin reducción del trabajo
      const I = D.irpf, auto = I.autonomicas[sel.value];
      const minimo = I.minimo_personal;
      const irpf = Math.max(0, escala(baseIrpf, I.estatal) - escala(Math.min(baseIrpf, minimo), I.estatal)) + Math.max(0, escala(baseIrpf, auto.escala) - escala(Math.min(baseIrpf, minimo), auto.escala));
      const neto = fact - gastos - cuota * 12 - irpf;
      out.innerHTML = `<div class="stats">${stat("Te queda al mes", eur(neto / 12), { hero: true, sub: "después de gastos, cuota e IRPF" })}${stat("Cuota de autónomo al mes", eur2(cuota), { sub: plana ? "tarifa plana" : `tramo de ${eur(tr[0])} a ${tr[1] == null ? "más" : eur(tr[1])} de rendimiento` })}${stat("Rendimiento neto mensual", eur(rendMes))}${stat("IRPF anual estimado", eur(irpf))}</div>` +
        rows([
          ["Facturación anual (sin IVA)", eur(fact)],
          ["− Gastos deducibles", "−" + eur(gastos)],
          ["− Cuotas a la Seguridad Social", "−" + eur(cuota * 12)],
          [`− Gastos de difícil justificación (${A.gastos_dificil_pct} %, máx. ${eur(A.gastos_dificil_max)})`, "−" + eur(dif)],
          ["= Base del IRPF", eur(baseIrpf)],
          ["IRPF (estatal + " + auto.nombre + ")", eur(irpf)],
          ["Neto anual", eur(neto)],
        ], 6) +
        `<p class="note">Cuotas de ${A.year} por ingresos reales. El IVA que cobras no es tuyo: lo ingresas cada trimestre. Lo que retienes en facturas (15 %, o 7 % los primeros años) y los pagos del modelo 130 son adelantos del IRPF anual que ves aquí. ${A.nota || ""}</p>`;
    }
    $$("input,select", root).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------------- Plan de acción (localStorage) ---------------- */
  function initPlanAccion() {
    const steps = $$(".plan .step");
    if (!steps.length) return;
    const KEY = "guia-finanzas-plan";
    let st = {};
    try { st = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) {}
    const upd = () => {
      const done = steps.filter((s) => $("input", s).checked).length;
      $(".plan-progress").textContent = `${done} de ${steps.length} pasos hechos`;
    };
    steps.forEach((s, i) => {
      const cb = $("input", s);
      cb.checked = !!st[i]; s.classList.toggle("done", cb.checked);
      cb.addEventListener("change", () => { st[i] = cb.checked; s.classList.toggle("done", cb.checked); try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} upd(); });
    });
    upd();
  }

  /* ---------------- navegación ---------------- */
  function initNav() {
    const links = $$("nav.toc a[href^='#']");
    const targets = links.map((a) => document.getElementById(a.getAttribute("href").slice(1))).filter(Boolean);
    const bar = $(".progress");
    function onScroll() {
      const y = window.scrollY + 90;
      let cur = targets[0];
      for (const t of targets) if (t.offsetTop <= y) cur = t;
      links.forEach((a) => a.classList.toggle("active", cur && a.getAttribute("href") === "#" + cur.id));
      const h = document.documentElement.scrollHeight - innerHeight;
      if (bar) bar.style.width = (h > 0 ? (scrollY / h) * 100 : 0) + "%";
    }
    addEventListener("scroll", onScroll, { passive: true }); onScroll();
    const menu = $("#menuBtn"), toc = $("nav.toc");
    if (menu) menu.onclick = () => toc.classList.toggle("open");
    links.forEach((a) => a.addEventListener("click", () => toc.classList.remove("open")));
    const theme = $("#themeBtn");
    if (theme) theme.onclick = () => {
      const r = document.documentElement;
      const dark = r.dataset.theme ? r.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
      r.dataset.theme = dark ? "light" : "dark";
    };
    const gs = $("#glosSearch");
    if (gs) gs.addEventListener("input", () => {
      const q = gs.value.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
      $$("dl.glossary dt").forEach((dt) => {
        const dd = dt.nextElementSibling;
        const t = (dt.textContent + " " + dd.textContent).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
        const show = !q || t.includes(q);
        dt.style.display = dd.style.display = show ? "" : "none";
      });
    });
  }
  window.GUIA_test = { irpfTrabajo, escala, cuotaFrancesa, simDeudas, interp }; // para las pruebas automáticas
  window.GUIA_irpf = irpfTrabajo;
  const inits = [initNeto, initInteres, initHipoteca, initAmort, initAlquiler, initPlan, initPension, initDeudas, initPresupuesto, initAutonomo];
  document.addEventListener("DOMContentLoaded", () => {
    inits.forEach((f) => { try { f(); } catch (e) { console.error(f.name, e); } });
    initPlanAccion(); initNav();
  });
})();
