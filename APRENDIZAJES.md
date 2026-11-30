# Aprendizajes de la cuenta GNews (se actualiza con cada vídeo)

Este archivo recoge **todo lo aprendido**: quién es la cuenta, las preferencias de Albert, las métricas reales de cada reel, las reglas que salen de ellas, cómo se produce cada vídeo y lo pendiente. **Antes de hacer un vídeo nuevo, se lee entero.**

> **Para retomar en una sesión nueva:** Albert dirá "Soy Albert, lee `APRENDIZAJES.md`". Lee este archivo, después `PUBLICAR.md`, y continúa desde "Pendiente" (al final).

---

## Quién y qué

- **Creador:** Albert (llamarle así; trato cercano, en español).
- **Cuenta:** **GNews**, en YouTube, Instagram y TikTok. Las tres cuentas son nuevas (creadas el 9-10 nov 2026).
- **Temas (pilares):**
  1. **Noticias y teorías gaming** (GTA 6 y grandes lanzamientos).
  2. **Gaming por dentro / trucos**: cómo funcionan mandos y consolas, problemas y soluciones (serie del drift).
- **Formato:** vídeos cortos verticales 1080×1920 de 22-27 s, con voz de narrador, subtítulos, animaciones y bucle.
- **Momento clave:** GTA 6 sale el **19 nov 2026** (PS5 y Xbox Series). Esa semana, contenido diario de GTA.

## ⚠️ DECISIÓN (30 nov): GNews queda aparcada. Todo el foco en Albertesonrrei
Albert deja la cuenta de GNews y quiere ir "a full" con su canal Albertesonrrei (directos de Twitch → vídeos largos de YouTube + clips para Shorts, TikTok e Instagram). Lo de GNews de este archivo se queda como referencia (reglas de gancho, retención, compartidos), pero ya no se producen vídeos de GNews salvo que él lo pida.

## Cuenta principal de Albert: "Albertesonrrei" (17 nov)
- **Formato fijo de los clips de directo (20 nov):** formato "juego" (`"formato": "juego"` en la config de `compilacion.py`): partida 4:5 a todo el ancho, cámara en miniatura arriba a la derecha (crece en las reacciones) y subtítulos en la franja de abajo. A Albert le gusta más que la cámara grande.
- **Voz grave (20 nov, cambio de Albert): opción E "bass boost"**: cinta lenta al 78 % (asetrate, más lenta y grave a la vez como los virales) + graves +14 dB + algo de saturación. Sustituye a la de rubberband 0,89/0,66. Está en `albertesonrrei/efectos.py`.
- **Clips de gameplay sin voz de Albert (20 nov):** dejar el **sonido original del juego**, sin música ni efectos por encima (pedido de Albert en el clip del camión).
- **Clips de directo de 30 s como máximo (21 nov, queja de Albert: "muy largos, no son graciosos y lo mejor queda cortado"):** empezar YA en la acción (nada de esperas antes del momento), terminar justo después de la risa o del remate (comprobar con los tiempos de las palabras que el remate entra entero) y como mucho 1-2 cortes. Voz grave solo en UNA frase elegida a mano (`"graves": [[t0, t1]]` en el momento de `compilacion.py`): la automática en todas las frases con tacos alarga y aburre el clip. Buscar los momentos puntuando risas + gritos + tacos en ventanas de 30 s y revisar fotogramas antes de elegir.
- **Clips de consola sin la voz de Albert (22 nov):** si pide "solo el sonido del juego", separar voz y juego con `separate_stems` de Higgsfield (htdemucs; el sandbox baja el vídeo de Drive y sube los stems a d2ol7oe51mr4n9.cloudfront.net, ya permitido en el entorno "Reel"). Mezcla (22 nov, la primera versión "se escuchaba fatal"): **el audio ORIGINAL intacto y solo donde habla Albert (palabras de Scribe ±0,2 s, fundidos de 60 ms) el stem sin voz**; el audio NO pasa por la cadena de voz de `compilacion.py` (paso alto, ecualizador, compresor y mono estropean el sonido del juego): estéreo y solo loudnorm, con `albertesonrrei/audio_sin_voz.py`, y se pega al vídeo con -c:v copy. Sin subtítulos, sin voz grave y sin whoosh en los cortes (`"suave": true`). Comprobar con Scribe que no queda su voz. Encuadre que sigue al personaje: `"crop_x"` y `"sin_cam": true` en `compilacion.py`.
- **Ojo con las capturas de consola con micro (22 nov):** en las 3 del 22 nov el juego estaba 17-34 dB por debajo de su voz; al quitar la voz el juego queda casi inaudible y, al subirlo, suena robotizado. Albert lo descartó dos veces y se quedó con los clips **sin audio** (le pone sonido él). Antes de separar, medir el nivel del juego frente a la voz; si está muy bajo, avisar y pedir la captura sin micro (PS5: Ajustes → Capturas y emisiones → Capturas → desactivar "Incluir el audio de tu micrófono").
- **Decisión de Albert (22 nov, tercer directo):** en sus vídeos **se dejan TODOS los insultos y el humor negro** (también los racistas), y **la voz grave va justo en esas frases**; también se dejan **la radio del juego y los spoilers**. Solo importa coger los mejores momentos. (Los subtítulos siguen con puntitos en lo malsonante.) No volver a quitar nada de eso ni insistir.
- **Vídeo largo de directo: solo un juego por vídeo** (GTA 6 por un lado; Rocket League en otro aparte).
- **Momento que pide Albert = prioridad:** si dice "busca cuando el chat me dice X", buscarlo con el OCR del chat (p. ej. "SIGUELOOOOS / UN PORSHE GRATIS SI LOS SIGUES") y meterlo entero en el vídeo largo y como clip.
- **Técnico:** no renderizar los clips y el vídeo largo a la vez (se queda sin memoria y ffmpeg muere con SIGKILL dejando trozos rotos). `zoompan` de `largo_directo.py` falla con 3 zooms al chat en el mismo tramo: máximo 2.
- **Recopilación de capturas de consola (28 nov, "Este juego me hace feliz"):** Albert sube varios clips de consola y pide uno con los mejores momentos: un solo título fijo arriba (el que diga él), los momentos resumidos (7-20 s cada uno, ~1:30 en total), sin cámara, **sin demasiado zoom: `"alejar": 1.25` (se ve un 25 % más de la partida y arriba/abajo se rellena con la misma imagen desenfocada); Albert lo pidió porque se recortaba demasiado**, encuadre 4:5 que sigue la acción (`"box"` para hacer zoom en una zona fija, `"crop_x"` para seguir) y **sonido original del juego en estéreo** (vídeo de `compilacion.py` + audio concatenado aparte con loudnorm, `albertesonrrei/recopilacion_consola.py`). Si un archivo de Drive no se baja, es que no está compartido con enlace.
- **Cuarto directo (28 nov):** Rocket League + GTA 6 → **dos vídeos largos** (uno por juego, ~16-19 min, ~18-30 momentos) y 10 clips (5 y 5). La cámara del directo cambió de sitio: en `compilacion.py` se puede poner `"cam": [x0, y0, x1, y1]` (en 1280x720) en la config del clip; aquí era `[45, 221, 261, 384]`. **Las tareas en segundo plano tienen límite de tiempo (30 min por defecto):** lanzar los renders largos con `timeout` de 2 h; si se cortan durante la unión, los tramos suelen estar bien y basta `--unir`.
- **Escenas de noche muy oscuras (29 nov, clip de la fiesta):** Albert pidió aclararlas: `"brillo": 1.7` en el momento (gamma solo a la partida, no a la cámara ni al texto). Revisar el brillo de los clips de noche antes de entregar.
- **Pocos cortes (20 nov):** a Albert no le gustan los vídeos "solo de cortes". Momentos largos y seguidos (15-40 s) dejando ver la partida entre frase y frase; máximo ~4-5 cortes por vídeo.
- Si hay mucho material, **dividir en partes** (~70 s cada una), la parte 1 acaba con el sello "PARTE 2 EN MI PERFIL".
- VOD de 3 h: transcribir el directo **entero** con Scribe en trozos de 30 min, **de uno en uno** (en paralelo da error 429), para poder buscar momentos por palabra (p. ej. "excavadora").
- Es su cuenta **principal de creador**: lleva **~1 año y medio** haciendo directos en **Twitch y TikTok** y subiendo gameplays y clips de **Rocket League, GTA 5, Overwatch, Minecraft** y un poco de todo.
- **Plan nuevo:** seguir con los reels de **GNews** (noticias y curiosidades, crecer la cuenta) **y además editar los clips y gameplays** que Albert pase **para Albertesonrrei**.
- Son **dos marcas distintas**: GNews = noticias con la voz de Dan y animaciones; Albertesonrrei = Albert jugando (su voz, su cara y su humor). No mezclar estilos sin hablarlo.
- **Humor negro: es el estilo de su canal y es decisión suya** (17 nov). En sus clips: **la voz se deja tal cual** y en los **subtítulos se censura con puntitos** lo muy malsonante (insultos fuertes, palabras racistas u homófobas), por ejemplo "n•••o", "p••a". Ya se le avisó una vez de que las plataformas también analizan el audio: no insistir más.
- **Cómo pasar los clips:** el archivo original (clip de Twitch, OBS o VOD; en horizontal, 1080p y a ser posible 60 fps), no descargas de TikTok ni por WhatsApp. Si puede: micro y juego en pistas separadas en OBS. Decir el minuto del momento bueno.
- **Análisis de sus 3 clips antiguos:** tiene personalidad y gracia (el mejor concepto es el del cocinero italiano en directo). Fallos: arranque flojo (ajustando el audio o una captura del chat), 50 s sin un pico, pantalla saturada de overlays, marca de agua de TikTok y baja resolución, y audio bajo (-25/-29 dB de media).
- Pendiente de definir con Albert: formato de sus clips (¿cámara?, ¿vertical u horizontal?), estilo de edición y si se promocionan entre sí.

### Métricas de Albertesonrrei (capturas del 22 nov, 16:00)
| Vídeo | YouTube Shorts | Instagram Reels | TikTok |
|---|---|---|---|
| **Pavo** ("Huye de la poli… y se lleva un pavo", 30 s, publicado 20 nov 22:06, ~41 h) | **1,2 K** (+33 % sobre sus Shorts), **+2 subs**, media 0:17 (**57,7 %**), arranca por encima del 100 % (se repite) y cae fuerte hacia el s 4-6; 1,2 K del feed de Shorts | 1.634 reprod., 1.347 personas, media 12 s, 18 me gusta, 1 republicación, omisión 33 % (mejor que su media), 77,7 % desde la pestaña Reels | 97 visual., 1 me gusta, media 3,9 s (13 %), 1,6 % lo terminan, **la mayoría se va en el s 2** |
| **Camión** ("POV: intentas robar un camión…", 33 s, publicado 21 nov 16:51, ~23 h) | **1,0 K** (+11 %), **+2 subs**, 481 interesadas: 45,4 % se quedan / 54,6 % deslizan; retención aún sin datos | 329 reprod., 256 personas, media 7 s, 6 me gusta, omisión 44,3 %; 37 % Reels / 36 % historias | 109 visual., 5 me gusta, **4 comentarios, 1 guardado**, media 5,8 s (18 %), 4,1 % lo terminan, se van en el s 2 |
| **Vídeo largo 1** ("Mi PRIMER DÍA en GTA 6", 29:51) | 22 visualizaciones en 35 h, 0,8 h de visualización (≈2 min de media); retención aún sin datos | – | – |

**Conclusiones (22 nov):**
1. **YouTube Shorts es su mejor plataforma** (como en GNews): 1-1,2 K y +2 subs por clip; Instagram, segundo; TikTok, casi muerto (~100 visual.).
2. **TikTok corta en el segundo 2** en los dos clips: allí el primer fotograma tiene que ser YA el clímax (el golpe, el bug, la caída), no alguien andando. El pavo arrancaba corriendo por el campo (YouTube también cae en el s 4-6) → empezar con el momento del pavo y luego "unos segundos antes".
3. El formato **POV** saca más conversación (4 comentarios y 1 guardado en TikTok) aunque retenga menos: seguir usando POV en los títulos.
4. **0 compartidos en todo**: falta un motivo para mandarlo ("etiqueta al que haría esto", pique). Probar una llamada a compartir con destinatario (como en GNews, regla 12).
5. Instagram: el camión vino un 36 % de historias y casi no salió en Reels (omisión 44 %); el pavo, con mejor gancho, salió en Reels (77,7 %). El gancho decide si Instagram lo reparte.
6. Vídeo largo: muy pocas visualizaciones (canal pequeño); empujarlo desde los Shorts con "vídeo relacionado" y un comentario fijado con el enlace. Pedir impresiones, CTR y retención a los 3 días.
7. Pendiente: segundo vídeo largo, los clips de 30 s del 21 nov y estas métricas a los 3 y 7 días.

### Métricas del canal de YouTube (capturas del 30 nov, últimos 28 días)
- **Canal:** 4.033 visualizaciones, 12,9 h de visualización, pico del 20 al 23 nov y casi plano desde el 25 (no se subieron Shorts nuevos con tirón). Audiencia mensual 1,6 K: **99,2 % usuarios nuevos**, 0,2 % habituales; los suscritos solo hacen el 2,7 % del tiempo de visualización.
- **Contenido más visto:** Short Porsche ("El CHAT me obligó a robar…", POV) **1,3 K** · Short pavo 1,2 K · Short camión (POV) 1,1 K · Short contenedor 138 (recién subido) · largo 1: 35. **Los Shorts traen ~90 % de las visitas**, pero casi nadie pasa de un Short a un vídeo largo.
- **Público:** hombres 83 %; 25-34 años 46 %, 35-44 23 %, 18-24 16 %, 45-54 10 %, 13-17 5 % (adulto, no niños: el humor negro encaja). España 18,4 %, México 18,2 %, Argentina 12,4 % (más de la mitad es Latinoamérica). Móvil 65 %, **TV 23 %**, PC 8 %. 97,6 % sin subtítulos de YouTube (los nuestros van quemados en los clips). Horas de actividad: aún sin datos.

| Vídeo largo | Duración | Tiempo medido | Visual. | Impresiones / CTR | Duración media | Tráfico |
|---|---|---|---|---|---|---|
| 1. "Mi PRIMER DÍA en GTA 6 fue un CAOS…" | 29:52 | 8 días | 40 | 1,1 K / **0,8 %** | 4:41 (15,7 %) | Exploración 67,5 %, sugeridos 22,5 % |
| 2. "GTA 6 se me va de las manos – segundo directo" | 21:34 | 8 días | **1** | **0,0 %** | 0:00 | – |
| 3. "Llevando GTA 6 al LÍMITE 🔥" | 24:17 | 7 días | 10 | 172 / 2,3 % | **0:38** | Exploración 60 %, sugeridos 20 % |
| 4a. RL "NOOB se vuelve SSL en Rocket League 😂 (no)" (miniatura: "EL MEJOR TIRO… Y ME LO PARAN") | 18:46 | 30 h | **26** | **0,5 %** (subiendo a ~1,4 %) | 2:01 | Sugeridos 50 %, exploración 31 % |
| 4b. "Me cuelo en una FIESTA en helicóptero en GTA 6 🚁 (y M…" (miniatura: "POR UNA CERVEZA") | 16:12 | 13 h | 3 | **4,9 %** | **9:40 (~60 %)** | – |

- **Retención del largo 1:** cae del 100 % al ~30 % en el primer minuto y medio, aguanta ~25 % hasta el min 11 y luego se queda en ~13 % hasta el final.

**Conclusiones (30 nov):**
1. **Los Shorts son el motor del canal** y el formato POV + chat ("El CHAT me obligó…", "POV: intentas robar un camión…") es el que más tira. Más Shorts por directo y constancia diaria: cuando no se suben Shorts, el canal se para (gráfica plana desde el 25).
2. **El paso Short → vídeo largo no funciona todavía** (99 % nuevos, 2,7 % suscritos). Hace falta enlazarlos: "Vídeo relacionado" (cuando YouTube lo active), comentario fijado con el enlace al largo, y que el largo tenga el MISMO gancho que el Short que se hizo viral.
3. **El CTR de los largos es muy bajo** (0-2,3 %; lo sano es 4-10 %). Lo único que llegó al 4,9 % es el último vídeo de GTA (historia concreta: fiesta en helicóptero). Títulos genéricos o numerados ("segundo directo") = **0 clics**. Regla: título = UNA historia concreta, como un Short ("Me persigue la poli por una cerveza"), nunca "directo N" ni "al límite".
4. **Título y miniatura deben contar la misma historia.** En los dos vídeos del cuarto directo Albert eligió el título 2 y la miniatura dice otra cosa (RL: título "NOOB se vuelve SSL" / miniatura "el mejor tiro"; GTA: título fiesta / miniatura cerveza). Si cambia el título, hay que cambiar la miniatura (o darle una miniatura para cada título).
5. **Duración:** el de 16 min retiene ~60 % y los de 24-30 min retienen 3-16 %. Largos de **12-16 min** como objetivo, solo con lo mejor; el avance tiene que ser el mejor momento en los primeros 20-30 s (la gente se va en el primer minuto).
6. **Público adulto (25-44) y medio latino:** el humor negro encaja; en títulos evitar jerga solo de España, y subir a una hora que pille a España por la noche y a Latinoamérica por la tarde (21:00-22:00 en España = 14:00-15:00 en México y 17:00-18:00 en Argentina).
7. **23 % ve en TV:** los vídeos largos se ven en la tele; subtítulos y textos grandes, y el formato juego a pantalla completa en los largos está bien.
8. Rocket League (4a) consigue visitas por sugeridos (50 %) aunque su CTR es bajo: hay hueco, pero la miniatura no convence. GTA 6 sigue siendo el juego principal.
9. Arreglos propuestos: retitular el largo 2 (tiene "¡UN OSO!" en la miniatura) y el 3 (aprovechar que el Short del Porsche hizo 1,3 K) con historias concretas y miniaturas a juego.
10. Faltan: TikTok e Instagram de los clips nuevos, retención de los Shorts, seguidores, horario de directos y objetivos de Albert.

### Shorts y canal de YouTube (capturas del 30 nov, 2.ª tanda)
- **Canal:** @AlberteSonrreí (con tilde; Twitch e Instagram van sin ella), **57 suscriptores**, 98.029 visualizaciones totales desde ene 2025. La descripción tiene erratas ("Twich", "sonrria"), no dice qué contenido hay (GTA 6 / Rocket League) ni cuándo hay directo, y no enlaza TikTok.
- **Su rango normal por Short es de 520 a 1.100 visualizaciones** (lo dice YouTube): todos los Shorts arrancan con ese empujón y solo destaca el que retiene más.

| Short | Duración | Tiempo | Visual. | % medio visto | Subs | Notas |
|---|---|---|---|---|---|---|
| Pelícano con rabia (RL) | 30 s | 14 h | 870 (normal) | **62,3 %** ↑ | +1 | 4 me gusta |
| Porsche (POV chat) | 47 s | 7 días | **1,3 K** (+25 %, menos deslizamientos) | 56,3 % (0:26) | +1 | arranca al ~125 % (se repite), cae al ~65 % en el s 15 y se queda en ~40 % |
| Contenedor | 49 s | 6 días | **144** (326 menos de lo normal) | 57,6 % (0:28) | 0 | 9 me gusta; cae del ~125 % al ~55 % en los primeros 12 s |

**Conclusiones:**
1. **Rocket League funciona en Shorts igual que GTA 6** (pelícano: 870 en 14 h y el mejor % visto). Seguir sacando Shorts de RL.
2. **En los Shorts largos (47-49 s) la gente ve ~26-28 s, lo mismo que en uno de 30 s**, así que el % baja. El Porsche aguantó porque la promesa ("el chat me dice que persiga…") se entiende en el segundo 1; el contenedor no, porque arranca con el robo y el gancho (el abogado del contenedor) llega al final → YouTube casi no lo repartió. **Regla: 30 s por defecto; si Albert pide uno largo, el texto de arriba y el primer segundo tienen que prometer el final.**
3. **~1 suscriptor por cada 1.000 visualizaciones:** conversión muy baja. Ideas: frase final o comentario fijado que invite a suscribirse ("cada día un clip nuevo, pelotuditos"), canal con trailer, listas y descripción clara.
4. Recomendado cambiar en el canal: handle sin tilde (@albertesonrrei, como en Twitch), descripción nueva, enlaces (Twitch, Instagram, TikTok), trailer para no suscritos (el largo de la fiesta, el que mejor retiene) y listas "GTA 6" y "Rocket League".

### ⭐ Su mejor Short: "Nunca llegaré a Diamante💎😕" (Rocket League, 16 abr 2026)
- **15 s**, **32,0 K visualizaciones** (su rango normal es 520-1.100), **112,5 % medio visto** (la gente lo ve más de una vez), 313 me gusta, **71,3 % se quedan / 28,7 % deslizan** (el camión tenía 45 % / 55 %). La retención empieza en ~140 % y acaba en ~90 %: casi nadie se va. Comentarios de sorpresa ("Que cojones?", "Ostia").
- **Formato:** cámara arriba (con la barra de objetivo de subs del directo), Rocket League abajo, y texto meme en el centro: "POV: Estás intentando salir de Brócoli 3 / Mi pana en el Mic:" → el chiste se entiende ANTES de que pase nada, y es una situación con la que se identifica cualquier jugador (ranked, el amigo que no ayuda). No depende de una historia.

**Conclusiones (regla nueva):**
1. **Lo que hace explotar un Short es la duración corta + que se repita:** 15 s con remate al final que enlaza con el principio → más del 100 % visto → YouTube lo reparte 30 veces más.
2. **Texto "POV: [situación] / Mi pana: / Yo:"** arriba desde el fotograma 1: plantea el chiste en 1 s. Mejor que contar una historia.
3. **Situaciones con las que se identifica el jugador** (ranked, el compañero inútil, el tiro que te paran) > historias concretas de una partida.
4. Además de los clips de 30 s, sacar en cada directo **2-3 "microclips" de 10-15 s**: un solo chiste, texto meme, sin introducción, y que el final enganche con el inicio.

### ⚠️ REGLA DE MINIATURAS (30 nov, decisión de Albert)
- **Miniaturas SIN TEXTO.** Un frame épico del vídeo (GTA: persecución, robo, explosión…) + **la cara de Albert recortada de la cámara y pegada en la cabeza de un personaje, dentro de un coche, etc.** **SIN contorno blanco (no le gustó): la cara INTEGRADA en la escena** (color igualado a la luz del frame, tono cálido, bordes suaves, barbilla fundida, sombra de contacto), algo más grande que la cabeza real para que se reconozca.
- **El frame: el momento más luminoso e impactante** (atardecer, cielo, coche protagonista grande). Revelado fuerte: nitidez (unsharp), más luz, sombras levantadas, saturación ×1,45, tono cálido, bloom en el cielo y viñeta suave. Borrar avisos del HUD con cv2.inpaint.
- Cómo: `albertesonrrei/recortar_cabeza.py FOTOGRAMA_CAM salida.png x0,y0,x1,y1` (recorte AJUSTADO a la cabeza: con el fotograma entero de la cámara el modelo confunde la pared; modelo selfie_multiclass de MediaPipe con ai-edge-litert, clases pelo+cara+accesorios, se corta por debajo de la barbilla). Montaje de ejemplo: `albertesonrrei/configs/vod4/miniatura_porsche_cabeza.py`. El modelo se baja de storage.googleapis.com/mediapipe-models/... (el paquete mediapipe 1.2.3 no funciona aquí).
- Recortar el frame del juego para que no salgan el chat, la cámara, los subtítulos ni avisos del HUD ("Mapa actualizado").
- Instagram: no se puede leer el perfil sin login → pedir a Albert capturas de Estadísticas → Contenido ordenado por reproducciones.

### Análisis de TODO su contenido público (30 nov): 61 Shorts de YouTube + 98 TikToks
(Sacado con yt-dlp: `--flat-playlist -J` del canal de YouTube y de tiktok.com/@albertesonrrei. Se añadieron www.youtube.com, i.ytimg.com y www.tiktok.com al entorno. YouTube pide login para el detalle de cada vídeo, pero la lista da título y visualizaciones, y las portadas salen de i.ytimg.com/vi/ID/hq2.jpg. Instagram no es accesible sin login.)

**YouTube Shorts, top:** Diamante 32 K (RL) · "Battlefield 6 es cine" 9,8 K (texto "Pov: le das al que te ha jodido toda la partida") · perro "No quiero ir a trabajar, quiero quedarme con él" 3,6 K ("Pov: te levantas para trabajar y ves al consentido…") · "Esto es Rocket League" 2,6 K ("POV: eres malísimo pero te lo pasas de p*** madre") · "Hoy no se duerme soldado" 2,6 K ("Pov: son las 5 am y tu pana dice que ya está cansado") · perro Apolo 2,1 K · Año nuevo 2,1 K · Overwatch 2,0 K · Brócoli 2 1,7 K ("Yo a las 4 AM con mi pana subiendo de Brócoli 2") · "Gritos y ansiedad para bajar de rango" 1,6 K ("POV: intentas mantener la calma / tu pana gritando en el micro"). Los de GTA 6 de ahora: 1,1-1,3 K (su media).
**YouTube, los peores:** clips de Twitch exportados tal cual ("… | #albertesonrrei de #Twitch": 8-12), God of War 17, anuncios ("Empieza la Temporada 2" 21), "Resumen del directo" 197, viajes sin gancho (Venecia 182, Andorra mundial 22).

**TikTok, top:** boda 7,8 K · "La rutina del mejor fontanero de Andorra" 3,8 K · caricatura con ChatGPT 3,6 K · "Vaya experiencia trabajando en Andorra" 3,4 K (237 me gusta) · "Salvadita épica" (RL, 14 s) 1,6 K · "Que nos bendiga la diosa del Rocket League" 1,3 K (209 me gusta). El gaming normal en TikTok se queda en 150-650; los GTA 6 nuevos: contenedor 433, el resto 100-190.

**Conclusiones:**
1. **La fórmula ganadora de YouTube es el meme de jugador "POV + tu pana"**: los 5 mejores Shorts de gaming lo usan (Diamante, Battlefield, soldado, Esto es RL, Gritos). Texto arriba en 2 líneas, cámara visible, situación con la que se identifica cualquiera, 15 s más o menos. Da igual el juego (RL, Battlefield, Overwatch).
2. **Los clips de historia de GTA 6 se quedan en su media (~1 K)**; nunca han pasado de ahí. Hay que presentar los momentos de GTA también como POV meme corto.
3. **Su perro Apolo funciona en YouTube** (3,6 K, 2,1 K y 1,2 K) y **su vida real (fontanero en Andorra, boda) es lo mejor en TikTok** (3,4-7,8 K, 10 veces más que su gaming). En TikTok engancha la persona: "fontanero de día, streamer de noche" es su marca.
4. **Lo que nunca funciona:** clips sin editar exportados de Twitch, anuncios del canal, resúmenes, viajes sin un chiste.
5. TikTok ahora mismo es su red más floja para gaming: priorizar YouTube Shorts y probar en TikTok el contenido de vida/fontanero + Apolo.

### Albertesonrrei: primer clip editado, "Le está revisando el VAR" (17 nov)
- Fuente: VOD de Twitch (2 h 47 min). **Cómo se sacó:** solo el audio con yt-dlp → picos de energía (gritos y risas) → transcripción **solo de esos tramos** con ElevenLabs Scribe (para no gastar créditos) → descarga de los trozos .ts del 720p60 con curl (ffmpeg no pasa por el proxy). En el entorno "Reel" se permitieron gql.twitch.tv, usher.ttvnw.net y d3stzm2eumvgb4.cloudfront.net (el servidor de los VOD puede cambiar).
- Montaje (`albertesonrrei/clip_var.py`): 1080×1920 a **60 fps**; gancho arriba ("EMPATE A 3 Y QUEDAN 24 SEGUNDOS…"), cámara arriba (recorte 268×148 → ancho completo, con enfoque), partida en el centro (recorte sin chat ni turbo), **arranque en frío con el gol**, rebobinado de "20 SEGUNDOS ANTES", karaoke con su voz y censura con puntitos, zoom a la cara en la reacción, golpe en el gol, sticker "VAR REVISANDO" y audio a -14 LUFS.
- **Efecto viral de voz (pedido por Albert):** en lo malsonante, voz grave: **velocidad al 89 %** (al 85 % se entendía poco), tono a 0,66, realce de claridad a 2,5 kHz y más volumen con rubberband (grave y separado de la lentitud; al 62 % "estilo cinta" no le gustó: demasiado lento y poco grave). Vídeo al 85 % con zoom a la cara. **Se ralentiza la FRASE entera** (`efectos.frase_lenta`: corta en . ? ! o en pausas de más de 1 s, como mucho ~2 s antes y ~2,4 s después de la palabra), no solo la palabra. Los subtítulos siguen censurados con puntitos.
- **Albert normalmente dirá la frase exacta a ralentizar** (17 nov): si la indica, se usa esa; si no, la detección automática (`frase_lenta`).
- Limitación: la cámara del directo es muy pequeña y se ve algo blanda → pedirle que grabe la cámara aparte (Source Record de OBS).

## Preferencias y decisiones de Albert

- ✅ **REGLA FIJA (17 nov): TODO en español.** Los mensajes, los avisos de lo que voy haciendo, las explicaciones entre pasos y los textos de las herramientas que ve Albert: siempre en español, nunca en inglés.

- **No quiere** "un top con solo texto y fondo": quiere **acción y animación** (disparos, explosiones, cámara que se mueve, imágenes).
- Para GTA: **teorías de la comunidad e hipótesis**, con un par sobre el **Online**, y datos "locos" (la policía con IA, el mundo que se para).
- Duración: entre 15 y 25 s si es posible (aceptó ~27 s en el drift). Preguntas tipo **"¿Tú qué crees?"** intercaladas.
- Para temas técnicos: **lo más realista posible**, "como si la cámara se metiera dentro". Eligió **fotos IA de Higgsfield con la cámara hecha por código** (y no vídeo IA, más caro e impredecible).
- Prefiere **dos reels cortos** a uno largo (drift: causas + soluciones).
- **Voz:** quiere una voz "de las virales que narran muy bien". La definitiva es **Dan (ElevenLabs, de su cuenta)**; antes se probaron Juan y Orion de Higgsfield.
- Le gustó la idea del **bucle continuo** y pidió aplicarlo.
- Revisa los vídeos con atención (detectó la "aaaa" alargada en la voz): **su revisión final es imprescindible**.
- Pide los textos de publicación **por plataforma y listos para copiar**.
- **Créditos de Higgsfield:** a Albert no le preocupa gastarlos si mejora el vídeo (12 nov: "no te preocupes por los créditos"). Priorizar la calidad (vídeo IA con movimiento real), aunque informándole del gasto.
- Prefiere **productos reales** (consolas reales) antes que diseños inventados.
- Quiere que **todo lo aprendido se guarde** para ir afinando vídeo a vídeo.
- **SIEMPRE enseñarle el boceto ANTES de producir** (14 nov): escena por escena, con el texto de arriba, la voz, la animación y el sello. No generar voz, imágenes ni render hasta que diga "sí" al boceto, aunque cambie el tema o el gancho: un cambio de tema = un boceto nuevo.

---

## Reglas actuales (de más a menos importante)

1. **El primer segundo lo decide todo.** En todos los vídeos se pierde entre el 40 % y el 70 % en el arranque. Cuando un vídeo no crece, el problema casi siempre está ahí, no en el contenido.
2. ✅ **REGLA FIJA, confirmada con el Drift R2: fotograma 0 con el texto que engancha arriba y grande, movimiento real desde el primer instante y algo satisfactorio en el primer segundo.** Resultado: en YouTube se quedan el 79 % (antes 37 %) y en Instagram 1.458 reproducciones (antes 149). El titular abajo y una foto quieta parecen un anuncio (Drift R1 en YouTube: 63-69,5 % lo pasa).
3. **Afirmación concreta, no abstracta.** "5 TEORÍAS" funcionó mejor que "EL MUNDO SE PARA".
4. **Nada en el vídeo que parezca un fallo o "parte de algo"**: ni "PARTE 2" en pantalla (ahuyenta a quien no te sigue, que es más del 90 %), ni pausas o pantallas grises, ni destellos blancos en el primer fotograma.
5. **La primera pregunta, a mitad del vídeo, y que no suene a final.** En GTA Parte 1 (YouTube) hay una caída clara entre los segundos 5 y 9, justo en el primer "¿Tú qué crees?".
6. **Duración de 22 a 27 s.** Cuando el arranque funciona, la retención es buena (75 % de media en YouTube).
7. ✅ **REGLA FIJA (pedida por Albert): todos los reels en bucle continuo.** Datos que la respaldan: en YouTube la retención de GTA P1 empieza por encima del 100 % (la gente repite) y en Instagram el pico de "me gusta" del Drift R1 (50 %) está en el cierre. Cómo se hace, siempre:
   - **Imagen:** la última escena termina en el mismo plano que el fotograma 0 (mismo fondo y mismo encuadre: la cámara vuelve sola en los últimos 0,6 s). Si el gancho tiene un elemento clave (por ejemplo, el probador), el cierre lo repite en el mismo sitio.
   - **Voz:** la última frase enlaza con la primera. Ejemplo: "…el 19 vemos qué era verdad" → "El 19, el mundo se para…".
   - **Audio:** sin fundido final; *whoosh* antes del salto; duración total cuadrada al compás (140 bpm) para que la música no se descuadre.
   - **Guion:** `"bucle": true`.
   - **Comprobación:** sin silencio entre los últimos y los primeros 150 ms, y el último fotograma parecido al primero (revisado a ojo).
8. **Sellos de credibilidad** (REAL / RUMOR / TEORÍA) y datos con fuente: los guardados y republicaciones suben.
9. **Guion: máximo 3-4 datos, cada uno con su explicación** (dato → qué significa para ti); si salta de dato en dato "sin procesar", no funciona (Albert, 14 nov).
9b. **Voz**: Dan (ElevenLabs), frases cortas, sin puntos suspensivos (estiran las vocales) y revisando que ninguna vocal sostenida pase de 0,13 s. **Ritmo con el ajuste de velocidad de ElevenLabs (~1,1), nunca con atempo de más de 1,05×** (ver regla 18). Para que tenga "vidilla": estabilidad 0,28-0,35 y estilo 0,6. "PS5" se escribe "la Play cinco" en la voz.
10. **YouTube retiene mejor que Instagram** con este contenido: hay que cuidar siempre el título de YouTube.
11. **Titular siempre con margen de seguridad** (máximo ~880 px de ancho): las apps recortan los bordes y la animación lo agranda. Comprobado por código antes de exportar.
12. ✅ **REGLA FIJA: llamada a compartir con un destinatario concreto** ("pásaselo a tu jefe", "pásaselo a quien culpa al mando") en la mitad del vídeo. Funcionó dos veces: 2 compartidos en TikTok (GTA P2) y **2,4 % en Instagram** (Drift R1, el mejor dato).
13. **Nada de escenas de introducción**: el primer dato o la primera solución tiene que llegar **antes del segundo 3**. En el Drift R1, la escena "Entramos dentro" (2,2-4,9 s) coincidió con la caída fuerte del 100 % al ~38 %.
14. **El contenido útil o práctico ("cómo arreglar…", "qué hacer si…") + "guárdalo para cuando te pase" dispara los guardados** (Drift R2: 12 guardados, 1,0 %). Alternar vídeos de curiosidad con vídeos útiles.
14b. **YouTube es la plataforma principal** (la mejor en vistas, duración media y suscriptores): título siempre cuidado y es donde primero miramos las métricas.
15. **Cada vídeo con un primer plano propio**, distinto de los anteriores, y **sin "Parte X" en el título de YouTube** (la Parte 2 en YouTube: 8 vistas).
16. **TikTok necesita calentar la cuenta** y publicar en hora punta: de madrugada y con la cuenta nueva solo llegó a 6 personas.
17. **La hora de subida importa poco en Instagram y YouTube, pero mucho en TikTok** (03:47 → 6 vistas; 21:12 → 92) comparada con el gancho. Franja de referencia: 20:00-22:00 (España), y también funciona a mediodía.

18. ✅ **REGLA FIJA: control de calidad de imagen ANTES de entregar, y "versión final" clara antes de publicar** (13 nov: Albert subió "Adiós, GTA 5" con grano y clips ralentizados, y la versión corregida llegó tarde).
   - **Yo, antes de entregar:** amplío al 200 % un trozo de un fotograma de **cada escena** y lo comparo con el clip o la foto original. Si se ve peor (grano, borroso, efecto fantasma, bloques), lo corrijo antes de enviarlo. En vídeos con imagen real: `"grano": false`, cada clip con la duración de su escena (máximo ~1,2× más lento), enfoque suave y crf 18. Además: brillo de cada escena ≥ 60, titulares ≤ ~900 px, voz sincronizada y bucle sin silencio.
   - **Ampliación (14 nov, reel de Kick):** `"grano": false` **SIEMPRE**, también en vídeos dibujados por código (Albert lo nota como "filtro" en cualquier vídeo). Nada de imágenes pequeñas estiradas dentro de la escena (por ejemplo, la pantalla del monitor).
   - **Voz de Dan:** **nunca acelerarla más de 1,05×** con atempo (al 1,15× suena robótica: Albert lo notó en el reel de Kick). Si el vídeo se alarga, se **acortan las frases** o se usa el ajuste de velocidad de ElevenLabs al generar. **Antes de montar, Albert escucha las voces** y da el visto bueno.
   - **Al enviar:** lo marco como **"✅ VERSIÓN FINAL, lista para publicar"**. Cualquier otra entrega es un borrador.
   - **Albert:** antes de subirlo, lo ve una vez **en el móvil, a pantalla completa**. Si nota algo raro, me lo dice **antes** de publicar.
   - **Si ya está publicado y se encuentra un fallo menor:** **no borrar ni volver a subir** (se pierden vistas y las plataformas penalizan el contenido repetido). La corrección se aplica al vídeo siguiente. Solo se reemplaza si el fallo es grave (texto cortado, imagen en blanco, audio roto) **y** lleva menos de 30 min con menos de 50 vistas.

19. ✅ **REGLA FIJA (confirmada 3 veces: GTA P2, Drift R1, Adiós GTA 5): el cierre no debe "sonar a final" ni alargarse** (gráficas de retención de YouTube, 14 nov). En GTA P2 y en el Drift R1 hay una **caída brusca en los últimos 3-4 s** (P2: del ~60 % al ~20 %; R1: del ~33 % al ~12 %), justo cuando entra la escena de cierre con la llamada a la acción. GTA P1, que no tiene ese cierre largo, termina con ~50 %. **Escena final de 3,5 s como máximo**, con la llamada a compartir antes (a mitad del vídeo, regla 12) y el salto al bucle rápido. *(El de Kick ya salió con un cierre de 5,2 s: vigilar su gráfica para confirmarlo).*
20. **YouTube a veces "despierta" tarde un vídeo:** GTA P2 tenía 8 vistas a las 22 h y al día y medio saltó a ~1 K. **Nunca juzgar ni borrar un vídeo de YouTube antes de los 3 días.**


21. ✅ **REGLA FIJA (confirmada 3 veces en YouTube): fondos de clips realistas con movimiento** (vídeo IA tipo cine), no animación tipo dibujo. Se quedan: "Adiós, GTA 5" 69,8 %, "Horas antes" 67,4 %, "4 teorías Online" 74,1 % frente al 59,9 % de Kick (animado). En Instagram también dan la mejor omisión (33,1 % y 30,5 %).
22. **Lo que se comparte es lo útil o el pique, no las teorías.** Kick (útil + amigo que pide juegos): 2,7 %; "Horas antes" (pique entre países): 4,1 %; "4 teorías Online": 0 %. Las teorías enganchan (buen gancho) pero nadie se las manda a nadie: a un vídeo de teorías hay que darle un motivo para compartir (un pique o algo que el amigo NECESITE saber).
---

## Método para afinar el tiro

1. **Cambiar 1 o 2 cosas por vídeo, no todo a la vez.** Así sabemos qué mejoró. Cada vídeo apunta en "Qué probamos" lo que cambia respecto al anterior.
2. **Medir siempre en los mismos momentos:** a las **24 h** (arranque) y a los **3 días** (recorrido completo).
3. **Métricas que miramos, por orden:**
   - **Omisión** (Instagram) / **% que se queda** (YouTube): mide si el gancho funciona. Objetivo: **< 35 % de omisión / > 60 % se quedan**.
   - **Tiempo medio y retención:** si el contenido engancha. Objetivo: **> 60 % del vídeo**.
   - **Compartidos y guardados:** lo que más empuja a no seguidores. Objetivo: **> 1 %**.
   - **Seguidores nuevos:** si la cuenta crece.
4. **Comparar por plataforma**, porque cada una reacciona distinto (YouTube retiene mejor que Instagram).
5. **Cuando algo funcione dos veces seguidas, pasa a ser una regla.** Cuando falle dos veces, se descarta.

## Tabla comparativa (24 h)

| Vídeo | Plataforma | Vistas | Omisión / saltan | Tiempo medio | Compart. | Guard. | Seguid. | Qué probamos |
|---|---|---|---|---|---|---|---|---|
| GTA P1 | Instagram | 1.585 | 39,5 % | 13 s (52 %) | 0 % | 0,6 % | 0 | Primer vídeo: explosión de entrada y lista de 5 teorías |
| GTA P1 | YouTube | 1,2 K | 50,5 % | 18 s (75 %) | — | — | — | Igual |
| GTA P1 | TikTok | **6** | (muestra pequeña) | 8,9 s (36 %) · 20 % completo | 1 | 1 | 0 | Publicado a las **03:47**; cuenta nueva |
| GTA P2 | Instagram | 148 | 47,6 % | 7 s (29 %) | 0 % | 1,6 % | 0 | Titular abstracto, "PARTE 2" en pantalla y pausa gris |
| GTA P2 | TikTok | 92 | (cae en 1-2 s) | 5,9 s (24 %) · 3 % completo | **2 (2,2 %)** | 2 | **1** | Publicado a las **21:12**; llamada a compartir ("pásaselo a tu jefe") |
| GTA P2 | YouTube | **8** (22 h) | (4 personas) | sin datos | — | — | — | YouTube casi no lo enseñó en el feed de Shorts |
| Drift R1 | YouTube | **1.051** (33 h) | 63 % (antes 69,5 %) | **16 s (59 %)** | — | — | **+1 suscriptor** | Fotos realistas y zoom lento; texto que engancha abajo; publicado a las 13:00 |
| Drift R1 | Instagram | 149 | 41,9 % | 9 s (33 %) | **2,4 %** ✅ | 0,8 % | **1** | Igual; llamada "pásaselo a quien culpa al mando" |
| Drift R1 | TikTok | 92 | (se van en 2 s) | 5,7 s (21 %) · 2 % completo | 1 | 0 | 0 | Igual |
| **Drift R2** | **YouTube** | (sin dato) | **21,1 % saltan** 🏆 (R1: 63 %) | **20 s (73 %)** 🏆 | — | — | — | Titular arriba, probador con movimiento desde el fotograma 0, "ARREGLADO" en el s 0,9, sin introducción |
| **Drift R2** | **Instagram** | **1.458** 🏆 (R1: 149) | 39,8 % | 12 s (44 %) | 0,2 % | **1,0 % (12)** ✅ | 0 | Igual |
| Drift R2 | TikTok | 85 | (se van en 1 s) | 6 s (22 %) · 4,6 % completo | 1 | 0 | 0 | Igual |
| **Adiós GTA 5** (17 h) | **YouTube** | **2.081** | **30,2 % saltan** (2.º mejor) | (retención pendiente) | — | — | **+3** 🏆 | Vídeo IA con movimiento real, música nostálgica, titular arriba; versión con grano. 49 likes, 4 comentarios. **46 % del tiempo de visualización, en TELEVISIÓN** |
| Adiós GTA 5 (17 h) | Instagram | 133 (114 personas) | 44,3 % | 11 s (41 %) | **0 %** | **0 %** | 0 | Igual. Instagram dejó de enseñarlo a la 1.ª hora (curva plana) |
| Adiós GTA 5 (17 h) | TikTok | 90 | (se van en 1 s) | 40,5 s de media (repeticiones de pocos) · 5,6 % completo | 1 | 1 | 0 | Igual |
| **Kick** (29 h) | **Instagram** | **730** (600 personas) 🥈 | 43,7 % | 10 s (37 %) | **2,7 %** 🏆 récord | **0 %** | **1** | Contenido útil con fecha + "pásaselo a ese amigo que siempre te pide juegos". 15 likes, **2 republicaciones** (0,3 %). Siguió creciendo durante el día |
| Kick (29 h) | YouTube | 1.322 | 40,1 % saltan | (retención pendiente) | — | — | +1 | Animación por código (dibujos). Se estancó a las ~3 h |
| Kick (29 h) | TikTok | 89 | (76 % sigue en el s 1) | 5,8 s (21 %) · 4,3 % completo | 1 | 1 | 0 | Igual: techo de ~90 en TikTok |
| **Horas antes** (26 h) | **YouTube** | 1,2 K interesadas (~2,3 K en 48 h, 2.ª ola) | **32,6 % saltan** (Kick: 40,1 %) | (retención pendiente) | — | — | — | Clips de acción IA realistas + relojes. El 95 % del tráfico, del feed de Shorts |
| **Horas antes** (26 h) | **Instagram** | 156 (121 personas) | **33,1 %** 🏆 (1.ª vez por debajo del 35 %) | 12 s (43 %) | **4,1 %** 🏆 récord | 0,8 % | 0 | Pique "¿quién de los dos lo juega antes?". **Todas las tasas "Superior"**, pero Instagram casi no lo repartió (curva plana). Pico de likes en el truco de Xbox |
| Horas antes (26 h) | TikTok | 81 | (cae en el s 1) | 7,7 s (27 %) · **8 % completo** (el mejor de TikTok) | 0 | 0 | 0 | Igual: techo de ~90 |
| **4 teorías Online** (23 h) | YouTube | **30** (casi sin repartir) | **25,9 % saltan** 🏆 (74,1 % se quedan) | (retención pendiente) | — | — | 0 | Clips IA de "ambiente online", 36 s, sellos TEORÍA #N, conectores. YouTube lo enseñó a muy poca gente: esperar a los 3 días (regla 20) |
| 4 teorías Online (23 h) | Instagram | 147 (131 personas) | **30,5 %** 🏆 (la mejor omisión) | 12 s (33 %) | **0 %** | **0 %** | 0 | Pico de likes a los 3 s (el gancho). Nadie lo compartió ni lo guardó |
| 4 teorías Online (23 h) | TikTok | 81 | (cae en el s 2) | 7,8 s (21 %) · 5,3 % completo | 1 | 0 | 0 | Igual: techo de ~90 |

### Retención de YouTube (gráfica completa)

| Vídeo | Días | Vistas | Duración media | Arranque | Dónde se cae |
|---|---|---|---|---|---|
| GTA P1 | 4 | 1,5 K | **0:20 (83,9 %)** 🏆 | ~125 % (la gente repite) | Bajada suave; pequeña caída a los 6-7 s (1.ª pregunta); termina con ~50 % |
| GTA P2 | 3 | ~1 K (despertó al día y medio) | 0:17 (71,8 %) | ~115 % | Caída a los 3-6 s y **caída brusca en el cierre** (s 21 → ~20 %) |
| Drift R1 | 3 | ~1 K | 0:16 (57,2 %) | ~110 % | Caída a los 4 s (la escena de introducción, regla 13) y **caída brusca en el cierre** (s 23 → ~12 %) |
| Drift R2 | 42 h | 127 | 0:18 (66,0 %) | ~115 % | Bajada por escalones (muestra pequeña); termina con ~30 % |
| Adiós GTA 5 | 2 | 3,2 K (segunda ola de visitas) | **0:21 (76,7 %)** | ~120 % | Bajada suave, escalón a los ~20 s (escena "¿Y después?") y **caída en picado en los últimos 3 s** (→ ~12 %) |

**Conclusiones:**
- **Todos empiezan por encima del 100 %**: el bucle funciona (regla 7 confirmada).
- **Los de GTA retienen más que los del drift** en YouTube (84 % y 72 % frente a 57 % y 66 %).
- **El cierre largo con llamada a la acción hace que se vayan** (regla 19).

## Registro de vídeos

### GTA 6 Parte 1: "5 teorías que los fans juran que son reales" (24,9 s)
**Instagram** (16 h): 1.585 reproducciones · 1.211 espectadores · tiempo medio 13 s (52 %) · **omisión 39,5 %** · me gusta 3,5 % · guardados 0,6 % · compartidos 0 · comentarios 0,2 % · 0 seguidores · 94 % desde la pestaña Reels.
- Picos de "me gusta": segundos 0-3 (arranque), segundo 10 (teoría 2, "Uno mata al otro") y el final.
- Fallo detectado: el primer fotograma salía blanco por el destello de la explosión.

**TikTok** (publicado el 10 nov a las 03:47): **6 visualizaciones** · tiempo medio 8,9 s (36 %) · 20 % lo vio completo · 1 me gusta, 1 comentario, 1 compartido, 1 guardado · 0 seguidores.
- Muestra demasiado pequeña para juzgar el vídeo. El problema es de **distribución**: publicado de madrugada y cuenta de TikTok nueva, con difusión limitada al principio.
- Acciones: comprobar que la cuenta sea pública y que no aparezca "No apto para Para ti"; subir desde la app a las 20:00-22:00; calentar la cuenta usando TikTok a diario unos días.

**YouTube** (39 h): 1,2 K visualizaciones (casi todas en las primeras 6 h, después se estancó) · **se quedaron 49,5 % / saltaron 50,5 %** · duración media **18 s (75,1 %)** · ~38 % llega al final · la retención empieza por encima del 100 % (repeticiones).
- Caída fuerte entre los segundos 5 y 9: el final de la teoría 1 y la pregunta "¿Tú qué crees?".

### GTA 6 Parte 2: "El mundo se para" (24,4 s)
**Instagram** (~10 h): 148 reproducciones · 124 espectadores · tiempo medio 7 s (29 %) · **omisión 47,6 %** · me gusta 4,8 % · guardados 1,6 % · republicaciones 0,8 % · compartidos 0 · comentarios 0 · 0 seguidores.
- El contenido gustó más (me gusta y guardados por encima de la Parte 1), pero el arranque falló. Causas probables: "PARTE 2" en pantalla, la pausa gris en el segundo 1,2 y un titular abstracto.
**TikTok** (publicado el 10 nov a las 21:12): 92 visualizaciones · tiempo medio 5,9 s (24 %) · 3 % lo vio completo · 4 me gusta · 0 comentarios · **2 compartidos** · 2 guardados · **1 seguidor nuevo**.
- **15 veces más vistas que la Parte 1 en TikTok** (92 frente a 6) solo por publicar a las 21:12 en vez de a las 03:47: en TikTok la hora sí importa mucho.
- El arranque falla igual que en Instagram (la mayoría se va en 1-2 s), pero aparecen los **primeros compartidos (2) y el primer seguidor**: la llamada "pásaselo a tu jefe" funciona con quien se queda.
- **Fallo detectado:** en el fotograma 0 el titular salía cortado por los lados ("L MUNDO SE PAR"). Corregido en el motor: margen de seguridad de 110 px por lado.

**YouTube** (22 h): **8 visualizaciones** · 4 "interesadas" · fuentes: exploración 3, página del canal 2, notificaciones 2, externas 1 · retención todavía sin datos.
- YouTube prácticamente **no lo enseñó en el feed de Shorts**. Las pocas vistas vienen del canal y de las notificaciones. El canal no está penalizado: el drift sacó 542 vistas en 6 h.
- Hipótesis, sin confirmar: el arranque es casi igual que el de la Parte 1 (la misma ciudad con el helicóptero), y el título lleva "(Parte 2)". Para la próxima: **cada vídeo con su propio primer plano** y sin "Parte X" en el título.

**Conclusión de la Parte 2:** falló en las 3 plataformas por el arranque (Instagram 47,6 % de omisión, TikTok cae en 1-2 s, YouTube casi no lo distribuyó). Lo que sí funcionó con quien se quedó: más me gusta y guardados, y los primeros compartidos.

- Se hizo una versión independiente (`salida/parte2_prueba/`) para subirla como Reel de prueba. **Pendiente: sus métricas.**

### Drift Reel 1: "¿Por qué tu mando hace drift?" (27,0 s, fotos realistas)
Publicado a las 13:00.
**YouTube** (~6 h): 542 visualizaciones **y subiendo a escalones** (YouTube le sigue dando empujones) · 172 visualizaciones interesadas · **se quedaron 30,5 % / saltaron 69,5 %** · retención todavía sin datos.
- Lectura: arranque con una foto quieta y oscura, el texto que engancha abajo y un zoom lento. Parece un anuncio. Aun así crece, porque quien se queda lo ve.

**YouTube** (33 h): **1.051 visualizaciones** (subió a escalones hasta ~10 h y luego se estabilizó) · **+1 suscriptor** · duración media **16 s (59 %)** · se quedaron 37 % / saltaron 63 % · gráfica de retención todavía sin datos.

**Instagram** (~34 h): 149 reproducciones · 122 espectadores · tiempo medio 9 s (33 %) · **1 seguidor nuevo** · omisión 41,9 % · **compartidos 2,4 % (el mejor dato hasta ahora)** · me gusta 3,2 % · guardados 0,8 % · **comentarios 0,8 % (el mejor)** · 87 % desde la pestaña Reels.
- Retención: **cae del 100 % a ~38 % en los primeros ~4 s** y después baja suave hasta ~8 % al final. La caída fuerte abarca el gancho (0-2,2 s) **y la escena de "Entramos dentro"** (2,2-4,9 s), que no da ningún dato: es una introducción.
- Picos de me gusta: el segundo 0, ~11 s (causa 2, polvo) y **el final (50 %)**, con el cierre y el bucle.

**TikTok** (~34 h): 92 visualizaciones (todas en las primeras ~6 h) · tiempo medio 5,7 s (21 %) · 2 % completo · 0 me gusta · 1 compartido · 0 seguidores · la mayoría se va a los 2 s.
- TikTok sigue con muy poca difusión en general (92 vistas, igual que la Parte 2): **la cuenta todavía necesita calentarse**.

**Conclusiones del Reel 1 del drift:**
1. **YouTube vuelve a ser la mejor plataforma**: 1 K vistas, 59 % de duración media y el primer suscriptor.
2. **La llamada a compartir con destinatario funciona por segunda vez** (2,4 % de compartidos en Instagram) → **pasa a regla fija**.
3. **Las escenas de introducción cuestan espectadores**: "Entramos dentro" retrasó el primer dato hasta el segundo 4,9, y ahí se fue gran parte del público. El Reel 2 ya va directo a la solución 1 (segundo 2,5).

### Drift Reel 2: "Cómo arreglar el drift" (27,4 s)
Publicado el 12 nov a las 22:26. **Qué probamos** (todo lo aprendido hasta ahora, en un solo vídeo):
- **Titular arriba y grande** ("ARREGLA EL DRIFT"), no abajo.
- **Movimiento desde el fotograma 0**: probador grande con el punto rojo ya desviado.
- **Lo satisfactorio en el segundo 0,9**: el punto vuelve al centro en verde, "ARREGLADO".
- **Primera pregunta a mitad del vídeo** (solución 4, "¿LO SABÍAS?"); la solución 1 va sin sticker.
- **Llamada a compartir con destinatario**: "PÁSASELO A TU AMIGO CON DRIFT" (solución 3).
- **Primer plano propio** (manos jugando), distinto del Reel 1; titulares con margen de seguridad.
- **Bucle**: el final vuelve al probador en drift en el mismo sitio que en el fotograma 0.
- **Publicar a las 20:00-22:00** (sobre todo por TikTok).

**Resultados del Drift R2 (~25 h):**
- **YouTube:** **79 % se quedaron / 21,1 % saltaron** (R1: 37 / 63). Duración media **20 s de 27,4 (73 %)**. **El mejor gancho hasta ahora, con diferencia.**
- **Instagram:** **1.458 reproducciones** (R1: 149, casi 10 veces más) · 1.227 espectadores · tiempo medio 12 s (44 %) · omisión 39,8 % · **12 guardados (1,0 %, "superior")** · me gusta 1,5 % · compartidos 0,2 % · comentarios 0 · 0 seguidores. Retención: tras el arranque se queda **~65 % a los 3 s** (R1: ~38 % a los 4 s) y baja suave hasta ~10 %. Picos de me gusta: el arranque, el s 2 ("ARREGLADO"), ~16-20 s (garantía y Hall) y el final.
- **TikTok:** 85 visualizaciones · 6 s (22 %) · 4,6 % completo · 1 me gusta · 1 compartido. Pico de me gusta en el s 10 (zona muerta). Sigue con poca difusión: es la cuenta.
- **Conclusiones:**
  1. **El gancho nuevo funciona** (titular arriba + movimiento real desde el fotograma 0 + algo satisfactorio en el primer segundo + sin introducción) → **pasa a regla fija**.
  2. **El contenido práctico ("cómo arreglarlo") se guarda**: 12 guardados con la llamada "guárdalo para cuando te pase".
  3. **Comentarios = 0** con "¿LO SABÍAS?" y "¿Cuál vas a probar?": las preguntas abiertas o de sí/no no bastan. Probar preguntas más personales y fáciles ("¿qué mando tienes?", "¿cuántas horas…?").

### "Adiós, GTA 5" (27 s, nostalgia)
Se publica el **13 nov a las 20:00-22:00** (Albert adelanta la fecha para hacer un vídeo al día). **Qué probamos:**
- **Vídeo IA con movimiento real** en todas las escenas (Kling 3.0, clips de 3 s a partir de fotos generadas antes), en lugar de fotos fijas. Petición de Albert: "le falta más movimiento".
- **Titular arriba en todas las escenas** (no solo en el gancho), con velo oscuro superior.
- **Música nostálgica original** (80 bpm), en vez del trap.
- **Voz de Dan más pausada** (estabilidad 0,55, estilo 0,35, atempo 1,04).
- **Bucle perfecto**: el cierre reproduce el clip del gancho al revés.
- Encuesta "¿SEGUIRÁS JUGANDO?" a mitad-final, compartir "PÁSASELO A QUIEN JUGÓ DESDE 2013" a mitad.
- Coste: 6 fotos (1,5 créditos) + 6 clips de Kling (27 créditos; uno no se usó: el de consolas inventadas). Saldo restante ~33 créditos.

**Resultados (17 h) y lecciones:**
- **YouTube: el movimiento real funciona.** El 69,8 % se queda (GTA P1: 49,5 %; Drift R1: 37 %), y es el que más suscriptores ha dado (+3) y más comentarios (4: la pregunta "¿cuántas horas le echaste?" hace hablar). Confirma la regla 2 con otro tema.
- **Instagram: la nostalgia no se guarda ni se comparte** (0 % y 0 %), e Instagram corta la distribución en la 1.ª hora. El Drift R2, que era útil, llegó a 1.458. **En Instagram manda el contenido útil o el que se manda a un amigo con un motivo práctico** (regla 14). "Pásaselo a quien jugó desde 2013" es demasiado vago.
- **El 46 % del tiempo de YouTube es en TELEVISIÓN.** Hay que escribir textos grandes y legibles (ya lo hacemos) y cuidar la imagen nítida, porque en una pantalla grande el grano se nota mucho más.
- **TikTok sigue estancado en ~90** con cualquier vídeo: es la cuenta, no el contenido. Toca calentar la cuenta (ver consejos).

### "¡Corre! GTA 6 gratis" (sorteo de Kick, 27 s)
Para el **14 nov a las 20:00-22:00**. Gancho de Albert: "Corre, GTA 6 está gratis, pero solo para unos pocos". Al principio iba sobre el streaming que resucita con GTA 6; Albert lo cambió a **solo el sorteo**, porque se puede explicar bien.

**Proceso (lo que salió mal y cómo se corrigió):**
- La 1.ª versión se produjo **sin enseñar el boceto**. Además llevaba **grano** y la voz **acelerada al 1,15×**, que sonaba robótica. Albert lo notó todo, y de ahí salen las reglas nuevas de la regla 18 y de las preferencias.
- Rehecho así: voces primero (Albert las escucha), boceto, montaje y revisión ampliada.
- **Voz con "vidilla":** estabilidad 0,28-0,35, estilo 0,6 y velocidad de ElevenLabs 1,1 (no atempo). De 3 tomas por frase, la más limpia.
- **"PS5" suena raro con Dan:** se escribe "la Play cinco" en la voz; en pantalla sigue "PS5". "¡Corre!" con exclamaciones sonaba raro: mejor "Corre," sin exclamación.

**Qué probamos:**
- **Contenido útil con caducidad**: cómo participar (3 h de directos → 1 caja al día, hasta el 7 dic). Esperamos guardados y compartidos.
- **Gancho de promesa y urgencia**, con una caja que se abre en el segundo 0,35 (momento satisfactorio).
- **Contraste de precio** (frase de Albert): "Imagínate tener GTA 6 gratis mientras todo el mundo paga 100 dólares". Etiqueta "99,99 $" tachada con un sello de GRATIS.
- **Cierre de Albert:** "Por intentarlo no pierdes nada. Pásaselo a ese amigo que siempre te pide juegos". Compartir dirigido a un tipo de amigo muy concreto.
- **Honestidad:** "sortea", "puede tocarte o no" y "ojo con la PS5".
- **Todo animado por código, 0 créditos**: caja de premio, precio tachado, lluvia de copias, contador hasta 10.000, anillo de 3 h y tarjetas Xbox/PS5.
- **Subtítulos en zona segura:** y = 1390 (antes 1500, tapados por la descripción de Instagram y TikTok), ancho máximo 840 px (lejos de los botones de la derecha) y `subtitulos_continuos` (no se apagan entre frases). Albert dijo que antes "no se veían en algunas partes".

**Control de calidad:**
- Sin grano y escalado LANCZOS (`"nitido": true`). La pantalla del monitor se recorta a resolución completa.
- Brillo entre 63 y 87.
- Voz con correlación de 0,71 a 0,97: en la escena del contador, el trap tapaba la voz, así que el ducking subió de 0,6 a 0,75 (`duck_voz`).
- Bucle sin salto.

**Resultados de Kick (29 h) y lecciones:**
- **Instagram: récord de compartidos (2,7 %)** con el destinatario concreto y con gracia ("ese amigo que siempre te pide juegos"). Instagram lo repartió 5 veces más que "Adiós, GTA 5" (730 frente a 133). **Regla 12 confirmada por tercera vez**: el destinatario concreto es lo que más mueve Instagram.
- **0 guardados:** un sorteo con fecha se **comparte**, no se guarda. Los guardados salen de lo útil y atemporal ("cómo arreglar el drift"). Para buscar guardados: trucos que sirvan siempre.
- **YouTube: se quedan el 59,9 %**, menos que "Adiós, GTA 5" (69,8 %) y el Drift R2 (79 %). **Hipótesis:** en YouTube engancha más la imagen realista con movimiento que la animación tipo dibujo. Lo comprobamos con "Horas antes que tú" (clips de acción IA).
- **TikTok: 89 visitas otra vez.** Es la cuenta, no el vídeo (todos rondan los 90).

### "Horas antes que tú" (GTA 6, 28,7 s, clips de acción IA)

**Resultados (26 h):**
- **YouTube: se queda el 67,4 %** (Kick, animado: 59,9 %). **Segundo dato a favor de la hipótesis**: en YouTube, la imagen realista con movimiento engancha más que la animación tipo dibujo. Si se repite una vez más, pasa a regla.
- **Instagram: la mejor calidad de la cuenta** (omisión del 33,1 %, compartidos 4,1 %, likes 4,1 %, guardados 0,8 %, republicaciones 0,8 %, todo "Superior"), pero **solo 156 reproducciones**: Instagram no lo empujó. Esperar a los 3 días (regla 20); si sigue igual, el problema es de distribución, no del vídeo.
- **El pique entre países funciona:** 4,1 % de compartidos, récord. **Regla 12 confirmada por cuarta vez.**
- **El truco de Xbox fue el pico de likes**: a la gente le gustan los trucos concretos, paso a paso.
- TikTok: 81 (cuenta sin calentar), aunque con el mejor % de vídeo completo (8 %).
Hecho el 14 nov. **Proceso:**
- Albert quería **clips del tráiler** de fondo → **NO** (copyright de Rockstar: Content ID + 3 avisos = canal borrado). Alternativa aceptada: **clips de acción IA originales** (persecución de noche, atraco con pasamontañas, persecución desde helicóptero, amanecer en la playa). Le encantaron. Sin personajes ni planos del tráiler.
- **El guion v1 "saltaba de un dato a otro sin procesar el anterior"** → regla nueva: **máximo 3-4 datos por vídeo, cada dato con su explicación** (dato + qué significa para ti) y la voz a ritmo natural.
- **Voz entrecortada al principio** → el silenceremove se comía el arranque. Ahora: umbral -55 dB, 0,08 s y `adelay=40`. Estabilidad 0,45-0,5, estilo 0,45, velocidad 1,0 (más fluida que con 0,3).
- A Albert le interesan **cosas que la gente NO sabe** (descartó lo del disco, los spoilers y los golpes por demasiado conocidos o poco útiles).
- **Horas por país hispanohablante:** el juego sale a las 00:00 locales en cada país. Lo potente es enseñar qué hora es en cada país cuando Nueva Zelanda ya juega (España 12:00, Argentina 08:00, Colombia 06:00, México 05:00).
- La duración subió a 35 s → Albert eligió recortar a ~28 s (fuera el modo juego, que pasa a la descripción y al comentario fijado).

**Qué probamos:**
- Fondos de **acción** con movimiento real y **capas animadas útiles** encima: relojes, tabla de países, menú de Xbox paso a paso, comparativa 30/60 FPS.
- Público **hispanohablante** (no solo España).
- **Compartir con pique (idea de Albert):** justo después de la tabla de horas, sticker de 2 líneas "¿QUIÉN DE LOS DOS LO JUEGA ANTES? / PÁSASELO A TU AMIGO DE OTRO PAÍS". En el comentario fijado: "¿En qué país lo vas a jugar tú?". (Descartado: presumir de que España juega 7 h antes que México, por si molesta a Latinoamérica.) Encuesta "¿TE VALEN 30 FPS?" para generar debate.
- Cierre de 2,4 s (regla 19).

**Control de calidad:**
- Brillo de 63 a 70, tras subir la gamma en las escenas de noche.
- Voz con correlación de 0,86 a 0,97. La música tapaba la pregunta final (0,25): nuevo `musica_baja` en el cierre y `volumen_musica` 0,45.
- Bucle sin salto y sin grano.
- **Créditos:** ~82 (9 imágenes y 8 clips; 2 clips del intento anterior no se usaron). Quedan ~119.

### "4 teorías de GTA 6 Online" (36,4 s, clips IA de ambiente online)
**Resultados (23 h):** el mejor gancho de la cuenta (Instagram: omisión del 30,5 %; YouTube: 74,1 % se quedan), pero **0 compartidos y 0 guardados** y muy poco alcance (YouTube 30, Instagram 147). Con 36 s, el tiempo medio en Instagram baja al 33 %.

Hecho el 16 nov. Idea de Albert. **Proceso:**
- Albert pasó un **vídeo de gameplay oficial de GTA 6** (con la etiqueta RP/ESRB y carteles de Leonida) para usarlo de fondo → **NO**: es material de Rockstar y además no se puede recrear su aspecto con IA. Alternativa: escenas originales con **"ambiente online"**: quedada de coches de noche, una crew con la misma ropa, amigos jugando con cascos, motos de cross y salida de una carrera callejera. Le encantaron.
- **"Les falta algo entre dato y dato"** → conectores en la voz + **sello "TEORÍA #N" que golpea la pantalla** con sonido de impacto (`sello_teoria`).
- **La voz cambiaba de tono en los conectores** ("La dos:", "Y la más loca:") → **regla nueva:** conectores **dentro de la frase**, sin dos puntos ("La segunda teoría dice que…"), y generar cada frase con `previous_text` y `next_text` de ElevenLabs (las frases de alrededor) para que la entonación sea continua. Estabilidad 0,55-0,6, estilo 0,4.
- Albert quitó la teoría del rol y pidió **desarrollar más la 1 y la 2** (dato + qué significa: "como Warzone", "todos empezaríamos de cero"). Quedó en **36,4 s**: Albert decidió "jugárnosla" con la duración larga.

**Qué probamos:**
- **Vídeo largo (36 s) pero con cada dato bien explicado.** Comparar su retención con la de los de ~27 s.
- **Tercera prueba de clips realistas en YouTube**: si el % que se queda supera el 65 %, pasa a regla.
- Compartir "PÁSASELO A TU COMPAÑERO DE GTA ONLINE" a mitad del vídeo (teoría 2) y encuesta "¿LO PAGARÍAS APARTE?".
- Cierre de 2,4 s.

**Control de calidad:**
- Brillo de 59 a 85 (la escena de la crew queda en 59, se ve bien).
- Voz con correlación de 0,81 a 1,0.
- Bucle sin salto y sin grano.
- **Créditos:** ~39.

---

## Referencias rápidas
- Instagram: máximo 5 hashtags; la palabra clave en la primera frase del texto.
- YouTube: título de 5-10 palabras con la palabra clave delante; 3 hashtags.
- TikTok: la primera frase hace de título; 4-5 hashtags.
- Kit de textos de cada vídeo: `PUBLICAR.md`.

---

## Cómo se produce un vídeo (receta técnica)

**Archivos del motor**
- `reel.py`: motor principal. Ilustraciones neón originales, efectos (disparos, explosiones, dinero, pausa, retícula, lluvia, rayos…), subtítulos karaoke, música y efectos de sonido generados, stickers de pregunta y de compartir, y bucle.
- `drift.py`: animaciones técnicas dibujadas (mando genérico, despiece, potenciómetro, efecto Hall).
- `drift2.py`: **cámara sobre fotos realistas** (zoom que atraviesa de una foto a la siguiente) y capas (marcas con etiqueta, partículas, carbono, lectura, probador de joystick, spray, garantía, campo magnético, flechas, velo superior).
- `logo.py`: identidad visual de GNews (carpeta `marca/`).
- Cada vídeo tiene su guion JSON: `guion.json` (GTA P1), `guion_parte2.json`, `guion_parte2_prueba.json`, `guion_drift.json` (versión dibujada, descartada), `guion_drift_causas.json` y `guion_drift_soluciones.json`.

**Renderizar**
```
python3 reel.py   --guion guion_X.json --salida salida/X [--preview 2]
python3 drift2.py --guion guion_X.json --salida salida/X      # vídeos con fotos
```

**Opciones útiles del guion:** `"bucle": true`, `"transicion": "zoom"` (sin glitch ni destello), `"sfx": "suave"` (sin disparos), `"serie"` (etiqueta fija: **no usar**, ahuyenta), y por escena `"y_titular"` (titular arriba), `"pregunta"`, `"compartir"`, `"etiqueta"`, `"audio_voz"` y `"fx"`.

**Voz (ElevenLabs, voz Dan)**
- Voz `9F4C8ztpNUmXkdDDbz3J` ("Dan – Upbeat, Dynamic and Friendly", español nativo), modelo `eleven_multilingual_v2`, `language_code: es`, estabilidad 0,36-0,5, similitud 0,8, estilo 0,45-0,6 y realce del hablante activado.
- La API key está guardada **como secreto del entorno cloud "Reel"** (el proxy la inyecta). En curl se usa `-H "xi-api-key: proxy-injected"`. **Nunca** en el código, en el chat ni en el repositorio. Ojo: la key empieza por `sk_`; el ID de 64 caracteres no sirve.
- Texto: frases cortas, **sin puntos suspensivos**, números escritos en letra para la voz ("GTA seis") y en cifra en los subtítulos.
- Procesado: recortar silencios → `atempo` 1,08-1,15 → paso alto 70 Hz + compresor → `loudnorm` -16 LUFS.
- **Control de calidad:** medir la vocal sostenida más larga (debe ser < 0,13 s). Si una frase falla, generar 2-3 tomas y quedarse con la más limpia.
- Duración de cada escena = voz + 0,15-0,2 s (gancho + 0,12 s); mínimo 2,8-3 s si lleva sticker. **Total cuadrado al compás** (140 bpm) para que el bucle no se descuadre.

**Vídeo IA (Higgsfield + Kling 3.0)**
- Kling 3.0 `std`, 3 s, sin sonido: **4,5 créditos por clip** (5 s: ~7,5). Salida de 716×1280 a 24 fps (73 fotogramas).
- Método: primero la foto (0,25 créditos), se revisa, y se anima con `medias: [{role: "start_image", value: <job_id de la foto>}]` y un prompt de movimiento suave.
- En el motor: efecto `"clip"` de `drift2.py` (extrae los fotogramas a `salida/_fotogramas/`, los estira a lo que dure la escena con fundido entre fotogramas y añade zoom). `"reverso": true` para el cierre del bucle.
- **Ojo:** si una tanda se interrumpe, puede haberse enviado igual. Comprobar con el saldo y con `show_generations` antes de repetir.

**Imágenes realistas (Higgsfield)**
- Modelo `gpt_image_2_6`, 9:16, **0,25 créditos por imagen**. En los prompts siempre "generic unbranded… no logos, no text".
- **Límite de peticiones (429):** mandar de 2 en 2 o de 3 en 3 y esperar.
- Los resultados se descargan de `d8j0ntlcm91z4.cloudfront.net` (permitido en el entorno "Reel").
- Créditos restantes a 11 nov: unos **57**. Vídeo IA (Kling 5 s ≈ 7,5 créditos; Seedance ≈ 35): solo si de verdad aporta.

**Comprobaciones antes de entregar** (todas por código)
1. **Brillo de cada escena**: ni blanco en el fotograma 0 ni demasiado oscuro. En vídeos con fotos o clips, **brillo medio ≥ 60** (Albert notó "Adiós, GTA 5" oscuro con 32-43). Si hace falta: `"gamma"` 0,55-0,85 y `"color"` ~1,1 en el clip, velo superior con `fuerza` ~125, `"oscurecer_inferior": [0.66, 150]` y `"vineta": 0.45`.
2. Ancho del titular ≤ ~900 px (margen de seguridad).
3. Correlación de cada voz con la mezcla (≥ 0,7 = sincronizada y audible).
4. Bucle: sin silencio entre el final y el principio.
5. Hoja de fotogramas de muestra revisada a ojo (etiquetas que no se salgan, nada tapado).

**Fallos que ya tuvimos (no repetir)**
- **Vídeo con imagen real con aspecto "raro" o poco nítido** (Albert, "Adiós, GTA 5"). Tenía tres causas:
  1. El grano de película del motor parece suciedad sobre vídeo real → `"grano": false` en estos vídeos.
  2. Clips de 3 s estirados hasta 2,6 veces (mezcla de fotogramas = efecto fantasma) → **generar cada clip con la duración de su escena** (Kling admite de 3 a 15 s; 1,5 créditos por segundo). Ralentizar como máximo ~1,2 veces.
  3. Ampliación de 716×1280 → LANCZOS + enfoque suave (UnsharpMask) y exportación con crf 18.
- Destello de explosión en t=0 → primer fotograma blanco (GTA P1).
- Pausa gris y "PARTE 2" en el arranque (GTA P2).
- Titular cortado por los lados en el fotograma 0 (GTA P2, prueba y drift R1). Corregido en el motor.
- Puntos suspensivos → la voz alarga la vocal ("se paraaa").
- La mezcla de audio sobrescribió un archivo de voz (variable reutilizada). Corregido.
- Temblor de cámara fuera de la foto → error de recorte. Corregido.
- Etiquetas que se salían de la pantalla. Corregido (se limitan al borde).

**Derechos de autor (criterio ajustado por Albert el 12 nov)**
- Albert prefiere **no ser excesivamente estricto**: solo evitar lo que sea claramente ilegal o arriesgado.
- ✅ **Sí:** mostrar **productos reales** (consolas, mandos, móviles…) en fotos generadas, nombrar juegos, marcas y plataformas.
- ❌ **No:** recrear **personajes** de juegos (por ejemplo, los protagonistas de GTA), usar **capturas o vídeos oficiales** del juego y usar **música con derechos**. Esto sí puede provocar reclamaciones o bloqueos.
- En el logo de GNews se usan iconos genéricos (decisión ya tomada, se mantiene).
- La música y los efectos se generan por código (son originales).

---

## Gameplay propio de GTA 6 (desde el 19 nov)
- **SÍ se puede usar el gameplay que grabe Albert** con su consola. La política de vídeos de Rockstar permite que los fans suban su gameplay. Lo que NO: tráileres o vídeos oficiales de Rockstar, filtraciones o datamining.
- **Reglas al grabar:**
  1. **Radio APAGADA.** Las emisoras llevan canciones con derechos que Content ID detecta; en el reel va solo nuestra música, la voz y los efectos.
  2. **Sin spoilers de la historia** las primeras semanas (sobre todo el final), aunque se permita.
  3. **Nada de "masacres" de NPC en los primeros segundos**: YouTube desmonetiza la violencia gráfica pensada para impactar al principio del vídeo.
  4. Grabar en la mayor calidad posible (en PS5 y Xbox, la función de capturar/compartir) y pasarme el clip original, sin recomprimir por WhatsApp.
- Su política está pensada para uso "no comercial": cuando el canal se monetice, revisar la política vigente.

## Arranque de las frases de Dan (18 nov, queja de Albert)
- Si se genera la frase tal cual, Dan arranca "de golpe" (voz a los 10-30 ms, sin aire) y se oye entrecortado al principio ("Según los datos", "Las estimaciones", "GTA 5 salió").
- **Final de cada audio:** ElevenLabs cuela el arranque de la frase siguiente (por el `next_text`) y queda un corte feo antes del siguiente párrafo. **Solución fija:** cortar en el primer silencio tras la última letra + fundido de salida (`largo/recortar_finales.py`), y comprobar con Scribe que no falta ninguna palabra.
- **Tildes:** escribir siempre "Lucía" con tilde o Dan la pronuncia mal.
- **Solución fija:** enviar el texto con "... " delante, cortar el audio 120 ms antes de la primera letra (según la alineación) y fundido de entrada de 15 ms. Ya está en `largo/voces.py`.

## Qué funciona sobre GTA 6 en TikTok e Instagram (investigación del 18 nov)
Fuentes: artículos y blogs de creadores. No hay datos públicos fiables por plataforma; tomarlo como tendencias, no como cifras exactas.
1. **Rapidez en la semana de lanzamiento.** El pico de búsquedas es el día de salida. Gana quien sube primeras impresiones y gameplay propio en horas, no en días.
2. **Formato reconocible.** La mayoría resubirá clips; la gente se queda con quien tiene un formato que se reconoce en el primer segundo (en nuestro caso: estilo GNews + voz de Dan + sello).
3. **Polémica y pique** ("mi pareja no me deja jugar a GTA 6": cientos de miles de vistas). Encaja con la regla 22: se comparte por pique o por utilidad.
4. **Nostalgia o relevo** ("adiós a Los Santos", de GTA 5 a GTA 6) con audio melancólico. Ya lo validamos con "Adiós, GTA 5".
5. **Comparaciones** "vida real vs juego" y GTA 5 vs GTA 6 (detalles, físicas, policía, mapa).
6. **Cuenta atrás con número exacto** ("Mañana", "24 h") para crear urgencia; ojo, caduca el día 19.
7. **Clips de directos.** Trocear los directos en vídeos cortos durante los primeros días (para Albertesonrrei).
8. **Mismo vídeo en las 3 redes**: uno que muere en una puede funcionar en otra.
9. **Lo que NO hacemos:** clips de IA que se hacen pasar por gameplay real (generan rechazo y denuncias), "filtraciones" falsas, música del tráiler (Content ID).
- **Dinero:** los Shorts pagan muy poco; el programa de recompensas de TikTok paga más, pero solo en vídeos de más de 1 minuto. Cuando haya gameplay, probar algún TikTok de más de 1 minuto.

## Marca GNews

- **Archivos** (`marca/`): `gnews_perfil_1080.png` (foto de perfil apta para recorte circular), `gnews_banner_youtube_2560x1440.jpg` (todo dentro de la zona segura de 1546×423) y `gnews_logo_transparente.png`.
- **Estilo:** "G" morada metálica + "News" cromo plateado, neón de magenta a cian, fondo oscuro con rejilla retro. Tipografía Inter Display Black Itálica (OFL).
- **Bio de TikTok** (elegida la opción 1): "🎮 Noticias, teorías y trucos gaming / 🔧 Arregla tu mando · GTA 6 cada semana".
- **Descripción de YouTube:** empieza con "🎮 GNews: noticias, teorías y trucos gaming en español, en vídeos cortos." + pilares + "Nuevos Shorts cada semana" + suscríbete + invitación a comentar + correo de contacto (pendiente que Albert ponga uno solo para el canal).
- **Palabras clave del canal:** gaming, videojuegos, GTA 6, noticias gaming, teorías GTA 6, drift mando, trucos consola, PlayStation, Xbox, Nintendo, PC gaming, shorts gaming.
- El mismo usuario, foto y estilo en las tres redes.

## Consejos de crecimiento ya dados a Albert
- Constancia: 1 vídeo al día (o 4-5 por semana), en las 3 plataformas, **siempre desde el archivo original** (sin marcas de agua de otra red).
- **No borrar** vídeos que van lentos. **No comprar** seguidores.
- TikTok: calentar la cuenta 10-15 min al día; responder a comentarios con vídeo; descripciones con lo que la gente busca.
- YouTube: títulos con palabra clave; listas de reproducción; más adelante, un vídeo largo.
- Instagram: Historias con encuesta al subir cada reel; Reels de prueba para probar ganchos; fijar los 3 mejores reels.
- Comunidad: responder a todo en la primera hora, comentario fijado, comentar en cuentas grandes de gaming, colaboraciones más adelante.
- Aprovechar momentos (el 19 nov con GTA 6) y noticias de la semana.
- Los primeros ~30 vídeos son de aprendizaje.

---

## Pendiente (actualizar al retomar)

1. ✅ **12 nov:** Albert subió el **Drift Reel 2** (soluciones). Falta: sus métricas a las 24 h y a los 3 días, y responder a los comentarios del Reel 1 con "Ya está la solución en mi perfil 👆".
2. **Métricas pendientes:**
   - ✅ Drift R1: Instagram y TikTok recibidas. Falta solo la gráfica de retención de YouTube.
   - ✅ Drift R2 a las 24 h (las 3 plataformas). Falta: a los 3 días y la retención de YouTube.
   - ✅ "Adiós, GTA 5": 17 h y retención de YouTube (76,7 %).
  - ✅ Kick a las 29 h (las 3 plataformas). Falta: la retención de YouTube (¿cae en el cierre de 5,2 s?).
  - ✅ "Horas antes que tú" a las 26 h. Falta: Instagram a los 3 días (¿despega?) y la retención de YouTube.
   - ~~Versión de prueba de la Parte 2 de GTA~~: **no se subió**. A Albert no le aparece la opción de Reel de prueba en Instagram (requiere cuenta profesional de creador, y se activa poco a poco). Decisión: no subirla como reel normal (duplicaría la Parte 2); su aprendizaje se aplica en la Parte 3.
   - Instagram de GTA P1 y P2 a los 3 días.
- **Ritmo nuevo: un vídeo al día** (decisión de Albert, 13 nov). Calendario propuesto hasta el lanzamiento:
  - 13 nov: "Adiós, GTA 5" ✅ publicado
  - 14 nov: "¡Corre! GTA 6 gratis" (sorteo de Kick) ✅ publicado
  - 15 nov: "Horas antes que tú" (Nueva Zelanda, truco de Xbox, 30 FPS) ✅ publicado (sustituyó a "5 cosas que hacer antes del 19")
  - 16 nov: "4 teorías de GTA 6 Online" ✅ publicado
  - 17 nov: "El mapa de GTA 6 en 30 segundos" ✅ publicado el 17 por la noche (35 s; mapa propio con pines; "pásaselo a ese amigo que no dormirá esta noche")
  - 18 nov: "Mañana sale GTA 6" (cuenta atrás / lo que sabemos)
  - 19 nov: "¿Se cumplieron las teorías?"
3. **19 nov:** **GTA Parte 3, "¿Se cumplieron las teorías?"**, con todas las reglas (sin "Parte 3" en pantalla ni en el título de YouTube).
4. Albert cambia la foto de perfil, el banner y las biografías en las 3 redes; falta la **bio de Instagram** (≤150 caracteres).
5. Ofrecido y aún sin respuesta: calendario de contenido de 2 semanas, firma o animación del logo en los reels y plantilla de miniatura de YouTube.

## Enviar archivos grandes a Albert (18 nov)
- Por el chat el límite es **400 MB**. Para más: **Google Drive** con subida reanudable (`curl` a `www.googleapis.com/upload/drive/v3/files?uploadType=resumable`).
- El conector de Drive no sirve para archivos enormes. Albert pega un **Access token temporal** (OAuth Playground, permiso `drive.file`, empieza por `ya29.`, dura 1 hora) en el formulario seguro; nunca en el chat.
- Carpeta del vídeo largo: "GNews – Vídeo largo GTA 6" (id `1rIxPOCGfe_pgiRMw1X_Qazvt8lcgzyD6`).
- Albert NO quiere versiones comprimidas: siempre el original.
- Subida de archivos grandes a Drive: con `curl -T` (en streaming). Con `--data-binary @archivo` falla por memoria en vídeos de más de 1 GB.
- **Vídeo largo de un directo (21 nov):** `albertesonrrei/largo_directo.py` (16:9, 60 fps): avance de ~40 s, capítulos con rótulo, voz grave E solo en ~8 frases, **zoom al chat** cuando dicen algo gracioso (OCR con tesseract para encontrarlos; zoom con `zoompan`, no con scale+crop, que recorta mal). Si se para un render con SIGTERM, ffmpeg cierra los tramos a medias como si estuvieran completos: comprobar duraciones antes de unir.
- **Para que Albert me pase vídeos grandes (permanente, 20 nov):** enlace de Drive con "Cualquier persona con el enlace". En el entorno "Reel" están permitidos `drive.google.com` y `drive.usercontent.google.com`. Descarga: `https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t` con curl. Para directos, mejor el enlace de Twitch.
