#!/usr/bin/env python3
"""Aligera los juegos: saca las imágenes metidas dentro del HTML (const IMG0 = {...: "data:image/..."})
a ficheros sueltos compartidos en public/juegos/_img/<hash>.<ext>.

Así el juego arranca sin tener que descargar 15 MB de golpe: cada imagen se pide cuando hace falta
y, cuando la página ya está quieta, el resto se descarga poco a poco en segundo plano (caché).
Las mismas imágenes en varios juegos se descargan una sola vez.

Uso: python3 _herramientas/aligerar_juegos.py   (desde la raíz del repo; se puede repetir sin problema)
"""
import base64, hashlib, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'public' / 'juegos'
OUT = ROOT / '_img'
OUT.mkdir(exist_ok=True)
EXT = {'webp': 'webp', 'png': 'png', 'jpeg': 'jpg', 'jpg': 'jpg', 'gif': 'gif', 'svg+xml': 'svg'}

# Se inserta justo antes de "const LITE=": convierte las rutas a absolutas (los juegos comparan img.src === IMG[k])
# y precarga en segundo plano el resto de imágenes, sin bloquear nada.
HELPER = ("/*ALIGERAR*/(function(){var a=document.createElement('a');for(var k in IMG0){var v=IMG0[k];"
          "if(typeof v==='string'&&v.indexOf('../_img/')===0){a.href=v;IMG0[k]=a.href}}"
          "function pre(){var L=[],k;for(k in IMG0){var v=IMG0[k];if(typeof v==='string'&&v.indexOf('/_img/')>0)L.push(v)}"
          "var i=0,n=0;function nx(){if(i>=L.length)return;var u=L[i++];n++;"
          "var d=function(){n--;setTimeout(nx,30)};"
          "if(window.fetch)fetch(u).then(function(r){return r.blob()}).then(d,d);else{var im=new Image();im.onload=im.onerror=d;im.src=u}}"
          "for(var j=0;j<3;j++)nx()}"
          "if(document.readyState==='complete')setTimeout(pre,1500);else addEventListener('load',function(){setTimeout(pre,1500)})})();\n")

pat = re.compile(r'"data:image/([\w+.-]+);base64,([A-Za-z0-9+/=]+)"')

def run(slug):
    p = ROOT / slug / 'index.html'
    s = p.read_text(encoding='utf-8')
    i = s.find('const IMG0=')
    if i < 0:
        return
    j = s.find('\n', i)
    line = s[i:j]
    n = 0
    def rep(m):
        nonlocal n
        b = base64.b64decode(m.group(2))
        ext = EXT.get(m.group(1), m.group(1))
        name = hashlib.sha1(b).hexdigest()[:16] + '.' + ext
        f = OUT / name
        if not f.exists():
            f.write_bytes(b)
        n += 1
        return '"../_img/' + name + '"'
    line2 = pat.sub(rep, line)
    s = s[:i] + line2 + s[j:]
    if '/*ALIGERAR*/' not in s:
        k = s.find('const LITE=')
        if k < 0:
            sys.exit(f'{slug}: no encuentro const LITE=')
        s = s[:k] + HELPER + s[k:]
    p.write_text(s, encoding='utf-8')
    print(f'{slug}: {n} imágenes fuera · {p.stat().st_size // 1024} KB')

for slug in ['word-clash', 'thunder-catchers', 'spell-racers', 'galaxy-blasters',
             'grammar-castle', 'gate-runner', 'sentence-heist']:
    run(slug)
tot = sum(f.stat().st_size for f in OUT.iterdir())
print(f'_img: {len(list(OUT.iterdir()))} ficheros · {tot // 1024} KB')
