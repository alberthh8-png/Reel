# Cuaderno de `montador-clips`
Reglas vigentes de los clips y recetas de `compilacion.py` y `crudo.py`. Los vídeos de su trabajo tienen su propia hoja: `equipo/saber/obra.md`.

## Reglas vigentes
- **SIN títulos, textos ni emojis en el vídeo (Albert, 20 dic): el título lo pone él.** Solo subtítulos. Manda sobre cualquier receta de abajo.
- **Dos tipos, nunca mezclados:**
  - **Directo** (su cámara y su voz): `compilacion.py`, siempre con cámara, subtítulos karaoke y voz grave + efecto de cara.
  - **Grabación normal** (solo juego): `crudo.py`, en crudo, con el sonido del juego y zoom a los subtítulos del juego.
- **Por red:** YouTube, `"juego"` (nunca pantalla partida). TikTok e Instagram, `"juego"` o `"partida"`: 2-3 por directo en partida, sobre todo reacciones de GTA.
- **Duración:** historias, lo que necesiten (30-85 s) sin tiempo muerto; un solo chiste, 18-22 s; microclip de 10-15 s (Rocket, 8-15) solo si se entiende entero. Caos seguido, 12 s como mucho.
- **Ritmo:** fotograma 0 = la situación; nada de más de 2 s sin acción ni frase; trayectos cortados o a ×2; si se puede, el final enlaza con el principio.
- **Cortes con aire:** ~1 s antes y ~2 s después, con SU reacción y nunca la repetición. Frases completas. El desenlace se tiene que ver.
- **Voz grave "E" en UNA frase** (el insulto o el humor negro). En la pantalla partida de GTA para TikTok e Instagram, 2-3.
- **Efectos de cara:** vórtice, aplastada e hinchada, cambiando de un clip a otro, a la vez que la voz grave. `temblor` solo cuando se enfada. Ningún otro.
- **Insultos y humor negro, todos.** En los subtítulos, puntitos en lo malsonante.
- **Rocket del directo:** como cualquier clip del directo. La fórmula de Instagram (13-21 s, rabia o charla con el colega, corte en seco en el grito) solo si la pide.
- **Rocket con audio viral (29 dic, lo pidió él):** fuera el sonido del directo y encima un audio de TikTok de peleas, gritos o insultos que case con la jugada, con su cara y el audio subtitulado. Plantilla: `configs/vod28/preparar_audio_viral.py` (cada frase cae en su segundo).
- **Rocket "en crudo" para TikTok:** jugadas casi sin editar, con su sonido. El audio viral lo pone él.
- **Excepciones que pidió él (29 dic):** en GTA con diálogo, **subtítulos grandes con un emoji al final** según lo que digan; y una **frase suya escrita arriba** cuando él la da ("No sé por qué los NPC me odian tanto… / Yo conduciendo:", "La misión más rara que he hecho"). Plantilla: `configs/vod24/preparar_clips2.py`.
- **Zoom a los textos de abajo cada vez que habla alguien** (29 dic), si no van ya en grande.
- **Recopilaciones:** como mucho efectos y música de fondo bajita.
- **Solo con su sí en el boceto:** narrador, y lo que lleva algo encima del vídeo ("Top 3", mensajes del chat). Las imágenes de memes, en los del directo, ya las pide él (30 dic): `"memes"` en el cfg.

## Voz grave y efectos
- **Voz grave "E"** en **una** frase elegida a mano por clip (`"graves"`), sobre todo en el insulto o el humor negro. `GRAVE_AF` en `efectos.py`: cinta al 78 %, rubberband conservando formantes, menos 320 Hz, más 2,6-5,5 kHz (con la versión anterior no se entendía "gonorrea"). Se ralentiza la frase entera. La automática en todas las frases con tacos alarga y aburre.
- Si Albert usa **su propio efecto de voz grave en directo** (desde el 6.º directo; su voz normal ~100 Hz, la del efecto ~55-60 Hz; Scribe lo marca como `[voz distorsionada]`), ahí no se añade la nuestra.
- **Vórtice = voz grave (4 dic):** su cara en grande + vórtice suave (`VORTICE = 0.32`; 0.45 era fuerte, 0.7 irreconocible) durante toda la frase grave. `compilacion.py` lo hace solo a partir de `"graves"` (`cargar_config`); `"vortice_en_grave": false` lo desactiva. Las reacciones sueltas se quitan salvo las de intensidad 0 (`"reacciones": [[s, dur, 0]]`: solo su cara en grande, p. ej. cuando el juego se queda en negro). `"cara": [x, y]` = centro de su cara en la cámara (`[0.48, 0.38]` en vod7).
- **Vórtice FIJO todo el clip (Albert, 7 dic, clip de la obra en pantalla partida):** "que tenga el efecto constante, el mismo efecto todo el rato en mi cámara" → `"efecto_fijo": 1.0` en el cfg: el vórtice suave va en su cámara desde el primer fotograma hasta el último, con la misma intensidad (en las frases graves solo se acerca su cara). Por ahora en formato "partida". También existen `"efectos": [...]` por momento (un efecto por frase grave) y `"congelar": s` (imagen quieta desde ese segundo, si el juego abre un menú mientras habla).
- **Última palabra cortada:** Scribe da el final de la palabra 0,3-0,4 s antes de que deje de sonar, y la voz grave la estira. Acaba el clip en el silencio de después (mide el volumen).

## Encuadre
- **Zoom a la partida en el momento clave** (Albert, 7 dic: "que se haga un zoom hacia él para que se note cómo pasa por encima"): cuando lo importante pasa pequeño o lejos (un atropello, algo que aplasta), `"zoom_punto": [[s, dur, cx, cy, zoom]]` (centro en 1280x720, ×1,6-1,9) + zoom a su cara a la vez (`"reacciones": [[s, dur, 0]]`).
- **"juego"** (YouTube Shorts): partida 4:5 a todo el ancho, cámara pequeña arriba a la derecha, subtítulos karaoke abajo. Le gusta más que la cámara grande.
- **"partida"** (TikTok e Instagram): cámara 1080x640 arriba, partida 1080x984 debajo, subtítulos bajo la costura (`"box_partida"`).
- **`"cam": [x0, y0, x1, y1]`** en 1280x720 si la cámara del directo cambia de sitio (vod4-vod7: `[45, 221, 261, 384]`). **`"cam_entera": true`** si la cámara no es 16:9 (si no, se recorta y se amplía ×2 y queda borrosa y rojiza).
- **Escena nueva de OBS (desde el 20 dic):** `"cam": [32, 235, 287, 377]`, `"cara": [0.48, 0.34]` en 1280x720 (en 1080p, x 48-431, y 352-565; chat debajo). Mídelo en cada vídeo.
- **Partida centrada:** `"box_partida"` centrado en x=640 y desde x=335, para no meter la cámara ni el chat: Rocket `[335, 80, 915, 608]`, Fortnite `[335, 90, 945, 646]`. El `JUEGO_P` por defecto deja el coche a la izquierda.
- **Noche:** `"brillo": 1.7` (gamma solo a la partida). **Ojo (7 dic): con luces rojas de coches queda rojizo y a Albert no le gusta**; mirar una vista previa y, si tiñe, sin brillo.
- **`crudo.py`, `"camino"`:** el encuadre y el zoom siguen la acción. Con cámara lenta solo en el golpe, a Albert le gustaron los 6 clips del 28 dic a la primera. Plantilla: `configs/vod24/preparar_clips.py`.
- **Zoom a los subtítulos del juego:** `"zoom": [1.75, 960, 1005-540/1.75]` en `crudo.py`. Para que se lean, recorta el 1080p; ampliar el 720p los deja borrosos.
- **Zoom al chat de la pantalla** (`"zoom_chat"` en un momento de `compilacion.py`): la partida se cambia por el chat en grande, con SOLO las líneas `"nitidos"` legibles y el resto desenfocado; `"hd"` = recortes del chat sacados del 1080p (se leen mucho mejor). Caja lo más ajustada posible a las líneas (más grande se lee peor) y `realce` (menos color, más contraste) porque la barra verde de vida de Fortnite tapa el texto blanco. El chat se desplaza al llegar mensajes: elegir un rato en que no entren nuevos.
- **Recopilaciones de capturas de consola:** sin cámara ni título (el título fijo de antes ya no va), `"alejar": 1.25` (Albert: "se recortaba demasiado"), `"box"`/`"crop_x"`, sonido del juego en estéreo (`recopilacion_consola.py`).

## Clips de consola sin su voz
- Sonido **original del juego en estéreo**, sin música ni efectos, solo loudnorm, pegado con `-c:v copy`. Sin subtítulos, sin voz grave ni whoosh (`"suave": true`). Encuadre que sigue al personaje: `"crop_x"` y `"sin_cam": true`.
- **Quitar su voz:** `separate_stems` de Higgsfield (htdemucs). Audio original intacto y **solo donde habla él** (palabras de Scribe ±0,2 s, fundidos de 60 ms) el stem sin voz (`audio_sin_voz.py`). Comprobar con Scribe que no queda su voz.
- **Antes, medir el juego frente a su voz:** en las capturas con micro del 22 nov el juego estaba 17-34 dB por debajo y al subirlo sonaba robotizado. Albert se quedó con los clips **sin audio**. Si está muy bajo: avisar y pedir la captura sin micro (PS5: Ajustes → Capturas y emisiones → Capturas → sin "Incluir el audio de tu micrófono").
- **Quitar la música de la radio dejando el juego** (30 nov, clip del drift): `separate_stems` modo **four**. Motor y derrapes caen sobre todo en **other** y **bass**; la radio en vocals, drums y parte de bass/other. Mezcla que funcionó: other + bass + drums solo donde no hay bombos (energía <150 Hz por cuartos de segundo) + vocals solo en la frase del juego; estéreo + loudnorm. Comprobar con Scribe (`tag_audio_events`: "motor", no "música").
- **Clip del drift (30 nov):** Albert lo quiso **desde el principio original** y cortado justo antes de la escena del taller, con zoom al diálogo "¿Entras?". Lección: no recortar el arranque si no lo pide; acabar en el remate de la partida. El zoom a una zona fija (`"zoom_zona"`) y los fotogramas a 1920x1080 no están en `compilacion.py`: el cambio está guardado en `albertesonrrei/parches/zoom_zona_drift.patch` (`git apply`) por si vuelve a hacer falta.

## Recetas de `compilacion.py`
- Preparación por directo en `configs/vodN/preparar_clips*.py`: `M(id, t0, t1, graves, zooms, antes, despues, fin)`. Guarda `inicio.txt` y vuelve a sacar fotogramas si faltan o cambió el corte (la bachata salió congelada por una extracción a medias).
- Render: `python3 albertesonrrei/compilacion.py --dir VOD --salida salida_clips/NOMBRE --config cfg_NOMBRE.json` (~1-1,5 min por clip). En bucle secuencial, nunca a la vez que el largo.
- Congelados: `ffmpeg -vf "crop=1080:690:0:950,freezedetect=n=0.002:d=1.2"`.
- **Opciones nuevas del cfg de `compilacion.py` (7 dic):** `"efecto_fijo": 1.0` (vórtice todo el clip en su cámara, por ahora en "partida") · por momento `"efectos": [...]` (un efecto de cara por frase grave) · `"congelar": s` (imagen quieta desde ese segundo; p. ej. si el juego abre un menú mientras habla) · `"zoom_punto": [[s, dur, cx, cy, zoom]]` · `"memes": [{"s", "dur", "png", "wav", "volumen", "llenar": false, "y"}]` (imagen tapando su cámara + sonido) · `"titulo_vs": [[líneas amarillas], "VS" o null, "línea blanca" o [2 líneas]]` (título de 3-5 filas en la franja de arriba; mismas letras en las líneas amarillas). Vista previa antes del render: `--preview 2 10 20` (fotogramas sueltos).
- **Sonidos con ElevenLabs** (`/v1/sound-generation`, `duration_seconds` 3, `prompt_influence` 0.7) → wav 48 kHz mono con loudnorm. El de trauma: "sudden heavy distorted deep bass boom hit, then eerie high-pitched ear ringing… creepy and traumatizing".
- **Cámara lenta:** fotogramas con `setpts=2*PTS`; el `-t` va ANTES del `-i` o corta a la mitad. Ejemplo: `configs/vod9/preparar_caza.py`.

## Lecciones de los compañeros
- 🌱 31 dic · tuya: letrero del juego que cruza el centro: `delogo` por fotogramas (`sin_letrero()` en `play31/clips_jeison.py`). De `critico`: si su frase sigue cuando salta la repetición del gol, tapa con su cara en grande.
- 🔁 31 dic · de `critico`: **ninguna frase mordida.** En cada corte, espectrograma de ±0,5 s y la hora a la que el juego pone y quita su subtítulo; mira también gritos de fondo y radio de la policía. Pasó en 5 de 7 clips. Varios trozos seguidos de menos de 1 s, mejor uno continuo.
- 🌱 31 dic · tuya: si un menú corta la frase, alarga solo el sonido encima de la imagen siguiente; el mismo truco suma un fondo (`lluvia()` en `play31/clips_61214.py`). Al bajar o parchear su voz, pon debajo ambiente del mismo vídeo.
- 🌱 31 dic · tuya: letreros del juego: con objetivo activo, ventana desde y=100 (zoom 1,40, y 486); en peleas, revisa la franja baja cada 0,2 s («L1 CUCHILLO»). `blackdetect` con `d=0.01`: un fotograma negro suelto se escapa.
- 🌱 31 dic · de `critico`: si el remate depende de algo pequeño (la granada del 12), síguelo con zoom de la mano al golpe. Texto blanco del juego = voz que se oye; gris = de fondo. Que esté escrito no asegura que suene: pasa Scribe.
- 🌱 31 dic · del director: dos montadores no tocan `montar.py` a la vez, y el informe se entrega cuando el render ha acabado.
- 🌱 31 dic · tuya: **clips de la Play con título y subtítulos con emoji: `configs/play31/montar.py`** (uso en la cabecera). Ventana y=60-880 del 1080p: deja fuera los subtítulos pequeños (y≈885-955) y el minimapa.
- 🌱 31 dic · tuya: el texto español se lee del propio juego (tira de la franja de abajo, 5 fotogramas/s) y Scribe solo pone los tiempos. Al final, Scribe al vídeo terminado: enseña la sincronía y lo escrito que no se oye.
- 🌱 31 dic · de `critico`: antes de renderizar, busca voz sin subtítulo: micro por encima de -38 dB más de 0,25 s y sin texto. Había huecos en los tres clips (29b, 26 y 13). Script: `C:/Albert/Grabaciones/trabajo_directo29/critico/revision_31dic/huecos.py`.
- 🌱 31 dic · de `critico`: no corrijas una palabra solo por gramática (26: «loquita» pasó a «loquito» sin prueba). Si dudas, deja lo que oyó Scribe y pregunta.
- 🌱 31 dic · de `critico`: antes de poner un meme, mira que lo que comenta esté en pantalla en ese segundo (26: el gato sale en 2,7 y el Herbie vuelve en 4,0).
- 🌱 31 dic · tuya: en los GTA de la Play, recortar 1573x885 desde arriba quita a la vez subtítulos y minimapa, sin difuminar (`configs/bucle_directo/montar.py`).
- 🌱 31 dic · tuya: en un bucle, funde los últimos 0,5 s con el medio segundo anterior al primer trozo. El salto de la unión queda igual que entre dos fotogramas seguidos.
- 🌱 31 dic · tuya: frase dudosa: pasa Scribe al trocito con dos modelos, normal y al 80 %; si no coinciden, no se escribe. Si se repite algo raro, puede ser un nick ("a lo pro" era ALOPRO). Cámara lenta (`"lenta"` en `configs/vod29/montar.py`), solo con el micro callado. Si el meme va abajo, sube la acción en el encuadre.
- 🌱 30 dic · de `critico`: para la voz grave, solo frases que Scribe transcriba igual dos veces. Si dos clips comparten segundos, copia también sus correcciones de subtítulos.
- 🌱 30 dic · de `critico`: antes de renderizar, pasa Scribe solo al micro del clip y compáralo con los subtítulos ("el mejor de todos" era "el mejor ping de todos"). La voz grave se corta antes del golpe, porque la cara lo tapa. Si el clip acaba en voz grave, su final es el del trozo.
- 🌱 30 dic · tuya: Scribe también alarga la última palabra antes de un silencio: mide el final en el micro (0,1 s seguidos por encima de -35 dB es voz; un pico suelto, no). Al poner un meme en Rocket, mira el balón durante TODO el meme.
- 🌱 30 dic · de `critico`: Scribe adelanta la primera palabra tras un silencio (hasta 2,4 s) y el subtítulo destripa el golpe: compara cada palabra con el micro antes de renderizar. El primer trozo empieza 0,1 s antes de la primera frase buena, y el final deja 0,2-0,25 s tras la última palabra.
- 🌱 30 dic · tuya: con las pistas de OBS separadas, haz mezcla propia: juego 8 dB bajo la voz y música 14, sin cortarla en los saltos (falta el visto bueno de Albert). El velocímetro, en un recuadro mejor que con zoom. De noche, sube solo la luz y limpia antes el grano. El meme, como tarjeta en la mitad de abajo.
- 🌱 30 dic · de `tendencias`: el meme entra después de la jugada, 0,8-1,5 s, uno por clip (pista, no probado). Recorta marcas y logos de los nº 3, 6 y 10 de `C:/Albert/Grabaciones/memes`.
- 🌱 30 dic · de `buscador`: en Need for Speed, el puesto (arriba a la izquierda) y el velocímetro (abajo a la derecha) cuentan el chiste: zoom a ellos.
- 🌱 30 dic · de `montador-largo`: mide las letras por segundo de los subtítulos antes de renderizar y acorta lo que pase de 25-26: en la hoja de fotogramas no se nota.
- 🌱 29 dic · tuya: en cinemáticas, el recorte y=60-955 del 1080p deja fuera las franjas negras y los subtítulos del juego. En planos de dos, ventana grande sobre fondo desenfocado (`configs/largo_gta/preparar_final.py`).
- 🌱 29 dic · tuya: imagen y sonido por separado desde el primer render: cambiar la música no obliga a repetirlo. Antes de poner música, mira el espectrograma por si el juego ya lleva.
- ✅ 29 dic · de Albert: si la gracia está en lo que dice él, se queda SU voz; el audio viral, solo en jugadas sin frase suya.
- 🌱 29 dic · tuya: subtítulos a y=1450-1550, en grupos de 780 px como mucho y con fondo oscuro suave; si no caben, se parten (nunca letra menor de 82). El encuadre se elige para que menús y carteles queden fuera de esa franja (`preparar_var_real.py`).
- 🌱 29 dic · tuya: si mientras habla no pasa nada en el juego, pon la repetición de la jugada y deja su cámara pequeña en directo.
- 🌱 29 dic · de `critico`: subtítulos por encima de y≈1550 y sin pasar de x≈930; más abajo pueden taparlos la descripción y los botones de TikTok. Medida aproximada: falta verlo en el móvil con Pepe.
- 🌱 29 dic · tuya: los subtítulos a tamaño 72 en la franja de abajo no se notan: Albert los pidió en un clip que ya los tenía. A 112, con sombra y dentro de la parte baja del juego (`configs/vod28/preparar_var_titulo.py`). Falta saber si los quiere así en todos.
- 🌱 29 dic · tuya: para añadir título o subtítulos a un clip aprobado, rehaz solo la imagen y copia el audio (`-c:a copy`). Con título de tres líneas, baja el juego 155 px.
- 🌱 29 dic · tuya: antes de empalmar un audio, mira el espectrograma (`showspectrumpic`); si queda un hueco, rellénalo con público limpio del mismo audio y fundidos de 20-40 ms. Después, pasa Scribe al vídeo terminado.
- 🌱 29 dic · de `critico`: la franja del cartel del gol, de lado a lado (hasta x=1280): entra más ancho en los primeros fotogramas. Tapa el nombre también fuera del encuadre, por si se mueve el recorte.
- 🌱 29 dic · de `critico`: si Scribe duda de un nombre propio, no se escribe ("Fran").
- 🌱 29 dic · tuya: para seguir una etiqueta, posiciones a mano cada 0,25 s y afinar con `cv2.matchTemplate`; en los giros bruscos, a mano fotograma a fotograma.
- 🌱 29 dic · tuya: para quitar tiempo muerto con un audio seguido, quita lo mismo de imagen y de audio, cada uno en su sitio: la imagen donde no pasa nada y el audio en un silencio.
- 🌱 29 dic · de `buscador`: el OCR no basta para tapar un nombre. Franja fija en el cartel del gol (x 330-940, y 200-260 en 1280x720) y en los avisos, y la etiqueta a mano.
- 🌱 29 dic · de `buscador`: el nombre de un jugador sale en cuatro sitios: aviso de arriba a la derecha, chat del juego arriba a la izquierda, cartel del gol y etiqueta del coche.
- 🌱 29 dic · tuya: tapa el nombre hasta que sale de la pantalla, no hasta el gol. Para arreglar un clip ya aprobado, trabaja en copia y compara el md5 del audio.
- 🌱 29 dic · de `critico`: en una salvada **la portería tiene que verse** en el vertical; el recorte fijo la dejó fuera (`r_calma_salvada`).
- 🌱 29 dic · de `critico`: el subtítulo no enseña el remate antes de que suene, y no se cambia el orden de una narración (`r_alexis_fallo`).
- 🌱 29 dic · tuya: Scribe coloca mal los gritos (en `pepe.wav`, 0,6 en vez de 2,4). Mide el volumen cada 0,05 s antes de sincronizar.
- 🗑️ 29 dic · anulada por Albert: ya **no se tapan los nicks** de nadie (ver `equipo/CRITERIO.md`). La receta para tapar algo en movimiento sigue en `configs/vod28/preparar_audio_viral2.py`.
- 🌱 29 dic · de `buscador`: el cartel del juego sale después de la jugada (contacto en 8003,4 y cartel en 8005). Sincroniza con el contacto visto en fotogramas.
- 🌱 29 dic · de `tendencias`: con audio viral, el toque del balón cae DENTRO del grito, ni antes ni después ("Aquí no ha entrado ni Dios": despeje en el 4,5, grito de 3,2 a 7,1).
- 🔁 29 dic · de Albert: en GTA vuelve a querer **título escrito arriba**, siempre suyo y con situación ("Cada vez que…", "A veces solo me apetece…", "Mi carrera promedio:"). Pregúntaselo en cada boceto; no lo inventes.
- 🌱 29 dic · de Albert: **guarda la sorpresa para el final**. No enseñes el coche destrozado antes del remate.
- 🌱 29 dic · de Albert: si la radio dice algo gracioso, la radio es el chiste: subtitúlala y no la cortes. Lo que estorbe en la imagen (menús) se tapa con cámara lenta de lo de antes (`radio_seguida()` en `configs/vod24/preparar_clips2.py`).
- 🌱 28 dic · de `critico`: un plano clave de menos de 0,5 s no se entiende (el taller). Déjalo respirar.
- 🌱 28 dic · de `critico`: la cámara lenta, solo en el golpe; en el resto sobra (el taxi).
- 🌱 1 ene · de Albert (pista, 1 caso): si el momento acaba en una frase graciosa, corta al terminarla. En el 1 de la Play quitó los 7 s que venían detrás.
- 🌱 1 ene · tuya: si Scribe no entiende una voz lejana, saca la franja del subtítulo del juego a 10 fotogramas por segundo: el hueco entre dos textos iguales marca el corte.
