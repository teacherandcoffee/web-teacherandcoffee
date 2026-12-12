#!/usr/bin/env python3
"""Pone la vista previa al compartir (WhatsApp, Instagram...) en cada juego suelto: /juegos/<slug>/.
Solo añade etiquetas <meta> en la cabecera; no toca el juego. Imágenes en public/assets/og/juego-<slug>.jpg.
Se puede repetir sin problema. Uso: python3 _herramientas/og_juegos.py"""
import pathlib, re, html, importlib.util
R = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://teacherandcoffee.com'
src = (R/'_herramientas/build_juegos.py').read_text(encoding='utf-8')
G = {m[0]: (m[1], m[3]) for m in re.findall(r"\('([\w-]+)','([^']+)','([^']+)','([^']+)'\)", src)}
G['christmas-bingo'] = ('Christmas Bingo', 'Bingo navideño en inglés con dibujos, pistas y frases para jugar con toda la clase.')
for slug, (name, desc) in G.items():
    p = R/'public/juegos'/slug/'index.html'
    if not p.exists() or not (R/f'public/assets/og/juego-{slug}.jpg').exists():
        print('falta', slug); continue
    s = p.read_text(encoding='utf-8')
    s = re.sub(r'<!--OG-->.*?<!--/OG-->\n?', '', s, flags=re.S)
    t, d = html.escape(f'{name} · Teacher & Coffee'), html.escape(desc)
    url = f'{SITE}/juegos/{slug}/'
    block = (f'<!--OG--><meta name="robots" content="noindex">\n<meta name="description" content="{d}">\n<meta property="og:type" content="website">\n'
             f'<meta property="og:site_name" content="Teacher &amp; Coffee">\n<meta property="og:title" content="{t}">\n'
             f'<meta property="og:description" content="{d}">\n<meta property="og:url" content="{url}">\n'
             f'<meta property="og:image" content="{SITE}/assets/og/juego-{slug}.jpg">\n<meta property="og:image:width" content="1200">\n'
             f'<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">\n<script data-goatcounter=\"https://teacherandcoffee.goatcounter.com/count\" async src=\"//gc.zgo.at/count.js\"></script><!--/OG-->\n')
    i = s.find('</title>')
    i = s.find('\n', i) + 1
    s = s[:i] + block + s[i:]
    p.write_text(s, encoding='utf-8')
    print('ok', slug)
