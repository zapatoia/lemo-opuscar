/* Cuentas Claras: navegación por vistas, portada interactiva y deslizadores. */
(function () {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const fmt0 = new Intl.NumberFormat("es-ES", { maximumFractionDigits: 0, useGrouping: "always" });
  const eur = (v) => fmt0.format(Math.round(v)) + " €";
  const BRAND = document.title.split(" · ")[0];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------- vistas ---------------- */
  let views = [], current = null;
  function viewFor(id) {
    const el = id && document.getElementById(id);
    if (!el) return { view: $("#inicio"), el: null };
    const view = el.classList.contains("view") ? el : el.closest(".view");
    return { view: view || $("#inicio"), el: view === el ? null : el };
  }
  function show(id, smooth) {
    const { view, el } = viewFor(id);
    if (view !== current) {
      views.forEach((v) => v.classList.toggle("on", v === view));
      current = view;
      const t = view.dataset.title;
      document.title = view.id === "inicio" ? `${BRAND} · Guía de finanzas personales en España 2027` : `${t} · ${BRAND}`;
      $$("[data-nav]").forEach((a) => a.classList.toggle("active", a.dataset.nav === view.id));
      $("#chaptersBtn") && $("#chaptersBtn").classList.toggle("active", view.classList.contains("chapter"));
      $$("#drawer a").forEach((a) => a.classList.toggle("active", a.getAttribute("href") === "#" + view.id));
      setupSpy(view);
      requestAnimationFrame(() => redrawCharts(view));
    }
    closeDrawer();
    if (el) {
      const y = el.getBoundingClientRect().top + scrollY - 84;
      scrollTo({ top: y, behavior: smooth && !reduce ? "smooth" : "auto" });
      if (el.classList.contains("calc")) { el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash"); }
    } else {
      scrollTo({ top: 0, behavior: "auto" });
    }
    onScroll();
  }
  function route(smooth) { show(decodeURIComponent(location.hash.slice(1)) || "inicio", smooth); }

  // los gráficos se dibujan al ancho real de su caja: se rehacen al mostrarse o al cambiar el ancho
  function redrawCharts(view) {
    $$(".calc", view).forEach((c) => {
      const box = $(".chartbox", c);
      if (!box || !box.clientWidth) return;
      const want = Math.round(Math.max(360, Math.min(1000, box.clientWidth)));
      if (String(want) === box.dataset.w) return;
      const inp = $(".inputs input, .inputs select", c);
      if (inp) inp.dispatchEvent(new Event("input", { bubbles: true }));
    });
  }
  let rT;
  addEventListener("resize", () => { clearTimeout(rT); rT = setTimeout(() => current && redrawCharts(current), 200); });

  /* ---------------- índice desplegable ---------------- */
  const drawer = () => $("#drawer");
  function closeDrawer() {
    const d = drawer(); if (!d) return;
    d.hidden = true;
    ["#menuBtn", "#chaptersBtn"].forEach((s) => $(s) && $(s).setAttribute("aria-expanded", "false"));
  }
  function toggleDrawer(btn) {
    const d = drawer(); const open = d.hidden;
    closeDrawer();
    if (open) { d.hidden = false; btn.setAttribute("aria-expanded", "true"); }
  }

  /* ---------------- progreso y apartado activo ---------------- */
  let spyLinks = [], spyTargets = [];
  function setupSpy(view) {
    spyLinks = $$(".in-ch a", view);
    spyTargets = spyLinks.map((a) => document.getElementById(a.getAttribute("href").slice(1))).filter(Boolean);
  }
  function onScroll() {
    const bar = $(".progress");
    if (bar && current) {
      const top = current.offsetTop, h = current.offsetHeight - innerHeight;
      const p = h > 0 ? Math.min(1, Math.max(0, (scrollY - top) / h)) : 0;
      bar.style.transform = `scaleX(${current.id === "inicio" ? 0 : p})`;
    }
    document.body.classList.toggle("scrolled", scrollY > 8);
    if (!spyTargets.length) return;
    const y = scrollY + 120;
    let cur = null;
    for (const t of spyTargets) if (t.getBoundingClientRect().top + scrollY <= y) cur = t;
    spyLinks.forEach((a) => a.classList.toggle("active", !!cur && a.getAttribute("href") === "#" + cur.id));
  }

  /* ---------------- glosario ---------------- */
  function initGlossary() {
    const gs = $("#glosSearch"); if (!gs) return;
    const norm = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    gs.addEventListener("input", () => {
      const q = norm(gs.value.trim());
      $$(".glos-letter").forEach((g) => {
        let any = false;
        $$("dt", g).forEach((dt) => {
          const dd = dt.nextElementSibling;
          const show = !q || norm(dt.textContent + " " + dd.textContent).includes(q);
          dt.hidden = dd.hidden = !show; if (show) any = true;
        });
        g.hidden = !any;
      });
    });
  }

  /* ---------------- deslizadores en las calculadoras ---------------- */
  function niceMax(v, step) {
    const target = Math.max(v * 3, step * 20);
    const mag = Math.pow(10, Math.floor(Math.log10(target)));
    return Math.ceil(target / mag) * mag;
  }
  function initSliders() {
    $$(".calc input[type=number]").forEach((inp) => {
      const step = parseFloat(inp.step) || 1;
      const val = parseFloat(inp.value) || 0;
      if (step < 25 && !inp.dataset.max) return; // campos pequeños (edad, hijos, años…): solo número
      const min = parseFloat(inp.min) || 0;
      const max = inp.dataset.max ? parseFloat(inp.dataset.max) : inp.max ? parseFloat(inp.max) : niceMax(val, step);
      if (max - min < step * 4) return;
      const r = document.createElement("input");
      r.type = "range"; r.min = min; r.max = max; r.step = step; r.value = val;
      r.tabIndex = -1; r.setAttribute("aria-hidden", "true"); r.className = "slider";
      const paint = () => r.style.setProperty("--p", ((Math.min(max, parseFloat(r.value)) - min) / (max - min)) * 100 + "%");
      r.addEventListener("input", () => { inp.value = r.value; paint(); inp.dispatchEvent(new Event("input", { bubbles: true })); });
      const sync = () => { const v = parseFloat(inp.value); if (!isNaN(v)) { r.value = Math.min(max, Math.max(min, v)); paint(); } };
      inp.addEventListener("input", sync); inp.addEventListener("change", sync);
      inp.insertAdjacentElement("afterend", r); paint();
    });
    // la restauración de campos rellena los números después de cargar: re-sincroniza
    setTimeout(() => $$(".calc input[type=number]").forEach((i) => i.dispatchEvent(new Event("change"))), 400);
  }

  /* ---------------- portada: ¿adónde va tu sueldo? ---------------- */
  function initFlow() {
    const svg = $("#flowSvg"), sal = $("#flowSal"), out = $("#flowOut"), cc = $("#flowCcaa");
    if (!svg || !window.GUIA_irpf || !window.GUIA_DATA) return;
    const A = window.GUIA_DATA.irpf.autonomicas;
    cc.innerHTML = Object.entries(A).map(([k, v]) => `<option value="${k}">${v.nombre}</option>`).join("");
    const NS = "http://www.w3.org/2000/svg";
    const W = 560, H = 330, colX = [8, 222, 436], colW = 116, top = 26, gap = 10, usable = H - top - 8;
    function el(name, attrs, parent) {
      const e = document.createElementNS(NS, name);
      for (const k in attrs) e.setAttribute(k, attrs[k]);
      (parent || svg).appendChild(e); return e;
    }
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    function ribbon(x0, y0a, y0b, x1, y1a, y1b, cls) {
      const m = (x0 + x1) / 2;
      el("path", { d: `M${x0},${y0a} C${m},${y0a} ${m},${y1a} ${x1},${y1a} L${x1},${y1b} C${m},${y1b} ${m},${y0b} ${x0},${y0b} Z`, class: "rib " + cls });
    }
    function node(x, y, h, cls, label, value, align) {
      el("rect", { x, y, width: colW, height: Math.max(2, h), rx: 6, class: "nd " + cls });
      const tx = align === "end" ? x + colW - 10 : x + 10;
      if (h >= 30) {
        const t = el("text", { x: tx, y: y + 17, class: "nl " + cls, "text-anchor": align || "start" }); t.textContent = label;
        const v = el("text", { x: tx, y: y + 33, class: "nv " + cls, "text-anchor": align || "start" }); v.textContent = value;
      } else {
        const t = el("text", { x: tx, y: y + h / 2 + 4, class: "nl " + cls + " small", "text-anchor": align || "start" }); t.textContent = `${label} · ${value}`;
      }
    }
    function draw() {
      const bruto = parseFloat(sal.value);
      out.textContent = eur(bruto);
      sal.style.setProperty("--p", ((bruto - sal.min) / (sal.max - sal.min)) * 100 + "%");
      const r = window.GUIA_irpf({ bruto, ccaa: cc.value, edad: 35 });
      const neto = bruto - r.ss - r.cuota;
      const k = (usable - gap * 2) / bruto;
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      // títulos de columna
      [["Tu bruto", 0], ["Se reparte", 1], ["Neto: 50 / 30 / 20", 2]].forEach(([t, i]) => { const e = el("text", { x: colX[i] + (i === 2 ? colW : 0), y: 14, class: "colt", "text-anchor": i === 2 ? "end" : "start" }); e.textContent = t; });
      // columna 2: SS, IRPF, neto
      const parts = [["Seg. Social", r.ss, "c-ss"], ["IRPF", r.cuota, "c-tax"], ["Neto", neto, "c-net"]];
      let y = top, y0 = top; const pos = [];
      parts.forEach(([l, v, c]) => { const h = v * k; pos.push([y, h, y0]); y0 += h; y += h + gap; });
      // columna 3: 50/30/20 del neto
      const split = [["Necesidades", 0.5, "c-n1"], ["Deseos", 0.3, "c-n2"], ["Ahorro", 0.2, "c-n3"]];
      const netY = pos[2][0], netH = pos[2][1];
      // cintas
      parts.forEach(([l, v, c], i) => ribbon(colX[0] + colW, pos[i][2], pos[i][2] + pos[i][1], colX[1], pos[i][0], pos[i][0] + pos[i][1], c));
      let yy = top, acc = netY;
      split.forEach(([l, f, c]) => { const h = netH * f; ribbon(colX[1] + colW, acc, acc + h, colX[2], yy, yy + h, c); acc += h; yy += h + gap; });
      node(colX[0], top, bruto * k, "c-gross", "Bruto", eur(bruto));
      parts.forEach(([l, v, c], i) => node(colX[1], pos[i][0], pos[i][1], c, l, eur(v)));
      yy = top;
      split.forEach(([l, f, c]) => { const h = netH * f; node(colX[2], yy, h, c, l, eur((neto * f) / 12) + " al mes", "end"); yy += h + gap; });
      const sum = $("#flowSum");
      if (sum) sum.innerHTML = `Neto: <b>${eur(neto / 14)}</b> en 14 pagas · tipo medio de IRPF ${(r.tipoMedio).toFixed(1).replace(".", ",")} % · marginal ${String(r.marginal).replace(".", ",")} %`;
    }
    sal.addEventListener("input", draw); cc.addEventListener("change", draw);
    const p = document.createElement("p"); p.id = "flowSum"; p.className = "flow-sum"; svg.insertAdjacentElement("afterend", p);
    draw();
  }

  /* ---------------- arranque ---------------- */
  document.addEventListener("DOMContentLoaded", () => {
    views = $$(".view");
    initGlossary(); initSliders();
    try { initFlow(); } catch (e) { console.error("flow", e); }
    $("#menuBtn") && $("#menuBtn").addEventListener("click", (e) => toggleDrawer(e.currentTarget));
    $("#chaptersBtn") && $("#chaptersBtn").addEventListener("click", (e) => toggleDrawer(e.currentTarget));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeDrawer(); });
    document.addEventListener("click", (e) => {
      const a = e.target.closest("a[href^='#']");
      if (a && a.getAttribute("href") === location.hash) { e.preventDefault(); route(true); }
      else if (!e.target.closest(".topbar")) closeDrawer();
    });
    addEventListener("hashchange", () => route(true));
    addEventListener("scroll", onScroll, { passive: true });
    addEventListener("resize", onScroll);
    route(false);
    document.documentElement.classList.add("ready");
  });
  addEventListener("beforeprint", () => views.forEach((v) => v.classList.add("on")));
  addEventListener("afterprint", () => views.forEach((v) => v.classList.toggle("on", v === current)));
})();
