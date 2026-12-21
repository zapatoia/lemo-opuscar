#!/usr/bin/env python3
"""Construye la guía en un único HTML autocontenido: dist/guia-finanzas-espana-2027.html"""
import html
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
SRC, RES, DIST = ROOT / "src", ROOT / "research", ROOT / "dist"

CHAPTERS = [
    ("01-irpf", "irpf", "IRPF y la declaración de la renta", "Cómo funciona el impuesto y cómo pagar lo justo", ["c-neto"]),
    ("06-trabajo", "trabajo", "Nómina, paro y autónomos", "Bruto, neto, despido, prestaciones y cuota de autónomo", ["c-neto", "c-autonomo"]),
    ("03-ahorro", "ahorro", "Presupuesto y ahorro", "Dónde guardar el dinero y cómo ahorrar sin pensarlo", ["c-presupuesto"]),
    ("02-invertir", "invertir", "Invertir a largo plazo", "Fondos indexados, comisiones, fiscalidad y errores", ["c-interes"]),
    ("04-vivienda", "vivienda", "Vivienda: comprar o alquilar", "Hipotecas, impuestos por comunidad y la Ley de Vivienda", ["c-hipoteca", "c-amort", "c-alquiler"]),
    ("05-jubilacion", "jubilacion", "Jubilación", "Pensión pública, planes de pensiones y cómo cubrir la brecha", ["c-pension", "c-plan"]),
    ("07-proteccion", "proteccion", "Deudas, seguros y estafas", "Salir de deudas, qué seguros valen la pena y cómo no caer", ["c-deudas"]),
    ("08-etapas", "etapas", "Por etapas de la vida", "Qué hacer con el dinero en cada momento", []),
]
CALC_NAMES = {
    "c-neto": "Sueldo neto", "c-presupuesto": "Presupuesto", "c-interes": "Interés compuesto", "c-hipoteca": "Hipoteca",
    "c-amort": "Amortizar", "c-alquiler": "Alquilar o comprar", "c-pension": "Pensión", "c-plan": "Plan vs fondo",
    "c-deudas": "Deudas", "c-autonomo": "Autónomo",
}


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


def chapter_html(key, cid, title, sub, calcs, n):
    path = RES / f"{key}.md"
    if not path.exists():
        return None, []
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"^\s*# .*\n", "", text, count=1)  # el título lo ponemos nosotros
    # Quita la entradilla que repite el nombre de la guía, conservando el resto
    text = re.sub(r"^\s*([*_])Gu[ií]a pr[aá]ctica de finanzas personales[^.]*\.\s*", r"\1", text, count=1, flags=re.I)
    body = md_to_html(text)
    body = re.sub(r"\(?⚠\uFE0F?\)?", '<span class="pend" title="Dato pendiente de confirmar en la fuente oficial">⚠</span>', body)
    # Tablas con scroll horizontal
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # Enlaces externos en pestaña nueva
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
    # Enlaces desnudos en texto (URLs sin markdown)
    # Caja "Lo esencial": bloque blockquote o sección h2 que contiene "esencial"
    m = re.search(r"<h2[^>]*>[^<]*[Ee]sencial[^<]*</h2>(.*?)(?=<h2)", body, re.S)
    if m:
        body = body.replace(m.group(0), f'<div class="essentials">{m.group(0)}</div>', 1)
    else:
        body = re.sub(r"<blockquote>(\s*<p><strong>Lo esencial.*?)</blockquote>", r'<div class="essentials">\1</div>', body, count=1, flags=re.S)
    # Fuentes al final, plegadas
    m = re.search(r"<h2[^>]*>\s*(Fuentes[^<]*)</h2>(.*)$", body, re.S)
    if m:
        body = body[: m.start()] + f'<details class="sources-box"><summary>{m.group(1)}</summary><div class="sources">{m.group(2)}</div></details>'
    # ids para los h2 y subíndice
    subs = []

    def add_id(mo):
        t = re.sub("<[^>]+>", "", mo.group(1))
        sid = f"{cid}-{slug(t)}"
        subs.append((sid, html.unescape(t)))
        return f'<h2 id="{sid}">{mo.group(1)}</h2>'

    body = re.sub(r"<h2>(.*?)</h2>", add_id, body)
    chips = "".join(f'<a class="chip" href="#{c}">Calculadora: {CALC_NAMES[c]}</a>' for c in calcs)
    out = f'''<section class="chapter" id="{cid}">
<div class="prose">
<div class="chapter-head"><span class="n">{n}</span><h1>{html.escape(title)}</h1></div>
<p style="color:var(--ink-2);margin-top:-6px">{html.escape(sub)}</p>
{f'<div class="chapter-calcs">{chips}</div>' if chips else ''}
{body}
<a class="backtop" href="#top">↑ Volver al inicio</a>
</div></section>'''
    return out, subs


def glossary_html():
    p = RES / "90-glosario.json"
    if not p.exists():
        return ""
    items = json.loads(p.read_text(encoding="utf-8"))
    items.sort(key=lambda x: slug(x["termino"]))
    dl = "".join(f"<dt>{html.escape(i['termino'])}</dt><dd>{html.escape(i['definicion'])}</dd>" for i in items)
    return f'''<section class="chapter" id="glosario"><div class="prose"><h1>Glosario</h1>
<p>{len(items)} términos que te vas a encontrar en bancos, nóminas y Hacienda, explicados sin jerga.</p>
<input class="search" id="glosSearch" type="search" placeholder="Busca un término: TAE, Euríbor, MEI…" aria-label="Buscar en el glosario">
<dl class="glossary">{dl}</dl></div></section>'''


def calendar_html():
    p = RES / "91-calendario.md"
    if not p.exists():
        return ""
    text = re.sub(r"^\s*# .*\n", "", p.read_text(encoding="utf-8"), count=1)
    body = md_to_html(text).replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
    m = re.search(r"<h2[^>]*>\s*(Fuentes[^<]*)</h2>(.*)$", body, re.S)
    if m:
        body = body[: m.start()] + f'<details class="sources-box"><summary>{m.group(1)}</summary><div class="sources">{m.group(2)}</div></details>'
    return f'<section class="chapter" id="calendario"><div class="prose"><h1>Calendario financiero 2027</h1>{body}</div></section>'


def main():
    DIST.mkdir(exist_ok=True)
    data = json.loads((SRC / "data.json").read_text(encoding="utf-8"))
    data.pop("_estado", None)
    chapters, toc = [], []
    for n, (key, cid, title, sub, calcs) in enumerate(CHAPTERS, 1):
        h, subs = chapter_html(key, cid, title, sub, calcs, n)
        if h:
            chapters.append(h)
            toc.append((n, cid, title, sub))
    plan = (SRC / "plan.html").read_text(encoding="utf-8") if (SRC / "plan.html").exists() else ""
    tpl = (SRC / "template.html").read_text(encoding="utf-8")
    toc_html = "".join(f'<li><a href="#{cid}"><span class="num">{n}</span>{html.escape(t)}</a></li>' for n, cid, t, s in toc)
    cards = "".join(f'<a class="card" href="#{cid}"><b>{n}. {html.escape(t)}</b><span>{html.escape(s)}</span></a>' for n, cid, t, s in toc)
    extra_toc = []
    if plan:
        extra_toc.append(("plan", "Plan de acción"))
    extra_toc.append(("calculadoras", "Calculadoras"))
    cal = calendar_html()
    if cal:
        extra_toc.append(("calendario", "Calendario 2027"))
    glos = glossary_html()
    if glos:
        extra_toc.append(("glosario", "Glosario"))
    calc_toc = "".join(f'<li><a href="#{k}">{v}</a></li>' for k, v in CALC_NAMES.items())
    out = (tpl.replace("{{CSS}}", (SRC / "style.css").read_text(encoding="utf-8"))
           .replace("{{TOC}}", toc_html)
           .replace("{{TOC_EXTRA}}", "".join(f'<li><a href="#{k}">{v}</a></li>' for k, v in extra_toc))
           .replace("{{TOC_CALCS}}", calc_toc)
           .replace("{{CARDS}}", cards)
           .replace("{{PLAN}}", plan)
           .replace("{{CHAPTERS}}", "\n".join(chapters))
           .replace("{{CALCS}}", (SRC / "calcs.html").read_text(encoding="utf-8"))
           .replace("{{CALENDAR}}", cal)
           .replace("{{GLOSSARY}}", glos)
           .replace("{{DATA}}", json.dumps(data, ensure_ascii=False))
           .replace("{{JS}}", (SRC / "calc.js").read_text(encoding="utf-8")))
    figs = json.loads((SRC / "figs.json").read_text(encoding="utf-8"))
    figs_html = '<div class="figs" aria-label="Cifras clave">' + "".join(
        f'<div class="fig"><b>{html.escape(f["v"])}</b><span>{html.escape(f["k"])}</span><small>{html.escape(f["d"])}</small></div>' for f in figs) + "</div>"
    out = out.replace("{{FIGS}}", figs_html)
    # ids estables en los campos de las calculadoras (los necesita la restauración de campos)
    def ids(m):
        sec = m.group(0)
        cid = m.group(1)
        return re.sub(r'<(input|select)([^>]*?) name="([a-zA-Z0-9]+)"', lambda mm: f'<{mm.group(1)}{mm.group(2)} id="{cid}-{mm.group(3)}" name="{mm.group(3)}"', sec)
    out = re.sub(r'<div class="calc" id="(c-[a-z]+)">.*?(?=<div class="calc" id=|</section>)', ids, out, flags=re.S)
    hot = (SRC / "hot.js").read_text(encoding="utf-8").strip()
    out = out.replace("</body>", f'<script type="module">{hot}</script>\n</body>')
    target = DIST / "guia-finanzas-espana-2027.html"
    target.write_text(out, encoding="utf-8")
    print(f"OK {target} ({len(out)//1024} KB, {len(chapters)} capítulos)")


if __name__ == "__main__":
    main()
