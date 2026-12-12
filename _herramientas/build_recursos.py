# Genera public/recursos/index.html (material descargable) con el mismo diseño que la portada y /juegos/.
# Ejecutar DESPUÉS de build_juegos.py (toma de allí el CSS de las tarjetas).
from PIL import Image
import re,os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
home=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
jue=open(os.path.join(ROOT,'juegos','index.html'),encoding='utf-8').read()
head=home[:home.index('</head>')].replace('url(assets/','url(../assets/')
head=re.sub(r'<title>.*?</title>','<title>Recursos para tu aula · Teacher &amp; Coffee</title>',head,flags=re.S)
head=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Recursos para descargar y usar en clase. De profe a profe.">',head)
head=re.sub(r'<meta property="og:title"[^>]*>','<meta property="og:title" content="Recursos para tu aula, de profe a profe">',head)
head=re.sub(r'<meta property="og:description"[^>]*>','<meta property="og:description" content="Recursos para descargar y usar en clase.">',head)
head=head.replace('https://teacherandcoffee.com/assets/og/home.jpg','https://teacherandcoffee.com/assets/og/recursos.jpg').replace('<meta property="og:url" content="https://teacherandcoffee.com/">','<meta property="og:url" content="https://teacherandcoffee.com/recursos/">')
hdr=home[home.index('<header class="pn"'):home.index('</header>')+9].replace('href="#inicio"','href="../"').replace('href="#','href="../#')
hdr=hdr.replace('class="pn-l" href="/recursos/"','class="pn-l" href="/recursos/" aria-current="page"')
foot=home[home.index('<footer>'):home.index('</footer>')+9]
contact=home[home.index('  <!-- CONTACTO -->'):home.index('</main>')].replace('href="#','href="../#')
scr=home[home.index('<script>',home.index('</footer>')):]
scr=scr[:scr.index('</body>')]
hero_photo=home[home.index('<svg class="hx-blob"'):home.index('<img class="hx-photo"')].rstrip()
gcss=jue[jue.index('<style>\n/* ===== Página de juegos'):jue.index('</style>',jue.index('/* ===== Página de juegos'))+8]
A='../assets/banco/'
# (id, título, nivel, descripción, archivo, enlace extra)
R=[
 ('05_christmas_bingo','Christmas Picture Bingo','Infantil y Primaria','El bingo que nunca falla en diciembre: cartones de 2, 4, 6 u 8 por folio para colorear, hoja del profesorado con 3 niveles y una versión para la pizarra que canta las palabras por ti.','05_christmas_bingo/Christmas_Bingo_teacherandcoffee_.zip',('Jugar en la pizarra','../juegos/christmas-bingo/')),
 ('31_verb_trio','Verb Trio','Primaria y ESO','Los verbos irregulares, por fin divertidos. Un juego de cartas con 60 verbos, 4 packs y 6 formas de jugar, con guía, solucionario y versión ahorro de tinta.','31_verb_trio/Verb_Trio_teacherandcoffee_.pdf',None),
 ('04_ascensor_mates','Mi ascensor de mates','Primaria','Sube y baja con los números: plantillas en A4 y a medio tamaño con números y signos recortables para que la suma y la resta se toquen con las manos.','04_ascensor_mates/Mi_ascensor_teacherandcoffee_.pdf',None),
 ('28_the_ophelia_file','The Ophelia File','5.º y 6.º de Primaria','Un diario desaparecido, cinco roles y tres sobres por abrir: tu clase se convierte en un equipo de detectives que investiga en inglés. En 3 niveles: A1, A2 y B1.','28_the_ophelia_file/The_Ophelia_File_3_niveles_teacherandcoffee_.zip',None),
 ('27_the_missing_spell','The Missing Spell','Primaria','¡Alguien ha perdido el hechizo de Halloween! Diez adivinanzas escondidas por el aula guardan sus letras. Tres niveles y un final con baile incluido.','27_the_missing_spell/The_Missing_Spell_teacherandcoffee_.pdf',None),
 ('23_frank_halloween_key','Frank and the Halloween Key','Primaria','Frank y sus amigos tienen una misión: encontrar la llave de Halloween. Un cuento ilustrado en inglés para leer en clase y dejarse llevar por la aventura.','23_frank_halloween_key/Frank_and_the_Halloween_Key_teacherandcoffee_.pdf',None),
 ('29_grammar_keyring','Grammar Keyring','Primaria y ESO','La gramática básica de inglés, colgada de un llavero: 54 fichas resumen con to be, have got, plurales, posesivos y mucho más, siempre a mano.','29_grammar_keyring/Grammar_Keyring_teacherandcoffee_.pdf',None),
 ('30_my_english_helper','My English Helper','Primaria y ESO','Adiós al «¿cómo se dice…?». 24 tarjetas en llavero con las frases clave para pedir ayuda y hablar en inglés en clase.','30_my_english_helper/My_English_Helper_teacherandcoffee_.zip',None),
 ('10b_write_the_room_feelings','Write the Room · Feelings','Primaria y ESO','Toda la clase en movimiento: pistas por el aula, un mensaje secreto y las emociones en inglés. Tarjetas en 3 niveles, ficha a color y en blanco y negro, y hoja del profesorado.','10b_write_the_room_feelings/Write_the_Room_Feelings_teacherandcoffee_.pdf',None),
 ('22_halloween_popup','Tarjeta pop-up de Halloween','Primaria','Un castillo encantado que sale del papel al abrir la tarjeta. Recortan, pliegan y montan, con guía visual para el profesorado y plantillas en A4.','22_halloween_popup/Halloween_PopUp_teacherandcoffee_.pdf',None),
 ('25_halloween_attendance_bus','Halloween School Bus','Infantil y Primaria','Who\'s here today? Un autobús de Halloween con 12 o 24 ventanas para pasar lista y empezar el día en inglés.','25_halloween_attendance_bus/Halloween_Attendance_Bus_teacherandcoffee_.pdf',None),
 ('26_mandalas_halloween','Mandalas de Halloween','Infantil y Primaria','Cuadernillo de 18 mandalas de Halloween para colorear: el plan perfecto para bajar revoluciones después del recreo.','26_mandalas_halloween/Mandalas_Halloween_teacherandcoffee_.pdf',None),
 ('01_infografias_ia','Infografías con IA','Todas las etapas','Escribe /infografia con la asignatura, el curso y el tema, y obtén una infografía de una página. Subes la plantilla una vez a ChatGPT y te sirve siempre.','01_infografias_ia/teacherandcoffee_infografia_ia.txt',None),
 ('02_juegos_con_comandos_ia','Juegos de clase con IA','Infantil, Primaria y ESO','Cinco comandos, juegos sin fin: /tablero, /quienesquien, /tabu, /domino y /bingo para crear juegos de cualquier tema, listos para imprimir.','02_juegos_con_comandos_ia/teacherandcoffee_juegos_ia.txt',None),
 ('06_calendario_adviento','Calendario de Adviento de retos','Primaria y ESO','Un reto de speaking de 2 minutos cada día de clase hasta las vacaciones: 15 minirretos y tres diseños en blanco y negro para colorear, en versión Primaria y ESO.','06_calendario_adviento/Calendario_de_adviento_teacherandcoffee_.zip',None),
 ('07_dados_navidad_3d','Dados de Navidad 3D','Primaria y ESO','Colorean, recortan, montan su dado… ¡y a hablar en inglés! Talking Dice, Story Dice y un dado en blanco para inventar el vuestro.','07_dados_navidad_3d/Dados_de_Navidad_3D_teacherandcoffee_.zip',None)]
# Filtros: (etapas, asignatura, tipo)  ·  asignatura "todas" = sirve para cualquiera
META={'05_christmas_bingo':('infantil primaria','ingles','juego'),
'06_calendario_adviento':('primaria eso','ingles','juego'),
'07_dados_navidad_3d':('primaria eso','ingles','juego'),
'29_grammar_keyring':('primaria eso','ingles','aula'),
'30_my_english_helper':('primaria eso','ingles','aula'),
'31_verb_trio':('primaria eso','ingles','juego'),
'10b_write_the_room_feelings':('primaria eso','ingles','juego'),
'04_ascensor_mates':('primaria','mates','aula'),
'27_the_missing_spell':('primaria','ingles','juego'),
'28_the_ophelia_file':('primaria','ingles','juego'),
'23_frank_halloween_key':('primaria','ingles','aula'),
'22_halloween_popup':('primaria','plastica','manualidad'),
'26_mandalas_halloween':('infantil primaria','plastica','manualidad'),
'25_halloween_attendance_bus':('infantil primaria','ingles','aula'),
'01_infografias_ia':('infantil primaria eso bach fp','todas','ia'),
'02_juegos_con_comandos_ia':('infantil primaria eso','todas','ia')}
def card(i,t,lvl,d,f,extra):
    e,a,ty=META[i]
    n=len([x for x in os.listdir(os.path.join(ROOT,'assets','banco',i)) if re.match(r'p\d+\.jpg$',x)])
    dims=[Image.open(os.path.join(ROOT,'assets','banco',i,f'p{k}.jpg')).size for k in range(1,n+1)]
    imgs=''.join(f'<img src="{A}{i}/p{k}.jpg" alt="{t}: vista {k}" width="{dims[k-1][0]}" height="{dims[k-1][1]}" loading="lazy" decoding="async">' for k in range(1,n+1))
    nav='' if n<2 else '<button class="rg-b prev" type="button" aria-label="Anterior">‹</button><button class="rg-b next" type="button" aria-label="Siguiente">›</button><span class="rg-dots">'+'<i></i>'*n+'</span>'
    lab='Descargar PDF' if f.endswith('.pdf') else ('Descargar plantilla' if f.endswith('.txt') else 'Descargar')
    btns=f'<a class="gx-btn" href="{A}{f}" download>{lab} <span class="arw">↓</span></a>'
    if extra: d+=f' <a class="rd-in" href="{extra[1]}">{extra[0]} →</a>'
    return f'''        <div class="gx-card rd" data-e="{e}" data-a="{a}" data-t="{ty}">
          <div class="rg"><div class="rg-t">{imgs}</div>{nav}</div>
          <span class="gx-info"><span class="gx-lvl">{lvl}</span><span class="gx-t">{t}</span><span class="gx-d">{d}</span><span class="rd-btns">{btns}</span></span>
        </div>
'''
sections='      <div class="gx-grid rd-grid">\n'+''.join(card(*x) for x in R)+'      </div>\n'
CSS='''<style>
.rd-grid{margin-top:22px}
.rg{position:relative;height:0;padding-top:78%;overflow:hidden;background:radial-gradient(circle at 25% 15%,rgba(255,255,255,.28),rgba(255,255,255,0) 55%),linear-gradient(135deg,#6236d6,#a24fd0 60%,#c46be0)}
.rg-t{position:absolute;top:0;left:0;right:0;bottom:0;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.rg-t::-webkit-scrollbar{display:none}
.rd .rg-t img{flex:0 0 100%;width:100%;height:100%;object-fit:contain;padding:12px 14px 28px;box-sizing:border-box;scroll-snap-align:center;filter:drop-shadow(0 14px 18px rgba(20,8,60,.38))}
.rd .rg-t img:first-child{padding:0;object-fit:cover;filter:none}
.rg-b{position:absolute;top:50%;margin-top:-18px;width:36px;height:36px;border-radius:50%;border:0;background:rgba(255,255,255,.92);color:#2a1f6e;font-size:24px;line-height:1;cursor:pointer;box-shadow:0 6px 14px -6px rgba(0,0,0,.4);z-index:2}
.rg-b.prev{left:8px}.rg-b.next{right:8px}
.rg-dots{position:absolute;left:0;right:0;bottom:10px;display:flex;justify-content:center;gap:6px;z-index:2}
.rg-dots i{width:7px;height:7px;border-radius:7px;background:rgba(255,255,255,.55);transition:width .2s}
.rg-dots i.on{background:#fff;width:18px}
.rd-btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.rd-btns .gx-btn{margin-top:0;text-decoration:none}
.rd-btns .gx-btn:hover{background:#2a1f6e}
.rd-l{display:inline-flex;align-items:center;font-size:14px;font-weight:800;color:#6236d6;background:#efe7ff;padding:8px 14px;border-radius:999px;text-decoration:none;transition:background .2s}
.rd-l:hover{background:#e0d3ff}
.rd-in{color:#6236d6;font-weight:800;text-decoration:none;white-space:nowrap}.rd-in:hover{text-decoration:underline}
.rg-b{width:44px;height:44px;margin-top:-22px}
.rd-filtros{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end;margin:26px 0 6px;background:#fff;border-radius:20px;padding:16px 18px;box-shadow:0 20px 40px -30px rgba(42,31,110,.45)}
.rd-filtros label{display:flex;flex-direction:column;gap:5px;flex:1;min-width:170px}
.rd-filtros span{font-size:13px;font-weight:800;color:#5b5486}
.rd-filtros select{font:inherit;font-size:15px;font-weight:700;color:#2a1f6e;background:#f6f3ff;border:2px solid #e4def5;border-radius:12px;padding:10px 12px;cursor:pointer}
.rd-filtros select:focus{outline:none;border-color:#6236d6}
.rd-x{font:inherit;font-size:14px;font-weight:800;color:#6236d6;background:#efe7ff;border:0;border-radius:999px;padding:11px 18px;cursor:pointer}
.rd-n{font-size:14px;font-weight:700;color:#5b5486;margin-top:10px}
.rd-vacio{margin-top:24px;font-size:16px;color:#4a4373}
@media (max-width:640px){.rd-filtros{gap:10px;padding:14px}.rd-filtros label{min-width:calc(50% - 5px)}.rd-filtros select{font-size:14px;padding:9px 8px}.rd-x{flex:1;min-width:calc(50% - 5px)}}
</style>
'''
main=f'''<main id="inicio">
  <section class="hx" aria-label="Recursos para tu aula">
    <div class="hx-card">
      <div class="hx-copy">
        <h1 class="in in2">Recursos para tu aula, <em>de profe a profe</em></h1>
        <p class="hx-lede in in3">Material para descargar y usar mañana mismo en tu clase.</p>
        <div class="hx-ctas in in3">
          <a class="pbtn light" href="#descargas">Ver los recursos <span class="arw">↓</span></a>
        </div>
      </div>
      <div class="hx-me" aria-hidden="false">
        {hero_photo}
        <img class="hx-photo" src="../assets/jose-juegos.webp" alt="José, de Teacher &amp; Coffee" width="1156" height="1000">
      </div>
    </div>
  </section>

  <section id="juegos" class="descargas-wrap">
    <div class="wrap" id="descargas">
      <h2>Elige un <span class="accent">recurso</span></h2>
      <p class="gx-sub">Usa los filtros para encontrar lo que necesitas. ¿Buscas los juegos interactivos? Escríbeme <b>JUEGOS</b> por <a href="https://ig.me/m/teacherandcoffee_" class="rd-in" target="_blank" rel="noopener">Instagram</a> y te paso el enlace.</p>
      <div class="rd-filtros" role="search" aria-label="Filtrar recursos">
        <label><span>Etapa</span><select id="fE"><option value="">Todas</option><option value="infantil">Infantil</option><option value="primaria">Primaria</option><option value="eso">ESO</option><option value="bach">Bachillerato</option><option value="fp">FP</option></select></label>
        <label><span>Asignatura</span><select id="fA"><option value="">Todas</option><option value="ingles">Inglés</option><option value="mates">Matemáticas</option><option value="plastica">Plástica</option></select></label>
        <label><span>Tipo</span><select id="fT"><option value="">Todos</option><option value="juego">Juegos y dinámicas</option><option value="aula">Material para el aula</option><option value="manualidad">Manualidades</option><option value="ia">Plantillas de IA</option></select></label>
        <button type="button" id="fX" class="rd-x">Ver todo</button>
      </div>
      <p class="rd-n" id="fN" aria-live="polite"></p>
{sections}      <p class="rd-vacio" id="f0" hidden>No hay recursos con esa combinación todavía. Prueba con otro filtro.</p>
      <p class="gx-tip"><b>Si usas las plantillas de IA:</b> se suben una vez a ChatGPT y luego se usan con un comando corto. Revisa siempre lo que genera la IA antes de llevarlo a clase y no introduzcas datos personales del alumnado.</p>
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
    N.textContent=n+(n===1?' recurso':' recursos');Z.hidden=n>0;
  }
  E.onchange=A.onchange=T.onchange=run;
  var gs=document.querySelectorAll('.rg');
  for(var g=0;g<gs.length;g++)(function(r){
    var t=r.querySelector('.rg-t'),d=r.querySelectorAll('.rg-dots i'),p=r.querySelector('.prev'),x=r.querySelector('.next');
    if(!p)return;
    function cur(){return Math.round(t.scrollLeft/t.clientWidth);}
    function paint(){var c=cur();for(var k=0;k<d.length;k++)d[k].className=k===c?'on':'';}
    function go(k){var n=d.length;k=(k+n)%n;t.scrollLeft=k*t.clientWidth;paint();}
    p.onclick=function(){go(cur()-1);};x.onclick=function(){go(cur()+1);};
    t.addEventListener('scroll',paint);paint();
  })(gs[g]);
  document.getElementById('fX').onclick=function(){E.value=A.value=T.value='';run();};
  run();
})();
</script>
'''
out=head+gcss+CSS+'</head>\n<body>\n\n'+hdr+'\n\n'+main+'\n'+foot+'\n\n'+scr+JS
os.makedirs(os.path.join(ROOT,'recursos'),exist_ok=True)
open(os.path.join(ROOT,'recursos','index.html'),'w',encoding='utf-8').write(out)
print('ok',len(out))
