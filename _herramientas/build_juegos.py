# Genera public/juegos/index.html con el mismo diseño (CSS, menú y pie) que la portada.
import re,sys,os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
home=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
head=home[:home.index('</head>')]
head=head.replace('url(assets/','url(../assets/')
head=re.sub(r'<title>.*?</title>','<title>Juegos para la pizarra · Teacher &amp; Coffee</title>',head,flags=re.S)
head=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Juegos para aprender inglés en Primaria y Secundaria, pensados para la pizarra digital. De profe a profe.">',head)
head=re.sub(r'<meta property="og:title"[^>]*>','<meta property="og:title" content="Juegos para tu pizarra · Teacher &amp; Coffee">',head)
head=re.sub(r'<meta property="og:description"[^>]*>','<meta property="og:description" content="Juegos para aprender inglés en Primaria y Secundaria.">',head)
hdr=home[home.index('<header class="pn"'):home.index('</header>')+9]
hdr=hdr.replace('href="#inicio"','href="../"').replace('href="#','href="../#')
foot=home[home.index('<footer>'):home.index('</footer>')+9]
contact=home[home.index('  <!-- CONTACTO -->'):home.index('</main>')]
contact=contact.replace('href="#','href="../#')
scr=home[home.index('<script>',home.index('</footer>')):]
scr=scr[:scr.index("  if(document.getElementById('hero-screen')){")]+'})();\n</script>\n'
hero_photo=home[home.index('<svg class="hx-blob"'):home.index('<img class="hx-photo"')].rstrip()

G=[('Vocabulario',[
 ('word-clash','Word Clash','Primaria y ESO','Combate de criaturas en inglés: acierta las palabras y gana el duelo.'),
 ('thunder-catchers','Thunder Catchers','Primaria y ESO','Atrapa las palabras que caen de la tormenta antes de que se escapen.'),
 ('spell-racers','Spell Racers','Primaria y ESO','Devuelve las letras a las palabras y gana la carrera.'),
 ('galaxy-blasters','Galaxy Blasters','Primaria y ESO','Defiende la galaxia: dispara al dibujo o a la palabra correcta.'),
 ('christmas-bingo','Christmas Picture Bingo','Primaria','Bingo navideño de vocabulario que la pizarra canta en voz alta.')]),
('Gramática',[
 ('grammar-arena-2','Grammar Arena · 4 niveles','Primaria y ESO','Starter, Explorer, Champion y Legend: temas de gramática por equipos o en modo clase.'),
 ('grammar-castle','Grammar Castle','Primaria y ESO','Defiende el castillo: cada respuesta bien hecha frena el asedio.'),
 ('gate-runner','Gate Runner','Primaria y ESO','Corre y cruza la puerta con la opción gramatical correcta.'),
 ('sentence-heist','Sentence Heist','Primaria y ESO','Recupera las palabras robadas y vuelve a ordenar las frases.'),
 ('grammar-arena-1','Grammar Arena','ESO y Bachillerato','La primera entrega: practica la gramática compitiendo por equipos.')])]
SOON=[('grammar-arena-espanol','Grammar Arena · Español','ELE','La versión para aprender español como lengua extranjera.'),
 ('club-de-la-lupa','El Club de la Lupa','Primaria','La clase se convierte en un club de detectives.'),
 ('codigo-lupa','Código Lupa · Expedientes','5.º y 6.º Primaria','Casos para resolver con lógica y comprensión lectora.')]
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
sections+='      <h3 class="gx-cat">Muy pronto</h3>\n      <div class="gx-grid">\n'+''.join(card(*x,soon=True) for x in SOON)+'      </div>\n'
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
.gx-lvl{font-size:12.5px;font-weight:800;color:#b04fc4;background:#f8e9fb;padding:4px 11px;border-radius:999px}
.gx-t{font-size:21px;font-weight:800;color:#2a1f6e;margin-top:10px;letter-spacing:-.01em}
.gx-d{font-size:15px;line-height:1.5;color:#4a4373;margin-top:6px;flex:1}
.gx-btn{display:inline-flex;align-items:center;gap:8px;margin-top:14px;background:#6236d6;color:#fff;font-weight:800;font-size:16px;padding:10px 20px;border-radius:999px}
a.gx-card:hover .gx-btn{background:#2a1f6e}
.gx-card.soon img{opacity:.7}
.gx-card.soon .gx-btn{background:#e4def5;color:#5b5486}
.gx-tip{margin-top:36px;background:#fff;border-radius:20px;padding:20px 24px;font-size:16px;line-height:1.55;color:#3b3466;border-left:6px solid #b04fc4}
.gx-tip b{color:#6236d6}
@media (max-width:1000px){.gx-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.gx-grid{grid-template-columns:minmax(0,1fr)}#juegos{padding-top:44px}.hx-meta{flex-wrap:wrap!important;row-gap:6px!important}}\n.hx-me .hx-ig{top:1%!important;right:0!important}
</style>
'''
main=f'''<main id="inicio">
  <section class="hx" aria-label="Juegos para la pizarra">
    <div class="hx-card">
      <div class="hx-copy">
        <h1 class="in in2">Juegos para tu pizarra, <em>de profe a profe</em></h1>
        <p class="hx-lede in in3">Juegos para aprender inglés en Primaria y Secundaria. Elige uno, ponlo a pantalla completa y a jugar con toda la clase.</p>
        <div class="hx-ctas in in3">
          <a class="pbtn light" href="#juegos">Elegir un juego <span class="arw">↓</span></a>
        </div>
        <div class="hx-sub in in4">
          <ul class="hx-meta">
            <li>✨ Vocabulario y gramática</li>
            <li>📚 Primaria y Secundaria</li>
            <li>🖥️ Pizarra, ordenador y móvil</li>
          </ul>
        </div>
      </div>
      <div class="hx-me" aria-hidden="false">
        {hero_photo}
        <img class="hx-photo gx-photo" src="../assets/jose-sorpresa.png" alt="José, de Teacher &amp; Coffee" width="875" height="1000">
        <span class="stk stk-nice" aria-hidden="true">¡Funciona<br>en clase!</span>
      </div>
    </div>
  </section>

  <section id="juegos">
    <div class="wrap">
      <h2>Elige un <span class="accent">juego</span></h2>
      <p class="gx-sub">Vocabulario y gramática en inglés. Por equipos, en duelo o con toda la clase a la vez.</p>
{sections}      <p class="gx-tip"><b>Truco para la pizarra:</b> abre el juego y pulsa el botón de pantalla completa (arriba a la derecha). La primera vez puede tardar unos segundos en cargar, porque cada juego lo lleva todo dentro.</p>
    </div>
  </section>

{contact}</main>
'''
out=head+CSS+'</head>\n<body>\n\n'+hdr+'\n\n'+main+'\n'+foot+'\n\n'+scr
open(os.path.join(ROOT,'juegos','index.html'),'w',encoding='utf-8').write(out)
print('ok',len(out))
