# Genera las páginas de servicio/ciudad. Uso: python _landings.py
# (GitHub Pages ignora los ficheros que empiezan por "_", así que este script no se publica.)
import json, html, os

SITE = "https://aitorcavero.com"
WA = "https://wa.link/gv2l3m"
TODAY = "2026-12-10"
WSRV = lambda u: f"https://wsrv.nl/?url={u.replace('https://', '')}&w=720&output=webp&q=80"  # tamaño ya cacheado por la portada
IMG = lambda u: "/img/" + u.rsplit("/", 1)[1].rsplit(".", 1)[0].lower() + ".webp"  # fotos alojadas en el propio dominio

P = {  # fotos del portfolio (alt ya descriptivo)
 "dj_calida": ("https://i.ibb.co/93Ghq0kK/DSC6332.jpg", "Fotografía nocturna de DJ en discoteca con luces cálidas"),
 "dj_verde": ("https://i.ibb.co/NdWTPBrP/DSC4815.jpg", "DJ pinchando en cabina de discoteca bajo luces verdes"),
 "cabina_alta": ("https://i.ibb.co/VcHRsyRH/DSC5003.jpg", "Vista elevada de cabina DJ durante sesión de club"),
 "pista": ("https://i.ibb.co/KzQwZy6J/DSC6153.jpg", "Vista desde cabina hacia pista llena en discoteca"),
 "llamas": ("https://i.ibb.co/b5RwP0pJ/DSC5152.jpg", "Cabina de DJ con llamaradas y pista llena en discoteca"),
 "club_rojo": ("https://i.ibb.co/wZnM7m1Y/20251125-DSC6432.jpg", "Ambiente de club bajo luces rojas y azules"),
 "humo": ("https://i.ibb.co/mVs28DJ3/DSC4856.jpg", "DJ con humo e iluminación de discoteca"),
 "haces": ("https://i.ibb.co/mV36wCMJ/DSC5102.jpg", "DJ frente al público con haces de luz en sala"),
 "fm_publico": ("https://i.ibb.co/Dsp3d8Y/DSC0210.jpg", "Público y escenario en fiesta mayor de verano"),
 "fm_carpa": ("https://i.ibb.co/tTnr3rzj/DSC6656.jpg", "Carpa llena de público y cabina en fiesta mayor"),
 "fm_grupo": ("https://i.ibb.co/Pv63GDZF/DSC4270.jpg", "Grupo y batería actuando en fiesta mayor"),
 "fm_dj": ("https://i.ibb.co/rGn1Y17y/DSC6298.jpg", "DJ concentrado en la mesa de mezclas durante fiesta mayor"),
 "festival": ("https://i.ibb.co/Y4bqnCqw/DSC0221.jpg", "Escenario exterior con público en festival nocturno"),
 "guitarra": ("https://i.ibb.co/nMLc6Lmd/DSC5892.jpg", "Músico con guitarra en concierto al aire libre"),
 "contraluz": ("https://i.ibb.co/840y6rF1/DSC6117.jpg", "Público abrazado a contraluz en concierto"),
 "cantante_bn": ("https://i.ibb.co/kR4sK3X/DSC4065.jpg", "Fotografía en blanco y negro de cantante en evento en directo"),
 "social": ("https://i.ibb.co/Z6Hhd18f/DSC4209.jpg", "Actuación musical en escenario durante evento social"),
 "saxo": ("https://i.ibb.co/Dg6w42Y5/DSC4030.jpg", "Saxofonista en directo animando evento privado"),
 "micro": ("https://i.ibb.co/Gv3rRHzT/DSC6557.jpg", "Animación en directo con micrófono durante fiesta"),
 "retrato_fiesta": ("https://i.ibb.co/Xr7cj9sg/DSC00064-2.jpg", "Retrato documental en fiesta con auriculares"),
 "tardeo": ("https://i.ibb.co/qYhFFcm0/DSC9777.jpg", "DJ señalando a cámara en fiesta de tardeo"),
 "retrato_azul": ("https://i.ibb.co/dsm0Wprw/DSC00048.jpg", "Retrato nocturno con luz azul en evento musical"),
 "m1": ("https://i.ibb.co/J6NfrR0/DSC0648.jpg", "Fotografía de automoción en exterior"),
 "m2": ("https://i.ibb.co/C5Z6M424/DSC0545.jpg", "Detalle de carrocería y líneas deportivas"),
 "m3": ("https://i.ibb.co/NbSqRWd/DSC0559.jpg", "Plano lateral de coche en sesión de motor"),
 "m4": ("https://i.ibb.co/vvsSqmLb/DSC0739.jpg", "Sesión fotográfica de automoción al atardecer"),
 "m5": ("https://i.ibb.co/HpKsS3CP/DSC0741.jpg", "Encuadre bajo de vehículo deportivo"),
 "m6": ("https://i.ibb.co/3y2DYFbd/DSC0742.jpg", "Fotografía de motor y reflejos en pintura"),
}

PAGES = [
 dict(
  slug="fotografo-discotecas-tarragona",
  nav="Discotecas y clubs",
  service="Fotografía y vídeo para discotecas",
  title="Fotógrafo de Discotecas en Tarragona, Salou y Reus | Aitor Cavero",
  desc="Fotógrafo de discotecas y clubs en Tarragona, Salou, Reus y Cambrils. Fotos de cabina, pista y reservados y reels verticales con entrega exprés en 24–48 h.",
  h1="Fotógrafo de discotecas en Tarragona",
  kicker="Discotecas · Clubs · Sesiones DJ",
  lead="Soy Aitor Cavero y fotografío la noche: discotecas, clubs, salas y sesiones DJ en Tarragona, Salou, Reus y Cambrils. Entrego una selección editada en 24–48 horas para que la sala publique mientras la gente aún habla de la fiesta.",
  areas=["Tarragona", "Salou", "Reus", "Cambrils", "Vila-seca", "Barcelona"],
  body=[
   ("Fotos que llenan la próxima fiesta", "Una discoteca vende ambiente, y el ambiente se vende con imágenes. Trabajo con luz mínima, humo y láser sin flash agresivo, para que las fotos conserven los colores de la sala y no parezcan un photocall. Cubro la cabina, el público, los reservados, la entrada y los momentos de pico de la sesión."),
   ("Pensado para redes", "Cada noche se entrega en formato vertical 4:5 y 9:16 listo para Instagram y TikTok, además de horizontales para web y cartelería. Si se añade vídeo, monto reels cortos al ritmo del tema más fuerte de la noche, para colgarlos al día siguiente."),
   ("Para salas, promotores y DJs", "Trabajo tanto para la propia discoteca como para promotores que organizan su fiesta en una sala, y para DJs que necesitan material de su set para su press kit. Puedo hacer coberturas puntuales o fijas cada fin de semana."),
  ],
  includes=["Fotografía de cabina, pista, reservados y público", "Selección exprés editada en 24–48 h", "Galería completa en 2–5 días laborables", "Reels verticales opcionales para Instagram y TikTok", "Formatos 4:5, 9:16 y horizontal", "Coberturas sueltas o de temporada"],
  photos=["llamas", "dj_verde", "pista", "club_rojo", "humo", "cabina_alta"],
  faq=[
   ("¿Cuánto tardas en entregar las fotos de una noche de discoteca?", "Una selección editada en 24–48 horas, para publicar al día siguiente. La galería completa llega en 2 a 5 días laborables."),
   ("¿Usas flash en la pista?", "Lo mínimo posible. Trabajo sobre todo con la luz de la sala para mantener el ambiente; si hace falta, uso flash rebotado o de relleno muy suave para no molestar al público."),
   ("¿Trabajas en discotecas de Salou y la Costa Daurada?", "Sí. Mi base está entre Tarragona y Reus, así que Salou, Cambrils, Vila-seca y La Pineda son zona habitual sin coste de desplazamiento relevante."),
   ("¿Puedo contratar una cobertura fija cada fin de semana?", "Sí. Para salas y promotores con programación regular preparo una tarifa de temporada. Escríbeme por WhatsApp con el calendario."),
  ],
 ),
 dict(
  slug="fotografo-eventos-reus",
  nav="Eventos en Reus",
  service="Fotografía y vídeo de eventos",
  title="Fotógrafo de Eventos en Reus | Fiestas, Empresa y Conciertos · Aitor Cavero",
  desc="Fotógrafo y filmmaker de eventos en Reus y el Baix Camp: fiestas, eventos de empresa, inauguraciones, conciertos y discotecas. Presupuesto por WhatsApp en menos de 24 h.",
  h1="Fotógrafo de eventos en Reus",
  kicker="Reus · Baix Camp · Camp de Tarragona",
  lead="Trabajo desde el Camp de Tarragona, así que Reus es casa. Fotografío y grabo eventos de todo tipo en Reus y alrededores: fiestas, presentaciones de empresa, inauguraciones de locales, conciertos y noches de discoteca.",
  areas=["Reus", "La Selva del Camp", "Cambrils", "Riudoms", "Vila-seca", "Tarragona"],
  body=[
   ("Un fotógrafo cercano para Reus", "Al estar a pocos minutos, puedo hacer coberturas cortas (una presentación, un brindis, una inauguración) sin que el desplazamiento encarezca el presupuesto, y llegar con tiempo para ver el espacio antes de empezar."),
   ("Foto, vídeo o las dos cosas", "Puedes contratar solo fotografía, solo vídeo (reel o aftermovie) o la cobertura combinada. En eventos de empresa entrego también material horizontal para web y presentaciones internas."),
   ("Estilo documental", "No interrumpo el evento para posar a nadie salvo que lo pidas. Busco los gestos reales, la gente riendo y el momento en que la sala se llena, que es lo que de verdad cuenta cómo fue."),
  ],
  includes=["Fiestas privadas y cumpleaños", "Eventos de empresa, presentaciones e inauguraciones", "Conciertos y actuaciones en directo", "Discotecas y sesiones DJ", "Reels y aftermovies", "Entrega en 24–48 h (selección) y 2–5 días (completo)"],
  photos=["social", "micro", "saxo", "fm_dj", "guitarra", "retrato_fiesta"],
  faq=[
   ("¿Cobras desplazamiento dentro de Reus?", "No para Reus ni para los pueblos cercanos del Baix Camp. Para el resto de Cataluña lo indico en el presupuesto."),
   ("¿Haces coberturas de solo una o dos horas?", "Sí. Para inauguraciones, presentaciones o brindis hago coberturas cortas; cuéntame el horario y te paso precio."),
   ("¿Puedo pedir fotos y vídeo a la vez?", "Sí, la cobertura combinada de fotografía y vídeo es habitual y sale más económica que contratar a dos personas por separado."),
   ("¿Cómo reservo fecha?", f"Escríbeme por WhatsApp al +34 644 643 895 con fecha, lugar y tipo de evento. Respondo en menos de 24 horas."),
  ],
 ),
 dict(
  slug="fotografo-fiestas-privadas-tarragona",
  nav="Fiestas privadas",
  service="Fotografía de fiestas privadas y eventos sociales",
  title="Fotógrafo de Fiestas Privadas y Cumpleaños en Tarragona | Aitor Cavero",
  desc="Fotografía y vídeo de fiestas privadas, cumpleaños, aniversarios, graduaciones y cenas de empresa en Tarragona, Reus, Salou y Barcelona. Estilo natural, entrega rápida.",
  h1="Fotógrafo de fiestas privadas y cumpleaños",
  kicker="Cumpleaños · Aniversarios · Eventos sociales",
  lead="Una fiesta privada pasa rápido y casi nadie sale en sus propias fotos. Me encargo de que quede contada de principio a fin: los invitados llegando, los discursos, la tarta, la música y la pista cuando ya nadie se acuerda de la cámara.",
  areas=["Tarragona", "Reus", "Salou", "Cambrils", "Valls", "Barcelona"],
  body=[
   ("Para qué tipo de fiestas", "Cumpleaños (18, 30, 40, 50…), aniversarios, graduaciones, despedidas, cenas de empresa, fiestas de fin de año y celebraciones en casa, masía, restaurante o local privado."),
   ("Natural, sin posados eternos", "Hago un par de fotos de grupo si las quieres y el resto es documental. La idea es que la gente se olvide de que hay un fotógrafo y que las fotos parezcan la fiesta, no una sesión."),
   ("Y si quieres un recuerdo en vídeo", "Además de las fotos, puedo montar un reel corto o un aftermovie de 1–3 minutos con la música que elijas, perfecto para compartir con los invitados."),
  ],
  includes=["Cobertura por horas adaptada a tu evento", "Fotos de grupo opcionales y reportaje documental", "Galería online para compartir con invitados", "Reel o aftermovie opcional", "Entrega en 2–5 días laborables", "Interior, exterior y luz de noche"],
  photos=["saxo", "micro", "social", "retrato_fiesta", "tardeo", "retrato_azul"],
  faq=[
   ("¿Cuántas horas necesito para un cumpleaños?", "Para la mayoría de fiestas basta con 2–3 horas cubriendo la llegada, el momento central (tarta, discursos) y el principio del baile. Te lo ajusto según el programa."),
   ("¿Las fotos se pueden compartir con los invitados?", "Sí. Entrego una galería online con enlace para que cada invitado descargue sus fotos."),
   ("¿Trabajas en masías y casas particulares?", "Sí, en cualquier espacio: casas, masías, restaurantes, locales y salas alquiladas en Tarragona, Reus, Salou y Barcelona."),
   ("¿Puedo pedir solo vídeo?", "Sí. Puedes contratar solo fotografía, solo vídeo o la cobertura combinada."),
  ],
 ),
 dict(
  slug="fotografo-fiestas-mayores-conciertos",
  nav="Fiestas mayores y conciertos",
  service="Fotografía de fiestas mayores, conciertos y festivales",
  title="Fotógrafo de Fiestas Mayores, Conciertos y Festivales en Cataluña | Aitor Cavero",
  desc="Fotografía de directo y aftermovies para fiestas mayores, conciertos y festivales en Tarragona y Cataluña. Para ayuntamientos, comisiones de fiestas, promotores y bandas.",
  h1="Fotógrafo de fiestas mayores y conciertos",
  kicker="Festa Major · Conciertos · Festivales",
  lead="Cubro fiestas mayores, conciertos y festivales en el Camp de Tarragona y el resto de Cataluña: escenario, público, carpas, DJs y orquestas. Para comisiones de fiestas, ayuntamientos, promotores y grupos que necesitan material para comunicar el evento y vender la próxima edición.",
  areas=["La Selva del Camp", "Reus", "Tarragona", "Valls", "Cambrils", "Cataluña"],
  body=[
   ("Del escenario a la carpa", "Fotografío lo que pasa arriba y abajo del escenario: los artistas, pero sobre todo el público, que es lo que más se comparte. En una Festa Major también cubro los actos de día si el programa lo pide."),
   ("Aftermovies al ritmo de la música", "Monto aftermovies y reels editados al ritmo de la música del evento, como el reel de la Festa Major de La Selva del Camp que tienes en la portada. Ideales para redes del ayuntamiento o del festival."),
   ("Material para la próxima edición", "Entrego fotos con y sin recorte vertical para carteles, redes, prensa y web, y una selección rápida en 24–48 horas para publicar durante las propias fiestas."),
  ],
  includes=["Fotografía de escenario y público", "Cobertura de varios días o actos sueltos", "Aftermovie y reels verticales", "Selección rápida en 24–48 h durante las fiestas", "Material apto para prensa, cartelería y redes", "Opción de planos aéreos con dron"],
  photos=["fm_carpa", "fm_publico", "fm_grupo", "festival", "contraluz", "cantante_bn"],
  faq=[
   ("¿Trabajas para ayuntamientos y comisiones de fiestas?", "Sí. Preparo presupuesto por día o por programa completo y facturo a la entidad organizadora."),
   ("¿Puedo tener fotos publicadas durante las fiestas?", "Sí. Entrego una selección editada en 24–48 horas para que se puedan publicar mientras las fiestas siguen."),
   ("¿Haces fotos para bandas y orquestas?", "Sí, tanto de directo como material promocional, y videoclips en videoclips.aitorcavero.com."),
   ("¿Grabáis con dron?", "Es una opción para planos generales del recinto y la plaza, sujeta a permisos y normativa del lugar."),
  ],
 ),
 dict(
  slug="fotografo-eventos-barcelona",
  nav="Eventos en Barcelona",
  service="Fotografía y vídeo de eventos y discotecas",
  title="Fotógrafo de Eventos y Discotecas en Barcelona | Aitor Cavero",
  desc="Fotógrafo y filmmaker de eventos, clubs, fiestas privadas y conciertos en Barcelona. Estilo nocturno, reels para redes y entrega exprés en 24–48 h.",
  h1="Fotógrafo de eventos en Barcelona",
  kicker="Barcelona · Clubs · Eventos de marca",
  lead="Además del Camp de Tarragona, trabajo con frecuencia en Barcelona: clubs, fiestas de marca, eventos privados, conciertos y sesiones DJ. Llevo el mismo estilo nocturno y la misma entrega rápida.",
  areas=["Barcelona", "L'Hospitalet de Llobregat", "Badalona", "Sitges", "Castelldefels", "Tarragona"],
  body=[
   ("Noche y eventos de marca", "En Barcelona hago sobre todo clubs, sesiones DJ, presentaciones y fiestas de marca, donde el material tiene que estar en redes al día siguiente. Por eso entrego una selección editada en 24–48 horas."),
   ("Reels que funcionan", "Monto reels verticales cortos y aftermovies al ritmo de la música, pensados para Instagram y TikTok, con el ritmo y los cortes que la gente no salta."),
   ("Producción de videoclips", "Para artistas de Barcelona también produzco videoclips y visualizers con packs cerrados desde 120 € en videoclips.aitorcavero.com."),
  ],
  includes=["Clubs, salas y sesiones DJ", "Eventos de marca y presentaciones", "Fiestas privadas y de empresa", "Conciertos y showcases", "Reels y aftermovies", "Selección exprés en 24–48 h"],
  photos=["haces", "pista", "dj_calida", "contraluz", "cabina_alta", "retrato_azul"],
  faq=[
   ("¿Te desplazas a Barcelona?", "Sí, trabajo en Barcelona con frecuencia. El desplazamiento desde Tarragona se incluye en el presupuesto."),
   ("¿Cuánto tardas en entregar?", "Una selección editada en 24–48 horas y la galería o el vídeo final en 2 a 5 días laborables."),
   ("¿Puedo contratar solo vídeo?", "Sí: solo vídeo, solo foto o los dos, según lo que necesite el evento."),
   ("¿Haces videoclips en Barcelona?", "Sí. Consulta packs y precios en videoclips.aitorcavero.com."),
  ],
 ),
 dict(
  slug="video-reels-restaurantes-tarragona",
  nav="Reels para restaurantes",
  service="Vídeo y reels gastronómicos para restaurantes",
  title="Reels y Vídeo para Restaurantes en Tarragona y Reus | Aitor Cavero",
  desc="Reels gastronómicos y vídeo para restaurantes, bares y hostelería en Tarragona, Reus, Salou y Cambrils. Contenido vertical para Instagram y TikTok que da hambre.",
  h1="Reels y vídeo para restaurantes",
  kicker="Hostelería · Gastronomía · Negocio local",
  lead="Grabo reels gastronómicos para restaurantes, bares y locales de Tarragona, Reus, Salou y Cambrils: platos, cocina en acción, sala y ambiente, montados en vertical para Instagram y TikTok.",
  areas=["Tarragona", "Reus", "Salou", "Cambrils", "Valls", "Barcelona"],
  body=[
   ("Vídeo que da hambre", "Planos cortos de producto, vapor, fuego, emplatado y manos trabajando, montados con ritmo para que se vean enteros. Es el formato que mejor funciona hoy en redes para hostelería."),
   ("Un ejemplo real", "Puedes ver el reel que hice para 11.11 Restaurant más abajo: una sola sesión de grabación convertida en contenido para varias semanas."),
   ("Sin parar el servicio", "Grabo en horas tranquilas o durante el servicio sin molestar a los clientes. Salgo con varios reels y fotos de los platos para la carta, la web y Google."),
  ],
  includes=["Reels verticales para Instagram y TikTok", "Fotografía de platos y local", "Grabación de cocina, sala y ambiente", "Varias piezas de una misma sesión", "Música y ritmo adaptados a tu marca", "Entrega en 2–5 días laborables"],
  photos=[],
  video="srj63XebCds",
  faq=[
   ("¿Cuántos reels salen de una sesión?", "Depende de la duración y de la carta, pero lo normal es sacar varias piezas cortas de una sola sesión, más fotos de los platos."),
   ("¿Grabas en horario de servicio?", "Puedo grabar fuera de horario o durante el servicio sin molestar. Lo decidimos según el local."),
   ("¿Puedo usar las fotos en Google y en la carta?", "Sí, entrego fotos en alta resolución para carta, web, Google Business y plataformas de delivery."),
   ("¿Haces contenido mensual?", "Sí, puedo plantear sesiones periódicas para que tengas contenido nuevo cada mes."),
  ],
 ),
 dict(
  slug="fotografo-automocion-tarragona",
  nav="Automoción",
  service="Fotografía de automoción",
  title="Fotógrafo de Automoción y Coches en Tarragona | Aitor Cavero",
  desc="Sesiones de fotografía de coches y automoción en Tarragona, Reus y Cataluña: particulares, concesionarios, talleres, preparadores y eventos de motor.",
  h1="Fotógrafo de automoción en Tarragona",
  kicker="Coches · Motor · Eventos",
  lead="Hago sesiones fotográficas de coches en exterior, en localización o en circuito, para particulares, concesionarios, talleres, preparadores y eventos de motor en Tarragona, Reus y el resto de Cataluña.",
  areas=["Tarragona", "Reus", "Valls", "Cambrils", "Vila-seca", "Cataluña"],
  body=[
   ("Luz y localización", "Elegimos sitio y hora pensando en el coche: atardecer, carretera de montaña, nave industrial o parking urbano de noche. La luz y el fondo hacen la mitad del trabajo."),
   ("Detalle y presencia", "Combino planos generales con encuadres bajos y detalles de llantas, faros, líneas de carrocería e interior, como las fotos que ves abajo."),
   ("Para vender o para presumir", "Sirve tanto para un anuncio de venta que destaque como para un preparador que quiere enseñar su trabajo o un particular que quiere fotos de su coche."),
  ],
  includes=["Sesión en exterior o localización", "Planos generales, bajos y de detalle", "Interior y motor si se quiere", "Reels de coche en movimiento opcionales", "Edición y entrega en 2–5 días laborables", "Concesionarios, talleres y eventos de motor"],
  photos=["m1", "m4", "m5", "m2", "m6", "m3"],
  faq=[
   ("¿Cuánto dura una sesión de coche?", "Normalmente entre 1 y 2 horas en una localización, ajustada a la hora de mejor luz."),
   ("¿Haces fotos para concesionarios?", "Sí, tanto sesiones de stock como de vehículos destacados y eventos en el concesionario."),
   ("¿También grabas vídeo del coche?", "Sí, puedo añadir reels verticales con el coche en movimiento y detalles."),
   ("¿Dónde hacemos la sesión?", "Te propongo localizaciones en Tarragona, Reus y alrededores según el estilo que busques."),
  ],
 ),
]

CSS = """
:root{--bg:#0b0b0c;--bg2:#141416;--fg:#f2f0ea;--mut:#9a978f;--acc:#ff3b30;--line:#26262a}
*{box-sizing:border-box;margin:0;padding:0}
html{background:var(--bg);color:var(--fg)}
body{font:400 17px/1.65 'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit}
img{display:block;max-width:100%}
:focus-visible{outline:2px solid var(--fg);outline-offset:3px}
h1,h2,.brand{font-family:'Anton',Impact,sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.01em;line-height:.95}
.wrap{max-width:1100px;margin:0 auto;padding:0 24px}
nav{position:sticky;top:0;z-index:9;background:rgba(11,11,12,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
nav .wrap{display:flex;justify-content:space-between;align-items:center;height:62px;gap:12px}
.brand{font-size:1.3rem;letter-spacing:.05em;text-decoration:none}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--acc);color:#fff;font:800 .85rem 'Inter',sans-serif;letter-spacing:.04em;text-transform:uppercase;padding:14px 22px;border-radius:2px;text-decoration:none;border:1px solid var(--acc)}
.btn:hover{background:#e33127}
.btn.ghost{background:none;border-color:var(--fg);color:var(--fg)}
nav .btn{padding:9px 14px;font-size:.75rem}
.crumbs{font:500 .75rem 'JetBrains Mono',monospace;color:var(--mut);padding:28px 0 0;text-transform:uppercase;letter-spacing:.05em}
.crumbs a{text-decoration:none}.crumbs a:hover{color:var(--fg)}
header{padding:40px 0 56px;border-bottom:1px solid var(--line)}
.kicker{font:500 .8rem 'JetBrains Mono',monospace;color:var(--acc);text-transform:uppercase;letter-spacing:.08em;margin-bottom:14px}
h1{font-size:clamp(2.6rem,8vw,5.6rem);margin-bottom:24px}
.lead{font-size:1.2rem;max-width:760px;color:#d9d6cf;margin-bottom:28px}
.ctas{display:flex;flex-wrap:wrap;gap:12px}
section{padding:56px 0;border-bottom:1px solid var(--line)}
h2{font-size:clamp(1.8rem,4vw,2.8rem);margin-bottom:22px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:32px}
.cols h3{font:800 1.05rem 'Inter',sans-serif;margin-bottom:8px}
.cols p{color:#cfccc5}
ul.inc{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px 28px}
ul.inc li{padding-left:22px;position:relative}
ul.inc li:before{content:"";position:absolute;left:0;top:.7em;width:10px;height:2px;background:var(--acc)}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:10px}
.gal img{width:100%;aspect-ratio:4/5;object-fit:cover;background:var(--bg2)}
.gal.wide img{aspect-ratio:3/2}
.video{position:relative;aspect-ratio:16/9;background:var(--bg2)}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.areas{color:var(--mut);margin-top:18px;font-size:.95rem}
details{border-top:1px solid var(--line);padding:18px 0}
details:last-child{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-weight:600}
details p{color:#cfccc5;margin-top:10px}
.links{display:flex;flex-wrap:wrap;gap:10px}
.links a{border:1px solid var(--line);padding:10px 14px;text-decoration:none;font-size:.9rem}
.links a:hover{border-color:var(--fg)}
.cta-band{text-align:left}
.cta-band p{color:#cfccc5;margin-bottom:22px;max-width:680px}
footer{padding:32px 0;color:var(--mut);font-size:.85rem}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:14px}
footer a{text-decoration:none}footer a:hover{color:var(--fg)}
@media(max-width:600px){.wrap{padding:0 16px}body{font-size:16px}.gal{grid-template-columns:1fr 1fr}.gal.wide{grid-template-columns:1fr}}
"""

e = html.escape


def page(p):
    url = f"{SITE}/{p['slug']}/"
    photos = [P[k] for k in p["photos"]]
    others = [o for o in PAGES if o is not p]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#servicio", "name": p["service"], "serviceType": p["service"],
         "description": p["desc"], "url": url,
         "provider": {"@id": f"{SITE}/#servicio"},
         "areaServed": [{"@type": "City", "name": a} for a in p["areas"]],
         **({"image": [SITE + IMG(u) for u, _ in photos]} if photos else {})},
        {"@type": ["ProfessionalService", "LocalBusiness"], "@id": f"{SITE}/#servicio",
         "name": "Aitor Cavero · Fotógrafo y Filmmaker de Eventos", "url": f"{SITE}/",
         "telephone": "+34644643895", "image": SITE + IMG(P["fm_publico"][0]),
         "address": {"@type": "PostalAddress", "addressLocality": "Tarragona", "addressRegion": "Cataluña", "addressCountry": "ES"},
         "founder": {"@type": "Person", "@id": f"{SITE}/#aitor", "name": "Aitor Cavero"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Aitor Cavero", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": p["nav"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]}
    gal = ""
    if photos:
        cls = "gal wide" if p["slug"].startswith("fotografo-automocion") else "gal"
        gal = f'<section><div class="wrap"><h2>Trabajos</h2><div class="{cls}">' + "".join(
            f'<img src="{IMG(u)}" alt="{e(a)} · Aitor Cavero" loading="lazy" decoding="async" width="720" height="900">'
            for u, a in photos) + "</div></div></section>"
    if p.get("video"):
        v = p["video"]
        gal += (f'<section><div class="wrap"><h2>Reel para 11.11 Restaurant</h2><div class="video">'
                f'<iframe src="https://www.youtube-nocookie.com/embed/{v}" title="Reel gastronómico 11.11 Restaurant por Aitor Cavero" '
                f'loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div></div></section>')
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:image" content="{SITE + IMG((photos[0] if photos else P['fm_publico'])[0])}">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0b0c">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;600;800&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<nav aria-label="Navegación principal"><div class="wrap">
  <a class="brand" href="/">Aitor Cavero</a>
  <a class="btn" href="{WA}" target="_blank" rel="noopener">Pedir presupuesto</a>
</div></nav>
<main>
<header><div class="wrap">
  <p class="crumbs"><a href="/">Inicio</a> / {e(p['nav'])}</p>
  <p class="kicker" style="margin-top:28px">{e(p['kicker'])}</p>
  <h1>{e(p['h1'])}</h1>
  <p class="lead">{e(p['lead'])}</p>
  <div class="ctas">
    <a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp · +34 644 643 895</a>
    <a class="btn ghost" href="/#booking">Ver booking</a>
  </div>
</div></header>
<section><div class="wrap cols">
{''.join(f'<div><h3>{e(t)}</h3><p>{e(x)}</p></div>' for t, x in p['body'])}
</div></section>
<section><div class="wrap"><h2>Qué incluye</h2><ul class="inc">
{''.join(f'<li>{e(i)}</li>' for i in p['includes'])}
</ul><p class="areas">Zonas: {e(' · '.join(p['areas']))} y alrededores.</p></div></section>
{gal}
<section><div class="wrap"><h2>Preguntas frecuentes</h2>
{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p['faq'])}
</div></section>
<section class="cta-band"><div class="wrap"><h2>¿Tienes fecha?</h2>
<p>Escríbeme por WhatsApp con la fecha, el lugar y el tipo de evento y te respondo con presupuesto en menos de 24 horas.</p>
<a class="btn" href="{WA}" target="_blank" rel="noopener">Reservar fecha por WhatsApp</a></div></section>
<section><div class="wrap"><h2>Otros servicios</h2><div class="links">
{''.join(f'<a href="/{o["slug"]}/">{e(o["nav"])}</a>' for o in others)}
<a href="https://videoclips.aitorcavero.com/">Videoclips musicales ↗</a>
</div></div></section>
</main>
<footer><div class="wrap">
  <span>© 2026 Aitor Cavero · Fotógrafo y filmmaker de eventos · Tarragona · Reus · Barcelona</span>
  <span><a href="/">Portfolio</a> · <a href="https://www.instagram.com/aitorcavero/" target="_blank" rel="noopener">Instagram</a> · <a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></span>
</div></footer>
</body>
</html>
"""


def fetch_images(here):
    import urllib.request
    os.makedirs(os.path.join(here, "img"), exist_ok=True)
    for u in {P[k][0] for p in PAGES for k in p["photos"]} | {P["fm_publico"][0]}:
        dst = os.path.join(here, IMG(u).lstrip("/"))
        if not os.path.exists(dst):
            req = urllib.request.Request(WSRV(u), headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=60).read()
            assert data[:4] == b"RIFF", f"no es webp: {u}"
            open(dst, "wb").write(data)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    fetch_images(here)
    for p in PAGES:
        d = os.path.join(here, p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(page(p))
    # sitemap
    urls = [f"{SITE}/"] + [f"{SITE}/{p['slug']}/" for p in PAGES] + [f"{SITE}/llms.txt"]
    with open(os.path.join(here, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.writelines(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n" for u in urls)
        f.write("</urlset>\n")
    assert all(k in P for p in PAGES for k in p["photos"]), "foto desconocida"
    print("\n".join(urls))
