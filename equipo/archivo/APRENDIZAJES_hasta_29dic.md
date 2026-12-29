# Aprendizajes del canal de Albert: **Albertesonrrei**

Todo lo aprendido para el canal de Albert (directos de Twitch → vídeo largo de YouTube + Shorts, TikTok e Instagram): métricas, decisiones suyas, recetas técnicas y errores que no hay que repetir. **Antes de hacer nada, se lee entero.** Las reglas fijas resumidas están en `CLAUDE.md`; si algo de aquí choca con `CLAUDE.md`, manda `CLAUDE.md`.

Ordenado por temas (5 dic). Lo de la antigua cuenta **GNews** (aparcada desde el 30 nov) está en `gnews/GNEWS_ARCHIVO.md`, solo como referencia.

---

## 1. Quién es Albert y cómo trabajamos
- Streamer de Twitch (~1 año y medio de directos en Twitch y TikTok), **fontanero en Andorra**, perro **Apolo**. Llama a sus seguidores "pelotuditos". Juega sobre todo a **GTA 6** y **Rocket League** (antes también GTA 5, Overwatch, Minecraft, Fortnite).
- Canal: **@AlberteSonrreí** en YouTube (con tilde); Twitch y TikTok: **albertesonrrei** (sin tilde); Instagram: **@alberte.sonrrei** (con punto).
- **Directos:** sobre todo viernes, sábado y domingo a las 23:00 (España); a veces entre semana.
- **Juega en consola con capturadora**; portátil con Intel Iris Xe. Graba en local con OBS según `GUIA_OBS.md` (desde el 5 dic, con "Grabar automáticamente al emitir"). **Audio (8 dic):** micro con voice mode (pista 1+2), capturadora y alertas Overlay/TriggerFyre (1+3), música de YouTube en Chrome (1+4), y **Speech Chat (TTS que lee el chat) y Discord solo para él: pista 5, fuera del directo** (captura de audio por aplicación; sin "Audio del escritorio"). La pista 5 sirve de contexto para los clips. **Prueba del 8 dic (1:44):** pista 1 limpia (solo voz + juego/alertas; el Speech Chat no entra), voz con picos de -6 dB (no satura), voz ~10 dB por encima del juego. Fallos: salieron 2 grabaciones de la escena entera y ninguna de la cámara (Source Record puesto en la escena, no en la cámara), una de ellas a ~131 Mbps (~60 GB/h); una alerta también en la pista 4; pista 5 vacía; alerta "fuerte" más alta que su voz. **2.ª prueba (8 dic, 0:58):** ✅ cámara aparte (`… CAMARA.mkv`, Source Record, boca abajo, sin audio: es normal; sincronizar con la grande), ✅ Speech Chat solo en la pista 5. OBS además remultiplexa a .mp4 (mismo contenido que el .mkv: basta uno). Pendiente: cámara a 640x480 (subir a 1280x720/1080p en sus propiedades) y música muy baja en el directo (~-53 dB). **Imagen apagada (8 dic):** en GTA 6 la partida llega oscura y sin color (luz máx. ~166 de 235 a pleno sol, saturación media ~8) y en Rocket League no: es el **HDR de la PS5** en juegos HDR. Arreglo: HDR desactivado en la PS5 (o, si la capturadora lo permite, HDR a la tele y SDR a OBS). Quizá por eso las escenas de noche necesitaban `"brillo"`. Si no hay grabación local, se baja el VOD de Twitch.
- **Una sesión nueva de Claude Code por directo o tarea**, con el repositorio Reel y el entorno "Reel". La rama por defecto es `claude/crear-reel-desde-cero-3uv69x`. **Al acabar cada entrega, juntar la rama de la sesión con la principal** (si la principal es antecesora, basta `git push origin HEAD:claude/crear-reel-desde-cero-3uv69x`); si no, la sesión siguiente no ve las reglas nuevas.
- Sus preferencias de trato:
  - Todo en **español** (mensajes, avisos y explicaciones; nunca en inglés).
  - **Boceto antes de producir** y esperar su "sí"; un cambio de tema = un boceto nuevo.
  - Textos de publicación **por plataforma y listos para copiar**.
  - Revisa los vídeos con mucha atención: **su revisión final es imprescindible**.
  - Todo lo aprendido se guarda aquí.
- **Humor (decisión suya, 17 y 22 nov):** se dejan TODOS los insultos y el humor negro (también racista), la radio del juego y los spoilers. La voz va tal cual; en los subtítulos, puntitos en lo malsonante ("p••a", "n•••o"). Ya se le avisó de que las plataformas analizan el audio: no insistir ni quitar nada.
- **Si pide un momento concreto** ("busca cuando el chat me dice X"), es prioridad: buscarlo (OCR del chat, transcripción) y meterlo en el largo y como clip.
- **Sesiones largas (7 dic):** cuando la conversación se hace muy larga, Albert abre una sesión nueva. Para ampliar la memoria de la sesión a 1 M de tokens: `/model opus[1m]` (depende del plan).
- **Va añadiendo peticiones a mitad de trabajo** (interrumpe para cambiar el título, el formato, un zoom…): apuntar cada cambio, no perder los anteriores y seguir.
- **Equipo de agentes (28 dic, idea de Albert):** nueve especialistas en `.claude/agents/` (el mismo día pidió añadir el `explorador`, antes de tendencias, y el `supervisor`, al final de todo). El crítico es un filtro suave y lo hacen a medias ("que yo ayude al crítico": le enseña lo que filtra y lo que no); el de tendencias le pasa lo que funciona ahora y "que los dos vayan coordinados". Las miniaturas, "como las estamos haciendo últimamente, que me gustan mucho". Forma de trabajar en `CLAUDE.md`; aún sin probar con un directo. Quiere ver al equipo en una **oficina visual ya hecha por otros, no montada por Claude** (opciones en `equipo/NOVEDADES.md`).
- **Si él pone el título o el título de un capítulo**, se usa tal cual ("Raúl se vuelve comunista por culpa del chat"; "temaxo").

## 2. Qué funciona (métricas)
### YouTube (su red principal)
- **Los Shorts son casi todo el canal:** ~90-97 % de las visitas, del feed de Shorts. Casi cada Short tiene un **suelo de 520-1.400 visitas**, así que **más Shorts = más visitas**. Cuando no se suben Shorts, el canal se para.
- **Duración:** los de 15-17 s se ven al 80-150 % (se repiten). Su mejor Short, **"Nunca llegaré a Diamante💎😕" (RL, 15 s): 32 K, 112 % visto**, 71 % se quedan; texto meme arriba ("Estás intentando salir de Brócoli 3 / Mi pana en el Mic:"), cámara arriba y partida abajo. Los de 30-49 s se quedan en 46-63 %: la gente ve ~23-28 s sea cual sea la duración. **Pero Albert (4 dic) prefiere ~20 s si así se ve el contexto y el desenlace.**
- **Lo que mejor funciona:**
  - frustración de jugador con la que se identifica cualquiera (Diamante 32 K, Battlefield 9,8 K, "Gritos y ansiedad" 1,7 K);
  - historia de GTA con el chat (Porsche "El CHAT me obligó…" 1,3 K, el mejor % de likes);
  - su vida real y Apolo (3,6 K, 2,1 K; fontanero 1,35 K).
- **Lo que nunca funciona:** clips de Twitch exportados tal cual (8-12 visitas), anuncios del canal, "resumen del directo", viajes sin chiste, Shorts largos cuyo gancho llega al final (contenedor: 144).
- **Vídeos largos casi sin alcance:** 2-40 visitas cada uno con ~60 subs. La mitad se va en el primer minuto. Los de 24-30 min retienen 3-16 %; el de 16 min (fiesta en helicóptero) retuvo ~60 % y tuvo el mejor CTR (4,9 %) por ser **una historia concreta**. Títulos genéricos o numerados ("segundo directo") = 0 clics.
- **Conversión baja:** ~1-2 subs por 1.000 visitas y **0 compartidos**. 99 % de usuarios nuevos.
- **Público:** hombres ~80 %; 25-34 años 44 %, 35-44 25 %. España 25 %, México 21 %, Argentina 18 %, Colombia/Chile/Perú ~7 % cada uno. Móvil 65 %, **TV 23 %** (textos grandes en los largos).
- **Datos del canal (3 dic):** 59 subs, 78 vídeos, monetización muy lejos (1.000 subs y 4.000 h).

### Repaso de YouTube del 5 dic (vidIQ, datos hasta el 2 dic; YouTube Analytics va 2-3 días por detrás)
- **Ojo con "visitas":** desde el 27 ago 2026 YouTube cuenta la visita desde el primer fotograma. La cifra buena es **"visitas con interacción" (engagedViews)**: en sus Shorts es solo el **27-51 %** de las visitas, o sea, **la mitad desliza en el primer segundo**. El gancho del fotograma 0 es lo que más hay que mejorar.
- **Suelo confirmado y también techo:** los 7 Shorts desde el 20 nov dan **850-1.450 visitas** cada uno; ninguno ha despegado desde Diamante (32 K). El de los 49 s (contenedor) se quedó en 144.
- **El canal vive de los días con Short nuevo:** días con Short, 900-1.600 visitas; del 24 al 28 nov sin Shorts, 0-38 al día. **De los 17 + 3 Shorts del 7.º directo solo se han subido 2** (4 dic): hay reserva para la prueba de 2 al día.
- **La prueba de horarios aún no ha empezado:** se publicaron a las 21:02 (2 dic) y a las 23:09 y 23:22 (4 dic), no a las 19:00 y 21:30. La comparación de horas cuenta desde que se respeten.
- **Los de 16 s se repiten:** "Da igual lo que haga que siempre me la paran" (16 s) se vio al **132 %**; los de 25-34 s, al 46-69 % (17-26 s de media).
- **Likes:** las historias de GTA gustan más (Porsche 2,5 %, pavo 1,9 %, IA de Fortnite 1,7 %) que los de Rocket (0,3-0,6 %).
- **Conversión muy baja:** 12 subs y 4 compartidos en 30 días con ~7.500 visitas. Sigue en 59 subs.
- **Largos:** 3-83 visitas en total; el de RL "DESESPERADO" retuvo de media 17 s (2 %), el de lanzagranadas 14 visitas el primer día. Confirma: el esfuerzo, a los Shorts.
- **Mejor Short nuevo:** "Atraco un BANCO en GTA 6… con un LANZAGRANADAS 💥" (25 s): 1.048 en ~1 día.
- Gasto: 15 créditos.

### Repaso del 7 dic (vidIQ, YouTube del 20 nov al 7 dic + IG y TikTok públicos)
- **YouTube, suelo intacto y techo sin romper:** 10 Shorts entre **700 y 1.470** visitas (la mitad o menos con interacción: 30-50 %). Arriba: "siempre me la paran" (16 s, 1.464, visto al 132 %), Porsche (47 s, 1.374, 35 likes, el que más gusta), ping/pinga (22 s, 1.288), lanzagranadas (25 s, 1.268, visto al 104 % y el mejor *breakout* de vidIQ, 5,1), pavo (1.240). Abajo: "el gol más penetrante" (695) y el contenedor (144). **~1 sub por Short.**
- **La válvula (fontanero, 65 s) hizo 1.186 en 1 día** con 22 likes y 4 comentarios (el que más comenta): su vida real funciona también en YouTube aunque dure 1 min.
- **El reel de la obra con título VS empezó fuerte:** 369 visitas en ~2 h (184 por hora, el mejor arranque de todos).
- **Todos sus Shorts grandes duran 14-17 s** con título corto, emocional y en primera persona + emoji: Diamante 32 K (15 s), "Battlefield 6 es cine" 9,8 K (17 s), Apolo "No quiero ir a trabajar" 3,6 K (14 s), "Esto es Rocket League" 2,7 K (16 s), "Hoy no se duerme soldado" 2,6 K (14 s).
- **Largos:** 40-106 visitas; el mejor (106) retuvo 61 s (6,8 %). Sigue sin alcance.
- **Instagram (@alberte.sonrrei):** la **válvula es el mejor reel reciente (2,5 K, 46 likes, 13 comentarios)**; luego contenedor 2 K, Porsche 1,9 K, ping 1,6 K, helicóptero 1,5 K, radio y banco 1,4 K, pelícano 1,3 K. La obra, 423 el primer día. Flojos: IA de Fortnite (300) y "siempre me la paran" (298).
- **TikTok:** el gaming sigue en **12-184 visitas** (obra 12, Rápidos 28 el primer día); lo que funciona es su vida real (boda fijada 7,8 K).
- Gasto: 35 créditos (quedan 5 hasta el 3 ene).

### Análisis a fondo del 7 dic (vidIQ, 262 créditos: curvas de retención, 14 Shorts vistos segundo a segundo, nicho en YT/IG/TikTok)
**Por qué se va la gente de sus Shorts (curvas de retención + qué pasa en pantalla en ese segundo):**
- **Tiempo muerto = fuga.** Siempre que no pasa nada 3-5 s, se pierde un tercio:
  - camión: 4,5-10 s Jason andando y hablando por teléfono, de 116 % a 48 %;
  - Porsche: 5-12 s conduciendo recto, de 100 % a 66 %;
  - gol penetrante: 4-9 s colocándose;
  - pelícano: de 4 a 15 s sin un solo corte;
  - válvula: 6-13 s forcejeando con la primera válvula, de 93 % a 66 %.
  - **Regla propuesta:** ningún tramo de más de ~2 s sin acción ni frase. Los trayectos (conducir, andar, colocarse) se cortan o se aceleran, y el planteamiento lo cuenta el texto de arriba.
- **Pasado el remate, se van:**
  - la repetición del gol en el pelícano (22-24 s);
  - los aplausos y "dale like" en la válvula: del 35 % al 11 % en los últimos 10 s;
  - la voz grave con vórtice después del gol en "el gol más penetrante" (12-14 s).
  - **Propuesta:** cortar como mucho ~1-2 s después del remate si es su reacción, nunca la repetición del juego. En la obra, aplausos de 2-3 s como mucho y la llamada a la acción en el título o la descripción.
- **Lo que retiene es el chiste, no la edición:**
  - **Diamante (32 K, 142 compartidos y 14 subs, frente a 0-6 compartidos del resto):** plano continuo SIN un efecto. Texto meme que plantea algo cotidiano ("Estás intentando salir de Brócoli 3 / Mi pana en el Mic:"), audio absurdo del colega y gol al final con su celebración.
  - **"Siempre me la paran" (132 % visto):** voz grave épica desde el fotograma 0 ("puedo con todos ellos"), un nombre absurdo para el tiro y un **bucle narrativo**: acaba en "me lo salvan, tío" y vuelve a "puedo pelear".
  - Los efectos (vórtice, zoom) ayudan, pero no sustituyen a una situación con la que te identificas.
- Curvas relativas (frente a Shorts de la misma duración):
  - Diamante 77-83 % y "siempre me la paran" ~70 %: muy buenas.
  - Lanzagranadas 50-78 %.
  - Porsche, camión y pelícano 23-50 %.
  - Válvula 26-50 %.
- **Las visitas siguen a los días con Short:** del 24 al 28 nov, sin Shorts, 0-38 visitas al día; el 4 y el 5 dic, ~2.000.
- **Público:** hombres 79 %; 25-34 años 44 %, 35-44 24 %.
- **Sin la extensión de vidIQ** en su navegador no se ve el dato clave "se quedaron a verlo / deslizaron" por Short. Recomendado instalarla (vidiq.com/extension).

**Lo que despega en su nicho (Shorts, Reels y TikTok en español; canales pequeños ×10-1.000):**
- **El formato ganador en IG y TikTok es su pantalla partida, y casi estática:** cara arriba, juego abajo, texto arriba y reacción real. Ejemplos:
  - IlloJuan con la radio Cocoteo FM: 4,1 M (×1.326), texto "el GTA 6 ya no tiene misiones, solo playlist".
  - "Cuando no vas al gym en GTA VI": 848 K.
  - "LUCÍA DEJA A JASON": 379 K.
  - "GTA 5 parece un pueblo fantasma al lado de GTA 6": 759 K.
- **Temas de GTA 6 que petan:**
  - drama con Lucía: "hace UNA misión sin Lucía y se le raya 💔", 1,3 M en un canal de 460 subs;
  - la radio;
  - NPC haciendo locuras;
  - GTA 5 vs GTA 6: "Policías en GTA 5 vs GTA 6", 3,1 M;
  - realismo: "Se descompone el cuerpo en GTA 6", 2 M;
  - y ahora **Mandy** (escena del fregadero, teorías de asesina): 0,4-1,2 M cada vídeo esta semana.
  - **Idea de oro:** el fontanero arreglándole el fregadero a Mandy (idea que ya propuso Albert).
- **Sketches de vida real sobre GTA 6** ("Cuando juegas demasiado GTA 6" 1,8 M, "Truco para jugar GTA 6" 5,5 M): su cruce obra + GTA es terreno libre.
- **Trucos de gancho de los virales:**
  - **conflicto en el fotograma 0**: comentario del chat en pantalla, como "sos malísimo amigo" (713 K, 14 s); la notificación del juego "La relación de Jason y Lucía ha bajado a Cómplices 💔";
  - **mensajes del chat superpuestos** en el momento cumbre;
  - **corte en seco en mitad del grito**;
  - el remate sincronizado con su reacción física (levantarse de la silla).
- **Top 3 de canales de clips:** "TOP 3 LOCURAS de IlloJuan" 25,8 K, "TOP 5 momentos del primer día" 86,6 K y Danirep 568 K.
  - ~30 s, clips de 7-9 s y un cartel "#3 …" con lo que va a pasar.
  - Se enseña 1 s del #1 al principio.
  - (Nuestro Top 3 estaba pensado de 45-60 s: mejor ~30 s.)
- **Rocket League:**
  - fórmula Diamante "Yo intentando… / Lo que pone mi bro:": "6 de mi 7🫩" 936 K; "Nosotros hoy modo serio para subir de rango / La plática de mis bros:" 448 K en IG;
  - hater del chat + jugada que lo calla;
  - el meme español **"Coches flipantes al lado del balón"**: 3 M y 2,1 M (16 s);
  - rabia ("Rompe el set up como padre alcohólico 😭" 430 K).
- **Fortnite:** golpes de suerte de streamers con la temporada (Rubius y el objeto de One Piece, 2,5 M en 11 s), suerte con el token (32 K), noticias y eventos.
- **Obra y fontanero (para TikTok e Instagram, donde funciona su vida real):** texto meme sobre trabajo real.
  - "Todo el mundo preocupado porque la IA los dejará sin trabajo…" + electricista: 918 K (×300).
  - "Me agrega mi suegro al WhatsApp: / Mis estados:" POV: 1,7 M.
  - "ING: ¿por qué la obra está tardando tanto?": 4,4 M.
  - "Albañiles de los 90 vs los de 2026": 1,1 M (×283) y 3,1 M.
  - Demolición con audio cómico: 16,5 M.
  - Grabados en el curro, en menos de una hora.
- Comentarios del público de GTA 6: piden "parte 2/3" (las series hacen volver) y se quejan de que "no hay en qué gastar el dinero".

### "Se quedaron a verlo" por Short (extensión de vidIQ, 7 dic): EL dato que decide si un Short despega
- **YouTube prueba cada Short con ~1.100-1.300 impresiones en el feed y solo lo amplía si pasa de ~65 % "se quedaron a verlo"** (lo contrario de deslizar).
  - Despegaron (más de 2.000 impresiones):
    - Diamante: 71 %, 22.273 impresiones, 32 K visitas.
    - Battlefield es cine: 66 %, 7.276.
    - Apolo "no quiero ir a trabajar": 66 %, 2.476.
    - "Hoy no se duerme soldado": 64 %, 2.152.
  - Se quedaron en ~1.200 todos los de menos de ~60 %.
- **Shorts del 20 nov al 7 dic, de más a menos:**
  - Válvula: 66 % (puede despegar).
  - Porsche: 57 %.
  - "Siempre me la paran": 54 %.
  - Pelícano: 52 %.
  - Ping: 48 %.
  - Camión: 47 %.
  - Obra VS: 47 % (aún en prueba).
  - Lanzagranadas: 36 %.
  - Gol penetrante: 35 %.
  - Contenedor: 35 %.
  - Pavo: 33 %.
  - IA de Fortnite: 31 %.
  - Media del canal: 46 %. En abril-mayo era 66 %, gracias a Diamante.
- **Por qué fallan los de 31-36 % (vidIQ viendo sus 3 primeros segundos):**
  - **Lanzagranadas:** empieza titubeando ("Mira… voy a atracar… de…") con el personaje corriendo por una calle vacía, y el título ya cuenta el chiste entero. Arreglo: empezar cuando saca el lanzagranadas dentro del banco y usar un título que dé intriga.
  - **IA de Fortnite:** "Hola, muy buenas" + personaje corriendo sin nada; la IA no aparece en los 3 primeros segundos. Arreglo: sin saludo, la voz o la pantalla de la IA en el segundo 1.
  - **Pavo:** trotando por un campo vacío con voz tranquila ("bosque a través… y pavos…"); el título promete una huida que no se ve. Arreglo: empezar cuando coge el pavo o con su frase.
- **Por qué enganchan los de 66-71 %:**
  - **Battlefield:** el disparo y la explosión del helicóptero en los 2 primeros segundos + texto con el que se identifica cualquiera ("…le das al que te ha jodido toda la partida") + ópera de fondo.
  - **Apolo:** primer plano expresivo del perro desde el fotograma 0 + **narrador de documental** ("probablemente el animal más vago de la creación") + situación cotidiana (madrugar).
  - **La válvula (66 %) también abre con el narrador insultándolo:** **el narrador de documental engancha**. Usarlo en más clips, como quería Albert.
  - **Diamante:** texto cotidiano + audio absurdo desde el segundo 0.
- **Regla:** fotograma 0 = la acción o la frase más fuerte. Nada de saludos, dudas, trayectos ni un título que destripe el chiste. Lo que cuente el título tiene que verse en los 3 primeros segundos.
- **Público:** **99 % espectadores nuevos**, 0,9 % ocasionales y 0,08 % habituales. Aún no hay comunidad que vuelva: series ("parte 2"), coletillas y caras repetidas (Apolo, "el Alberte") ayudan a que te recuerden.
- **Largos, CTR de la miniatura:**
  - Rocket "DESESPERADO": 1,2 % de 3.505 impresiones.
  - "NOOB se vuelve SSL": 0,48 % de 3.517.
  - Primer día de GTA 6: 0,84 % de 1.196.
  - Lanzagranadas: 1,6 % de 494.
  - Fiesta en helicóptero: 3,3 % de 61.
  - **YouTube sí les da impresiones, pero casi nadie hace clic** (lo normal es 2-10 %). Hay que trabajar la miniatura y el título de los largos; probar con "Probar y comparar" de YouTube (3 miniaturas).
- **Studio Trends del canal:** lo que buscan sus espectadores es "rocket league highlights" (volumen alto) y cosas de Andorra (vlog, après-ski, El Tarter). Vídeos parecidos que funcionan: DaniRep "Gané 100.000 $ jugando la carrera más difícil de GTA 6" (521 K), "Seguí a esta NPC en GTA 6 y no me esperaba esto 😱" (108 K) y "Robo un McLaren Senna y lo tuneo en GTA 6" (90 K).

### Repaso del 13 dic (vidIQ, 40 créditos; YouTube Analytics hasta ~12 dic, IG y TikTok públicos)
- **La extensión** dio primero `channel_mismatch` (YouTube Studio abierto con otra cuenta). Albert lo arregló y al repetir funcionó (60 créditos en total).
- **"Se quedaron a verlo" (15 nov - 13 dic, impresiones en el feed):**
  - **avión 66,8 % (1.369)** · **válvula 66,4 % (1.140)** · Porsche 56,9 % · "siempre me la paran" 53,8 % · pelícano 52,3 % · **Lucía 50,8 % (970)**;
  - obra VS 47,8 % · ping 47,7 % · camión 46,8 %;
  - **ciclistas 37,3 %** · lanzagranadas 35,8 % · gol penetrante 35,2 % · contenedor 34,7 % · pavo 33,4 % · IA 30,7 %.
  - Media: 47,5 %.
  - **El avión y la válvula pasan del 65 % y aun así se quedan en ~1.100-1.400 impresiones**, sin la segunda ola. Por lo visto, **el listón real está más cerca del 70 %** (Diamante 71 %), o YouTube mira también algo más (tiempo visto, likes). El avión sigue sumando: mirarlo otra vez dentro de unos días.
- **Largos, CTR de la miniatura (1-13 dic):** "Mejor ladrón" **2,19 % con solo 137 impresiones** (el mejor CTR de los tres); lanzagranadas 1,51 % de 530; RL "DESESPERADO" 1,19 % de 3.953.
- **De dónde vienen las visitas de los largos:** las 8 de "Mejor ladrón" son todas de suscriptores (0 de Shorts, de búsqueda o de sugeridos). En RL, **44 de 114 llegan por "vídeo relacionado" desde un Short** (y con eso tiene 30 veces más impresiones). **El enlace "vídeo relacionado" de los Shorts al largo funciona: hay que ponerlo en todos los Shorts del 8.º directo y del 9 dic hacia "Mejor ladrón".**
- **YouTube, últimos 6 Shorts** (visitas · con interacción · media vista · % visto):
  - avión "¿ROCKSTAR?" (84 s): 1.600 públicas · **57 %** · **48 s** · 58 %. Es el único que sigue sumando días después.
  - válvula (65 s): 1.189 · **64 %** · 39 s · 60 %. 3 subs y 2 comentarios: el que más convierte.
  - Lucía cita (37 s): 920 · 47 % · 20 s · 54 %. 26 likes (2,8 %, el mejor % de likes); 2 subs.
  - obra VS (35 s, partida + vórtice fijo): 1.267 · 47 % · 16 s · 48 %.
  - ciclistas (24 s, partida + vórtice fijo): 1.156 · **38 %** · **11 s** · 47 %. Fue el mejor arranque (110/h), pero tiene el peor enganche.
  - ping (22 s): 1.291 · 46 % · 13 s · 63 %.
  - **Todos se quedan en el suelo de ~900-1.600**: ninguno ha despegado. Compartidos: 0-1 en todos. Comentarios: solo la válvula.
- **Curvas:**
  - **Avión:** 69 % hasta el segundo 30. Cae al pasar del tramo corto al largo (31 s) y a los ~12 s de ese tramo largo (43 s). Luego se queda plano en ~48 % hasta el 65 y acaba en 27 %. **Los trozos largos con historia sí aguantan en YouTube** (lo que prefiere Albert).
  - **Lucía:** el diálogo tranquilo y el corte en seco aguantan por encima del 110 % los primeros 4,5 s. Se va un 20 % en el tramo del jet (5-6 s) y otro 25 % en los primeros cortes del caos (13-18 s). Acaba en 20 %: **pasados ~12 s, el caos repetido cansa**.
- **Formato partida + vórtice fijo en YouTube:** los dos peores en enganche (38-47 %) y en media vista (11-16 s). En YouTube, mejor el formato "juego" o la historia a pantalla entera (como ya dice la regla).
- **Largos:** "Mejor ladrón" (26 min): **8 visitas en 6 días** (3 con interacción, 8,7 min de media). Lanzagranadas: 41 (10,6 % visto). RL "DESESPERADO": 114 (6,8 %). En "Mejor ladrón" el problema no es la miniatura (2,19 % de CTR), sino que YouTube casi no lo enseña (137 impresiones) y ningún Short lleva a él.
- **Constancia:** el 9 dic, sin Short, hubo 9 visitas; el 10 dic, con 2 Shorts, 2.255. **Del 11 al 13 dic no se ha subido nada**, y hay terminados sin publicar: Top Gun, bachata, porro con Lucía, Jason inmortal, Rápidos (en YouTube e IG) y ciclistas (en IG y TikTok). **La prueba de 2 al día (19:00 y 21:30) no se está haciendo:** se ha subido a las 4:42, 11:49, 12:26, 19:40, 22:09 y 22:27 (España) y casi nunca dos al día. No se puede medir.
- **Instagram (últimos 6):** válvula **3,4 K** (57 likes, 13 comentarios con "Etiqueta a tu fontanero de confianza") · avión 1,8 K · Lucía 1,5 K (1,7 % likes) · radio 1,4 K · banco 1,4 K · obra VS 1,3 K. Suelo de ~1,3-1,8 K; la vida real dobla al gaming.
- **TikTok (últimos 6, sin contar la boda fijada):** Lucía 717 · avión 696 · obra VS 646 · Rápidos 387 · radio 132 · ping 115. **El gaming ha subido de 100-190 a 650-720 desde el 7 dic** (historias de GTA de 35-84 s); Lucía, con 4 guardados. Los cortos de RL y la radio, en ~120.
- **Subs:** 59 (3 dic) → 64 (13 dic).
- **Conclusiones (propuestas a Albert el 13 dic):**
  - ✅ **Funciona:** la vida real con el narrador (la válvula es la mejor en las 3 redes); las historias de GTA con trozos largos y desenlace (avión: el mejor tiempo visto del canal en los recientes); los títulos con intriga ("¿ROCKSTAR?") y "Cuando…" (los que más gustan); la llamada a etiquetar cuando el tema es cercano ("tu fontanero").
  - ❌ **No funciona:** "Envíaselo a tu pana" (0 compartidos); la partida + vórtice fijo **en YouTube**; los montajes de caos de más de ~12 s seguidos; el largo tal y como está (8 visitas); y los días sin Short.
  - ⚠️ **Hay que revisar** la regla de "< 25 s": en YouTube los de 22-24 s se ven 11-13 s y los de 65-84 s, 39-48 s. Mantener cortos los microclips de un chiste, pero dejar que las historias duren lo que pidan.
- **Aprobado por Albert (13 dic):** reglas nuevas en `CLAUDE.md`: listón del 70 %, historias de la duración que necesiten, caos de ~12 s como mucho, partida nunca en YouTube, "Etiqueta a tu…" en vez de "Envíaselo a tu pana" y Rocket "en crudo" para TikTok (él les pone el audio viral). **El "vídeo relacionado" aún no se lo deja YouTube** ("tienes que seguir creciendo"): avisará cuando se desbloquee.

### Repaso del 17 dic (vidIQ, 60 créditos; YouTube 17 nov-17 dic, IG y TikTok públicos, nicho GTA 6 y Rocket en español)
- **La extensión no estaba conectada** (`extension_not_connected`): no hay "se quedaron a verlo" esta vez. Para el próximo repaso, tener abierto el navegador con vidIQ.
- **EL DATO: Instagram explota con Rocket League hecho por Albert.**
  - "Si Rocket League solo fuera un juego...🥲" (16 dic, 13 s): **48,2 K reproducciones y 452 likes**, ×30 su media.
    - Últimos 30 s del partido, perdiendo 1-2, con el cartel "¡QUEDAN 30 SEGUNDOS!" del juego.
    - El colega por Discord, tranquilo ("hago fake, ¿eh?"); Albert falla y explota ("¡me cago en tu p•ta m•••e!"); el colega: "es un juego, tío, es un juego, ya está".
    - **Audio real del chat de voz**, sin música; **una línea arriba: "Bro es un juego...🥲"**. Se identifica cualquier jugador y se comparte ("literalmente tú").
  - "Mis humildes conversaciones a las 3 AM…" (15 dic, 21 s): **11,9 K reproducciones**, ×8.
    - Un tiro que bota en el larguero y entra, con la repetición.
    - Encima, **un audio viral español de una pelea telefónica** (uno insultando a gritos y el otro tranquilo).
    - Línea arriba: "Mi pana y yo comentando si iba a entrar o no: 🗣️". Corte en seco en el grito.
  - El resto de reels, entre 1,3 y 3,5 K: la válvula, 3,5 K; las historias de GTA (avión 1,9 K, Lucía 1,5 K, obra 1,3 K), en el suelo.
- **TikTok:** esos dos de Rocket son los mejores de gaming (780-800), pero TikTok sigue en 100-800 en gaming. Fijado: la boda, 7,8 K.
- **YouTube (Shorts, 30 días):**
  - Todos en el suelo de 1,0-1,6 K; ninguno despega.
  - El que mejor engancha es el de Rocket de las conversaciones (Vms1vpEpiKY): **55 % de visitas con interacción** y 72 % visto (15 s de 22).
  - Le siguen el avión (57 %, 51 s de media) y la válvula (64 %, 3 subs, el que más convierte).
  - "Si Rocket League solo fuera un juego": 1.462 en 1 día en YouTube frente a 48 K en Instagram: **el mismo vídeo funciona mucho más en IG**.
  - Largos: 40-114 visitas. Subs: 66.
- **Nicho de GTA 6 en YouTube Shorts (español):**
  - Mandan los **informativos**: "5 DETALLES ALUCINANTES" (Vandal, 713 K y 409 K) y **"GTA 5 vs GTA 6: la MISMA escena (PARTE 3)"** (canal de 611 subs, 25,8 K, ×8).
  - "GTA 5 vs GTA 6: 13 años de diferencia" (canal de 36 subs, 26,8 K, ×69).
  - Consolas y PS4 (634 K), trucos, easter eggs (Kraken, payaso, OVNI, ×12), "un oso polar suelto por Vice City" (×12).
  - Casi ningún clip de humor de streamer despega en YouTube.
- **Nicho de GTA 6 en IG y TikTok:**
  - Clips de streamers grandes en **pantalla partida** (cara arriba, juego abajo, frase en grande):
    - Willyrex contra Lucía, 1,8 M;
    - "El culo de Lucía" (Auron), 226 K;
    - "una ABUELA intentó ROBARME" (NPC), 1,2 M;
    - **"EL ACCIDENTE DE MOTO MÁS BRUTAL DE GTA 6"**, 1,6 M;
    - **"La teoría del tráfico: Rockstar te pone coches delante"**, 704 K (canal de 3 K);
    - "JUGAR GTA 6 A LAS 2 A.M. ES RARO", 400 K;
    - la radio (IlloJuan), 194 K.
  - Lucía es el tema estrella. También: una chica eligiendo el maquillaje y el peinado de Lucía, 2,4 M.
- **Nicho de Rocket en YouTube Shorts:**
  - **humor de chat de voz con amigos**:
    - "¡MI AMIGO SE PONE A CANTAR EN MITAD DE LA PARTIDA!" (canal de 297 subs, 173 K, **×137**);
    - "MI AMIGO PONE AUDIOS DE DORAEMON" (84 K);
    - **"Lo mejor es a las 3am 🤣" (138 K en 1 día: su mismo tema de las 3 AM)**;
    - "Que cojones dices" (104 K).
  - Rabia y títulos-lamento: "A una me quedé" (canal de 83 subs, 56 K, ×21), Peereira7.
  - Coches nuevos y mecánicas.
- **Nicho de Rocket en IG y TikTok:**
  - Jugada + texto meme de una línea + canción de moda, sin voz:
    - "Taggea a tu bro que nunca dejará de gritar FAKE" (239 K);
    - "Atento bro, voy a centrar" (775 K);
    - "Fue mi primera vez" (63 K con 66 seguidores).
  - Remontadas: el gol en el segundo 0, de NeneCreative, 7,5 M; el 99-0 que acaba 100-99, 466 K.
- **Conclusiones (propuestas el 17 dic y APROBADAS todas por Albert: "me gustan, cámbialas todas"; ya están en `CLAUDE.md`):**
  1. **Rocket con el chat de voz es ahora lo que más funciona en IG.** Sacar 3-4 por directo con su fórmula:
     - 13-21 s, el momento con su rabia o la charla con el colega, audio real o un audio viral encima;
     - **una sola línea arriba** tipo "Bro es un juego…" / "Mi pana y yo…" (la línea la pone él: no son los textos meme que no le gustaron);
     - corte en seco en el grito.
  2. **Aprovechar el Discord (pista 5 de OBS):** las charlas con los colegas son oro ("amigo canta", "amigo pone audios", "es un juego bro"). Mirar si la pista 5 se puede usar en los clips (avisar a quien salga).
  3. **Publicar primero en Instagram** lo de Rocket y luego en YouTube y TikTok. El mismo vídeo hace 48 K en IG y 1,5 K en YouTube.
  4. **GTA 6 en YouTube:** probar un **"GTA 5 vs GTA 6: la misma escena"** o **"3 detalles de GTA 6 que me dejaron loco"** con sus grabaciones, en serie (parte 1, 2, 3); en el nicho es lo que despega en canales pequeños.
  5. **GTA 6 en IG y TikTok:** pantalla partida con su cara cuando hay cámara. Temas: Lucía, NPC locos, accidentes de moto, "Rockstar te pone coches delante" (sus recopilaciones de conducción encajan ahí).
  6. **Serie "a las 3 AM"** en Rocket: ya le ha funcionado y está de moda (138 K en 1 día otro canal).
  7. Conectar la extensión de vidIQ antes del próximo repaso.

### Banco de ideas (7 dic; mirar antes de cada boceto, proponer 1-2 y tachar las hechas)
- **GTA 6:**
  - **El fontanero y el fregadero de Mandy** (tendencia: escena del fregadero y teorías de que Mandy es asesina, 0,4-1,2 M por vídeo esta semana). Real (él en una obra) o en el juego.
  - **Drama con Lucía**: cada vez que baje la relación o Lucía se enfade ("hace UNA misión sin Lucía y se le raya" 1,3 M).
  - **GTA 5 vs GTA 6** con sus clips (policías, gente, física).
  - **Realismo y detalles** que le dejan loco ("3 detalles de GTA 6 que me dejaron loco").
  - **Reacciones a la radio** (3-5 s de canción).
  - NPC haciendo locuras.
  - Su versión del sketch **"Cuando juegas demasiado GTA 6… y vas a la obra"** (1,8 M y 5,5 M en otros).
  - "No hay en qué gastar el dinero en GTA 6" (queja del público).
  - Seguir a un NPC hasta ver qué pasa.
- **Rocket League:**
  - Fórmula Diamante "Yo intentando ganar / Lo que pone mi bro:" o "Nosotros hoy modo serio / La plática de mis bros:".
  - Comentario de un hater del chat en pantalla + jugada que lo calla.
  - Su versión del meme español **"Coches flipantes al lado del balón"** (3 M).
  - Rabia.
  - Compilación "Rocket League highlights" (es lo que más buscan sus espectadores).
- **Fortnite:**
  - El clip el mismo día de un evento o temporada nueva.
  - Golpes de suerte o mala suerte con objetos nuevos o con el token.
- **Obra y fontanero (sobre todo TikTok e Instagram):**
  - **"Fontaneros de los 90 vs los de 2026"**.
  - "Todo el mundo preocupado porque la IA les quite el trabajo… / Yo, fontanero:".
  - "Me agrega mi suegro al WhatsApp: / Mis estados:".
  - "¿Por qué la obra tarda tanto?".
  - Más vídeos con el narrador Leónidas (la válvula: 66 %, el mejor gancho reciente).
  - Apolo con narrador de documental (66 %).
  - Andorra (vlog, nieve, El Tarter).
- **Series:** "Parte 2" de lo que funcione, para que vuelvan (99 % son nuevos).
- **Nuevas (17 dic):** "Rockstar te pone coches delante" con sus recopilaciones de conducción · "GTA 5 vs GTA 6: la misma escena" (serie) · "Bro es un juego" parte 2 (rabia + colega tranquilo) · serie "a las 3 AM" en Rocket · "mi amigo hace X en mitad de la partida" (charlas de Discord) · el accidente de moto más bestia (ya hay material de las grabaciones).

### TikTok e Instagram
- **TikTok:** el gaming se queda en 100-650; lo que funciona es **su vida real** (boda 7,8 K, "La rutina del mejor fontanero de Andorra" 3,8 K, "trabajando en Andorra" 3,4 K). En TikTok se van en el segundo 2: el primer fotograma tiene que ser ya el clímax.
- **Repaso de TikTok del 5 dic (vidIQ, datos públicos):** 379 seguidores, 1,8 K likes, 104 vídeos. Los 7 de gaming del 21 nov al 4 dic: **98-435 visitas**, 0-1 compartidos. El mejor, **el contenedor (49 s, 435 visitas, 5 comentarios)** con "Etiqueta al que te escondería así": el que fracasó en YouTube (144) funciona en TikTok, donde se aguanta mejor una historia larga y la llamada a etiquetar trae comentarios. Del 7.º directo solo hay 1 subido en TikTok. **Bio sin enlace a Twitch** y foto de perfil con un logo genérico (en TikTok, donde funciona su vida real, mejor su cara).
- **vidIQ solo tiene YouTube conectado** (5 dic). Para ver estadísticas privadas de Instagram (retención, omisión) y TikTok hay que conectarlas en vidIQ (`vidiq_social_account_connect`, gratis). Su Instagram es **@alberte.sonrrei** (con punto; distinto de TikTok/Twitch). Con datos públicos se lee con `vidiq_ig_profile_reels`; para las privadas (retención, omisión), conectarlo por OAuth en vidIQ. Las búsquedas fallidas no gastan créditos; las que salen bien, 5 cada una.
- **Repaso de Instagram del 5 dic (@alberte.sonrrei, datos públicos):** **2,1 K seguidores** (su red con más seguidores: YouTube 59, TikTok 379), 103 publicaciones, enlace a Twitch en la bio (con la errata "sonrria") y logo genérico como foto.
  - Reels del 21 nov al 4 dic: **282-1.900 reproducciones**. Los mejores, **el contenedor (49 s) y el Porsche (48 s): 1.900 cada uno**, y con más likes (1,7 % y 1,1 %). Luego helicóptero, ping y lanzagranadas (~1.500), pelícano (1.300). Flojos: IA de Fortnite (282), "siempre me la paran" (288, sin pregunta en el texto) y camión (367).
  - **Lección por plataforma (2 veces en IG + 1 en TikTok):** las historias de GTA de ~45-50 s con planteamiento y desenlace funcionan mejor en **Instagram y TikTok**; en **YouTube Shorts** ganan los de 15-20 s (el contenedor tuvo 144 en YouTube). Ojo: los de 48-49 s llevan más días publicados, aunque el camión, más antiguo, se quedó en 367. Probar: versión larga de la mejor historia de GTA para IG/TikTok y la corta para YouTube.
  - Likes muy bajos (0,2-1,7 %): hay reels con 1.500 reproducciones y 3 likes.
  - **Fijados desactualizados:** arriba hay dos reels de 2025 (uno con el "sorteo de 40 € al llegar a 50 seguidores"). Recomendado fijar los 3 mejores de ahora (contenedor, Porsche y el mejor del 7.º directo).
  - El reel con más reproducciones de los recientes sigue siendo el de 2025 con colaboración (@losterlegend_official, 2.900): las colaboraciones dan alcance.
- **Instagram:** segundo después de YouTube (pavo: 1.634 reproducciones, omisión 33 %). El gancho decide si sale en la pestaña Reels o solo a seguidores. No se puede leer sin login: pedir capturas de Estadísticas.

### La competencia (vidIQ, 3 dic)
- Canales parecidos que crecen: serraddor (RL + Fortnite, Shorts de 8-15 s, anuncia su directo en cada Short) y Rikiimaru12 (clips de streamers).
- **Rocket:** los Shorts que despegan duran 8-21 s; títulos como frase dicha por él con 💀🫩🗣️ ("y pierdo de las dos formas") o que piden acción ("Envíaselo a tu bro que…", "¿Aura o no?").
- **GTA 6:** QUIÉN + QUÉ + "en GTA 6" + emoji con giro final. Temas que petan: **la radio** (4,1 M), **realismo y detalles**, **drama con Lucía** (1,2 M), **NPC haciendo locuras**. Recopilaciones "Top 3" de 50-90 s funcionan en canales de clips.
- **Instagram y TikTok de GTA 6:** casi todos los que despegan llevan **la cara del streamer grande arriba y el juego abajo** (pantalla partida).
- El "POV:" lo siguen usando clips que funcionan, pero **Albert no lo quiere (3 dic)**: se mantiene su regla.

### Nicho en español, Shorts que despegan (vidIQ outliers, 7 dic)
- **GTA 6:** dominan **realismo y listas de detalles** (Vandal "detalles alucinantes" 542 K; 3DJuegos 275 K). Canales pequeños que multiplican ×7-19 su media: "El gameplay MÁS REALISTA" (428 K, ×10), "GTA 5 frente a GTA 6" (30 K, ×8, canal de 216 subs), "Los 3 mejores TRUCOS" (×12), "7 cosas que debes saber", "Los 6 finales" (×19). **Idea:** Shorts "3 detalles de GTA 6 que me dejaron loco" con sus reacciones del directo, o GTA 5 vs GTA 6 con sus clips.
- **Rocket League:** ganan **clips de streamer de 13-20 s con título emocional de una frase + emoji**: "Porque tú eres el 6 de mi 7🫩" (936 K, ×24, 18 s), "El último WTF 😂" (762 K), "Que se vayan todos!" (336 K, 13 s), "Este juego va a acabar conmigo 😔" (148 K, 15 s), "🎶Como canta" (51 K, ×23, canal de 713 subs). Es su misma fórmula de Diamante: **en RL, cortos y título-lamento.**
- **Fortnite:** manda la **actualidad** (resumen del evento de la nueva temporada 459 K ×24, noticias 285 K y 105 K), memes del lore y clips de 10-11 s ("Increíble jajsjs" 349 K). Su clip de la IA y el token encaja con "buscando el token" de otros (×5,7). **Si juega a Fortnite en una temporada nueva o un evento, subir el clip ese mismo día.**

### Cómo medir
- Mirar a las **24 h** y a los **3 días**. Por orden: % que se queda / omisión (gancho), retención (>60 %), compartidos y guardados (>1 %), seguidores nuevos.
- Cambiar 1-2 cosas por vídeo. Lo que funciona dos veces seguidas pasa a regla; lo que falla dos veces, se descarta.
- **vidIQ** (conectado al canal): repaso cada 1-2 semanas. **150 créditos al mes** (renueva el 3 de cada mes; ~5 por consulta, 10 la auditoría). Decirle a Albert los créditos gastados. **Albert amplió el plan el 7 dic: 2.000 créditos al mes** (renueva el 7 de cada mes; el 7 dic quedan 1.678) y **la extensión de vidIQ instalada** en su navegador (da "se quedaron a verlo", CTR de miniaturas, Studio Trends). Ver un Short segundo a segundo (`vidiq_watch_shortform_content`) cuesta 10 y es lo más útil para saber qué pasa en el segundo en que se va la gente.

## 3. Estrategia vigente (3 dic, aprobada por Albert)
1. **2 Shorts al día**, en prueba 2 semanas (hasta ~17 dic): **19:00 y 21:30 (España)**. Después comparar con vidIQ (`channel_analytics` por vídeo y por día) y quedarse con la mejor hora.
2. **Un solo vídeo largo por directo** (el del mejor juego). El esfuerzo va a los Shorts.
3. **Microclips** de 10-15 s (3-4 por directo) y **pantalla partida** en TikTok/IG (2-3 por directo).
4. **Un "Top 3 del directo" a la semana** (prueba).
5. **Más suscriptores:** cada Short enlazado a su largo ("vídeo relacionado"), comentario fijado con pregunta + suscripción + Twitch, y cada clip pide compartir u opinar.
6. **Canal (recomendado el 30 nov, pendiente de Albert):** handle sin tilde, descripción nueva sin erratas ("Twich", "sonrria") que diga qué hay y cuándo hay directo, enlaces a Twitch/IG/TikTok, trailer y listas "GTA 6" y "Rocket League".

## 4. Clips (Shorts, TikTok, Instagram)
### Qué se elige
- Empezar YA en la acción y acabar justo después del remate. Como mucho 1-2 cortes por clip.
- Buscar momentos puntuando risas + gritos + tacos y leyendo la transcripción entera; revisar fotogramas antes de elegir.
- Temas de GTA 6: radio (máx. 3-5 s de canción), realismo, Lucía, NPC. En Rocket: frustración, goles, el compañero.
- Si le pregunta algo a alguien (la IA, un colega): **dejar siempre la respuesta**, pero solo las partes que se oyen bien (medir el volumen; Albert prefiere cortarla antes que oírla mal).

### Duración y cortes (4 dic)
- **Clip de una pelea o acción (7 dic):** "cuando acabe la pelea, ahí se acaba el clip": no alargar con el comentario de después; su primer comentario + la acción entera.
- **Clips normales: ~18-22 s, siempre < 25 s.** Los de 14-15 s se quedaban sin contexto (Albert: "es mejor que sean de 20").
- **Microclips de 10-15 s y de Rocket de 8-15 s:** solo cuando el chiste es uno y se entiende entero.
- **Cortes con aire:** `corte()` deja ~1 s antes y ~2 s después; si sigue hablando, solo añade frases completas (acaban en . ? ! o risa).
- **Nunca acabar a mitad de frase** ("¿Quién…", "Desatasco…"): `M(..., fin=...)` en `configs/vod7/preparar_clips.py` fija el final justo tras la última frase completa.
- **Revisar siempre el primer segundo** (en la bachata había 2 s de pantalla gris del cambio de cámara) y que el desenlace se vea.

- **Correcciones del 8.º directo (6 dic):** el clip de la alarma no le gustó nada, **y quiere fuera también del largo** (la alarma y "la señora del culo"); el del "ñoche" tampoco le convenció; se quedó "me escondo de la policía debajo del agua"; el de Jason inmortal, **más largo** para que se vea cómo aparece Jason de la nada (42 s); el de los muertos abrazados, **empezar en el planteamiento** (entra al banco y reparte granadazos) y luego el desenlace. Lección: también en los clips, si el chiste depende de algo que pasa antes (la explosión) o después (Jason reaparece), se incluye aunque pase de 25 s.

### Texto de arriba y títulos
- **Títulos que puso él (7 dic):** primero "TU COLEGA CUANDO SE PONE A / CHAMBEAR POR PRIMERA VEZ:" y luego lo cambió a **"TODO EL MUNDO ACABANDO LA HISTORIA DE GTA 6 / VS / LO QUE YO ME DEDICO A HACER:"** con la parte de arriba en amarillo, el "VS" en medio y lo suyo separado en blanco → `"titulo_vs": [[líneas amarillas], "VS", "línea blanca"]` en el cfg de `compilacion.py` (4 filas en la franja de arriba; probado en "partida").
- Texto meme arriba desde el fotograma 0, en 2 líneas, **sin "POV:"**: frase directa o "Cuando… / Mi pana: / Yo:".
- Cada clip **pide algo**: compartir ("Envíaselo a tu pana que…") u opinar ("¿Gol o no gol?").

### Voz grave + vórtice
- **Voz grave "E"** en **una** frase elegida a mano por clip (`"graves"`), sobre todo en el insulto o el humor negro. `GRAVE_AF` en `efectos.py`: cinta al 78 %, rubberband conservando formantes, menos 320 Hz, más 2,6-5,5 kHz (con la versión anterior no se entendía "gonorrea"). Se ralentiza la frase entera. La automática en todas las frases con tacos alarga y aburre.
- Si Albert usa **su propio efecto de voz grave en directo** (desde el 6.º directo; su voz normal ~100 Hz, la del efecto ~55-60 Hz; Scribe lo marca como `[voz distorsionada]`), ahí no se añade la nuestra.
- **Vórtice = voz grave (4 dic):** su cara en grande + vórtice suave (`VORTICE = 0.32`; 0.45 era fuerte, 0.7 irreconocible) durante toda la frase grave. `compilacion.py` lo hace solo a partir de `"graves"` (`cargar_config`); `"vortice_en_grave": false` lo desactiva. Las reacciones sueltas se quitan salvo las de intensidad 0 (`"reacciones": [[s, dur, 0]]`: solo su cara en grande, p. ej. cuando el juego se queda en negro). `"cara": [x, y]` = centro de su cara en la cámara (`[0.48, 0.38]` en vod7).
- **Efectos de cara que van cambiando (Albert, 6 dic): "que en un vídeo sea el vórtice, en otro se me aplaste la cara, en otro el vórtice a un lateral…".** `compilacion.py` tiene `efecto_cara()` con 6 efectos: `vortice`, `aplastar`, `vortice_lado` (espiral descentrada, suave 0.36), `bulto` (hinchada), `chupar` (suave 0.5) y `ondas`. En los clips se elige con `"efecto"` en el cfg (rotar de un clip a otro); en el largo, `largo_directo.py` los pone en rueda en cada frase grave. Siempre que se le reconozca.
- Albert eligió el vórtice (espiral) frente al "bulto" (`deformar()`, sin usar).
- **Efectos de cara elegidos (20 dic, hoja de 14 pruebas `configs/vod20/prueba_efectos.jpg`):** para cualquier momento, **1 vórtice, 2 cara aplastada y 3 cara hinchada**; **12 zoom con temblor (`"temblor"`: golpe de zoom a la cara, girada y movida) solo cuando se enfada o dice "me cago en la puta"**. Descartados: chupada, espejo de feria, deep fried, glitch, trauma B/N, ojos láser, cabeza alargada, cara espejo, negativo y pixelado.
- **Vórtice FIJO todo el clip (Albert, 7 dic, clip de la obra en pantalla partida):** "que tenga el efecto constante, el mismo efecto todo el rato en mi cámara" → `"efecto_fijo": 1.0` en el cfg: el vórtice suave va en su cámara desde el primer fotograma hasta el último, con la misma intensidad (en las frases graves solo se acerca su cara). Por ahora en formato "partida". También existen `"efectos": [...]` por momento (un efecto por frase grave) y `"congelar": s` (imagen quieta desde ese segundo, si el juego abre un menú mientras habla).
- **Varias voces graves si él las pide** ("con sus voces graves"): en el clip de la obra, dos frases ("Y me peleo con todos los obreros, chaval" y "No hay casco que te salve de esta pala").

### Formatos
- **Reels de GTA para redes sacados del largo (Albert, 7 dic: "que tengan las mismas características que los anteriores"):** **pantalla partida + vórtice FIJO en su cara todo el clip** (`"formato": "partida"`, `"efecto_fijo": 1.0`), voz grave en 2-3 frases (las mejores), **título meme suyo** en la franja de arriba ("Cuando…", "Tu colega cuando…", "Todo el mundo… VS lo que yo…") y **sin narrador** ("aquí no quiero ningún narrador ni nada por el estilo, solo la voz grave"). Se le puede proponer el narrador, pero en estos clips lo rechazó.
- **Zoom a la partida en el momento clave** (Albert, 7 dic: "que se haga un zoom hacia él para que se note cómo pasa por encima"): cuando lo importante pasa pequeño o lejos (un atropello, algo que aplasta), `"zoom_punto": [[s, dur, cx, cy, zoom]]` (centro en 1280x720, ×1,6-1,9) + zoom a su cara a la vez (`"reacciones": [[s, dur, 0]]`).
- **Memes de edits de Reels (Albert, 7 dic):** le gustan (Mr. Increíble traumado justo después de lo bestia, con sonido de trauma). Ver el clip de los ciclistas en el historial.
- **"juego"** (YouTube Shorts): partida 4:5 a todo el ancho, cámara pequeña arriba a la derecha, subtítulos karaoke abajo. Le gusta más que la cámara grande.
- **"partida"** (TikTok/IG, 2-3 por directo): títulos arriba, cámara 1080x640, partida 1080x984 debajo, subtítulos bajo la costura (`JUEGO_P` o `"box_partida"`).
- **`"cam": [x0, y0, x1, y1]`** en 1280x720 si la cámara del directo cambia de sitio (vod4-vod7: `[45, 221, 261, 384]`). **`"cam_entera": true`** si la cámara no es 16:9 (si no, se recorta y se amplía ×2 y queda borrosa y rojiza).
- **Noche:** `"brillo": 1.7` (gamma solo a la partida). **Ojo (7 dic): con luces rojas de coches queda rojizo y a Albert no le gusta**; mirar una vista previa y, si tiñe, sin brillo.
- **Top 3:** sticker `"tipo": "numero"` (número gigante amarillo con brillo rosa).
- **Recopilaciones de capturas de consola:** un título fijo, sin cámara, `"alejar": 1.25` (Albert: "se recortaba demasiado"), `"box"`/`"crop_x"`, sonido del juego en estéreo (`recopilacion_consola.py`).

### Clips de consola sin su voz
- Sonido **original del juego en estéreo**, sin música ni efectos, solo loudnorm, pegado con `-c:v copy`. Sin subtítulos, sin voz grave ni whoosh (`"suave": true`). Encuadre que sigue al personaje: `"crop_x"` y `"sin_cam": true`.
- **Quitar su voz:** `separate_stems` de Higgsfield (htdemucs). Audio original intacto y **solo donde habla él** (palabras de Scribe ±0,2 s, fundidos de 60 ms) el stem sin voz (`audio_sin_voz.py`). Comprobar con Scribe que no queda su voz.
- **Antes, medir el juego frente a su voz:** en las capturas con micro del 22 nov el juego estaba 17-34 dB por debajo y al subirlo sonaba robotizado. Albert se quedó con los clips **sin audio**. Si está muy bajo: avisar y pedir la captura sin micro (PS5: Ajustes → Capturas y emisiones → Capturas → sin "Incluir el audio de tu micrófono").
- **Quitar la música de la radio dejando el juego** (30 nov, clip del drift): `separate_stems` modo **four**. Motor y derrapes caen sobre todo en **other** y **bass**; la radio en vocals, drums y parte de bass/other. Mezcla que funcionó: other + bass + drums solo donde no hay bombos (energía <150 Hz por cuartos de segundo) + vocals solo en la frase del juego; estéreo + loudnorm. Comprobar con Scribe (`tag_audio_events`: "motor", no "música").
- **Clip del drift (30 nov):** Albert lo quiso **desde el principio original** y cortado justo antes de la escena del taller, con zoom al diálogo "¿Entras?". Lección: no recortar el arranque si no lo pide; acabar en el remate de la partida. El zoom a una zona fija (`"zoom_zona"`) y los fotogramas a 1920x1080 no están en `compilacion.py`: el cambio está guardado en `albertesonrrei/parches/zoom_zona_drift.patch` (`git apply`) por si vuelve a hacer falta.

### Vídeos de su vida real (fontanero)
- **✅ VERSIÓN FINAL de la válvula (6 dic, v4): "ahora está perfecto".** Albert quiere que **todos los vídeos de la obra se hagan igual** (fórmula en `CLAUDE.md`) y que **el narrador se use a partir de ahora también en los clips normales**. Para reutilizar `edit_valvula.py`: cambiar `TRAMOS` (src0, src1, velocidad), `I_ABRE` (tramo a cámara lenta antes del BOOM), los puntos `ROJA/AZUL/CARA` y la lista de `zooms()`, las frases de `VOZ` y los títulos; `--audio` rehace solo la mezcla.
- **Edit de la válvula (5 dic, `albertesonrrei/edit_valvula.py`):** vídeo de móvil de su trabajo sin voz (solo suspiros) → ~60 s (v2) con **narrador con mala leche** (ElevenLabs, voz **"Leónidas"** `YKrm0N1EAM9Bw27j8kuD`, castellano ronco; `eleven_multilingual_v2`, `speed 1.15`, stability 0.35, style 0.55; a velocidad normal sale lentísimo), zooms que **alternan entre la válvula que se mueve y su cara** (petición suya), tramos acelerados ×2-3 y cámara lenta en el momento clave, música épica (ElevenLabs `/v1/music`) que se corta en seco en el ¡BOOM!, aplausos (`/v1/sound-generation`) y montaje de público aplaudiendo (Higgsfield `seedance_2_5`, 6 s 720p sin audio, 3 planos en un clip: ~42 créditos con 50 % de reembolso). Le gustan: frases tipo "mira la cara de gilipollas que se le está quedando", llamarle **"el Alberte"** (no "Alberto").
- **Corrección de Albert (6 dic): "alárgalo y sin tanto zoom, que se vea bien la situación: cómo intento agarrarla, cómo fallo y lo vuelvo a intentar".** v2: ~60 s, casi todo **a velocidad real o ×1,5-2** y en **plano entero** (todo el vídeo a lo alto con los lados desenfocados), zooms suaves (×1,4-1,8) solo en los momentos clave (la válvula cediendo, su cara con el insulto, el final). En sus vídeos de vida real, **el contexto de los intentos fallidos es el chiste**: no esconderlo con zooms ni acelerarlo de más.
- **v3 (6 dic), cambios suyos:** frases del narrador escritas por él ("Su única misión: abrir dos válvulas. Parecía una tarea fácil… pero no para este mono con pocas capacidades"; "usando el móvil para tener una visión tridimensional… y ni aun así es capaz de conseguirlo"), más zooms cortos (×1,4) **en los intentos fallidos de agarrarla**, y cierre con **"Y dale like, para que este puto inútil no pierda su trabajo"** (prefirió "puto inútil" a "mono" en el like) con el título "DALE LIKE 👍" al final. 64 s.
- **Audio (queja de Albert, 6 dic):** "se escuchan como interferencias" → era el **sonido original acelerado/ralentizado** muestra a muestra (chasquidos): en edits con velocidad cambiada, **quitar el audio original** (o usarlo solo en tramos a ×1). "Los aplausos tapan al narrador" → **aplausos más bajos y que se aparten (-14 dB) cuando habla el narrador**; la música épica le gusta tal cual. Dejar margen en la mezcla (pico <1) antes de loudnorm.
- Lección técnica: si lo importante está arriba del plano (las válvulas), el título tapa: **franja propia para el título** (330 px) y el vídeo debajo. El móvil graba con rotación 90° (cv2 ya la aplica). Comprobar la narración con Scribe sobre el vídeo final.
- **Carpeta "Grabaciones para Claude" (8 dic): `1XOO9fz4XAu06EEv4EhRx2hmReEvukbAZ`, compartida con enlace (lector).** Ahí sube Albert las grabaciones de OBS y lo que quiera pasarme. Listar con el conector de Drive (`search_files` con `parentId = '…'`) y bajar SIN token: `curl -L -o x "https://drive.usercontent.google.com/download?id=ID&confirm=t"`. El token (formulario) solo hace falta para SUBIR a su Drive. No quiere el formulario cada vez (8 dic); nunca pedir usuario ni contraseña.
- Drive: si el token caduca y Albert no quiere el formulario, el archivo compartido con enlace se baja igual con `drive.usercontent.google.com/download?id=…&confirm=t`.

## 5. Vídeo largo de YouTube
- **Un juego por vídeo, 12-16 min**, solo lo mejor. Estructura: **avance de 10-15 s** (recortes de 3-5 s, sin saludo) → primer capítulo → **saludo** ("¿Qué pasó, pelotuditos?", cuando ya se ve su cámara) → resto de capítulos.
- **El avance empieza con su frase más potente** (con voz grave si la lleva; se aplica si la frase cabe entera). **Revisar sus fotogramas:** acción hasta el final, nada de pantallas negras ("ELIMINADO").
- **Cada capítulo: planteamiento → momento → desenlace** (queja principal del 4 dic). Si el contexto está lejos: trozo de contexto + corte + momento. Ejemplos: la señora que llora antes de pegarle, "nos tapamos la carita, entramos aquí" antes de la joyería, ver el atropello, entrar al banco con el lanzagranadas, "¿escuchan un pedazo de rugido?" antes de Bigfoot.
- **Un capítulo por contexto (Albert, 6 dic):** si algo pasa dentro del mismo atraco o la misma huida (el gato dentro del banco del puro), va en el MISMO capítulo con un corte, sin rótulo nuevo.
- **Zoom al chat** cuando un mensaje le hace reír (OCR con tesseract), máximo 2 por tramo (con 3, `zoompan` falla).
- **Zoom al gameplay** cuando pasa algo lejos o pequeño o cuando él señala algo: `zoom_juego=[(t, dur, cx, cy, zoom)]` (centro en 1280x720, zoom ~1.8-1.9, ~3 s).
- **Voz grave en ~12-13 frases** (Albert pidió más el 4 dic), con **vórtice a la vez** (`preparar()` lo añade solo; `reacciones=[(t, dur)]` para reacciones extra: explota, acerca la cara a la cámara).
- **Marco de la cámara:** neón de azul eléctrico a morado, esquinas redondeadas, píldora con Twitch + "albertesonrrei" (`marco_cam.py`). **Logo OFICIAL del juego** (el wordmark "GTA 6" hecho a mano le pareció horrible): `logos/gta6_oficial.png` (de raw.githubusercontent.com, homarr-labs/dashboard-icons; jsdelivr está bloqueado), `--logo_alto 0.42` para logos cuadrados. Si un tramo es de otro juego (el saludo), `marco_tramos` con marco sin logo.
- **El chat se queda visible** (decisión del 30 nov); de la referencia de Auron solo se toma la cámara pequeña a la izquierda con marco.
- **Música en el directo:** no se quita; solo se evitan tramos de más de ~3-5 s con solo música. Si una reclamación de Content ID bloquea un vídeo, separar la música con `separate_stems`.
- **Título = UNA historia concreta** (como un Short), nunca "directo N". **Título y miniatura cuentan la misma historia** (en el 4.º directo no coincidían).
- **Capítulos en la descripción:** calcularlos con la duración real de cada tramo (avance primero, luego s00, s01…).

- **Prueba (6 dic, 8.º directo): DOS largos de ~13 min en vez de uno de 25** cuando el directo da para mucho (3 h de GTA con mucha acción), cada uno con UNA historia para el título y la miniatura: "Robo 3 bancos y me escapo en barco" (14,7 min) y "Arranco una caja fuerte con el coche" (12 min). Motivo: los de 24-30 min retienen 3-16 % y el de 16 min con una historia, ~60 %. Comparar con vidIQ; si funciona, pasa a regla.
- **Clips = solo locuras con acción** (Albert, 6 dic): persecuciones, tiroteos con la policía, barcos, helicópteros… con planteamiento y desenlace aunque duren 40-70 s. Lo de "charla" o más simple (la alarma, el NPC que graba, el perrito) va como fragmento rápido en el largo, no como clip. "Muchos clips se quedan flojos y no los acabo subiendo porque me parecen muy simples."

## 6. Miniaturas e historias
- **Regla de Albert (30 nov): miniaturas SIN TEXTO.** El frame más épico y luminoso, muy revelado (nitidez, luz, sombras levantadas, saturación ×1,45, tono cálido, bloom, viñeta; borrar avisos del HUD con cv2.inpaint), y **su cara recortada e integrada** en un personaje o un coche, **sin contorno blanco**, algo más grande que la cabeza real.
  - Recorte: `recortar_cabeza.py FOTOGRAMA_CAM salida.png x0,y0,x1,y1` (recorte ajustado a la cabeza; MediaPipe selfie_multiclass con ai-edge-litert). Ejemplo: `configs/vod4/miniatura_porsche_cabeza.py`.
  - **Alternativa con IA** (Higgsfield, `nano_banana_pro` 2K 16:9; usada en vod6 y vod7): referencias = su foto en alta + un fotograma del juego; "EXACT face", cara ~40 % del alto; solo personajes originales; correcciones con `seedream_5_5`. Coste: ~4 imágenes + 1 edición por vídeo. Albert manda una foto suya en alta con la cara que encaje; no pedirle sesiones de fotos.
- **Fondo del perfil de TikTok (15 dic):** TikTok tiene ya "Añadir fondo" en Editar perfil (le salió a Albert; solo deja **cargar imagen o una publicación ya subida**, nada animado). Sin medida oficial (guías: 1080x540 2:1); Albert lo quiso de **1920x1080**. `albertesonrrei/fondo_tiktok.py` (fondo sin textos del banner, Higgsfield `2f804853…`, + `marca/albert_apolo_dibujo.jpg`): Albert y Apolo a la izquierda, textos a la derecha y el **centro libre para la foto de perfil**. Archivos: `marca/fondo_tiktok_1920x1080.jpg` y `_sin_texto.jpg`. 
- **Historia para anunciar un vídeo nuevo:** `historia_video.py ILUSTRACIÓN MINIATURA salida.jpg X_CENTRO "LÍNEA 1" "LÍNEA 2" [feed]` (1080x1920: "NUEVO VÍDEO", fondo con su cara, la miniatura con play, el título y "Ya en mi canal"; con `feed` al final sale en 4:5, 1080x1350, para el feed de Instagram). Siempre las dos: historia (TikTok e historias de Instagram) y feed. Recordarle el adhesivo de enlace.

- **Marca ✅ FINAL (5 dic): Albert eligió el logo C** (solo su cara en dibujo guiñando el ojo con la lengua fuera, borde de pegatina blanco y neón azul→morado) y el banner tal cual. Archivos: `marca/logo_C_perfil.jpg` (foto de perfil con margen para el círculo), `logo_C_nombre.jpg` (con "ALBERTESONRREÍ"), `logo_C_pegatina.png` (transparente, para cámara/vídeos/miniaturas) y `banner_youtube.jpg`. El original C tenía una neblina gris abajo: se recortó la pegatina (borde blanco + neón) y se puso sobre fondo azul marino limpio.
- **Marca nueva (5 dic, proceso):** logo en dibujo de Albert (lengua fuera, gorra de fontanero, llave inglesa y mando, neón azul→morado como el marco de la cámara) en 3 versiones (`albertesonrrei/marca/logo_A/B/C.jpg`: A personaje con fondo redondo, B escudo esports, C solo la cara) y banner de YouTube 2560x1440 con Albert y **Apolo** en dibujo + atardecer neón Andorra/ciudad tropical (`banner_youtube.py FONDO DUO salida`: recorta el verde, textos escritos con PIL, todo dentro de la zona segura 1546x423). Fotos de referencia en Higgsfield: cara `52dfef34…` (lengua) y `088811c1…` (sonrisa); **Apolo `7a167555…`** (perro mestizo marrón y blanco, orejas caídas, raya blanca en la frente, cara de chulo con los ojos entornados). El dibujo de los dos sobre verde: `marca/albert_apolo_dibujo.jpg`. Coste: ~12 créditos de Higgsfield. Primer fondo salió con franjas raras: pedir "one continuous seamless scene, no borders, no stripes".

## 7. Publicación
- Textos de cada entrega en `PUBLICAR_*.md`: por plataforma, con la línea fija del horario del directo (en `CLAUDE.md`) y una pregunta para el comentario fijado.
- **Etiquetas de YouTube (Albert, 7 dic, las pidió):** en cada `PUBLICAR*.md`, además de títulos y descripciones, el campo **"Etiquetas"** de YouTube Studio (~15-20, separadas por comas, <500 caracteres): gta 6, gta vi, gta 6 español, gta 6 momentos graciosos, el tema del clip, humor gamer, streamer español, twitch clips, albertesonrrei.
- **Textos por el chat:** cuando los pide, pegarlos en el chat por red (TikTok, Instagram, YouTube título/descripción/etiquetas, comentario fijado), además del archivo.
- **Hashtags:** Instagram máximo 5, palabra clave en la primera frase; YouTube 3, título de 5-10 palabras con la palabra clave delante; TikTok 4-5, la primera frase hace de título.
- En títulos, evitar jerga solo de España (más de la mitad del público es latino).
- **Consejos ya dados:** constancia, siempre desde el archivo original (sin marca de agua de otra red), no borrar vídeos lentos, no comprar seguidores, responder comentarios en la primera hora, historias con encuesta en Instagram, fijar los 3 mejores reels.
- **Si ya está publicado y hay un fallo menor:** no borrar ni resubir; se corrige en el siguiente. Solo se reemplaza si el fallo es grave y lleva <30 min con <50 visitas.
- **Calidad antes de entregar:** mirar fotogramas de cada momento (mosaico + varios seguidos, para detectar congelados), el primer segundo, el desenlace y el brillo. Marcar "✅ VERSIÓN FINAL" solo lo terminado. Albert lo ve en el móvil a pantalla completa antes de subirlo.

## 8. Recetas técnicas
### Trabajar en un ordenador con Windows (28 dic)
- **Programas:** Python 3.12, ffmpeg (winget `Gyan.FFmpeg`) y con pip: `numpy pillow opencv-python ai-edge-litert requests yt-dlp`.
- **`PYTHONUTF8=1`** en las variables de entorno del usuario: sin eso, 79 de los 130 configs salen con las tildes mal o no se abren.
- **Clave de ElevenLabs:** variable de usuario `ELEVENLABS_API_KEY`, que lee `albertesonrrei/clave_eleven.py` (en la nube no hace falta: la pone el proxy). La guarda Albert a mano; nunca en el chat ni en el código.
- Tras cambiar variables, cerrar Claude del todo y volver a abrirlo. Probado: voz de Leónidas y Scribe. **Sin probar en Windows:** un montaje completo, `/v1/music`, `/v1/sound-generation` y `recortar_cabeza.py`.

- **Leer subtítulos del juego sin instalar nada (28 dic):** el OCR de Windows en español (`configs/vod24/ocr.ps1`) sustituye a tesseract. `configs/vod24/mapa.py n3` saca de una grabación los subtítulos con su segundo, hojas de imágenes cada 4 s y el volumen (34 min en 32 s). `drawtext` cierra ffmpeg en este ordenador: poner la hora con PIL.
- **Comprobar siempre el tamaño de lo bajado de Drive:** si está bloqueado ("Quota exceeded"), curl acaba "bien" con una página de 2 KB.

### Descargar y transcribir un directo
- **Para un clip suelto, bajar solo el trozo** (7 dic): `yt-dlp -N 6 -f 720p60-1 --download-sections "*INI-FIN" -o video.mp4 https://www.twitch.tv/videos/ID` (200 s en ~1 min) y `transcribir.py video.mp4 tr`. En el preparar, `OFF = INI` y `D(t) = t - OFF` para escribir los tiempos del directo. **Ojo: Twitch ya no da `720p60`**: los formatos son `720p60-0` (3,4 Mbps) y **`720p60-1` (Source, 6 Mbps)**; mirar con `--list-formats` si falla.
- **Webs bloqueadas en el entorno:** knowyourmeme, meming.world, imgflip, wikimedia (tampoco con WebFetch). Si hace falta una imagen de meme, **pedírsela a Albert por el chat** (la manda y llega como archivo).
- VOD de Twitch: `yt-dlp -N 6 -f 720p60` (~9 GB en ~3 min) + audio aparte (`-f Audio_Only`). **Twitch solo guarda 720p60 a ~6 Mbps**: su cámara queda en 216x163 px (blanda en pantalla partida y en el vórtice). Con la grabación local de OBS (1080p + cámara aparte con Source Record) sale nítido.
- Archivos de Albert por Drive: enlace "Cualquier persona con el enlace" y `https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t`. Si no se baja, no está compartido con enlace.
- **Scribe** (ElevenLabs) del directo **entero** en trozos de 30 min, **de uno en uno** (en paralelo da 429). Leer la transcripción completa para elegir. Etiquetas útiles: `[música electrónica]`, `[voz distorsionada]`, `[ríe]`. En los directos con grabación local, buscar "clip" (Albert dice "¡CLIP!" en los momentos buenos).
- Trabajo (VOD, transcripciones, fotogramas) en el scratchpad, no en el repo.

- **Encontrar lo que dicen los NPC en grabaciones sin voz (19 dic): OCR de los subtítulos del juego.** `ocr2.py` (scratchpad; se rehace en 5 min): ffmpeg a 1 fps → `crop=1160:100:380:910,format=gray,lutyuv=y='if(gt(val,228),0,255)'` (texto negro sobre blanco) → solo los fotogramas con texto centrado (150-25.000 píxeles y centro de masa a ±260 px del centro) → ×3 y `tesseract -l spa --psm 6` con 4 procesos. Luego filtrar las líneas con palabras reales (≥70 % de palabras limpias y ≥2 de 3+ letras) y agrupar las repetidas seguidas. Va a ~4-5 veces la velocidad real (2 h 54 min en ~45 min; el cuello de botella es decodificar el 1080p60). Saca también los diálogos de misión: los NPC se reconocen por ser frases sueltas de insulto o reacción. Funciona muy bien para encontrar momentos graciosos de NPC, rehenes, testigos y conductores.
- **Encontrar goles en grabaciones de Rocket sin voz (13 dic):** el volumen no sirve (audio plano). Recortar el marcador a 1 fps (`crop=340:80:790:0`), agrupar los dígitos en plantillas y sacar cuándo cambia el marcador (`configs/vod13/marcador2.py` y `goles.py`); el cartel central "¡ANOTÓ X!"/"SALVADA ÉPICA" con tesseract (`OMP_THREAD_LIMIT=1`, `--psm 11`, 4 en paralelo; sin el límite de hilos va 30 veces más lento). Mosaicos de 9 fotogramas antes de cada gol (`tiras.py`). Scribe con solo juego de GTA: `language_code=eng` (el audio va en inglés con subtítulos en castellano en pantalla).

### Clips (`compilacion.py`)
- Preparación por directo en `configs/vodN/preparar_clips*.py`: `M(id, t0, t1, graves, zooms, antes, despues, fin)`. Guarda `inicio.txt` y vuelve a sacar fotogramas si faltan o cambió el corte (la bachata salió congelada por una extracción a medias).
- Render: `python3 albertesonrrei/compilacion.py --dir VOD --salida salida_clips/NOMBRE --config cfg_NOMBRE.json` (~1-1,5 min por clip). En bucle secuencial, nunca a la vez que el largo.
- Congelados: `ffmpeg -vf "crop=1080:690:0:950,freezedetect=n=0.002:d=1.2"`.

- **Opciones nuevas del cfg de `compilacion.py` (7 dic):** `"efecto_fijo": 1.0` (vórtice todo el clip en su cámara, por ahora en "partida") · por momento `"efectos": [...]` (un efecto de cara por frase grave) · `"congelar": s` (imagen quieta desde ese segundo; p. ej. si el juego abre un menú mientras habla) · `"zoom_punto": [[s, dur, cx, cy, zoom]]` · `"memes": [{"s", "dur", "png", "wav", "volumen", "llenar": false, "y"}]` (imagen tapando su cámara + sonido) · `"titulo_vs": [[líneas amarillas], "VS" o null, "línea blanca" o [2 líneas]]` (título de 3-5 filas en la franja de arriba; mismas letras en las líneas amarillas). Vista previa antes del render: `--preview 2 10 20` (fotogramas sueltos).
- **Sonidos con ElevenLabs** (`/v1/sound-generation`, `duration_seconds` 3, `prompt_influence` 0.7) → wav 48 kHz mono con loudnorm. El de trauma: "sudden heavy distorted deep bass boom hit, then eerie high-pitched ear ringing… creepy and traumatizing".

### Vídeo largo (`largo_directo.py`)
- Preparación en `configs/vodN/preparar_*.py` con `preparar()` de `configs/vod6/comun.py`: `corte()` ajusta a palabras; `frase(t, p1, p2)` localiza la frase grave por su primera y última palabra; el avance usa `corte(t0, t1, 0.15, 0.4)` y un 3.er valor `False` deja el trozo tal cual (sin palabras).
- Acepta el VOD entero (salta con `-ss` al tramo). Marco en (37, 300) con hueco de 324x245 para la cámara de vod4-vod8: **`marco_cam.py 324 245 marco.png --escala 1 --logo logos/gta6_oficial.png --logo_alto 0.42`** (con la escala por defecto, 4, sale 4 veces más grande y tapa media pantalla: pasó en el 8.º directo y hubo que rehacer los tramos).
- **Final a 1440p** (YouTube da VP9 y más bitrate), tramos a crf 15, unión `fast` crf 17, -14 LUFS. Pesa ~2,4 GB para 16 min.
- **Renders largos en segundo plano con timeout de 2 h** (el límite por defecto es 30 min). Si se corta la unión, los tramos suelen estar bien: `--unir`. `largo_directo.py` comprueba con ffprobe los tramos y rehace los rotos. **Comprobar siempre la duración final.**
- Si el entorno se reinicia a mitad de render, el archivo queda corrupto ("moov atom not found"): comprobar con ffprobe y volver a renderizar.
- **No renderizar clips y largo a la vez** (sin memoria: ffmpeg muere con SIGKILL y deja trozos rotos). Si se para con SIGTERM, los tramos a medias parecen completos.

### Entregar
- Por el chat: ≤400 MB (los clips). Más grande: **Google Drive**, original sin comprimir (Albert no quiere versiones comprimidas).
- **Tutorial del token de Drive para Albert (19 dic, lo pidió):** developers.google.com/oauthplayground → en "Input your own scopes" poner `https://www.googleapis.com/auth/drive.file` → "Authorize APIs" con su cuenta → "Exchange authorization code for tokens" → copiar el **Access token** (empieza por `ya29.`, dura ~1 h) → pegarlo SOLO en el formulario seguro que abre Claude (`request_credential`, host www.googleapis.com, Bearer), nunca en el chat.
- Drive: credencial por el formulario seguro (`request_credential` para www.googleapis.com; dura ~1 h; nunca en el chat). Comprobar con `curl .../drive/v3/about -H "Authorization: Bearer proxy-injected"`. Subida reanudable con `curl -T` en streaming (`--data-binary @` falla con >1 GB). **Carpeta de los vídeos: `1BinSfc4TvhRceJXA-ADpIf5tEcM-JKOb`.**
- Si Albert rechaza el formulario, se entregan los clips por el chat y el largo queda pendiente hasta que lo pida.
- Carpetas de entrega en el repo (`entrega_clips_*/`) están en `.gitignore`: los vídeos no van a GitHub.

## 9. Errores que no hay que repetir
- Avance con pantalla negra (el ejército en vod7): revisar fotogramas del avance.
- Clips cortados a mitad de frase o sin desenlace: `fin=` y revisar el final.
- **Última palabra cortada con la voz grave** (obra, 7 dic: "la última palabra no se escucha"): Scribe da el final de la palabra ~0,3-0,4 s antes de que deje de sonar, y la voz grave la estira. Si la frase grave es la última, acabar el clip (y la frase grave) en el silencio de después (medir el volumen del original) y comprobar que el audio del clip se apaga antes del final.
- Primer segundo con pantalla gris o de carga: revisar el arranque.
- Fotogramas a medias → clip congelado: comprobar con `freezedetect` y varios fotogramas seguidos.
- Logo del juego hecho a mano: usar el oficial.
- Capítulos sin contexto en el largo.
- Miniatura y título contando historias distintas.
- Un fotograma negro suelto en el control de calidad puede ser solo un fundido del juego: mirar varios instantes antes de rehacer.

## 10. Historial de entregas
- **14 dic, 2.ª ronda:** a Albert **no le gustaron mucho los 9 de GTA** ("búscame otro tipo de momentos") y pidió **recopilaciones de ~20 s sin textos para ponerles un sonido en TikTok**: de Rocket, **solo FAKES** (pasar cerca del balón intentando darle y pasar de largo), y de GTA, más de la base militar ("ahí hay más jugo"). Hechas 3 de la base (`configs/vod13/gta_rec.json`: lo revienta todo, helicópteros derribados, intentos/muertes), cortes de 2-5 s. **Fakes: el juego no los marca** (ni cartel ni sonido distinto: el pico de agudos de un golpe es igual que el de un fallo). Probado: giro brusco de la cámara del balón (`giros.py`, desplazamiento horizontal a 10 fps) + coche girando (`flip.py`) + balón pegado al coche antes del giro (`cerca.py`). Da candidatos, pero hay que confirmarlos a ojo: se le mandó un vídeo con 8 candidatos numerados para que diga cuáles son fakes de verdad (o los minutos que recuerde).
- **17 dic, grabaciones del 16-17 dic (2 h 54 min + 12,5 min, solo GTA, sin voz):** boceto con épicos, graciosos y bugs. **Los bugs/WTF no le gustaron** (el de la cámara que sale al cielo al repostar, 3 veces): fuera. Hechos en crudo sin textos: 5 épicos (helicóptero a cohetazos, Mustang echando chispas, Mustang al río, Dimes y helicóptero al atardecer, caja fuerte de la grúa) y 4 graciosos (superdeportivo atravesando un porche, moto estampada, "has fallado", muerte en la obra), + **recopilación de "momentos raros y chulos de Lucía" (2 min)**: Lucía mata al perro que ataca a Jason en el tráiler, a puñetazos con mallas fosforito, perro y pelea en el jardín, sale despedida del Humvee, la moto, el jet, el paracaídas sobre la base (mezcla de esta grabación y las del 11-12 dic). Configs en `configs/vod17/` (RAW17 = grabaciones del 16-17, RAW13 = las del 11-12). Ojo al montar: quitar los instantes con el menú de armas y los planos blancos de transición.
- **14 dic, 3.ª ronda:** Albert dejó los fakes ("céntrate en las jugadas") y pidió **clips de los 10 s antes de cada jugada acabada en gol**. Solo los goles de SU equipo: **el color del centro de su medidor de turbo dice su equipo** (rojo = naranja, azul = azul; recorte `crop=60:60:1740:900` del 1080p) y se compara con qué lado del marcador sube (`configs/vod13/equipo.json`). 30 clips de 10,8 s (`goles10.json`): acaban 0,8 s después del primer segundo con el marcador nuevo (el marcador "estable" puede ir hasta 8 s tarde: buscar el primer segundo con el nuevo resultado). En la grabación larga juega 3c3 con desconocidos además de Reizor04.
- **16 dic, explosiones y tiros en Rocket:** Albert pidió explosiones entre coches de OTROS jugadores (mejor en el aire) y clips de 15-20 s con un tiro y una explosión a la vez. **Cómo se encuentran:** las demoliciones salen en el feed de arriba a la derecha con un icono de bomba entre los dos nombres (pastilla naranja "TÚ" si está él): plantilla `configs/vod13/bomba_feed.png`, umbral 0,9 (la bomba real da ~0,98; con 0,72 sale ruido), recortes a 2 fps (`extrae_ev.sh`, `eventos_rl.py`). **"DISPARO" solo sale para SUS tiros** y es raro (6 en g0, 0 en g1; cuando marca sale "GOL"). De 27 demoliciones entre otros, solo **6 se veían en pantalla** (las demás, fuera de cámara): 6 clips de 17 s (t-12, t+5) entregados por el chat. Ninguna coincidía con un "DISPARO" suyo. **Error y corrección (16 dic):** 3 de esos 6 eran explosiones DE ÉL (le revientan a él): se nota porque abajo sale "REAPARICIÓN IZQUIERDA/DERECHA" y en el feed sale "TÚ" a la DERECHA de la bomba. Hay que leer los dos nombres del feed (OCR a cada lado de la bomba) y descartar si cualquiera es "TÚ". Albert pidió las de otros, lejos de él, mejor en el aire, buscando el "BOOM!" o la bola de fuego (`boom_scan.py`: el color solo no basta, el turbo y los goles dan falsos). De 30 demoliciones entre otros, 10 se ven en pantalla (3 en el aire): `explosion_otros_01-10` (t-12, t+5) entregados por el chat.
- **Grabaciones del 11-12 dic (14 dic):** Albert aprobó el boceto pero pidió los clips **SIN ningún título ni texto**. Formato nuevo "en crudo" (`configs/vod13/crudo.py`): vertical 1080x1920 con la partida 4:3 en el centro y el mismo plano desenfocado de fondo, solo el sonido del juego, cortes con fundido de 30 ms. Las historias de GTA, de 22-82 s con trozos largos (excavadora 82 s, base militar 77 s). Al revisar: no acabar en la repetición de Rocket ni en un menú o fundido a negro (se recortaron 0,6-0,8 s).
- **17-28 nov:** primeros clips (VAR, pavo, camión, Porsche, contenedor…), recopilación "Este juego me hace feliz", 4.º directo (RL + GTA, dos largos y 10 clips).
- **6.º directo (29 nov, RL + Fortnite):** 2 largos en 1440p y 8 clips (`PUBLICAR_vod6_*.md`). Título que puso él: "El ALBERTE crea un modo en Rocket League INJUGABLE".
- **7.º directo (30 nov, GTA 6 + RL):**
  - Largo de GTA "Atraco un BANCO con un LANZAGRANADAS" v3 (16:31, 4 dic) con todas sus correcciones; en Drive (`1EKidu_DoV0X10Zk2Ij4VWfgbO6zgovWq`). Largo de RL opcional.
  - 17 Shorts + 3 en pantalla partida, rehechos el 4 dic (vórtice con la voz grave, ~20 s). Textos y orden de publicación en `PUBLICAR_vod7_clips2.md`; largos en `PUBLICAR_vod7_largos.md`.
  - Historia de anuncio: `configs/vod7/historia_gta_lanzagranadas.jpg`.
- **8.º directo (5-6 dic, 23:00, "SE ME HA RANDOMIZADO EL GTA 6", 4 h 25 min, VOD `v2950413591`):** la grabación local de OBS falló: los dos archivos del Drive (`2026-12-05 23-00-57.mp4` y `.mkv`, ~10 GB cada uno) son **solo la cámara, grabada boca abajo** (girar 180°), y el audio de sus 4 pistas está casi vacío (la pista 1 solo suena los primeros 10 min; las otras, ~22 min sueltos). El mkv además está dañado. Se usó el **VOD de Twitch** para la partida y el audio, y la cámara local (girada y sincronizada) para la cara nítida. Pendiente revisar con Albert en OBS: que la grabación sea de la escena completa y que las pistas suenen (abrirlo en VLC).
- **Directo del 5 dic:** no se grabó en local (OBS no graba solo al emitir; ya lo ha configurado). Se hace con el VOD de Twitch en una sesión nueva.

- **Grabaciones de solo gameplay (9 dic, carpeta "Grabaciones para Claude"):** 4 archivos de OBS: dos pruebas de 8 s y 2 s, `2026-12-09 22-16-12.mkv` (85 min, 8,1 GB) y `23-41-54.mkv` (11 min). 1080p60, **sin cámara y sin su voz**: solo el sonido del juego (pista 1 = pista 3; la 2, la 4 y la 5 en silencio). El color ya sale bien (sin el apagado del HDR). Scribe con solo juego: poner `language_code=eng` (en automático se queda en bucle con "[engine running]"). Para elegir momentos: mosaicos con la hora (`fps=1/4`, `tile=5x5`, `drawtext` con `%{pts\:hms}`) + mapa de sonidos de Scribe cada 20 s. Boceto propuesto: clips con el **narrador Leónidas** (al no haber voz ni cámara), título meme arriba y la partida a todo el ancho.
- **Microclip del avión que desaparece (10 dic, idea de Albert, `configs/vod9/preparar_avion.py`, 14,4 s, borrador):** él eligió el momento y el título ("Esto es lo que me pasa cuando estoy jugando solo"). Sin voz: **sin narrador** ("de momento no le pondremos ninguna frase") pero **con efectos de sonido famosos** (los pidió él): rayada de disco al cortar a la pista vacía, "¿eh?" con el texto "¿¿Y EL AVIÓN??" y **vine boom** en la cara del personaje al final (ElevenLabs `sound-generation`, `prompt_influence` 0.8). Sonido del juego en estéreo; **en tierra el juego suena ~25 dB más bajo que en el aire**: subir esos tramos (`ganancia` ×5) para que no parezca un corte de audio. **v2 (10 dic, Albert: "hazlo más largo, desde que voy conduciendo el propio avión… sin tanto corte, dejando los cachos largos"):** 72,9 s en 7 trozos largos (19 s pilotando con los cazas, 31 s seguidos de la avioneta al avión cayendo). En sus historias de GTA sin voz **prefiere ver la historia entera con trozos largos a un microclip muy cortado**. **v3 (10 dic, 83,1 s):** título solo "¿ROCKSTAR?" (bug del juego → el título culpa a Rockstar), empieza 2,7 s antes (el caza pegado al avión: buen fotograma 0), el tramo largo sigue hasta que se estampa contra el hangar ("que se vea bien cuando pierdo el avión de vista") y **final viral: imagen parada en la pista vacía con la silueta discontinua del avión parpadeando donde debería estar y una "?" amarilla encima del personaje**, con sonido de misterio tipo Expediente X (ElevenLabs; él dudó con el "¿eh? ¿eh? ¿eeeeh?" y eligió el misterio). **v4 (10 dic):** la silueta de perfil no le gustó → **avión de frente, grande, a todo el ancho del plano**, y **por detrás del personaje** (recorte de Jason con GrabCut de OpenCV en el fotograma congelado); además una **"?" que sigue al avión colgado en el aire** mientras va en la avioneta (posiciones leídas a mano cada 0,5 s en mosaicos con rejilla, `overlay` con x/y interpolados en ffmpeg). **v5 (10 dic):** **zoom ×2 hacia el avión colgado siguiéndolo** (nuevo `"zoom_sigue"` en `compilacion.py`: puntos [s, x, y] + zoom + rampa; `caja_juego()` da el recorte para colocar cosas encima) y la silueta **colocada donde estaba el avión de verdad** (él: "de frente, apoyado encima de la pista y el resto metido en el bosque"): ruedas en la pista justo delante del bosque, trazo más grueso y relleno fantasma suave; la "?" a un lado para no tapar el morro. **Pidió el sonido ORIGINAL de Expediente X**: YouTube no deja bajarlo desde aquí (pide iniciar sesión) → que lo suba él al Drive (ojo con el Content ID en YouTube). Silueta dibujada con PIL (`silueta()` en `preparar_avion.py`) y puesta con `overlay` + `enable` de ffmpeg; el momento congelado con `"congelar"`. Para encontrar un momento que describe: mosaicos a 1 fps y luego a 2-10 fps alrededor; buscar también lo que él no recuerda (aterrizó en el morro del avión).
- **"Cuando Lucía acepta cualquier plan para una cita" (10 dic, idea y guion de Albert, `configs/vod9/preparar_lucia_caos.py`, v1 17,7 s, borrador):** fórmula **diálogo tranquilo → corte en seco → caos total**. Empieza con 0,9 s del mapa con el destino marcado y **zoom a los subtítulos del juego** (Jason «¿Quieres ver este barrio?» / Lucía «Me parece estupendo…»): para que se lean, los fotogramas de ese tramo se sacan **recortando el 1080p a 1280x720 (`crop=1280:720:320:360`, resolución nativa)** y encima `zoom_sigue` ×1,7; ampliar el 720p deja el texto borroso. Corte justo cuando se va el subtítulo de Lucía. Luego 10 cortes de 1,2-1,6 s (jet contra el caza, helicópteros reventando, misiles del tanque, explosiones con 6 estrellas) y acaba en **«ELIMINADA»** (cierra el chiste de la cita). **Sin narrador ni música** (Albert: "no le pongas música épica ni nada"): solo el juego, con el diálogo subido (×2) y un golpe suave en el corte. Para localizar explosiones: picos de volumen (RMS cada 0,25 s) + mosaicos a 2 fps. **v2 (10 dic):** le gustó mucho; pidió **alargar las peleas del tanque hasta ~30 s** (cortes de 1,3 s → 2,4-2,9 s: se ve venir el helicóptero, el misil subir y la explosión) y que el jet empiece **pilotando unos segundos antes del impacto** (4,4 s). El principio, igual. → En sus montajes de caos prefiere **cortes de ~2,5-3 s con planteamiento y desenlace** antes que ráfagas de 1 s, y le parece bien llegar a ~30 s. **v3 (10 dic, 36,7 s):** quitó el final de «ELIMINADA» (no quiere acabar perdiendo), el jet más largo **después** del choque (gira sin control con «Esto no aguantará mucho más…») y pidió **solo lo más épico: misiles que persiguen a los helicópteros, que medio los esquivan echando humo y al final estallan**, y peleas contra otros vehículos/tanques con mucho caos. Fuera los cortes sin desenlace (misiles que no revientan nada). Acaba en la persecución más larga con **zoom (`zoom_sigue`) a la explosión** del helicóptero, que se veía pequeña.
- **Reel 4 "Creyéndome Top Gun" (10 dic, petición de Albert, `configs/vod9/preparar_caza.py`, v3 de 23 s ✅ VERSIÓN FINAL, "perfecto"):** el caza robado en picado hasta el mar y rozando el agua con el ala a velocidad real, y **luego el mismo rasante repetido a cámara lenta ×0,5 con música épica** (ElevenLabs `/v1/music`, 11 s) y sonido de rebobinar en el corte; sin el sonido del juego en la parte lenta. **Cámara lenta en `compilacion.py` sin tocarlo:** fotogramas sacados con `setpts=2*PTS` (¡el `-t` va ANTES del `-i`, si no corta a la mitad!) y tiempos "virtuales" en el cfg (`M(..., lento=2)` en `preparar_caza.py`). **v2 (10 dic, 19,7 s):** fuera el picado del principio y el rasante en **un solo trozo largo sin cortes** (2,5 s antes y hasta que vuelve a subir): otra vez prefiere ver el tramo entero a varios cortes. **v3 (10 dic, 23 s):** después de la cámara lenta, **corte y el último misil le revienta el caza** (estelas, impacto, fogonazo, trozos; acaba justo antes del «ELIMINADO») y **la música épica se corta en seco** en ese corte: el remate del "me creo Top Gun".
- **Reel 6 "Cuando ponen bachata en GTA 6 y te acuerdas de tu ex" (10 dic, `configs/vod9/preparar_bachata.py`, 21 s, ✅ VERSIÓN FINAL, "perfecto" tal cual, con los ~12 s de canción):** boceto aprobado: la rueda de la radio → cae en una bachata en español justo en «si te engañan duele» → tirabuzón sobre el mar → «llorarás y llorarás…» → «¡Bandolera!» con golpe de zoom → «Adiós. Bye.» y se tira en paracaídas dejando el avión solo (corte en seco). **Karaoke con la letra de la canción** usando las palabras de Scribe (`letra.json`, tiempos del vídeo original con `stt=0`). ~12 s de canción (más que la norma de 3-5 s: aquí la canción es el chiste; se le avisó del Content ID y eligió renderizar sin decir nada).

- **8.º directo (5-6 dic):** 12 clips de acción + 4 microclips. Los dos largos de prueba (bancos/barco y caja fuerte/helicóptero) se descartaron el 7 dic: Albert pidió **UN solo vídeo con lo mejor de todo el directo (20-25 min)** y un narrador con más gracia (`configs/vod8/preparar_todo.py` + `intro_todo.json`): ✅ "Intento ser el MEJOR LADRÓN de GTA 6" (26:00, 7 dic, Drive `18W7d0fVOJ7RFrPBzqKHN1U5KmRk7iMjw`). Todo en la carpeta de Drive "8.º directo (5 dic) - clips" (`17fnLuu_ZtqMGe9NJ24z67lKTbERPr1GP`). Textos en `PUBLICAR_vod8_clips.md` y `PUBLICAR_vod8_largos.md`; miniaturas en `configs/vod8/`.

- **Rápidos y Furiosos rehecho (7 dic):** "se ve como un efecto rojizo" → era el `"brillo": 1.4` de noche: **en escenas de noche con luces rojas (coches), sin brillo**; probar antes con una vista previa. Nueva versión (38 s): subida del parking → salto → "¡pum!" al caer → "nos vamos tranquilamente" → "esa sí que es de Rápidos y Furiosos", sin el gato. Título suyo: "Atracas un banco y la escapada sale de cine". `configs/vod8/preparar_rapidos.py`.
- **Clip de la obra (7 dic):** del capítulo final del largo del 8.º directo ("Así se paran las obras"), ~34 s en pantalla partida, vórtice fijo, 3 voces graves (alargado a petición suya hasta "y así se paran las obras, por eso se suelen tardar tanto", con voz grave; imagen quieta al final porque el juego abre un menú) y sin narrador (Albert: "aquí no quiero ningún narrador"). `configs/vod8/preparar_obra.py` (trozo del VOD 11250-11450 s) y `PUBLICAR_vod8_obra.md`.

- **Clip de los ciclistas (7 dic) ✅ VERSIÓN FINAL ("Perfecto"):** caja fuerte + ciclistas, 23 s, pantalla partida con vórtice fijo, título suyo de varias líneas. **Lo pidió con la cara de Mr. Increíble traumado** (meme de los Reels; se le avisó del riesgo de reclamación de Disney y lo quiso igual): `"memes": [{s, dur, png, wav}]` tapa su cámara ~2,5 s con un sonido de trauma (ElevenLabs sound-generation: golpe grave distorsionado + pitido). **Zoom a la partida en el momento clave** (`"zoom_punto": [[s, dur, cx, cy, zoom]]`, centro en 1280x720) cuando algo pasa pequeño (el atropello, la caja fuerte aplastándolo) + zoom a su cara (`"reacciones": [[s, dur, 0]]`). Las webs de memes están bloqueadas en el entorno: pedirle la imagen. `configs/vod8/preparar_ciclistas.py`, `PUBLICAR_vod8_ciclistas.md`.

- **Anuncio del largo "Intento ser el MEJOR LADRÓN de GTA 6" (7 dic):** `configs/vod8/historia_mejor_ladron.jpg` (9:16, TikTok e historias) y `configs/vod8/feed_mejor_ladron.jpg` (4:5, feed de Instagram), de la miniatura de la caja fuerte (`_sin_logo` de fondo, x_centro 340).
- **Entregas del 7 dic, todas por el chat (no están en Drive; el contenedor se borra):** obra v4 (`gta6_historia_vs_obra_partida_v4.mp4`, 34,6 s), Rápidos y Furiosos v2 (38 s) y ciclistas (23 s). Textos en `PUBLICAR_vod8_obra.md`, `PUBLICAR_vod8_clips.md` (Rápidos) y `PUBLICAR_vod8_ciclistas.md`. Para rehacerlos: bajar el trozo del VOD y ejecutar `configs/vod8/preparar_obra.py`, `preparar_rapidos.py` o `preparar_ciclistas.py` (cada uno dice el trozo y el comando).

- **Porro con Lucía y Jason inmortal REHECHOS (8 dic) ✅ VERSIÓN FINAL:** de 39 y 42 s a **23 y 22 s** con las reglas del 7 dic: pantalla partida, vórtice fijo, 3 graves cada uno, títulos "Cuando…" ("Cuando Lucía se enfada contigo en GTA 6", "Cuando tu colega se estrella con el helicóptero en GTA 6"). Fotograma 0: el menú del juego "PASAR EL PORRO" / el helicóptero cayendo. Chat encima **solo si viene a cuento** (Albert, 8 dic): "Pero hijo p•ta mataste al Jason" cuando Jason "muere"; los mensajes se leen ampliando el chat del propio directo (yt-dlp no baja el chat de este VOD). `configs/vod8/preparar_lucia_v2.py`, `PUBLICAR_vod8_lucia_v2.md`. Entregados por el chat.
  - Si un personaje queda fuera del recorte central de la pantalla partida (x 345-1135), `"box_partida"` por momento con la misma proporción (p. ej. `[200, 145, 830, 720]`). El cartel del chat ahora admite `"y"` (en pantalla partida, `y=1660`, para no pisar los subtítulos).
  - Arranque de títulos (vidIQ, 8 dic): "Cuando te desahogas con los CICLISTAS en GTA 6 🚲💀", **110 visitas/hora en las primeras 3 h**, el mejor de siempre; "Todo el mundo… VS lo que yo hago" 1.161. Seguir con "Cuando…" + situación + "en GTA 6" + 💀.

## 11. Pendiente
- **(28 dic) Directo de Rocket "1000hrs en Rocket League" (28 dic, 00:12, Twitch `v2970693230`, 2 h 24 min): 35 candidatos en 9 sí / 13 duda / 13 quitar, ESPERANDO QUE ALBERT ELIJA.** Tiempos en `configs/vod28/veredicto.json`. Bajado con `yt-dlp -f 720p60-1`; `configs/vod28/mapa_rl.py` saca marcador, carteles y chat con el OCR de Windows (usa `ocr.ps1` de vod24).
  - Límites ya aplicados en los trozos (Hugo, 16 años): 6864,4-6866,0, 7766,45-7768,2, desde 8210,9 y 1234-1263 fuera; el nº 35 no se usa ni en el largo. En el nº 8 hay que difuminar la etiqueta de un rival ("HEIL MOSES").
  - Falta saber la edad de Andrea y Tekashi, y si hay grabación de OBS del directo (Twitch va a 720p).
- **(28 dic) Grabaciones de GTA 6 del 20 y 23 dic (solo juego, en crudo): 31 candidatos. Albert eligió el 28 dic: 1, 2, 3 y 4+12 unidos (5 y 6 no los tachó). Seis clips ✅ VERSIÓN FINAL ("Me gustan todos")** (`configs/vod24/preparar_clips.py`; `crudo.py` admite ahora `"camino"`: el encuadre y el zoom siguen la acción). Textos en `PUBLICAR_vod24.md`; vídeos en `entrega_clips_vod24/` del ordenador de Albert. Tiempos y motivos en `configs/vod24/veredicto.json` (número = `orden`). Fuentes en "Grabaciones para Claude": n2 = `2026-12-23 21-35-03.mkv` (`1Y5jJU4acxOM4RYAnzAqr8fotmsKVD4Kq`), n3 = `2026-12-23 19-17-08.mkv` (`1bVc0xuKvi9FsYYYR0AaOASKWF7hQsvr-`), n4 = `2026-12-20 12-42-54.mkv` (`1Rut8zWb-aWsudQvwGOXwCeoEFwoDZZGh`; solo hay juego hasta 7815 s, el resto negro).
  - Sin mirar: `2026-12-24 00-01-43.mkv` (`1081o0wuvkVACyLE9HknJRkijOc4yBfdl`, 5 h 13 min, 29 GB): Drive da "Quota exceeded".
  - Carpeta "STREAMS ANTIGUOS" (`1B1fP6Wyi_AE7_upIWudL8QKuTOiy687Y`, ~82 GB): privada, falta que la comparta. "CAPITULO 1 PARTE 1" y "CAPITULO 2 PARTE 2" pesan lo mismo: posible repetido.
- **(20 dic) Directo de la noche del 19 al 20 dic (`2026-12-20 01-09-05.mkv`, Drive `1mTn7a2Nbvhf01mFhRXF3_iYvDuhpj6pw`, 2 h 34 min: Rocket 0-63 min con seguidores, Fortnite 64-154 min con Joaquín, Omar, Alo Pro…). Albert dijo "haz los vídeos sin esperar mi aprobación": todo hecho sin boceto y entregado como BORRADOR, esperando su opinión.**
  - **ERROR (Albert, 20 dic: "están todos fatal"):** los 6 clips de Rocket del directo se hicieron con `crudo.py` (sin su cámara ni subtítulos, como si fueran grabaciones normales). Se rehacen con `compilacion.py`. Regla nueva en `CLAUDE.md`: grabaciones normales y reels del directo SIEMPRE distintos; la fórmula de IG de Rocket solo si él la pide, y también con cámara y subtítulos. El Discord (pista 5) estaba casi en silencio (-62 dB).
  - **Fortnite** (`configs/vod20/preparar_clips.py`, `compilacion.py`): infinito, GTA 6 dentro de Fortnite, Joaquín volando y las 200 pestañas de Alo Pro, con voz grave + vórtice; infinito y pestañas también en pantalla partida.
  - **Largo de Rocket** (`configs/vod20/preparar_largo.py` + `intro_rl.json`, ~23 min, 25 tramos, 13 graves, 4 insertos del narrador): "ME HAGO 20 PARTIDAS Y ACABO LLORANDO EN ROCKET LEAGUE". Miniatura `configs/vod20/miniatura_rl.jpg` (la explosión del gol y su cabeza saliendo del coche).
  - **Fuera a propósito:** el chiste de Ceuta (≈2990-3060 s, humor sexual con menores: no se publica en ninguna red) y lo de los marroquíes como gancho.
  - **Pendiente:** subir el largo original (1440p, 8,7 GB) al Drive cuando Albert pase un token nuevo (caducó; se le mandó por el chat una copia en 720p para revisar). Si la sesión se pierde, se rehace con `preparar_largo.py` + `largo_directo.py rl salida_rl --procesos 2` (~2 h 30 min).
  - **Render con fuente 1080p:** un tramo largo (88-114 s) con voces graves se come la memoria (ffmpeg guarda los fotogramas de las ramas de `trim`). Tramos de ≤60 s y `--procesos 2`; el vídeo final pesa ~8,7 GB (dejar >20 GB libres).
  - **Opinión de Albert (20 dic):** de los 6 de Rocket solo "medio se salvan" el del joystick (el mejor) y aprender a volar (flojo); los de Fortnite, "horribles todos". Fallos: momentos sin nada épico en pantalla, el coche descentrado a la izquierda (`CX=1150` en `preparar_rl_ig.py`) y títulos inventados. Nueva forma de elegir momentos en `CLAUDE.md`.
  - **MENORES EN SU COMUNIDAD:** **freesavage37 (Free Savage) y Hugo tienen 16 años** (lo escribe Savage en el chat: "Si bro los dos tenemos 16", ~6580 s). Nada de contenido sexual en el que salgan ellos o se hable de ellos (la charla de la "primera vez", 6500-6630 s, con "si te la petas queremos un vídeo al Discord", queda fuera igual que lo de Ceuta).
  - **BOCETO APROBADO (20 dic), pendiente de hacer: "la primera vez" de Omar y Albert (Fortnite), solo lo de ellos dos (adultos):** 6580-6597 ("mi primera vez fueron fácilmente unos treinta segundos"), 6639-6662 ("estábamos hablando de la primera vez que chingamos" → zoom al chat SOLO a los mensajes de omar_fdez "Jajaja la mía fue como un minuto" / "Y el segundo round como 20", el resto del chat desenfocado → "yo ni segundo round tuve") y 6713-6746 ("mi único asalto… como la pelea del Andoni… corto, pero sabroso"). Formato directo: cámara, subtítulos, voz grave + efecto de cara; sin título; ~40-50 s. Nada de Savage ni Hugo.
  - **Hechos (20 dic, borrador):** recopilación de "fake" (`rl_fakes_partida`, 33 s, 11 fakes + "¡Nooo, cabrón!" al final, voz grave rotando vórtice/aplastar/bulto) y "la primera vez" (42 s, partida + juego) con `configs/vod20/preparar_fake_primera.py`. Pendiente: arreglar el largo (logo ROCKET LEAGUE debajo del marco tocándolo; música solo en algunos momentos y sin el anuncio del creador del remix, solo en la pista de música).
  - **Zoom al chat de la pantalla** (`"zoom_chat"` en un momento de `compilacion.py`): la partida se cambia por el chat en grande, con SOLO las líneas `"nitidos"` legibles y el resto desenfocado; `"hd"` = recortes del chat sacados del 1080p (se leen mucho mejor). Caja lo más ajustada posible a las líneas (más grande se lee peor) y `realce` (menos color, más contraste) porque la barra verde de vida de Fortnite tapa el texto blanco. El chat se desplaza al llegar mensajes: elegir un rato en que no entren nuevos.
  - **Partida centrada:** con la escena nueva de OBS, `"box_partida"` centrado en x=640 y a partir de x=335 para no meter la cámara ni el chat (Rocket `[335, 80, 915, 608]`, Fortnite `[335, 90, 945, 646]`); el `JUEGO_P` por defecto (centro 740) deja el coche a la izquierda.
  - **Escena de OBS nueva:** en el 1080p su cámara está en x 48-431, y 352-565 (chat debajo, a la izquierda). En 1280x720, `cam [32, 235, 287, 377]`, `cara [0.48, 0.34]`; marco `marco_cam.py 383 213 --escala 1` en (18, 322). `intro_narrador.py` y `narrador_capitulos.py` aceptan ahora `MARCO_XY=18:322` (antes estaba fijo en 37:300).
- **(20 dic) 7 clips de las grabaciones del 19 dic (solo gameplay, en crudo, sin textos):** alien en el búnker (85 s), actor porno (44), jefe del aeropuerto (47), actor colocado (46), comunista = hater (25), recepcionista (32) y NPC random parte 3 (67). `configs/vod17/preparar_gp19.py`; textos en `PUBLICAR_gp19.md`. Albert pidió NO hacer largo de estas grabaciones.
  - De las 9 grabaciones anunciadas solo había 7 en Drive. `2026-12-18 20-05-03` (3 h 51 min) era casi todo menú en pausa y luego la Elgato sin señal: **consejo para Albert: parar OBS cuando apague la PS5.** `19 dic 21-29-17` = 2 min de cinemática y negro; `13-29-06` vacía.
  - **OCR de subtítulos rápido:** leer solo los fotogramas clave (`-skip_frame nokey -fps_mode passthrough`; OBS pone uno cada 2 s): ~60× tiempo real (44 min en 43 s). Sin `-fps_mode passthrough` duplica fotogramas y los tiempos salen mal.
  - El token de Drive del formulario solo tiene permiso `drive.file` (no lista ni lee sus archivos; sí sirve para subir). Para leer, enlace público `drive.usercontent.google.com/download?id=ID&confirm=t` (falla con "Quota exceeded" si el archivo se ha bajado mucho) o el conector de Drive para listar.
- **(17 dic, 2.ª sesión) Recopilaciones de Lucía y de conducción: borradores entregados por el chat, esperando su revisión.** Fuentes en la carpeta de Drive "13 diciembre" (`1P5W_gJUTRN07F4Vg_BupY_xsD6VdW2qW`): h0 = `2026-12-16 21-29-20.mkv` (`12CHBd5wKsPCUw-kWn-ndFFwFPkL94ZPv`, 16,5 GB, baja en ~4 min), h1 = `2026-12-17 01-51-09.mkv` (`1K6RqGlibSScV6tnD-4ywKAQ-1RUidb7G`) y 5 capturas de la PS5 que subió el 17 dic (1080p60, ≤3 min): **c1** `16dnajAC4-gOUln69w_nBG3IiITlkU3Bw` (escena del piso: Jason y la ropa rosa rota, 30 s), **c2** `1LVLP2PvCAZ2nHN6g2-cWymEHVfJ0FT9u` (3 min conduciendo el coche negro de llantas amarillas: misión con Lucía), **c3** `1TENKY13bUFiHZzSXBqjlyA_GLgCBCEXF` (Lucía de blanco en el centro comercial: **doble puñetazo a los dos de la pared en 36,6-38 s**), **c4** `1TLXx_fgdMlyvzqcnRQfxeSgqIHU7rVig` (Jason saca a alguien de un coche), **c5** `1koSJCfYag_rgDcErR9iRpX90lBSYjjEl` (**Ferrari rojo de noche que atropella a un policía**, 13,5-15 s). Bajar con `drive.usercontent.google.com/download?id=ID&confirm=t` a una carpeta, con los nombres h0.mkv, h1.mkv y c1-c5.mp4, y renderizar con `CRUDO_RAIZ=carpeta python3 albertesonrrei/configs/vod13/crudo.py albertesonrrei/configs/vod17/recop_v2.json` (ahora `crudo.py` admite trozos de varios vídeos).
  - **v2 en crudo, sin memes: NO le gustó ("le faltan memes que representen lo que pasa y alguna música de fondo bajita").** Boceto aprobado y hecho (`configs/vod17/preparar_memes.py`; `crudo.py` admite ahora congelados con zoom, cámara lenta, textos PNG y música): **Lucía v3 (44,4 s):** perro del tráiler → congelado en el perro muerto + vine boom + "JOHN WICK VIENDO ESTO: 💀" → doble puñetazo a cámara lenta + "DOUBLE K.O.!" con voz de anunciador → Ferrari: congelado en blanco y negro con zoom al poli + sonido de trauma + "EL POLI EN 0,1 SEGUNDOS:" → perro del jardín con disco rayado + "OTRA VEZ NO…" y vine boom + 💀 al tumbar al de verde; phonk oscuro de fondo. **Conducción v2 (19,9 s):** "MI SEGURO VIENDO ESTO:" + bruh en el roce con chispas → cámara lenta "POR LOS PELOS 😳" junto al camión → congelado + vine boom en el poste → "EL TAXISTA CUANDO LE DICES QUE LLEGAS TARDE:" → cámara lenta "AURA +1000" entre la furgoneta y el autobús; drift phonk. Juego a -16 LUFS y música a -29 (bajita). Entregados por el chat, esperando su revisión.
  - **Lección (17 dic):** en las recopilaciones para TikTok ya no las quiere en crudo del todo: **memes que cuenten lo que pasa (texto meme + sonido famoso + congelado o cámara lenta) y música de fondo bajita**.
  - **Corrección (17 dic, tras verlas): "No me gusta que tengan textos ni los emojis".** Le sobran los textos meme y los emojis encima; de lo que se probó, lo que sí encaja es la música de fondo bajita (y los efectos de imagen y sonido, sin texto). **El clip de la moto: "está perfecto, ya lo cortaré yo y le pondré un audio".** Próximas recopilaciones: sin textos ni emojis.
  - **Clip de la MOTO (petición del 17 dic, "el mejor momento conduciendo en moto, 15-20 s"):** la huida con la caja fuerte al atardecer (h0 10039-10052) entre una furgoneta, un autobús y un taxi, con el golpe de antes como gancho (h0 10028,8-10030,6). `configs/vod17/preparar_moto.py`, 15,8 s, borrador entregado. Los otros tramos en moto (de noche con Lucía, h0 9514-9600; paseo al atardecer, h0 10095-10110) son flojos.
  - **Taxi con cámara de cine jugando con Lucía:** el único viaje de Lucía en taxi con la cámara de cine (planos del conductor, cenital, Lucía con gorra y gafas dentro) es **h1 0-75** (llega en 73,5 y se baja). **No se ve que atropelle a nadie.** Los dos viajes en taxi de h0 (5913-5956 con "darse prisa": derrapa y casi se come una furgoneta amarilla; 6620-6770 en un SUV) van con la cámara normal y tampoco atropellan (lo de 5934 es un peatón al que no toca). Se le mandó h1 0-75 en crudo para que confirme si es ese.
  - Sin hacer aún: `PUBLICAR_vod17.md` con los textos.
- **(19 dic) Recopilación "Los NPC más random de GTA 6" (petición de Albert: "sin texto ni memes, solo zooms a los subtítulos para que se lea lo que digan"): borrador entregado por el chat, en 2 partes (81 y 89 s, 18 momentos).** `configs/vod17/preparar_npc.py` (tiempos de cada trozo con h0, h1, g2 y g3) + `crudo.py`; textos en `PUBLICAR_vod17_npc.md`.
  - **Zoom a los subtítulos:** salen abajo en el centro, blancos, como mucho ~750 px de ancho y hasta 3 líneas (y≈880-990 en el 1080p). Con `"zoom": [1.75, 960, 1005-540/1.75]` en el trozo caben enteros y se leen en el móvil. Los planos de acción (choques, derrapes) van sin zoom.
  - Por si quiere más: quedan sin usar, p. ej., "¡Le voy a pasar por encima y fijo que hasta te mola!" (h0 8547), "Lo tuyo es morder almohadas" (h0 5332), "Uf, soy como un imán para anormales" (h0 5171), "Necesitas que alguien te enseñe modales a sopapos" (h0 5813), "Uno de mis mantenidos te va a dar de hostias" y "No te pongas en plan guay, que no molas, cagado" (h1 271-274), "Nena, bájate un puntito" (h1 588), "¿Te han meado en el café o qué?" (h1 587), la última comida con Lucía ("un perrito de gasolinera… rosquillas con restos de arsénico", h0 3537-3583, diálogo de misión).
  - **No se pudieron mirar** `2026-12-12 00-29-53.mkv` (g4) ni `2026-12-09 22-16-12.mkv`: Drive daba "Quota exceeded" en la descarga pública (pasa con archivos de varios GB bajados muchas veces; dice que hasta 24 h). Reintentar otro día o con el token de Drive (formulario).

- (14 dic) **Grabaciones de la carpeta "13 diciembre"**: 9 clips de GTA y 8 de Rocket entregados por el chat (borrador, esperando su revisión). Textos en `PUBLICAR_vod13.md`; para rehacerlos, bajar los 5 mkv del Drive (carpeta `1P5W_gJUTRN07F4Vg_BupY_xsD6VdW2qW`), cambiar `RAW/` en `configs/vod13/gta.json`/`rl.json` y `python3 configs/vod13/crudo.py gta.json`.
- (9 dic) Clips de las grabaciones de solo gameplay del 9 dic: boceto enviado; él empezó por el avión ("¿ROCKSTAR?" v5: dijo "Perfecto"; falta el sonido original de Expediente X si lo sube al Drive y marcarlo ✅) y "Cuando Lucía acepta cualquier plan para una cita" (v3 de 36,7 s: ✅ VERSIÓN FINAL, 10 dic); Reel 4 "Creyéndome Top Gun" (v3) y Reel 6 bachata (v1): ✅ VERSIÓN FINAL, 10 dic; el resto del boceto sigue esperando su "sí" (notas de momentos en el scratchpad `vod9/notas_momentos.md`).
- Confirmar con Albert si la obra v4 y Rápidos v2 son ✅ VERSIÓN FINAL (el de los ciclistas ya lo es).
- (7 dic) Las propuestas del análisis las **aprobó Albert**: reglas en `CLAUDE.md` (Ritmo y gancho, Top 3 de ~30 s, aplausos cortos) e ideas en el "Banco de ideas" (sección 2).
- Métricas de los Shorts del 7.º directo y de la prueba de horarios (19:00 y 21:30) con vidIQ hacia el 17 dic. **(13 dic) La prueba no se está haciendo** (horas sueltas, casi nunca 2 al día): reempezarla si Albert quiere. Volver a mirar el avión (66,8 % "se quedaron a verlo") por si despega.
- Vídeo largo de Rocket League del 3.er directo: aplazado ("ya haremos otro").
- Mejoras del canal del punto 3.6, si Albert quiere.
- **Windsor.ai for Social Media** (conector de Claude; estadísticas de Instagram/TikTok sin capturas; prueba gratis y luego de pago): el 5 dic se le explicó cómo conectarlo (claude.ai → Ajustes → Conectores; Instagram tiene que ser cuenta profesional). Antes probar las de vidIQ (`vidiq_instagram_my_account_analytics`, `vidiq_tiktok_my_account_analytics`), que ya están conectadas.

## Largos con narrador (6 dic, 8.º directo)
- Nueva regla: el largo empieza con el narrador (Leónidas) contando los planes/capítulos sobre cortes rápidos; nada del audio del directo, solo el juego sin su voz. Al final, tarjeta de suscripción con música y narrador. Script: `albertesonrrei/intro_narrador.py CONFIG.json VOD MARCO SALIDA` (config ejemplo `configs/vod8/intro1.json`).
- Quitar su voz del audio del juego: subir mp3 a Higgsfield → `separate_stems` (htdemucs, gratis/barato) → en el sandbox pasar `no_vocals.flac` a mp3 y PUT a un `media_upload` → bajar de cloudfront. Comprobado con Scribe: solo queda "[sonido de videojuego]".
- Albert acepta largos de 20-25 min si cada atraco tiene planteamiento, nudo y desenlace. **Mejor UN largo con lo mejor de todo el directo que dos largos** (7 dic: "une todo el directo en un vídeo, unos 20-25 minutos, y quédate solo con las mejores partes").
- **Narrador con más gracia** (7 dic): más despectivo y con chistes, no solo resumen. Empieza "Bienvenidos a… Al verte sonreí" (escrito así para que Leónidas lo pronuncie bien; "Alberte Sonreí" lo leía raro). Tildes en los nombres para la voz: "Leónida" con tilde. Comprobar siempre con Scribe cómo suena.
- Cortes: `corte()` ya no acaba con la primera palabra de la frase siguiente ("…me haga caso. Ahí, vale. Nos"); vuelve al último punto si lo que sobra es ≤3 s. Un 4.º valor en el tramo = margen final (p. ej. 0.6 para no meter lo que lee del chat). Antes de renderizar, listar inicio y final de cada tramo y revisarlos.
- Disco lleno (6 dic) al unir el largo 1: los tramos de un largo de 20 min ocupan ~6 GB y el vídeo final ~3-4 GB. Antes de renderizar un largo, borrar lo descargado que no sirve (grabaciones OBS, renders viejos) y dejar >15 GB libres (`df -h /tmp`). Narrador entre capítulos: `albertesonrrei/narrador_capitulos.py` (`extras["insertos"]`); carteles tipo videojuego: `extras["carteles"] = [[tramo, t, dur, texto]]`.
