#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Íconos de pestaña, vista previa y retoques estéticos del sitio de Teoría EM (idempotente).
  - favicon.svg, favicon-16/32.png, apple-touch-icon.png, icon-192/512.png, og-image.png, site.webmanifest
  - en cada página: enlaces a los íconos, theme-color (claro/oscuro), og:image y twitter:card
  - retoques CSS (marcadores estetica:inicio/fin): marca en el menú lateral, portada con onda, títulos equilibrados,
    realce de selección y de foco, desplazamiento suave (respeta prefers-reduced-motion)
Uso (desde la carpeta del repo):  python3 add_iconos_em.py        (necesita playwright para los PNG)
      python3 add_iconos_em.py --quitar"""
import os, re, sys
BASE = "https://elodiestrupiechonski.github.io/Teoria-Electromagnetica/"
NAVY, ORA, TEAL = "#1F3864", "#C1571B", "#1B7F8C"
SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="13" fill="{NAVY}"/><path d="M6 22c6-12 12-12 18 0s12 12 18 0 10-10 16-2" fill="none" stroke="{ORA}" stroke-width="4" stroke-linecap="round"/><path d="M6 34c6-12 12-12 18 0s12 12 18 0 10-10 16-2" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M6 46c6-12 12-12 18 0s12 12 18 0 10-10 16-2" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round"/></svg>'''
MANIFEST = '''{
  "name": "Teoría Electromagnética: exploradores interactivos",
  "short_name": "Teoría EM",
  "description": "Exploradores interactivos del curso de Teoría Electromagnética, ENES Juriquilla, UNAM",
  "start_url": "./index.html", "scope": "./", "display": "browser",
  "background_color": "#f3f1ec", "theme_color": "#1F3864", "lang": "es",
  "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}]
}
'''
I1, F1 = "<!-- iconos:inicio -->", "<!-- iconos:fin -->"
I2, F2 = "<!-- estetica:inicio -->", "<!-- estetica:fin -->"
ICONOS = f'''{I1}
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#f3f1ec" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f1117" media="(prefers-color-scheme: dark)">
<meta property="og:image" content="{BASE}og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Exploradores interactivos de Teoría Electromagnética, ENES Juriquilla, UNAM">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}og-image.png">
{F1}
'''
WAVE = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 240 120'%3E%3Cg fill='none' stroke-width='3' stroke-linecap='round'%3E"
        "%3Cpath d='M4 30c20-34 40-34 60 0s40 34 60 0 40-34 60 0 30 22 52 4' stroke='%23c96a1e'/%3E"
        "%3Cpath d='M4 60c20-34 40-34 60 0s40 34 60 0 40-34 60 0 30 22 52 4' stroke='%232456a6'/%3E"
        "%3Cpath d='M4 90c20-34 40-34 60 0s40 34 60 0 40-34 60 0 30 22 52 4' stroke='%232f7d46'/%3E%3C/g%3E%3C/svg%3E\")")
CSS_ALL = f'''{I2}
<style>
  html{{scroll-behavior:smooth}} @media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
  ::selection{{background:rgba(201,106,30,.28)}}
  :focus-visible{{outline:2px solid var(--accent,#c96a1e);outline-offset:2px;border-radius:4px}}
  h1{{text-wrap:balance}} .lede,.sect p{{text-wrap:pretty}}
  .nvside .nv-marca{{position:relative;padding-left:40px;min-height:30px}}
  .nvside .nv-marca::before{{content:"";position:absolute;left:0;top:1px;width:30px;height:30px;border-radius:7px;
    background:url(favicon.svg) center/contain no-repeat;box-shadow:0 1px 3px rgba(20,30,60,.25)}}
  canvas{{border-radius:10px}}
  .nv-lista a{{transition:background .12s ease,border-color .12s ease}}
  @media print{{.nvside,.nv-boton,.nv-velo{{display:none!important}} body{{margin:0!important}}}}
</style>
{F2}
'''
CSS_INDEX = f'''{I2}
<style>
  html{{scroll-behavior:smooth}} @media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
  ::selection{{background:rgba(201,106,30,.28)}}
  :focus-visible{{outline:2px solid var(--accent,#c96a1e);outline-offset:2px;border-radius:4px}}
  h1{{text-wrap:balance}} .lede,.sect p{{text-wrap:pretty}}
  .nvside .nv-marca{{position:relative;padding-left:40px;min-height:30px}}
  .nvside .nv-marca::before{{content:"";position:absolute;left:0;top:1px;width:30px;height:30px;border-radius:7px;
    background:url(favicon.svg) center/contain no-repeat;box-shadow:0 1px 3px rgba(20,30,60,.25)}}
  .wrap > header{{position:relative}}
  @media (min-width:1180px){{.wrap > header::after{{content:"";position:absolute;right:-6px;top:6px;width:230px;height:115px;opacity:.55;
    background:{WAVE} center/contain no-repeat;pointer-events:none}} .wrap > header h1{{max-width:15em}}}}
  a.card{{transition:transform .14s ease,border-color .14s ease,box-shadow .14s ease}}
  a.card:hover{{box-shadow:0 8px 22px rgba(20,30,60,.10)}}
  .swatch{{height:5px;border-radius:5px}}
  @media (prefers-color-scheme:dark){{:root:not([data-theme="light"]) .wrap > header::after{{opacity:.8}}}}
  @media print{{.nvside,.nv-boton,.nv-velo{{display:none!important}} body{{margin:0!important}}}}
</style>
{F2}
'''
def quita(s):
    for a, b in ((I1, F1), (I2, F2)):
        s = re.sub(re.escape(a) + r".*?" + re.escape(b) + r"\n?", "", s, flags=re.S)
    return s
def main():
    quitar = "--quitar" in sys.argv
    if not quitar:
        open("favicon.svg", "w").write(SVG); open("site.webmanifest", "w", encoding="utf-8").write(MANIFEST)
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            def png(name, w, h, html):
                pg = b.new_page(viewport={"width": w, "height": h}); pg.set_content(html); pg.screenshot(path=name, omit_background=True); pg.close()
            svg = lambda s: f'<body style="margin:0;background:transparent"><div style="width:{s}px;height:{s}px">{SVG.replace("<svg ", f"<svg width=%d height=%d " % (s, s), 1)}</div></body>'
            for n, s in (("favicon-16.png", 16), ("favicon-32.png", 32), ("icon-192.png", 192), ("icon-512.png", 512)): png(n, s, s, svg(s))
            png("apple-touch-icon.png", 180, 180, f'<body style="margin:0;background:{NAVY}"><div style="width:180px;height:180px;padding:22px;box-sizing:border-box">{SVG.replace("<svg ", "<svg width=136 height=136 ", 1).replace(f"""<rect width="64" height="64" rx="13" fill="{NAVY}"/>""", "")}</div></body>')
            og = f'''<body style="margin:0;width:1200px;height:630px;background:{NAVY};font-family:Arial,Helvetica,sans-serif;color:#fff;position:relative;overflow:hidden">
<div style="position:absolute;left:80px;top:96px;width:150px;height:150px">{SVG.replace("<svg ", "<svg width=150 height=150 ", 1)}</div>
<div style="position:absolute;left:80px;top:300px;font-size:30px;letter-spacing:.14em;color:#e9a36a">ENES JURIQUILLA, UNAM · INGENIERÍA AEROESPACIAL</div>
<div style="position:absolute;left:80px;top:350px;width:1000px;font-size:68px;font-weight:700;line-height:1.1">Exploradores interactivos de Teoría Electromagnética</div>
<div style="position:absolute;left:80px;top:560px;font-size:28px;color:#b9c6e4">24 simuladores gratuitos, en español</div></body>'''
            png("og-image.png", 1200, 630, og); b.close()
    for f in sorted(x for x in os.listdir(".") if x.endswith(".html")):
        s = open(f, encoding="utf-8").read(); o = s; s = quita(s)
        if not quitar:
            s = re.sub(r"(<meta charset=\"utf-8\">\s*)", lambda m: m.group(1) + ICONOS, s, count=1)
            css = CSS_INDEX if f == "index.html" else CSS_ALL
            if "</head>" in s: s = s.replace("</head>", css + "</head>", 1)
            else: s = s.replace(F1 + "\n", F1 + "\n" + css, 1)
        if s != o: open(f, "w", encoding="utf-8").write(s); print(("quitado " if quitar else "ok ") + f)
main()
