# Genera public/hoy-en-clase/index.html (página del "Panel de gestión de aula") con el mismo diseño que /juegos/:
# cabecera, hero morado con la foto de José, tarjetas por edición y pie de la portada.
# Página aparte (solo se llega por el enlace del mensaje directo): noindex y sin menú.
import re,os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
home=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
head=home[:home.index('</head>')]
head=head.replace('url(assets/','url(../assets/')
head=head.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="robots" content="noindex">',1)
head=re.sub(r'<title>.*?</title>','<title>Hoy en clase · Panel de gestión de aula · Teacher &amp; Coffee</title>',head,flags=re.S)
head=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Panel de gestión de aula para la pizarra digital, en español y en inglés. Elige tu edición: Infantil o Primaria.">',head)
head=re.sub(r'<meta property="og:title"[^>]*>','<meta property="og:title" content="Hoy en clase · Panel de gestión de aula">',head)
head=re.sub(r'<meta property="og:description"[^>]*>','<meta property="og:description" content="Elige tu edición: Infantil o Primaria. En español y en inglés.">',head)
head=head.replace('https://teacherandcoffee.com/assets/og/home.jpg','https://teacherandcoffee.com/assets/og/hoy-en-clase-primaria.jpg').replace('<meta property="og:url" content="https://teacherandcoffee.com/">','<meta property="og:url" content="https://teacherandcoffee.com/hoy-en-clase/">')
hdr=home[home.index('<header class="pn"'):home.index('</header>')+9]
hdr=re.sub(r'\s*<ul class="pn-menu">.*?</ul>','',hdr,flags=re.S)
hdr=re.sub(r'\s*<a class="pn-cta"[^>]*>.*?</a>','',hdr,count=1,flags=re.S)
hdr=re.sub(r'\s*<button class="pn-burger".*?</button>','',hdr,flags=re.S)
hdr=re.sub(r'\s*<div class="pn-sheet".*?</header>','\n</header>',hdr,flags=re.S)
hdr=hdr.replace('href="#inicio"','href="#inicio"').replace('class="brand pn-brand" href="/"','class="brand pn-brand" href="#inicio"')
hdr=hdr.replace('\n</header>','\n  <button id="pn-burger" hidden></button><div id="pn-sheet" hidden></div>\n</header>')
foot=home[home.index('<footer>'):home.index('</footer>')+9]
scr=home[home.index('<script>',home.index('</footer>')):]
scr=scr[:scr.index('</body>')]
hero_photo=home[home.index('<svg class="hx-blob"'):home.index('<img class="hx-photo"')].rstrip()

ED=[
 ('infantil','Infantil','De 3 a 6 años','Animalitos que acompañan cada momento del día: asamblea, rincones, material con dibujos y niveles de voz para toda la clase.'),
 ('primaria','Primaria','De 1.º a 6.º','Un equipo de héroes os da los buenos días: misión del día, estaciones, equipos, responsables de la semana y hasta los cumpleaños.'),
]
def card(slug,t,lvl,d):
    return f'''        <a class="gx-card" href="{slug}/">
          <img src="img/{slug}.jpg" alt="Hoy en clase, edición {t}" width="720" height="378" loading="lazy">
          <span class="gx-info"><span class="gx-lvl">{lvl}</span><span class="gx-t">{t}</span><span class="gx-d">{d}</span><span class="gx-btn">Abrir el panel <span class="arw">→</span></span></span>
        </a>
'''
cards=''.join(card(*x) for x in ED)
CSS='''<style>
/* ===== Página Hoy en clase (mismo estilo que /juegos/) ===== */
#ediciones{background:#f6f3ff;padding-top:64px}
.hx-proof{display:inline-flex;align-items:center;gap:8px;margin:18px 0 0;background:#e9f99a;color:#2a1f6e;font-weight:700;font-size:15.5px;line-height:1.25;padding:9px 18px;border-radius:999px;box-shadow:0 12px 26px -14px rgba(0,0,0,.45)}.hx-proof b{font-weight:800}
@media (max-width:640px){.hx-proof{order:2;display:block;align-self:center;width:fit-content;max-width:92%;margin:2px auto 8px;font-size:14px;padding:8px 18px;text-align:center;text-wrap:balance}.hx-proof>span:first-child{margin-right:6px}}
#ediciones h2{font-size:clamp(30px,3.6vw,44px);font-weight:800;letter-spacing:-.03em;line-height:1.1;color:#2a1f6e}
#ediciones h2 .accent{color:#6236d6}
.gx-sub{font-size:18px;color:#5b5486;margin-top:10px;max-width:62ch}
.gx-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;margin-top:32px}
.gx-card{display:flex;flex-direction:column;background:#fff;border-radius:22px;overflow:hidden;text-decoration:none;color:inherit;border:2px solid #fff;box-shadow:0 20px 40px -28px rgba(42,31,110,.45);transition:transform .25s,border-color .25s}
a.gx-card:hover{transform:translateY(-3px);border-color:#b04fc4}
.gx-card img{display:block;width:100%;height:auto}
.gx-info{display:flex;flex-direction:column;align-items:flex-start;padding:18px 22px 24px;flex:1}
.gx-lvl{font-size:13px;font-weight:800;color:#8a2fa0;background:#f8e9fb;padding:4px 11px;border-radius:999px}
.gx-t{font-size:26px;font-weight:800;color:#2a1f6e;margin-top:10px;letter-spacing:-.01em}
.gx-d{font-size:16px;line-height:1.5;color:#4a4373;margin-top:6px;flex:1}
.gx-btn{display:inline-flex;align-items:center;gap:8px;margin-top:16px;background:#6236d6;color:#fff;font-weight:800;font-size:16px;padding:11px 22px;border-radius:999px}
a.gx-card:hover .gx-btn{background:#2a1f6e}
.gx-tip{margin-top:36px;background:#fff;border-radius:20px;padding:20px 24px;font-size:16px;line-height:1.55;color:#3b3466;border-left:6px solid #b04fc4}
.gx-tip b{color:#6236d6}
@media (max-width:760px){.gx-grid{grid-template-columns:minmax(0,1fr)}#ediciones{padding-top:44px}.hx-meta{flex-wrap:wrap!important;row-gap:6px!important}}
@media (min-width:641px){.hx-me .hx-ig{top:1%!important;right:0!important}}
</style>
'''
main=f'''<main id="inicio">
  <section class="hx" aria-label="Hoy en clase, panel de gestión de aula">
    <div class="hx-card">
      <div class="hx-copy">
        <h1 class="in in2">Hoy en clase, <em>de profe a profe</em></h1>
        <p class="hx-lede in in3">El panel de gestión de aula para la pizarra digital. Como las Morning Slides, pero interactivo.</p>
        <p class="hx-proof in in3"><span aria-hidden="true">💛</span><span>Más de <b>150 docentes</b> ya han pedido este panel</span></p>
        <div class="hx-ctas in in3">
          <a class="pbtn light" href="#ediciones">Elegir mi edición <span class="arw">↓</span></a>
        </div>
        <div class="hx-sub in in4">
          <ul class="hx-meta">
            <li>🧸 Infantil y Primaria</li>
            <li>🌍 En español y en inglés</li>
          </ul>
        </div>
      </div>
      <div class="hx-me" aria-hidden="false">
        {hero_photo}
        <img class="hx-photo" src="../assets/jose-juegos.webp" alt="José, de Teacher &amp; Coffee" width="1156" height="1000">
      </div>
    </div>
  </section>
  <section id="ediciones">
    <div class="wrap">
      <h2>Elige tu <span class="accent">edición</span></h2>
      <p class="gx-sub">Las dos traen un botón ES / EN para cambiar de idioma cuando quieras.</p>
      <div class="gx-grid">
{cards}      </div>
      <p class="gx-tip"><b>Truco:</b> ábrelo en la pizarra digital y pulsa el botón de pantalla completa. Lo que personalices se queda guardado en ese navegador.</p>
    </div>
  </section>
</main>
'''
out=head+CSS+'</head>\n<body>\n\n'+hdr+'\n\n'+main+'\n'+foot+'\n\n'+scr
open(os.path.join(ROOT,'hoy-en-clase','index.html'),'w',encoding='utf-8').write(out)
print('ok',len(out))
