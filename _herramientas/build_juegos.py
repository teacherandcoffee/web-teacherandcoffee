# Genera public/juegos/index.html con el mismo diseño (CSS, menú y pie) que la portada.
import re,sys,os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
home=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
head=home[:home.index('</head>')]
head=head.replace('url(assets/','url(../assets/')
head=head.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="robots" content="noindex">',1)
head=re.sub(r'<title>.*?</title>','<title>Juegos de inglés · Teacher &amp; Coffee</title>',head,flags=re.S)
head=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Juegos de inglés para Primaria, Secundaria y Bachillerato, en clase o en casa. De profe a profe.">',head)
head=re.sub(r'<meta property="og:title"[^>]*>','<meta property="og:title" content="Que empiece el juego, de profe a profe">',head)
head=re.sub(r'<meta property="og:description"[^>]*>','<meta property="og:description" content="Juegos de inglés para Primaria, Secundaria y Bachillerato, en clase o en casa.">',head)
head=head.replace('https://teacherandcoffee.com/assets/og/home.jpg','https://teacherandcoffee.com/assets/og/juegos.jpg').replace('<meta property="og:url" content="https://teacherandcoffee.com/">','<meta property="og:url" content="https://teacherandcoffee.com/juegos/">')
hdr=home[home.index('<header class="pn"'):home.index('</header>')+9]
hdr=hdr.replace('href="#inicio"','href="../"').replace('href="#','href="../#')
hdr=hdr.replace('class="pn-l" href="/juegos/"','class="pn-l" href="/juegos/" aria-current="page"')
# PUBLICO=False: página de juegos "aparte" (solo se llega por el enlace del mensaje directo): sin menú ni enlaces al resto de la web.
# El día que los juegos sean públicos, poner PUBLICO=True: la dirección /juegos/ no cambia.
PUBLICO=False
if not PUBLICO:
    hdr=re.sub(r'\s*<ul class="pn-menu">.*?</ul>','',hdr,flags=re.S)
    hdr=re.sub(r'\s*<a class="pn-cta"[^>]*>.*?</a>','',hdr,count=1,flags=re.S)
    hdr=re.sub(r'\s*<button class="pn-burger".*?</button>','',hdr,flags=re.S)
    hdr=re.sub(r'\s*<div class="pn-sheet".*?</header>','\n</header>',hdr,flags=re.S)
    hdr=hdr.replace('class="brand pn-brand" href="../"','class="brand pn-brand" href="#inicio"')
    hdr=hdr.replace('\n</header>','\n  <button id="pn-burger" hidden></button><div id="pn-sheet" hidden></div>\n</header>')
foot=home[home.index('<footer>'):home.index('</footer>')+9]
contact=home[home.index('  <!-- CONTACTO -->'):home.index('</main>')]
contact=contact.replace('href="#','href="../#')
scr=home[home.index('<script>',home.index('</footer>')):]
scr=scr[:scr.index('</body>')]
hero_photo=home[home.index('<svg class="hx-blob"'):home.index('<img class="hx-photo"')].rstrip()

G=[('Inglés',[
 ('word-clash','Word Clash','Primaria y ESO','Dos equipos, dos criaturas y un combate épico donde el arma es el vocabulario. Cada acierto es un golpe. ¿Quién resistirá hasta el final?'),
 ('thunder-catchers','Thunder Catchers','Primaria y ESO','Se ha desatado la tormenta y llueven palabras en inglés. Atrapa las buenas antes de que toquen el suelo: reflejos, nervios y vocabulario a toda velocidad.'),
 ('spell-racers','Spell Racers','Primaria y ESO','Motores en marcha: las palabras han perdido sus letras y solo acelera quien las escribe bien. Una carrera en la que el spelling decide quién cruza la meta.'),
 ('galaxy-blasters','Galaxy Blasters','Primaria y ESO','Una flota alienígena se acerca y solo hay una forma de frenarla: dominar el vocabulario. Atención, cadetes: la galaxia está en vuestras manos.'),
 ('grammar-arena-2','Grammar Arena','Primaria y ESO','Saca tu espíritu de gladiador: entra en la arena y demuestra quién manda en gramática. De Starter a Legend, por equipos o todos a la vez.'),
 ('grammar-castle','Grammar Castle','Primaria y ESO','El enemigo está a las puertas del castillo. Cada respuesta correcta refuerza las murallas. ¿Resistiréis el asedio?'),
 ('gate-runner','Gate Runner','Primaria y ESO','Corre sin frenar: delante hay varias puertas y solo una esconde la opción gramatical correcta. Piensa rápido, elige bien… y no mires atrás.'),
 ('sentence-heist','Sentence Heist','Primaria y ESO','¡Golpe en la ciudad! Una banda ha robado las palabras de las frases. Vuestra misión: recuperarlas y devolver cada una a su sitio. Detectives, a trabajar.')])]
SOON=[]
def card(slug,t,lvl,d,soon=False):
    tag='div' if soon else 'a'; href='' if soon else f' href="{slug}/"'
    btn='Muy pronto' if soon else 'Jugar <span class="arw">→</span>'
    return f'''        <{tag} class="gx-card{' soon' if soon else ''}"{href}>
          <img src="img/{slug}.jpg" alt="Pantalla de inicio de {t}" width="720" height="405" loading="lazy">
          <span class="gx-info"><span class="gx-lvl">{lvl}</span><span class="gx-t">{t}</span><span class="gx-d">{d}</span><span class="gx-btn">{btn}</span></span>
        </{tag}>
'''
sections=''
for name,items in G:
    sections+=f'      <h3 class="gx-cat">{name}</h3>\n      <div class="gx-grid">\n'+''.join(card(*x) for x in items)+'      </div>\n'
CSS='''<style>
/* ===== Página de juegos ===== */
.gx-photo{}
#juegos{background:#f6f3ff;padding-top:64px}
#juegos h2{font-size:clamp(30px,3.6vw,44px);font-weight:800;letter-spacing:-.03em;line-height:1.1;color:#2a1f6e}
#juegos h2 .accent{color:#6236d6}
.gx-sub{font-size:18px;color:#5b5486;margin-top:10px;max-width:62ch}
.gx-cat{display:flex;align-items:center;gap:12px;font-size:22px;font-weight:800;color:#2a1f6e;margin:40px 0 16px}
.gx-cat::before{content:"";width:28px;height:5px;border-radius:5px;background:linear-gradient(90deg,#6236d6,#b04fc4)}
.gx-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.gx-card{display:flex;flex-direction:column;background:#fff;border-radius:22px;overflow:hidden;text-decoration:none;color:inherit;border:2px solid #fff;box-shadow:0 20px 40px -28px rgba(42,31,110,.45);transition:transform .25s,border-color .25s}
a.gx-card:hover{transform:translateY(-3px);border-color:#b04fc4}
.gx-card img{display:block;width:100%;height:auto}
.gx-info{display:flex;flex-direction:column;align-items:flex-start;padding:16px 18px 20px;flex:1}
.gx-lvl{font-size:13px;font-weight:800;color:#8a2fa0;background:#f8e9fb;padding:4px 11px;border-radius:999px}
.gx-t{font-size:21px;font-weight:800;color:#2a1f6e;margin-top:10px;letter-spacing:-.01em}
.gx-d{font-size:15px;line-height:1.5;color:#4a4373;margin-top:6px;flex:1}
.gx-btn{display:inline-flex;align-items:center;gap:8px;margin-top:14px;background:#6236d6;color:#fff;font-weight:800;font-size:16px;padding:10px 20px;border-radius:999px}
a.gx-card:hover .gx-btn{background:#2a1f6e}
.gx-card.soon img{opacity:.7}
.gx-card.soon .gx-btn{background:#e4def5;color:#5b5486}
.gx-tip{margin-top:36px;background:#fff;border-radius:20px;padding:20px 24px;font-size:16px;line-height:1.55;color:#3b3466;border-left:6px solid #b04fc4}
.gx-tip b{color:#6236d6}
@media (max-width:1000px){.gx-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.gx-grid{grid-template-columns:minmax(0,1fr)}#juegos{padding-top:44px}.hx-meta{flex-wrap:wrap!important;row-gap:6px!important}}\n@media (min-width:641px){.hx-me .hx-ig{top:1%!important;right:0!important}}
</style>
'''
main=f'''<main id="inicio">
  <section class="hx" aria-label="Juegos para la pizarra">
    <div class="hx-card">
      <div class="hx-copy">
        <h1 class="in in2">Que empiece el juego, <em>de profe a profe</em></h1>
        <p class="hx-lede in in3">Juegos para Primaria, Secundaria y Bachillerato, en clase o en casa.</p>
        <div class="hx-ctas in in3">
          <a class="pbtn light" href="#juegos">Elegir un juego <span class="arw">↓</span></a>
        </div>
        <div class="hx-sub in in4">
          <ul class="hx-meta">
            <li>📚 Primaria, Secundaria y Bachillerato</li>
            <li>🖥️ Pizarra, ordenador, tablet y móvil</li>
          </ul>
        </div>
      </div>
      <div class="hx-me" aria-hidden="false">
        {hero_photo}
        <img class="hx-photo gx-photo" src="../assets/jose-juegos.webp" alt="José, de Teacher &amp; Coffee" width="1156" height="1000">
        <span class="stk stk-nice" aria-hidden="true">¡Funciona<br>en clase!</span>
      </div>
    </div>
  </section>

  <section id="juegos">
    <div class="wrap">
      <h2>Elige un <span class="accent">juego</span></h2>
      <p class="gx-sub">Por equipos, en duelo o con toda la clase a la vez.</p>
{sections}      <p class="gx-tip"><b>Truco:</b> abre el juego y pulsa el botón de pantalla completa (arriba a la derecha). La primera vez puede tardar unos segundos en cargar.</p>
    </div>
  </section>

{contact if PUBLICO else ''}</main>
'''
out=head+CSS+'</head>\n<body>\n\n'+hdr+'\n\n'+main+'\n'+foot+'\n\n'+scr
open(os.path.join(ROOT,'juegos','index.html'),'w',encoding='utf-8').write(out)
print('ok',len(out))
