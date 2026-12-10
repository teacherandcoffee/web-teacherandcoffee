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
 ('29_grammar_keyring','Grammar Keyring','Primaria y ESO','54 fichas resumen de gramática inglesa para llevar en un llavero: to be, have got, plurales, this/that, posesivos y mucho más.',
  [('Descargar PDF',A+'29_grammar_keyring/Grammar_Keyring_teacherandcoffee_.pdf')]),
 ('30_my_english_helper','My English Helper','Primaria y ESO','24 tarjetas en llavero con las frases para pedir ayuda y hablar en inglés en clase. Elige dónde quieres el agujero.',
  [('Agujero a la izquierda',A+'30_my_english_helper/My_English_Helper_Agujero_Izquierda.pdf'),('Agujero en el centro',A+'30_my_english_helper/My_English_Helper_Agujero_Centro.pdf'),('Agujero a la derecha',A+'30_my_english_helper/My_English_Helper_Agujero_Derecha.pdf')]),
 ('31_verb_trio','Verb Trio','Primaria y ESO','El juego de cartas de los verbos irregulares: 60 verbos, 4 packs y 6 formas de jugar, con guía, solucionario y versión ahorro de tinta.',
  [('Descargar PDF',A+'31_verb_trio/Verb_Trio_teacherandcoffee_.pdf')]),
 ('08_roll_speak_learn_past_simple','Roll, Speak & Learn · Past Simple','ESO','Tablero de speaking con dado: cada casilla es una misión (TALK, ASK, FIX, NEGATIVE). Para proyectar, imprimir en color o fotocopiar.',
  [('Para proyectar',A+'08_roll_speak_learn_past_simple/04_past_simple_oscuro.pdf'),('Color',A+'08_roll_speak_learn_past_simple/04_past_simple_crema.pdf'),('Blanco y negro',A+'08_roll_speak_learn_past_simple/04_past_simple_bn.pdf')]),
 ('10b_write_the_room_feelings_gratis','Write the Room · Feelings','Primaria y ESO','Actividad de movimiento: pistas por el aula, mensaje secreto, tarjetas en 3 niveles, ficha a color y en blanco y negro y hoja del profe.',
  [('Descargar PDF',A+'10b_write_the_room_feelings_gratis/Write_the_Room_Feelings_teacherandcoffee_.pdf')]),
 ('04_ascensor_mates','Mi ascensor de mates','Primaria','Plantillas en A4 y a medio tamaño con números y signos recortables para trabajar la suma y la resta de forma manipulativa.',
  [('Descargar PDF',A+'04_ascensor_mates/Mi_ascensor_teacherandcoffee_.pdf')])]),
('Halloween',[
 ('27_the_missing_spell','The Missing Spell','Primaria','Write the Room de Halloween: 10 adivinanzas repartidas por el aula esconden las letras del hechizo perdido. Tres niveles y final con baile.',
  [('Descargar PDF',A+'27_the_missing_spell/The_Missing_Spell_teacherandcoffee_.pdf')]),
 ('28_the_ophelia_file','The Ophelia File','5.º y 6.º Primaria','Misterio cooperativo en inglés: cinco roles, tres sobres y un diario por recuperar. Guía docente, tablero y materiales en tres niveles.',
  [('Nivel 1 · A1',A+'28_the_ophelia_file/The_Ophelia_File_Nivel1_A1_teacherandcoffee_.zip'),('Nivel 2 · A2',A+'28_the_ophelia_file/The_Ophelia_File_Nivel2_A2_teacherandcoffee_.zip'),('Nivel 3 · B1',A+'28_the_ophelia_file/The_Ophelia_File_Nivel3_B1_teacherandcoffee_.zip')]),
 ('23_frank_and_the_halloween_key'.replace('_and_the_halloween_key','_halloween_key'),'Frank and the Halloween Key','Primaria','Un cuento ilustrado en inglés: la aventura de Frank y sus amigos para encontrar la llave de Halloween.',
  [('Descargar PDF',A+'23_frank_halloween_key/Frank_and_the_Halloween_Key_teacherandcoffee_.pdf')]),
 ('22_halloween_popup','Tarjeta pop-up de Halloween','Primaria','Manualidad 3D: recortan, pliegan y montan un castillo con sus personajes. Con guía visual para el docente y plantillas en A4.',
  [('Descargar PDF',A+'22_halloween_popup/Halloween_PopUp_teacherandcoffee_.pdf')]),
 ('26_mandalas_halloween','Mandalas de Halloween','Infantil y Primaria','Cuadernillo de 18 mandalas de Halloween para colorear.',
  [('Descargar PDF',A+'26_mandalas_halloween/Mandalas_Halloween_teacherandcoffee_.pdf')]),
 ('25_halloween_attendance_bus','Halloween School Bus','Infantil y Primaria','Panel "Who\'s here today?" para pasar lista: un autobús de Halloween con 12 o 24 ventanas.',
  [('Descargar PDF',A+'25_halloween_attendance_bus/Halloween_Attendance_Bus_teacherandcoffee_.pdf')])]),
('Plantillas de IA para docentes',[
 ('01_infografias_ia','Infografías con IA','Todas las etapas','Plantilla para ChatGPT: la subes una vez y escribes /infografia asignatura, curso, tema para crear una infografía de una página para proyectar o colgar en el aula.',
  [('Descargar plantilla',A+'01_infografias_ia/teacherandcoffee_infografia_ia.txt')]),
 ('02_juegos_con_comandos_ia','Juegos de clase con IA','Infantil, Primaria y ESO','Una plantilla con 5 comandos (/tablero, /quienesquien, /tabu, /domino, /bingo) para crear juegos de cualquier tema listos para imprimir.',
  [('Descargar plantilla',A+'02_juegos_con_comandos_ia/teacherandcoffee_juegos_ia.txt')])])]
# Filtros: (etapas, asignatura, tipo)
META={'05_christmas_bingo':('infantil primaria','ingles','juego'),
'06_calendario_adviento':('primaria eso','ingles','juego'),
'07_dados_navidad_3d':('primaria eso','ingles','manualidad'),
'29_grammar_keyring':('primaria eso','ingles','fichas'),
'30_my_english_helper':('primaria eso','ingles','fichas'),
'31_verb_trio':('primaria eso','ingles','juego'),
'08_roll_speak_learn_past_simple':('eso','ingles','juego'),
'10b_write_the_room_feelings_gratis':('primaria eso','ingles','movimiento'),
'04_ascensor_mates':('primaria','mates','manipulativo'),
'27_the_missing_spell':('primaria','ingles','movimiento'),
'28_the_ophelia_file':('primaria','ingles','juego'),
'23_frank_halloween_key':('primaria','ingles','lectura'),
'22_halloween_popup':('primaria','ingles todas','manualidad'),
'26_mandalas_halloween':('infantil primaria','todas','manualidad'),
'25_halloween_attendance_bus':('infantil primaria','ingles','aula'),
'01_infografias_ia':('infantil primaria eso bach fp','todas','ia'),
'02_juegos_con_comandos_ia':('infantil primaria eso','todas','ia')}
def card(i,t,lvl,d,links):
    e,a,ty=META[i]
    first=links[0][1]; many=len(links)>2
    btns=''.join(f'<a class="{"gx-btn" if k==0 and not many else "rd-l"}" href="{u}"{" target=\"_blank\" rel=\"noopener\"" if u.startswith("http") else (" download" if not u.endswith("/") else "")}>{lab}{" <span class=\"arw\">↓</span>" if k==0 and not many and not u.endswith("/") else ""}</a>' for k,(lab,u) in enumerate(links))
    return f'''        <div class="gx-card rd" data-e="{e}" data-a="{a}" data-t="{ty}">
          <img src="{A}{i}/thumb.jpg" alt="Vista previa de {t}" width="640" height="480" loading="lazy">
          <span class="gx-info"><span class="gx-lvl">{lvl}</span><span class="gx-t">{t}</span><span class="gx-d">{d}</span><span class="rd-btns{" many" if many else ""}">{btns}</span></span>
        </div>
'''
sections=''
for name,items in G:
    sections+=f'      <div class="rd-sec"><h3 class="gx-cat">{name}</h3>\n      <div class="gx-grid">\n'+''.join(card(*x) for x in items)+'      </div></div>\n'
CSS='''<style>
.rd img{aspect-ratio:4/3;object-fit:cover}
.rd-btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.rd-btns .gx-btn{margin-top:0;text-decoration:none}
.rd-btns .gx-btn:hover{background:#2a1f6e}
.rd-l{display:inline-flex;align-items:center;font-size:14px;font-weight:800;color:#6236d6;background:#efe7ff;padding:8px 14px;border-radius:999px;text-decoration:none;transition:background .2s}
.rd-l:hover{background:#e0d3ff}
.rd-filtros{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end;margin:26px 0 6px;background:#fff;border-radius:20px;padding:16px 18px;box-shadow:0 20px 40px -30px rgba(42,31,110,.45)}
.rd-filtros label{display:flex;flex-direction:column;gap:5px;flex:1;min-width:170px}
.rd-filtros span{font-size:13px;font-weight:800;color:#5b5486}
.rd-filtros select{font:inherit;font-size:15px;font-weight:700;color:#2a1f6e;background:#f6f3ff;border:2px solid #e4def5;border-radius:12px;padding:10px 12px;cursor:pointer}
.rd-filtros select:focus{outline:none;border-color:#6236d6}
.rd-x{font:inherit;font-size:14px;font-weight:800;color:#6236d6;background:#efe7ff;border:0;border-radius:999px;padding:11px 18px;cursor:pointer}
.rd-n{font-size:14px;font-weight:700;color:#5b5486;margin-top:10px}
.rd-vacio{margin-top:24px;font-size:16px;color:#4a4373}
@media (max-width:640px){.rd-filtros{gap:10px;padding:14px}.rd-filtros label{min-width:calc(50% - 5px)}.rd-filtros select{font-size:14px;padding:9px 8px}.rd-x{flex:1;min-width:calc(50% - 5px)}}
.rd-btns.many::before{content:"Descargar:";flex-basis:100%;font-size:13px;font-weight:700;color:#5b5486}
</style>
'''
main=f'''<main id="inicio">
  <section class="hx" aria-label="Recursos para tu aula">
    <div class="hx-card">
      <div class="hx-copy">
        <h1 class="in in2">Recursos para tu aula, <em>de profe a profe</em></h1>
        <p class="hx-lede in in3">Material para descargar y usar en clase: imprimibles, propuestas de Navidad y Halloween y plantillas de IA para docentes.</p>
        <div class="hx-ctas in in3">
          <a class="pbtn light" href="#descargas">Ver los recursos <span class="arw">↓</span></a>
        </div>
        <div class="hx-sub in in4">
          <ul class="hx-meta">
            <li>🖨️ Para imprimir</li>
            <li>🎄 Navidad y Halloween</li>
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
      <div class="rd-filtros" role="search" aria-label="Filtrar recursos">
        <label><span>Etapa</span><select id="fE"><option value="">Todas</option><option value="infantil">Infantil</option><option value="primaria">Primaria</option><option value="eso">ESO</option><option value="bach">Bachillerato</option><option value="fp">FP</option></select></label>
        <label><span>Asignatura</span><select id="fA"><option value="">Todas</option><option value="ingles">Inglés</option><option value="mates">Matemáticas</option><option value="todas">Cualquier asignatura</option></select></label>
        <label><span>Tipo</span><select id="fT"><option value="">Todos</option><option value="juego">Juegos y dinámicas</option><option value="movimiento">Actividades de movimiento</option><option value="fichas">Fichas y tarjetas</option><option value="manualidad">Manualidades</option><option value="lectura">Cuentos</option><option value="manipulativo">Material manipulativo</option><option value="aula">Para el aula</option><option value="ia">Plantillas de IA</option></select></label>
        <button type="button" id="fX" class="rd-x">Ver todo</button>
      </div>
      <p class="rd-n" id="fN" aria-live="polite"></p>
{sections}      <p class="rd-vacio" id="f0" hidden>No hay recursos con esa combinación todavía. Prueba con otro filtro.</p>
      <p class="gx-tip"><b>Plantillas de IA:</b> se suben una vez a ChatGPT y luego se usan con un comando corto. Revisa siempre lo que genera la IA antes de llevarlo a clase y no introduzcas datos personales del alumnado.</p>
    </div>
  </section>

{contact}</main>
'''
JS='''<script>
(function(){
  var E=document.getElementById('fE'),A=document.getElementById('fA'),T=document.getElementById('fT'),N=document.getElementById('fN'),Z=document.getElementById('f0');
  function has(list,v){return !v||(' '+list+' ').indexOf(' '+v+' ')!==-1;}
  function run(){
    var cards=document.querySelectorAll('.rd'),n=0,i,c,ok;
    for(i=0;i<cards.length;i++){c=cards[i];
      ok=has(c.getAttribute('data-e'),E.value)&&(has(c.getAttribute('data-a'),A.value)||(A.value&&A.value!=='todas'&&has(c.getAttribute('data-a'),'todas')))&&has(c.getAttribute('data-t'),T.value);
      c.style.display=ok?'':'none';if(ok)n++;}
    var secs=document.querySelectorAll('.rd-sec');
    for(i=0;i<secs.length;i++){var v=0,cs=secs[i].querySelectorAll('.rd');for(var j=0;j<cs.length;j++)if(cs[j].style.display!=='none')v++;secs[i].style.display=v?'':'none';}
    N.textContent=n+(n===1?' recurso':' recursos');Z.hidden=n>0;
  }
  E.onchange=A.onchange=T.onchange=run;
  document.getElementById('fX').onclick=function(){E.value=A.value=T.value='';run();};
  run();
})();
</script>
'''
out=head+gcss+CSS+'</head>\n<body>\n\n'+hdr+'\n\n'+main+'\n'+foot+'\n\n'+scr+JS
os.makedirs(os.path.join(ROOT,'recursos'),exist_ok=True)
open(os.path.join(ROOT,'recursos','index.html'),'w',encoding='utf-8').write(out)
print('ok',len(out))
