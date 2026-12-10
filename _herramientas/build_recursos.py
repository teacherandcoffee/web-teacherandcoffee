# Genera public/recursos/index.html (material descargable) con el mismo diseño que la portada y /juegos/.
# Ejecutar DESPUÉS de build_juegos.py (toma de allí el CSS de las tarjetas).
import re,os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
home=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
jue=open(os.path.join(ROOT,'juegos','index.html'),encoding='utf-8').read()
head=home[:home.index('</head>')].replace('url(assets/','url(../assets/')
head=re.sub(r'<title>.*?</title>','<title>Recursos para tu aula · Teacher &amp; Coffee</title>',head,flags=re.S)
head=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Recursos para descargar y usar en clase: imprimibles, material de Navidad y plantillas de IA para docentes. De profe a profe.">',head)
head=re.sub(r'<meta property="og:title"[^>]*>','<meta property="og:title" content="Recursos para tu aula · Teacher &amp; Coffee">',head)
head=re.sub(r'<meta property="og:description"[^>]*>','<meta property="og:description" content="Imprimibles, material de Navidad y plantillas de IA para descargar.">',head)
hdr=home[home.index('<header class="pn"'):home.index('</header>')+9].replace('href="#inicio"','href="../"').replace('href="#','href="../#')
foot=home[home.index('<footer>'):home.index('</footer>')+9]
contact=home[home.index('  <!-- CONTACTO -->'):home.index('</main>')].replace('href="#','href="../#')
scr=home[home.index('<script>',home.index('</footer>')):]
scr=scr[:scr.index("  if(document.getElementById('hero-screen')){")]+'})();\n</script>\n'
hero_photo=home[home.index('<svg class="hx-blob"'):home.index('<img class="hx-photo"')].rstrip()
gcss=jue[jue.index('<style>\n/* ===== Página de juegos'):jue.index('</style>',jue.index('/* ===== Página de juegos'))+8]
A='../assets/banco/'
# (id, título, nivel, descripción, [(etiqueta, ruta o url)], extra_html)
G=[('Navidad',[
 ('05_christmas_bingo','Christmas Picture Bingo','Infantil y Primaria','Bingo de Navidad en blanco y negro para colorear: cartones de 2, 4, 6 u 8 por folio, hoja del profe con 3 niveles y versión para la pizarra que canta las palabras.',
  [('Descargar (zip)',A+'05_christmas_bingo/Christmas_Bingo_teacherandcoffee_.zip'),('Jugar en la pizarra','../juegos/christmas-bingo/')]),
 ('06_calendario_adviento','Calendario de adviento de retos','Primaria y ESO','15 mini retos de speaking de 2 minutos, uno por día de clase hasta las vacaciones. Tres diseños en blanco y negro para colorear.',
  [('Casillas · Primaria',A+'06_calendario_adviento/adviento_1_casillas_primaria.pdf'),('Casillas · ESO',A+'06_calendario_adviento/adviento_1_casillas_eso.pdf'),('Árbol · Primaria',A+'06_calendario_adviento/adviento_2_arbol_primaria.pdf'),('Árbol · ESO',A+'06_calendario_adviento/adviento_2_arbol_eso.pdf'),('Tarjetas · Primaria',A+'06_calendario_adviento/adviento_3_tarjetas_primaria.pdf'),('Tarjetas · ESO',A+'06_calendario_adviento/adviento_3_tarjetas_eso.pdf')]),
 ('07_dados_navidad_3d','Dados de Navidad 3D','Primaria y ESO','Colorean, recortan y montan su dado, y después a hablar en inglés: Talking Dice, Story Dice y un dado en blanco.',
  [('Preguntas · Primaria',A+'07_dados_navidad_3d/dados_1_preguntas_primaria.pdf'),('Preguntas · ESO',A+'07_dados_navidad_3d/dados_1_preguntas_eso.pdf'),('Historias',A+'07_dados_navidad_3d/dados_2_historias.pdf'),('En blanco',A+'07_dados_navidad_3d/dados_3_en_blanco.pdf')])]),
('Para imprimir',[
 ('08_roll_speak_learn_past_simple','Roll, Speak & Learn · Past Simple','ESO','Tablero de speaking con dado: cada casilla es una misión (TALK, ASK, FIX, NEGATIVE). Para proyectar, imprimir en color o fotocopiar.',
  [('Para proyectar',A+'08_roll_speak_learn_past_simple/04_past_simple_oscuro.pdf'),('Color',A+'08_roll_speak_learn_past_simple/04_past_simple_crema.pdf'),('Blanco y negro',A+'08_roll_speak_learn_past_simple/04_past_simple_bn.pdf')]),
 ('10b_write_the_room_feelings_gratis','Write the Room · Feelings','Primaria y ESO','Actividad de movimiento: pistas por el aula, mensaje secreto, tarjetas en 3 niveles, ficha a color y en blanco y negro y hoja del profe.',
  [('Descargar PDF',A+'10b_write_the_room_feelings_gratis/Write_the_Room_Feelings_teacherandcoffee_.pdf')]),
 ('04_ascensor_mates','Ascensor de mates','Primaria','Tres plantillas en A4 y A5 con números y signos recortables para trabajar el cálculo de forma manipulativa.',
  [('Descargar PDF','https://drive.google.com/file/d/14GW88jAeYyAPXVoM_DSX-p8A4TUg-Ox0/view')])]),
('Plantillas de IA para docentes',[
 ('01_infografias_ia','Infografías con IA','Todas las etapas','Plantilla para ChatGPT: la subes una vez y escribes /infografia asignatura, curso, tema para crear una infografía de una página para proyectar o colgar en el aula.',
  [('Descargar plantilla',A+'01_infografias_ia/teacherandcoffee_infografia_ia.txt')]),
 ('02_juegos_con_comandos_ia','Juegos de clase con IA','Infantil, Primaria y ESO','Una plantilla con 5 comandos (/tablero, /quienesquien, /tabu, /domino, /bingo) para crear juegos de cualquier tema listos para imprimir.',
  [('Descargar plantilla',A+'02_juegos_con_comandos_ia/teacherandcoffee_juegos_ia.txt')])])]
def card(i,t,lvl,d,links):
    first=links[0][1]; many=len(links)>2
    btns=''.join(f'<a class="{"gx-btn" if k==0 and not many else "rd-l"}" href="{u}"{" target=\"_blank\" rel=\"noopener\"" if u.startswith("http") else (" download" if not u.endswith("/") else "")}>{lab}{" <span class=\"arw\">↓</span>" if k==0 and not many and not u.endswith("/") else ""}</a>' for k,(lab,u) in enumerate(links))
    return f'''        <div class="gx-card rd">
          <img src="{A}{i}/thumb.jpg" alt="Vista previa de {t}" width="640" height="480" loading="lazy">
          <span class="gx-info"><span class="gx-lvl">{lvl}</span><span class="gx-t">{t}</span><span class="gx-d">{d}</span><span class="rd-btns{" many" if many else ""}">{btns}</span></span>
        </div>
'''
sections=''
for name,items in G:
    sections+=f'      <h3 class="gx-cat">{name}</h3>\n      <div class="gx-grid">\n'+''.join(card(*x) for x in items)+'      </div>\n'
CSS='''<style>
.rd img{aspect-ratio:4/3;object-fit:cover}
.rd-btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.rd-btns .gx-btn{margin-top:0;text-decoration:none}
.rd-btns .gx-btn:hover{background:#2a1f6e}
.rd-l{display:inline-flex;align-items:center;font-size:14px;font-weight:800;color:#6236d6;background:#efe7ff;padding:8px 14px;border-radius:999px;text-decoration:none;transition:background .2s}
.rd-l:hover{background:#e0d3ff}
.rd-btns.many::before{content:"Descargar:";flex-basis:100%;font-size:13px;font-weight:700;color:#5b5486}
</style>
'''
main=f'''<main id="inicio">
  <section class="hx" aria-label="Recursos para tu aula">
    <div class="hx-card">
      <div class="hx-copy">
        <h1 class="in in2">Recursos para tu aula, <em>de profe a profe</em></h1>
        <p class="hx-lede in in3">Material para descargar y usar en clase: imprimibles, propuestas de Navidad y plantillas de IA para docentes.</p>
        <div class="hx-ctas in in3">
          <a class="pbtn light" href="#descargas">Ver los recursos <span class="arw">↓</span></a>
        </div>
        <div class="hx-sub in in4">
          <ul class="hx-meta">
            <li>🖨️ Para imprimir</li>
            <li>🎄 Navidad</li>
            <li>🤖 Plantillas de IA</li>
          </ul>
        </div>
      </div>
      <div class="hx-me" aria-hidden="false">
        {hero_photo}
        <img class="hx-photo" src="../assets/jose.png" alt="José, de Teacher &amp; Coffee" width="580" height="1000">
      </div>
    </div>
  </section>

  <section id="juegos" class="descargas-wrap">
    <div class="wrap" id="descargas">
      <h2>Elige un <span class="accent">recurso</span></h2>
      <p class="gx-sub">Descárgalo, imprímelo o proyéctalo. ¿Buscas juegos para la pizarra? Están en <a href="../juegos/" style="color:#6236d6;font-weight:800">Juegos</a>.</p>
{sections}      <p class="gx-tip"><b>Plantillas de IA:</b> se suben una vez a ChatGPT y luego se usan con un comando corto. Revisa siempre lo que genera la IA antes de llevarlo a clase y no introduzcas datos personales del alumnado.</p>
    </div>
  </section>

{contact}</main>
'''
out=head+gcss+CSS+'</head>\n<body>\n\n'+hdr+'\n\n'+main+'\n'+foot+'\n\n'+scr
os.makedirs(os.path.join(ROOT,'recursos'),exist_ok=True)
open(os.path.join(ROOT,'recursos','index.html'),'w',encoding='utf-8').write(out)
print('ok',len(out))
