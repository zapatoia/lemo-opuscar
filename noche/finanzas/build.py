#!/usr/bin/env python3
"""Construye «Cuentas Claras» en un único HTML autocontenido: dist/guia-finanzas-espana-2027.html

Uso: python3 build.py
"""
import html
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
SRC, RES, DIST = ROOT / "src", ROOT / "research", ROOT / "dist"

BRAND = "Cuentas Claras"
EDITION = "Edición 2027"
UPDATED = "21 de diciembre de 2026"

# (fichero, id, título, subtítulo, calculadoras relacionadas, icono)
CHAPTERS = [
    ("01-irpf", "irpf", "IRPF y la declaración de la renta", "Cómo funciona el impuesto, qué puedes deducir y cómo no pagar de más.", ["c-neto"], "irpf"),
    ("06-trabajo", "trabajo", "Nómina, paro y autónomos", "Del bruto al neto, el despido, el paro y la cuota de autónomo por ingresos reales.", ["c-neto", "c-autonomo"], "trabajo"),
    ("03-ahorro", "ahorro", "Presupuesto y ahorro", "Un sistema para ahorrar sin pensarlo y dónde guardar el dinero para que no pierda valor.", ["c-presupuesto"], "ahorro"),
    ("02-invertir", "invertir", "Invertir a largo plazo", "Fondos indexados, comisiones, impuestos y los errores que más dinero cuestan.", ["c-interes"], "invertir"),
    ("04-vivienda", "vivienda", "Vivienda: comprar o alquilar", "Hipotecas, impuestos de cada comunidad, la Ley de Vivienda y cómo decidir.", ["c-hipoteca", "c-amort", "c-alquiler"], "vivienda"),
    ("05-jubilacion", "jubilacion", "Jubilación", "Qué pensión te espera, planes de pensiones y cómo cubrir la diferencia.", ["c-pension", "c-plan"], "jubilacion"),
    ("07-proteccion", "proteccion", "Deudas, seguros y estafas", "Salir de deudas, qué seguros valen la pena y qué hacer si te estafan.", ["c-deudas"], "proteccion"),
    ("08-etapas", "etapas", "Por etapas de la vida", "Qué hacer con el dinero en cada momento: del primer sueldo a la jubilación.", [], "etapas"),
]
CALCS = [
    ("c-neto", "Sueldo neto", "Del bruto a lo que cobras", "trabajo"),
    ("c-presupuesto", "Presupuesto", "Reparto y fondo de emergencia", "ahorro"),
    ("c-interes", "Interés compuesto", "Cuánto crece lo que inviertes", "invertir"),
    ("c-hipoteca", "Hipoteca", "Cuota, impuestos y total", "vivienda"),
    ("c-amort", "Amortizar", "¿Cuota o plazo?", "vivienda"),
    ("c-alquiler", "Alquilar o comprar", "Tu patrimonio en 20 años", "vivienda"),
    ("c-pension", "Pensión pública", "Una primera estimación", "jubilacion"),
    ("c-plan", "Plan o fondo", "Qué te deja más dinero", "jubilacion"),
    ("c-deudas", "Salir de deudas", "Avalancha o bola de nieve", "proteccion"),
    ("c-autonomo", "Autónomo", "Cuota, IRPF y neto", "irpf"),
]

# Iconos de línea, 48×48, trazo con currentColor
ICONS = {
    "irpf": '<rect x="10" y="6" width="28" height="36" rx="3"/><path d="M16 16h16M16 23h16M16 30h8"/><circle cx="33" cy="34" r="7" fill="var(--paper)"/><path d="M30 37l6-6M30.5 31.5h.01M35.5 36.5h.01"/>',
    "trabajo": '<rect x="6" y="15" width="36" height="25" rx="3"/><path d="M18 15v-4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v4M6 25h36M22 25v4h4v-4"/>',
    "ahorro": '<path d="M12 18h24l-2 22a2 2 0 0 1-2 2H16a2 2 0 0 1-2-2z"/><path d="M15 18c0-6 4-10 9-10s9 4 9 10"/><path d="M20 30h8M24 26v8"/>',
    "invertir": '<path d="M6 40h36"/><path d="M9 33l9-9 7 6 14-15"/><path d="M31 15h8v8"/>',
    "vivienda": '<path d="M7 22L24 8l17 14"/><path d="M11 19v21h26V19"/><rect x="20" y="28" width="8" height="12"/>',
    "jubilacion": '<circle cx="24" cy="24" r="17"/><path d="M24 13v11l7 5"/>',
    "proteccion": '<path d="M24 6l15 5v11c0 10-6.5 17-15 20-8.5-3-15-10-15-20V11z"/><path d="M17 24l5 5 9-10"/>',
    "etapas": '<circle cx="10" cy="36" r="3"/><circle cx="24" cy="24" r="3"/><circle cx="38" cy="12" r="3"/><path d="M12.5 34l9-8M26.5 22l9-8"/>',
    "plan": '<rect x="9" y="7" width="30" height="35" rx="3"/><path d="M16 18l3 3 6-6M16 30l3 3 6-6M29 19h4M29 31h4"/>',
    "calc": '<rect x="10" y="5" width="28" height="38" rx="3"/><rect x="15" y="10" width="18" height="8" rx="1"/><path d="M16 25h.01M24 25h.01M32 25h.01M16 31h.01M24 31h.01M32 31h.01M16 37h.01M24 37h.01M32 37h.01"/>',
    "calendario": '<rect x="7" y="10" width="34" height="31" rx="3"/><path d="M7 19h34M16 6v8M32 6v8M14 27h4M22 27h4M30 27h4M14 34h4M22 34h4"/>',
    "glosario": '<path d="M9 9h12a5 5 0 0 1 5 5v26a4 4 0 0 0-4-4H9zM39 9H27a5 5 0 0 0-5 5v26a4 4 0 0 1 4-4h13z"/>',
}


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


LIST_RE = re.compile(r"^\s*([-*+]|\d+[.)])\s+")


def fix_lists(text: str) -> str:
    """Python-Markdown exige una línea en blanco antes de una lista; los textos a menudo no la ponen."""
    out, prev = [], ""
    for line in text.split("\n"):
        if LIST_RE.match(line) and prev.strip() and not LIST_RE.match(prev) and not prev.lstrip().startswith(("|", ">")) and not prev.startswith((" ", "\t")):
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def md_to_html(text: str) -> str:
    text = fix_lists(text)
    return markdown.markdown(text, extensions=["tables", "sane_lists", "attr_list", "fenced_code"], output_format="html5")


def slug(s: str) -> str:
    s = s.lower()
    for a, b in zip("áéíóúüñ", "aeiouun"):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60]


def post(body: str) -> str:
    """Retoques comunes del HTML de un capítulo."""
    body = re.sub(r"\(?⚠\uFE0F?\)?", '<span class="pend" title="Dato pendiente de confirmar en la fuente oficial">⚠</span>', body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
    # Casillas de verificación de las listas «- [ ]»
    body = re.sub(r"<li>\s*(<p>)?\s*\[[ xX]?\]\s*", r'<li class="todo">\1<span class="box" aria-hidden="true"></span>', body)
    # Fuentes plegadas
    m = re.search(r"<h2[^>]*>\s*(Fuentes[^<]*)</h2>(.*)$", body, re.S)
    if m:
        body = body[: m.start()] + f'<details class="sources-box"><summary>{m.group(1)}</summary><div class="sources">{m.group(2)}</div></details>'
    return body


def count_words(text: str) -> int:
    return len(re.sub(r"\(https?://[^)]+\)", "", text.split("## Fuentes")[0]).split())


def chapter_html(key, cid, title, sub, calcs, ico, n, prev_ch, next_ch):
    path = RES / f"{key}.md"
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"^\s*# .*\n", "", text, count=1)
    text = re.sub(r"^\s*([*_])Gu[ií]a pr[aá]ctica de finanzas personales[^.]*\.\s*", r"\1", text, count=1, flags=re.I)
    minutes = max(1, round(count_words(text) / 230))
    body = post(md_to_html(text))
    # «Lo esencial»: blockquote inicial o sección h2
    body, k = re.subn(r"<blockquote>\s*<p><strong>Lo esencial[^<]*</strong>\s*</p>(.*?)</blockquote>",
                      r'<aside class="essentials"><div class="ess-head">Lo esencial en 30 segundos</div>\1</aside>', body, count=1, flags=re.S)
    if not k:
        body = re.sub(r"<h2>[^<]*[Ee]sencial[^<]*</h2>(.*?)(?=<h2)", r'<aside class="essentials"><div class="ess-head">Lo esencial en 30 segundos</div>\1</aside>', body, count=1, flags=re.S)
    # Entradilla en cursiva al principio → nota de fecha
    body = re.sub(r"^\s*<p><em>(.*?)</em></p>", r'<p class="dateline">\1</p>', body, count=1, flags=re.S)

    # «Errores típicos»: tarjetas
    def errores(m):
        inner = re.sub(r"<li>", '<li class="err">', m.group(2))
        return f'<h2>{m.group(1)}</h2><div class="errors">{inner}</div>'
    body = re.sub(r"<h2>([^<]*Errores[^<]*)</h2>(.*?)(?=<h2|<details class=\"sources-box\"|$)", errores, body, count=1, flags=re.S)
    subs = []

    def add_id(mo):
        t = re.sub("<[^>]+>", "", mo.group(1))
        t_clean = re.sub(r"^\s*\d+[.)]\s*", "", html.unescape(t))
        sid = f"{cid}-{slug(t_clean)}"
        subs.append((sid, t_clean))
        return f'<h2 id="{sid}">{html.escape(t_clean)}</h2>'

    body = re.sub(r"<h2>(.*?)</h2>", add_id, body)
    real = [s for s in subs if not s[1].lower().startswith("fuentes")]
    in_ch = "".join(f'<li><a href="#{sid}">{html.escape(t)}</a></li>' for sid, t in real)
    names = {c[0]: c[1] for c in CALCS}
    chips = "".join(f'<a class="chip" href="#{c}">{icon("calc", "chip-ico")}{names[c]}</a>' for c in calcs)
    nav = '<nav class="pager">'
    nav += f'<a class="prev" href="#{prev_ch[1]}"><small>Anterior</small><b>{html.escape(prev_ch[2])}</b></a>' if prev_ch else '<a class="prev" href="#plan"><small>Anterior</small><b>Plan de acción</b></a>'
    nav += f'<a class="next" href="#{next_ch[1]}"><small>Siguiente</small><b>{html.escape(next_ch[2])}</b></a>' if next_ch else '<a class="next" href="#calculadoras"><small>Siguiente</small><b>Calculadoras</b></a>'
    nav += "</nav>"
    sec = f'''<section class="view chapter" id="{cid}" data-title="{html.escape(title)}">
<header class="opener">
  <div class="opener-in">
    <div class="opener-text">
      <div class="ch-num">Capítulo {n}</div>
      <h1>{html.escape(title)}</h1>
      <p class="ch-sub">{html.escape(sub)}</p>
      <div class="ch-meta"><span>{minutes} min de lectura</span><span>{len(real)} apartados</span><span>Actualizado el {UPDATED}</span></div>
      {f'<div class="chips">{chips}</div>' if chips else ''}
    </div>
    <div class="opener-art" aria-hidden="true"><span class="big-n">{n}</span>{icon(ico, "big-ico")}</div>
  </div>
</header>
<div class="ch-body">
  <aside class="in-ch"><div class="in-ch-in"><b>En este capítulo</b><ol>{in_ch}</ol></div></aside>
  <article class="prose">{body}{nav}</article>
</div>
</section>'''
    return sec, (n, cid, title, sub, ico, minutes)


def glossary_html():
    p = RES / "90-glosario.json"
    if not p.exists():
        return "", 0
    items = json.loads(p.read_text(encoding="utf-8"))
    items.sort(key=lambda x: slug(x["termino"]))
    letters = {}
    for i in items:
        letters.setdefault(slug(i["termino"])[:1].upper(), []).append(i)
    body = "".join(
        f'<div class="glos-letter" id="glos-{L.lower()}"><h3>{L}</h3><dl>'
        + "".join(f"<dt>{html.escape(i['termino'])}</dt><dd>{html.escape(i['definicion'])}</dd>" for i in its) + "</dl></div>"
        for L, its in letters.items())
    az = "".join(f'<a href="#glos-{L.lower()}">{L}</a>' for L in letters)
    return f'''<section class="view page" id="glosario" data-title="Glosario">
<header class="page-head"><div class="page-head-in"><div><div class="ch-num">Herramientas</div><h1>Glosario</h1><p class="ch-sub">{len(items)} términos de bancos, nóminas y Hacienda, explicados sin jerga.</p></div>{icon("glosario", "big-ico")}</div></header>
<div class="page-body"><div class="glos-tools"><input class="search" id="glosSearch" type="search" placeholder="Busca un término: TAE, Euríbor, MEI…" aria-label="Buscar en el glosario"><nav class="az">{az}</nav></div>
<div class="glossary">{body}</div></div></section>''', len(items)


def calendar_html():
    p = RES / "91-calendario.md"
    if not p.exists():
        return ""
    text = re.sub(r"^\s*# .*\n", "", p.read_text(encoding="utf-8"), count=1)
    body = post(md_to_html(text))
    return f'''<section class="view page" id="calendario" data-title="Calendario 2027">
<header class="page-head"><div class="page-head-in"><div><div class="ch-num">Herramientas</div><h1>Calendario financiero 2027</h1><p class="ch-sub">Las fechas que te conviene tener apuntadas: Hacienda, Seguridad Social, Tesoro y tu propio bolsillo.</p></div>{icon("calendario", "big-ico")}</div></header>
<div class="page-body"><article class="prose wide">{body}</article></div></section>'''


def main():
    DIST.mkdir(exist_ok=True)
    data = json.loads((SRC / "data.json").read_text(encoding="utf-8"))
    data.pop("_estado", None)
    chapters, meta = [], []
    for i, (key, cid, title, sub, calcs, ico) in enumerate(CHAPTERS):
        prev_ch = CHAPTERS[i - 1] if i > 0 else None
        next_ch = CHAPTERS[i + 1] if i + 1 < len(CHAPTERS) else None
        res = chapter_html(key, cid, title, sub, calcs, ico, i + 1, prev_ch, next_ch)
        if res:
            chapters.append(res[0])
            meta.append(res[1])
    total_min = sum(m[5] for m in meta)
    words = sum(count_words((RES / f"{c[0]}.md").read_text(encoding="utf-8")) for c in CHAPTERS if (RES / f"{c[0]}.md").exists())
    nav_ch = "".join(f'<li><a href="#{cid}"><span class="num">{n}</span>{html.escape(t)}</a></li>' for n, cid, t, s, ico, mins in meta)
    ch_cards = "".join(
        f'<a class="ch-card" href="#{cid}"><span class="top">{icon(ico)}<span class="n">{n:02d}</span></span><b>{html.escape(t)}</b><span class="d">{html.escape(s)}</span><span class="m">{mins} min de lectura</span></a>'
        for n, cid, t, s, ico, mins in meta)
    calc_cards = "".join(f'<a class="calc-card" href="#{c}">{icon(ic)}<b>{html.escape(t)}</b><span>{html.escape(d)}</span></a>' for c, t, d, ic in CALCS)
    figs = json.loads((SRC / "figs.json").read_text(encoding="utf-8"))
    figs_html = "".join(f'<div class="fig"><b>{html.escape(f["v"])}</b><span>{html.escape(f["k"])}</span><small>{html.escape(f["d"])}</small></div>' for f in figs)
    glos, n_terms = glossary_html()
    rep = {
        "{{CSS}}": (SRC / "style.css").read_text(encoding="utf-8"),
        "{{BRAND}}": BRAND, "{{EDITION}}": EDITION, "{{UPDATED}}": UPDATED,
        "{{NAV_CH}}": nav_ch, "{{CH_CARDS}}": ch_cards, "{{CALC_CARDS}}": calc_cards, "{{FIGS}}": figs_html,
        "{{PLAN}}": (SRC / "plan.html").read_text(encoding="utf-8"),
        "{{CHAPTERS}}": "\n".join(chapters), "{{CALCS}}": (SRC / "calcs.html").read_text(encoding="utf-8"),
        "{{CALENDAR}}": calendar_html(), "{{GLOSSARY}}": glos,
        "{{N_WORDS}}": f"{round(words / 1000)}.000", "{{N_HOURS}}": str(round(total_min / 60)),
        "{{N_TERMS}}": str(n_terms), "{{N_CH}}": str(len(meta)), "{{N_CALCS}}": str(len(CALCS)),
        "{{ICON_PLAN}}": icon("plan", "big-ico"), "{{ICON_CALC}}": icon("calc", "big-ico"),
        "{{DATA}}": json.dumps(data, ensure_ascii=False),
        "{{JS}}": (SRC / "calc.js").read_text(encoding="utf-8") + "\n" + (SRC / "app.js").read_text(encoding="utf-8"),
    }
    out = (SRC / "template.html").read_text(encoding="utf-8")
    for k, v in rep.items():
        out = out.replace(k, v)

    # ids estables en los campos de las calculadoras (los necesita la restauración de campos)
    def ids(m):
        cid = m.group(1)
        return re.sub(r'<(input|select)([^>]*?) name="([a-zA-Z0-9]+)"', lambda mm: f'<{mm.group(1)}{mm.group(2)} id="{cid}-{mm.group(3)}" name="{mm.group(3)}"', m.group(0))
    out = re.sub(r'<div class="calc" id="(c-[a-z]+)">.*?(?=<div class="calc" id=|</section>)', ids, out, flags=re.S)
    hot = (SRC / "hot.js").read_text(encoding="utf-8").strip()
    out = out.replace("</body>", f'<script type="module">{hot}</script>\n</body>')
    left = re.findall(r"\{\{[A-Z_]+\}\}", out)
    assert not left, f"marcadores sin sustituir: {left}"
    target = DIST / "guia-finanzas-espana-2027.html"
    target.write_text(out, encoding="utf-8")
    print(f"OK {target} ({len(out)//1024} KB, {len(chapters)} capítulos, {words} palabras, {total_min} min)")


if __name__ == "__main__":
    main()
