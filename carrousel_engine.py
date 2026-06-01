"""
carrousel_engine.py — Moteur du carrousel éditorial ReForm.

CHARTE (ne pas modifier ici sans raison) :
  - Palette STRICTE : noir #0A0A0A / blanc cassé #FAFAF7. Aucune couleur.
  - Typo : Fraunces (titres + corps) + JetBrains Mono (méta, eyebrows, footer).
  - Aucune décoration. Tout repose sur la typographie, les italiques,
    les contrastes et les fines lignes de séparation.
  - Logo ReForm haut-gauche (noir sur fond clair / blanc sur fond sombre),
    méta haut-droite, règle sous l'en-tête, footer signature en bas.
  - Format 1080×1350. Rythme clair / sombre au swipe.

USAGE : on ne touche PAS à ce fichier. On décrit un carrousel dans un
"deck" (voir exemple_vieilles_casseroles.py) puis on appelle render(deck).

Dépendances : playwright (+ chromium). Voir INSTRUCTIONS.md.
"""

import os, base64
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- logos
def _logo_b64(dark):
    name = "reform_logo_white.png" if dark else "reform_logo_black.png"
    with open(os.path.join(HERE, name), "rb") as f:
        return base64.b64encode(f.read()).decode()


# ---------------------------------------------------------------- CSS
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,500;0,9..144,600;0,9..144,900;1,9..144,300;1,9..144,400;1,9..144,600&family=JetBrains+Mono:wght@400;500;700&display=swap');
@page { size:1080px 1350px; margin:0; }
*{ margin:0; padding:0; box-sizing:border-box; -webkit-print-color-adjust:exact; print-color-adjust:exact; }
:root{ --noir:#0A0A0A; --blanc:#FAFAF7; --serif:'Fraunces',Georgia,serif; --mono:'JetBrains Mono','Courier New',monospace; }
body{ font-family:var(--serif); }

.slide{ width:1080px; height:1350px; position:relative; overflow:hidden;
  background:var(--blanc); color:var(--noir); page-break-after:always; font-optical-sizing:auto; }
.slide:last-child{ page-break-after:auto; }
.slide.dark{ background:var(--noir); color:var(--blanc); }

.hd{ position:absolute; top:56px; left:90px; right:90px; display:flex;
  justify-content:space-between; align-items:flex-start; }
.logo{ height:58px; width:auto; display:block; }
.meta{ font-family:var(--mono); text-align:right; line-height:1.55; }
.m1{ display:block; font-size:17px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; }
.m2{ display:block; font-size:14px; font-weight:500; letter-spacing:.12em; text-transform:uppercase; opacity:.5; }

.rule{ border:0; height:1.5px; background:currentColor; opacity:.22; }
.rule.top{ position:absolute; top:152px; left:90px; right:90px; }
.rule.mid{ margin:6px 0 4px; }
.rule.list-end{ margin-top:0; }

.ft{ position:absolute; bottom:58px; left:90px; right:90px; display:flex;
  justify-content:space-between; font-family:var(--mono); font-size:15px;
  font-weight:600; letter-spacing:.16em; text-transform:uppercase; opacity:.5; }

.stage{ position:absolute; left:90px; right:90px; top:200px; bottom:150px;
  display:flex; flex-direction:column; }
.stage.center{ justify-content:center; gap:34px; }
.stage.between{ justify-content:space-between; }
.stage.top{ justify-content:flex-start; gap:30px; }
.stage.solo{ justify-content:center; align-items:center; }
.stage.solo .title{ text-align:center; }

.eyebrow{ font-family:var(--mono); font-size:22px; font-weight:500; letter-spacing:.22em;
  text-transform:uppercase; display:flex; align-items:center; gap:16px; }
.eyebrow .bar{ width:5px; height:24px; background:currentColor; }
.eyebrow .line{ width:46px; height:2px; background:currentColor; }

.title{ font-family:var(--serif); font-weight:400; font-size:78px; line-height:1.02; letter-spacing:-.02em; }
.title.xl{ font-size:96px; }
.title.sm{ font-size:66px; }
.title em{ font-style:italic; font-weight:300; }

.lead{ font-family:var(--serif); font-weight:400; font-size:30px; line-height:1.42; max-width:880px; }
.lead.it{ font-style:italic; }
.lead strong{ font-weight:700; }
.slidecount{ display:block; font-family:var(--mono); font-size:15px; font-weight:600;
  letter-spacing:.16em; opacity:.5; margin-top:22px; font-style:normal; }

.qmark{ font-family:var(--serif); font-weight:900; font-size:150px; line-height:.5; height:78px; display:block; }

.rows{ display:flex; flex-direction:column; gap:30px; margin-top:4px; }
.row{ display:grid; grid-template-columns:210px 1fr; gap:26px; align-items:baseline;
  border-top:1.5px solid currentColor; padding-top:22px; }
.rlabel{ font-family:var(--mono); font-weight:700; font-size:16px; letter-spacing:.1em; text-transform:uppercase; }
.rlabel .sub{ display:block; font-weight:500; font-size:13px; opacity:.5; margin-top:7px; }
.rname{ font-family:var(--serif); font-weight:600; font-size:34px; line-height:1.08; }
.rname em{ font-style:italic; font-weight:400; }
.rdesc{ font-family:var(--serif); font-style:italic; font-weight:400; font-size:23px; line-height:1.3; opacity:.78; margin-top:6px; }

.dlist{ display:flex; flex-direction:column; margin-top:2px; }
.ditem{ display:grid; grid-template-columns:96px 1fr; gap:24px; align-items:baseline;
  border-top:1.5px solid currentColor; padding:20px 0; }
.dnum{ font-family:var(--serif); font-style:italic; font-weight:400; font-size:44px; line-height:1; }
.dttl{ font-family:var(--serif); font-weight:600; font-size:29px; margin-bottom:5px; }
.ddesc{ font-family:var(--serif); font-weight:400; font-size:22px; line-height:1.32; opacity:.72; }

.cta{ display:flex; flex-direction:column; margin-top:6px; }
.cta .c{ display:grid; grid-template-columns:78px 1fr; gap:20px; align-items:center;
  border-top:1.5px solid currentColor; padding:18px 0; }
.cta .cn{ font-family:var(--mono); font-size:15px; font-weight:600; letter-spacing:.1em; opacity:.55; }
.cta .ct{ font-family:var(--serif); font-style:italic; font-weight:400; font-size:27px; }
"""


# ---------------------------------------------------------------- helpers
def _eyebrow(text, kind="bar"):
    if not text:
        return ""
    mark = {"bar": '<span class="bar"></span>',
            "line": '<span class="line"></span>',
            "dash": ""}.get(kind, "")
    txt = ("— " + text) if kind == "dash" else text
    return f'<div class="eyebrow">{mark}{txt}</div>'


def _frame(inner, *, dark, tag, stage, footer_left, meta_main, meta_sub):
    logo = _logo_b64(dark)
    cls = "slide" + (" dark" if dark else "")
    return f'''
<section class="{cls}">
  <div class="hd">
    <img class="logo" src="data:image/png;base64,{logo}"/>
    <div class="meta"><span class="m1">{meta_main}</span><span class="m2">{meta_sub}</span></div>
  </div>
  <hr class="rule top">
  <div class="stage {stage}">{inner}</div>
  <div class="ft"><span>{footer_left}</span><span>{tag}</span></div>
</section>'''


def _lead(s):
    if not s.get("lead"):
        return ""
    it = " it" if s.get("lead_italic") else ""
    extra = f'<span class="slidecount">{s["count"]}</span>' if s.get("count") else ""
    return f'<p class="lead{it}">{s["lead"]}{extra}</p>'


def _title(s):
    c = s.get("title_class", "")
    return f'<h2 class="title {c}">{s["title"]}</h2>'


# ---------------------------------------------------------------- slide types
def _cover(s, ctx):
    inner = (f'{_eyebrow(s.get("eyebrow",""), s.get("eyebrow_kind","dash"))}'
             f'<h1 class="title {s.get("title_class","xl")}">{s["title"]}</h1>'
             f'<hr class="rule mid">{_lead({**s, "lead_italic":True})}')
    return _frame(inner, dark=s.get("dark", False), tag=s.get("tag",""),
                  stage="between", footer_left=ctx["footer_left"],
                  meta_main=ctx["theme_meta"], meta_sub=ctx["year"])


def _quote(s, ctx):
    inner = f'<span class="qmark">”</span>{_title(s)}{_lead(s)}'
    return _frame(inner, dark=s.get("dark", True), tag=s.get("tag",""),
                  stage="top", footer_left=ctx["footer_left"],
                  meta_main=ctx["num"], meta_sub=s.get("tag",""))


def _statement(s, ctx):
    inner = (f'{_eyebrow(s.get("eyebrow",""), s.get("eyebrow_kind","line"))}'
             f'{_title(s)}{_lead(s)}')
    return _frame(inner, dark=s.get("dark", False), tag=s.get("tag",""),
                  stage="center", footer_left=ctx["footer_left"],
                  meta_main=ctx["num"], meta_sub=s.get("tag",""))


def _rows(s, ctx):
    body = ""
    for row in s["rows"]:
        lab, sub, name, em, desc = row
        emhtml = f' <em>{em}</em>' if em else ""
        body += (f'<div class="row"><div class="rlabel">{lab}'
                 f'<span class="sub">{sub}</span></div>'
                 f'<div><div class="rname">{name}{emhtml}</div>'
                 f'<div class="rdesc">{desc}</div></div></div>')
    inner = (f'{_eyebrow(s.get("eyebrow",""), s.get("eyebrow_kind","bar"))}'
             f'<h2 class="title {s.get("title_class","sm")}">{s["title"]}</h2>'
             f'<div class="rows">{body}</div>')
    return _frame(inner, dark=s.get("dark", True), tag=s.get("tag",""),
                  stage="top", footer_left=ctx["footer_left"],
                  meta_main=ctx["num"], meta_sub=s.get("tag",""))


def _list(s, ctx):
    body = ""
    for num, ttl, desc in s["items"]:
        body += (f'<div class="ditem"><div class="dnum">{num}</div>'
                 f'<div><div class="dttl">{ttl}</div>'
                 f'<div class="ddesc">{desc}</div></div></div>')
    inner = (f'{_eyebrow(s.get("eyebrow",""), s.get("eyebrow_kind","bar"))}'
             f'<h2 class="title {s.get("title_class","sm")}">{s["title"]}</h2>'
             f'<div class="dlist">{body}<hr class="rule list-end"></div>')
    return _frame(inner, dark=s.get("dark", True), tag=s.get("tag",""),
                  stage="top", footer_left=ctx["footer_left"],
                  meta_main=ctx["num"], meta_sub=s.get("tag",""))


def _cta(s, ctx):
    body = ""
    for n, t in s["cta"]:
        body += f'<div class="c"><div class="cn">{n}</div><div class="ct">{t}</div></div>'
    inner = (f'{_eyebrow(s.get("eyebrow",""), s.get("eyebrow_kind","line"))}'
             f'{_title(s)}{_lead(s)}<div class="cta">{body}</div>')
    return _frame(inner, dark=s.get("dark", True), tag=s.get("tag",""),
                  stage="top", footer_left=ctx["footer_left"],
                  meta_main=ctx["num"], meta_sub=s.get("tag",""))


def _closing(s, ctx):
    inner = f'<h2 class="title {s.get("title_class","xl")}">{s["title"]}</h2>'
    return _frame(inner, dark=s.get("dark", True), tag=s.get("tag",""),
                  stage="solo", footer_left=ctx["footer_left"],
                  meta_main=ctx["num"], meta_sub=s.get("tag",""))


BUILDERS = {"cover": _cover, "quote": _quote, "statement": _statement,
            "rows": _rows, "list": _list, "cta": _cta, "closing": _closing}


# ---------------------------------------------------------------- build + render
def build_html(deck):
    total = deck.get("total", len(deck["slides"]))
    parts = []
    for i, s in enumerate(deck["slides"], start=1):
        ctx = {"footer_left": deck.get("footer_left", "REFORM · STRATÉGIE IA"),
               "theme_meta": deck.get("theme_meta", "REFORM"),
               "year": deck.get("year", "REFORM · 2026"),
               "num": f"{i:02d} / {total:02d}"}
        parts.append(BUILDERS[s["type"]](s, ctx))
    return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">'
            f'<style>{CSS}</style></head><body>{"".join(parts)}</body></html>')


def render(deck, out_path=None, keep_html=False):
    """Génère le PDF du carrousel décrit par `deck`. Retourne le chemin du PDF."""
    out_path = out_path or deck.get("out", "carrousel.pdf")
    out_path = os.path.abspath(out_path)
    html_path = out_path.rsplit(".", 1)[0] + ".html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(build_html(deck))
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto("file://" + html_path)
        pg.wait_for_timeout(3000)  # chargement des Google Fonts
        pg.pdf(path=out_path, width="1080px", height="1350px",
               print_background=True, prefer_css_page_size=True)
        b.close()
    if not keep_html:
        try:
            os.remove(html_path)
        except OSError:
            pass  # nettoyage best-effort : ne bloque jamais un rendu réussi
    print("PDF généré :", out_path)
    return out_path
