import os,sys
OUT=sys.argv[1]
D={'NOMBRE':'José','EXTRA':'','EMAIL':'<a href="mailto:infoteacherandcoffee@gmail.com">infoteacherandcoffee@gmail.com</a>','FECHA':'10 de diciembre de 2026'}
if len(sys.argv)>2:
    import json; D.update(json.load(open(sys.argv[2])))
CSS='''*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Plus Jakarta Sans",Arial,Helvetica,sans-serif;color:#2a1f6e;background:#f6f3ff;line-height:1.6}
a{color:#6236d6}
.top{background:#5a32cf;background:linear-gradient(135deg,#5a32cf 0%,#8a35bf 100%);color:#fff;padding:22px 20px}
.top .w{max-width:820px;margin:0 auto}
.top a{color:#fff;font-weight:700;text-decoration:none}
.top h1{font-size:34px;line-height:1.15;margin-top:14px;font-weight:800}
main{max-width:820px;margin:0 auto;padding:26px 20px 10px}
.card{background:#fff;border-radius:18px;padding:26px 28px;box-shadow:0 6px 20px rgba(42,31,110,.08)}
h2{font-size:20px;margin:22px 0 6px;font-weight:800}
h2:first-child{margin-top:0}
p,li{font-size:16px;color:#3b3466;margin-bottom:8px}
ul{padding-left:22px;margin-bottom:8px}
.upd{font-size:14px;color:#6b6496;margin-top:18px}
mark{background:#fde68a;color:#2a1f6e;padding:0 4px;border-radius:4px}
nav.legal{text-align:center;font-size:14px;padding:22px 10px 34px;color:#6b6496}
nav.legal a{margin:0 6px;display:inline-block}
@media (max-width:600px){.top h1{font-size:27px}.card{padding:20px 18px}}'''
LINKS='<nav class="legal"><a href="/legal/aviso-legal/">Aviso legal</a>·<a href="/legal/privacidad/">Privacidad</a>·<a href="/legal/cookies/">Cookies</a>·<a href="/legal/condiciones-de-uso/">Condiciones de uso</a><br>Teacher &amp; Coffee · De profe a profe</nav>'
def page(slug,title,body):
    body=body.format(**D)
    h=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Teacher &amp; Coffee</title><meta name="robots" content="noindex">
<link href="/fonts/f4.css" rel="stylesheet"><style>{CSS}</style>
<script data-goatcounter="https://teacherandcoffee.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body><header class="top"><div class="w"><a href="/">← Teacher &amp; Coffee</a><h1>{title}</h1></div></header>
<main><div class="card">{body}<p class="upd">Última actualización: {D['FECHA']}.</p></div></main>{LINKS}</body></html>'''
    os.makedirs(f'{OUT}/legal/{slug}',exist_ok=True); open(f'{OUT}/legal/{slug}/index.html','w',encoding='utf-8').write(h)

page('aviso-legal','Aviso legal','''
<h2>Quién está detrás de esta web</h2>
<p>Esta es una web personal e informativa. Estos son los datos para contactar con quien la lleva:</p>
<ul><li><b>Titular:</b> {NOMBRE}, de Teacher &amp; Coffee (@teacherandcoffee_).</li>
{EXTRA}<li><b>Contacto:</b> {EMAIL}</li></ul>
<h2>Para qué sirve</h2>
<p>Teacher &amp; Coffee es un espacio de un profe para otros profes: juegos interactivos para clase, ideas para el aula e información sobre formación docente en inteligencia artificial.</p>
<h2>Uso de la web</h2>
<p>Puedes navegar y usar los juegos sin registrarte. Te pido que la uses de buena fe, sin intentar dañarla, copiarla en bloque ni usarla para fines ilegales. Las condiciones de uso de los juegos y materiales están en <a href="/legal/condiciones-de-uso/">Condiciones de uso</a>.</p>
<h2>Enlaces a otras webs</h2>
<p>Algunos enlaces llevan a sitios de terceros, como Instagram. No controlo su contenido ni sus políticas, así que te recomiendo revisarlas cuando entres en ellos.</p>
<h2>Responsabilidad</h2>
<p>Pongo cuidado en que todo funcione y sea correcto, pero no puedo garantizar que la web esté siempre disponible o libre de errores. Los materiales son una ayuda: cada docente decide cómo usarlos con su alumnado.</p>
<h2>Legislación aplicable</h2>
<p>Esta web se rige por la legislación española.</p>''')

page('privacidad','Política de privacidad','''
<h2>Resumen rápido</h2>
<p>Esta web <b>no te pide datos personales</b>: no hay registro, ni formularios, ni boletín. Para jugar no hace falta dar ningún dato, tampoco del alumnado.</p>
<h2>Responsable</h2>
<p>{NOMBRE} (Teacher &amp; Coffee). Contacto: {EMAIL}.</p>
<h2>Qué datos se tratan</h2>
<ul><li><b>Datos técnicos de la visita.</b> Como en cualquier web, el servidor que la aloja recibe tu dirección IP y datos de tu navegador para poder mostrarte las páginas y protegerlas frente a ataques. Esta web está alojada en GitHub Pages (GitHub, Inc.), que actúa como encargado del tratamiento y está adherido al Marco de Privacidad de Datos UE-EE. UU.</li>
<li><b>Estadísticas de visitas.</b> Uso GoatCounter para saber cuántas visitas tiene cada página, de qué país aproximado y desde qué web llegan, y el tipo de navegador o pantalla. No usa cookies, no guarda tu dirección IP y no permite saber quién eres: solo da cifras de conjunto.</li>
<li><b>Si me escribes</b> por correo o por Instagram, usaré lo que me envíes solo para responderte. En Instagram se aplica además la política de privacidad de Meta.</li></ul>
<h2>Para qué y con qué base legal</h2>
<p>Los datos técnicos se tratan para que la web funcione y sea segura, y las estadísticas, para saber qué contenidos son útiles y mejorarlos (interés legítimo, art. 6.1.f del RGPD). Los mensajes que me envíes, para contestarte (tu consentimiento al escribirme, art. 6.1.a del RGPD).</p>
<h2>Cuánto tiempo</h2>
<p>Los datos técnicos, el tiempo que fije el proveedor de alojamiento para seguridad. Tus mensajes, mientras dure la conversación y después el tiempo necesario por si hubiera alguna responsabilidad legal.</p>
<h2>Con quién se comparten</h2>
<p>Con nadie más, salvo el proveedor de alojamiento y el servicio de estadísticas indicados y, si me escribes, la plataforma que uses para ello (Gmail, de Google, o Instagram, de Meta), o si una ley lo exige. No vendo ni cedo datos.</p>
<h2>Alumnado y menores</h2>
<p>Los juegos están pensados para usarse en clase guiados por el profesorado. No recogen nombres ni datos del alumnado. Si un juego guarda el progreso, lo hace solo en el propio navegador del dispositivo (ver <a href="/legal/cookies/">Cookies</a>) y nunca se envía a ningún servidor.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir acceso, rectificación, supresión, oposición, limitación o portabilidad de tus datos escribiéndome a {EMAIL}. Si crees que no se han respetado tus derechos, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" target="_blank" rel="noopener">www.aepd.es</a>).</p>''')

page('cookies','Política de cookies','''
<h2>Sin cookies de seguimiento</h2>
<p>No uso cookies de análisis, de publicidad ni de redes sociales. Por eso no te sale ningún aviso para aceptarlas.</p>
<h2>Almacenamiento en tu navegador</h2>
<p>Algunos juegos guardan en tu propio navegador (almacenamiento local) cosas como el progreso, el récord o si el sonido está activado, para que no las pierdas al volver. Esa información se queda en tu dispositivo, no me llega a mí ni a nadie, y solo sirve para que el juego funcione como has elegido. Puedes borrarla cuando quieras desde los ajustes de tu navegador (borrar datos de sitios).</p>
<h2>Servicios externos</h2>
<p>Las tipografías van alojadas en esta misma web, así que no se conecta a Google al cargarla. Para contar las visitas uso GoatCounter, que no usa cookies ni identifica a nadie (más información en <a href="/legal/privacidad/">Privacidad</a>). Los botones de Instagram son enlaces normales: solo te llevan a Instagram si los pulsas y, a partir de ahí, se aplican sus propias cookies.</p>
<h2>Si esto cambia</h2>
<p>Si algún día añado cookies que no sean imprescindibles, lo indicaré aquí y te pediré permiso antes de usarlas.</p>''')

page('condiciones-de-uso','Condiciones de uso','''
<h2>Uso en el aula</h2>
<p>Los juegos y materiales de esta web se pueden usar libremente en clase, imprimirlos y fotocopiarlos para tu alumnado, en centros educativos y en clases particulares, proyectándolos en la pizarra, en el ordenador o en tablets.</p>
<h2>Qué no está permitido</h2>
<ul><li>Vender, alquilar o cobrar por los juegos o materiales, o incluirlos en productos o packs de pago.</li>
<li>Subirlos a otras webs, plataformas o redes como si fueran propios, o quitarles el crédito.</li>
<li>Modificarlos y distribuir esa versión modificada.</li></ul>
<p>Si quieres compartirlos, comparte el enlace a esta web. Para cualquier otro uso, escríbeme y lo hablamos.</p>
<h2>Autoría</h2>
<p>Los textos, el diseño, los juegos y los materiales de esta web son de Teacher &amp; Coffee (@teacherandcoffee_), salvo que se indique otra cosa dentro de cada juego o material. Los créditos que aparecen dentro de los juegos y materiales deben mantenerse siempre.</p>
<h2>Uso responsable</h2>
<p>Los materiales son una ayuda para el profesorado, que decide cómo y cuándo usarlos y revisa que encajen con su grupo.</p>
<h2>Cambios</h2>
<p>Puedo actualizar estas condiciones cuando cambie la web. La versión válida es siempre la publicada aquí.</p>''')
print('ok')
