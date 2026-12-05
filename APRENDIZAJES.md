# Aprendizajes del canal de Albert: **Albertesonrrei** (se actualiza con cada vídeo)

Todo lo aprendido para el canal de Albert (directos de Twitch → vídeo largo de YouTube + Shorts, TikTok e Instagram): sus reglas, sus preferencias, las métricas reales y cómo se produce cada cosa. **Antes de hacer nada, se lee entero.** Las reglas fijas resumidas están en `CLAUDE.md`.

> Lo de la antigua cuenta **GNews** (aparcada desde el 30 nov) está en `GNEWS_ARCHIVO.md`: sus reglas de gancho, bucle, retención y compartidos siguen siendo útiles como referencia.

---

## Pendiente (actualizar al retomar)
- **Cómo trabajamos (30 nov):** una sesión nueva de Claude Code por cada directo o tarea, con el repositorio Reel y el entorno "Reel". La rama `claude/crear-reel-desde-cero-3uv69x` es la rama por defecto del repo, así que cada sesión nueva ya trae `CLAUDE.md` y este archivo. Al acabar cada entrega: guardar lo aprendido aquí, commit y push.
(30 nov: Albert descarta la miniatura del Porsche y el análisis de Instagram; no insistir.)
1. Ofrecidos los 4 microclips POV de 15 s con material ya descargado (pelícano, el mejor tiro, el futuro, Tyson): enseñar primero el boceto de textos.
2. Faltan: métricas de TikTok/Instagram de los clips nuevos, seguidores actuales en cada red, días y horas de directo y objetivos de Albert → con eso, el calendario semanal definitivo.
3. **Windsor.ai (Albert lo quiere configurar el 1 dic):** conector de claude.ai para leer las estadísticas de Instagram (y YouTube/TikTok) sin capturas. Pasos: claude.ai → Ajustes → Conectores → Windsor.ai → Conectar; crear cuenta en Windsor.ai y conectar su Instagram (cuenta profesional/creador) iniciando sesión él con Meta; es de pago con prueba gratis. Después, comprobar en la sesión si el conector aparece y analizar sus reels.
4. Vídeo largo de Rocket League del tercer directo: aplazado ("ya haremos otro").

## Cámara "rara" en los clips (1 dic, queja de Albert en el tiro electro)
- En el 4.º directo su cámara del stream es más estrecha (216×163, casi 4:3). `compilacion.py` la recortaba arriba y abajo para llenar el hueco 16:9 y la ampliaba casi ×2 (más aún en las reacciones) con mucha nitidez → borrosa, aspecto "pintado" y piel rojiza.
- **Solución: `"cam_entera": true` en la config** → cámara entera con su forma real, ampliación pequeña (crece solo un 15 % en reacciones), un poco de limpieza de ruido, nitidez suave y piel menos roja. **Usarlo siempre que la cámara del directo no sea 16:9.**
- Versión de 15 s del electro: 5824,0-5833,85 (tiro y parada) + 5837,9-5842,5 (la frase; voz grave en "He metido un tiro transversal electro patriarcal de la muerte", y "y me lo salvan, tío" con voz normal: así lo pidió Albert). La frase "estoy con la p•lla en directo" queda dentro porque la dice justo durante el tiro.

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
6. **Público adulto (25-44) y medio latino:** el humor negro encaja; en títulos evitar jerga solo de España, y subir a una hora que pille a España por la noche y a Latinoamérica por la tarde (21:00-22:00 en España = 14:00-15:00 en México y 17:00-18:00 en Argentina). **Desde el 3 dic, en prueba: 19:00 y 21:30** (ver "Nueva estrategia").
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

### 🆕 REFERENCIA NUEVA PARA LOS LARGOS (30 nov, captura de Albert del GTA 6 #4 de Auron)
**Formato del vídeo largo (GTA y Rocket League):**
- Partida a **pantalla completa 16:9**, limpia, con el HUD del juego y **sin el chat encima**.
- Su cámara **pequeña a la izquierda, a media altura**, con un **marco** (en la referencia es neón morado). Albert solo quiere cambiar el marco por uno suyo.
- **Decisión de Albert (30 nov): el CHAT SE QUEDA visible y se mantienen los zooms al chat.** De la referencia solo se toma la cámara pequeña a la izquierda con marco.
- ~~**Estructura fija del largo (30 nov):** gancho → saludo → resto.~~ **Cambiada el 3 dic** (ver "Nueva estrategia" al final): avance de 10-15 s → primer capítulo → saludo → resto.

**Marco de la cámara (30 nov, pedido de Albert):** universal para todos los juegos, neón con degradado de azul eléctrico a morado, esquinas redondeadas, brillo y una píldora morada abajo a la izquierda con el logo de Twitch y "albertesonrrei". Script: `albertesonrrei/marco_cam.py ANCHO ALTO salida.png` (hueco de la cámara en el vídeo final; el PNG lleva un margen de 30 px × escala para el brillo).
**5.º directo (29 nov): Rocket League + Fortnite** → dos vídeos largos, uno por juego. Foto de la cara para la miniatura: la de Albert del 30 nov (3468×4624, mirada de reojo con cara de sospecha; un poco movida, sirve de referencia para la IA). Albert recarga créditos de Higgsfield.
**Voz grave en directo (30 nov):** desde el 6.º directo (29 nov, RL + Fortnite) Albert usa a veces un efecto de voz grave en pleno directo. **En esos tramos no se añade nuestra voz grave E** (se quedaría doble). Para localizarlos, medir el tono (F0) de su voz y buscar los tramos muy por debajo de lo normal; elegir las frases graves solo fuera de ellos.
**Música en el directo (30 nov):** Albert va a poner música de fondo en sus directos. **No se baja ni se quita el audio**; solo se evita que en los clips y en el largo haya tramos en los que suene únicamente la música: como mucho unos pocos segundos (~3-5 s) sin su voz y se recorta lo demás. Ojo: Content ID también puede detectar la canción debajo de la voz (normalmente es una reclamación, no una baja). Si una reclamación bloquea un vídeo, la solución es separar la música con `separate_stems`.
**⚠️ REGLA NUEVA (3 dic, Albert): en los clips NO se pone "POV:" en el texto de arriba.** El texto meme se queda, pero sin el "POV:" (frase directa o tipo "Cuando…").
**⚠️ REGLA NUEVA (30 nov, Albert): los clips duran MENOS DE 25 s** (los microclips POV, ~15 s), reutilizando los mejores tramos ya encontrados para los largos. Configs del 6.º directo en `configs/vod6/preparar_clips.py`.
**Correcciones de Albert al largo de RL del 6.º directo (30 nov):**
- **Voz grave que no se entendía:** ahora `GRAVE_AF` en `efectos.py` (lo usan el largo y los clips). Misma lentitud y tono (78 %), pero con rubberband conservando los formantes, menos 320 Hz, más 2,6-5,5 kHz y casi sin saturación. Probado con Scribe: con la antigua no se entendía "gonorrea" y con la nueva sale la frase entera.
- **Calidad del gameplay:** el VOD de Twitch es 720p a 6 Mbps (no hay más). Desde ahora, tramos a crf 15 y vídeo final a **1440p** (YouTube le da VP9 y más bitrate). Para mejorar de verdad: emitir a 1080p o grabar en local.
- **Render a 1440p:** la unión final con `-preset medium` superó las 2 h que dura como máximo una tarea en segundo plano y se cortó. Ahora `fast` (crf 17): lanzar los tramos y la unión (`--unir`) de cada vídeo como tareas separadas.
- **Tramos rotos:** si un render se corta (límite de 2 h o reinicio de la sesión), quedan tramos a medias; la unión los aceptaba y el vídeo de Fortnite salió de 7 min en vez de 15. Ahora `largo_directo.py` comprueba con ffprobe cada tramo existente y rehace los rotos. **Comprobar siempre la duración final antes de entregar.**
- **Entrega del 6.º directo (1 dic):** 2 largos en 1440p por Drive y 8 clips (13-24 s) por el chat y por Drive, numerados en el orden de subida recomendado (`PUBLICAR_vod6_clips.md`). La sesión se reinició 2 veces durante los renders: después de cada reinicio, revisar la duración de todo lo renderizado.
- **Clip de la IA (2 dic, Albert):** si en un clip le pregunta algo a alguien (la IA, un colega), **dejar siempre la respuesta**, pero **solo las partes que se oyen bien**: Albert prefiere cortarla antes que oírla mal. En el directo, la primera respuesta (en catalán) estaba 20-25 dB por debajo de su voz y solo el final se entendía; quedó pregunta 1 → final de la respuesta → pregunta 2 + respuesta (24,8 s). Medir el volumen de la respuesta antes de meterla.
- **Logo cortado:** el recorte del fotograma a 720p se comía el borde. Ahora logo limpio generado (`logos/rocket_league.png`).
- **Ganchos:** él elige con qué frase empieza (RL: "el Alberte es un sucio gonorrea…"; Fortnite: la pregunta a la IA con su respuesta entera). Preguntarle con qué momento quiere abrir si no lo dice.
- **Título que puso él:** "El ALBERTE crea un modo en Rocket League INJUGABLE".
- En Fortnite el saludo es de la parte de Rocket League: marco sin logo en ese tramo (`marco_tramos`).
**Cómo se hizo el 6.º directo (30 nov), receta para los siguientes:**
- VOD entero con `yt-dlp -N 6 -f 720p60` (9 GB, se baja en ~3 min) + audio aparte (`-f Audio_Only`). Scribe en trozos de 30 min, de uno en uno, y transcripción completa leída de principio a fin para elegir momentos (las etiquetas de Scribe sirven: `[música electrónica]` marca la música y `[voz distorsionada]`, su voz grave en directo).
- Su voz grave en directo se detecta con el tono (Parselmouth): su voz normal ronda los ~100 Hz y la del efecto, ~55-60 Hz.
- `largo_directo.py` ya acepta el VOD entero (salta con `-ss` al tramo) y `"marco"` en extras.json (PNG en 1920×1080, se pone antes del zoom al chat). La cámara del directo sigue en `[45,221,261,384]` (1280×720) → marco en (37, 300) con hueco de 324×245. Preparación en `configs/vod6/comun.py` (cortes ajustados a palabras, frases graves por palabra inicial y final).
- **El saludo empieza cuando ya se ve su cámara**: los primeros segundos del directo son la pantalla de "empezando" y el marco salía vacío. En este directo: "¿Qué pasó, pelotuditos?" a 4:16.
- Logos: Rocket League recortado de su pantalla de título (en el directo); Fortnite generado con IA como letras (Wikimedia está bloqueado). En `albertesonrrei/logos/`. Marco con logo: `marco_cam.py ... --logo`.
- **Miniaturas con IA (Higgsfield, `nano_banana_pro` 2K 16:9)**: referencias = su foto + un fotograma del juego. Pedir "EXACT face", la expresión de su foto, la cara ~40 % del alto y la esquina de arriba a la izquierda libre para el logo. Solo personajes **originales** (nada de skins o personajes del juego). Si sale algo parecido a un personaje real, se corrige con `seedream_5_5` (edita sin tocar el resto). El logo se pone después con `configs/vod6/miniatura.py`. Coste: ~4 imágenes + 1 edición por vídeo.
**Fotos de la cara para las miniaturas:** Albert mandará en cada vídeo una foto suya en alta, con una cara que encaje con la historia. No pedirle una sesión de fotos.

**Miniatura de referencia (estilo "key art" de GTA 6):**
- **Ilustración generada**, no un fotograma: arte tipo portada oficial (pintado y realista), cielo azul, palmeras, coche de policía, helicóptero y polvo. Una acción concreta (moto con un personaje que dispara).
- **Su cara grande e integrada en el cuerpo de un personaje**, con cascos de gamer y cara de sorpresa exagerada, mirando a cámara. Ocupa ~40 % de la miniatura.
- Lleva **logo de GTA VI arriba a la izquierda y "#4" arriba a la derecha**. Choca con la regla "sin texto": preguntar a Albert si el logo y el número sí van.
- El título también sigue la regla: historia concreta + serie ("LO HAGO TODO POR CONSEGUIR IBUPROFENO 🌴 GTA 6 #4", 855 K).
- **Cómo hacerla:** generar con IA (Higgsfield: generador de imagen con fotos suyas de referencia, o un personaje entrenado con sus fotos) usando de base un fotograma del momento del vídeo. Con el recorte de la cámara del directo (216×163) no hay calidad para una cara tan grande. **Hacen falta fotos suyas en alta**, nítidas, con buena luz y varias expresiones exageradas (sorpresa, grito, risa), mejor con sus cascos. Además, **créditos en Higgsfield** (el 30 nov tenía 0,56 créditos, plan basic: no alcanza ni para una imagen).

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

## Preferencias generales de Albert (vienen de GNews, siguen valiendo)
- ✅ **REGLA FIJA (17 nov): TODO en español.** Los mensajes, los avisos de lo que voy haciendo, las explicaciones entre pasos y los textos de las herramientas que ve Albert: siempre en español, nunca en inglés.

- Revisa los vídeos con atención (detectó la "aaaa" alargada en la voz): **su revisión final es imprescindible**.
- Pide los textos de publicación **por plataforma y listos para copiar**.
- Quiere que **todo lo aprendido se guarde** para ir afinando vídeo a vídeo.
- **SIEMPRE enseñarle el boceto ANTES de producir** (14 nov): escena por escena, con el texto de arriba, la voz, la animación y el sello. No generar voz, imágenes ni render hasta que diga "sí" al boceto, aunque cambie el tema o el gancho: un cambio de tema = un boceto nuevo.

## Control de calidad y "versión final" (regla 18 de GNews, sigue valiendo)
18. ✅ **REGLA FIJA: control de calidad de imagen ANTES de entregar, y "versión final" clara antes de publicar** (13 nov: Albert subió "Adiós, GTA 5" con grano y clips ralentizados, y la versión corregida llegó tarde).
   - **Yo, antes de entregar:** amplío al 200 % un trozo de un fotograma de **cada escena** y lo comparo con el clip o la foto original. Si se ve peor (grano, borroso, efecto fantasma, bloques), lo corrijo antes de enviarlo. En vídeos con imagen real: `"grano": false`, cada clip con la duración de su escena (máximo ~1,2× más lento), enfoque suave y crf 18. Además: brillo de cada escena ≥ 60, titulares ≤ ~900 px, voz sincronizada y bucle sin silencio.
   - **Ampliación (14 nov, reel de Kick):** `"grano": false` **SIEMPRE**, también en vídeos dibujados por código (Albert lo nota como "filtro" en cualquier vídeo). Nada de imágenes pequeñas estiradas dentro de la escena (por ejemplo, la pantalla del monitor).
   - **Voz de Dan:** **nunca acelerarla más de 1,05×** con atempo (al 1,15× suena robótica: Albert lo notó en el reel de Kick). Si el vídeo se alarga, se **acortan las frases** o se usa el ajuste de velocidad de ElevenLabs al generar. **Antes de montar, Albert escucha las voces** y da el visto bueno.
   - **Al enviar:** lo marco como **"✅ VERSIÓN FINAL, lista para publicar"**. Cualquier otra entrega es un borrador.
   - **Albert:** antes de subirlo, lo ve una vez **en el móvil, a pantalla completa**. Si nota algo raro, me lo dice **antes** de publicar.
   - **Si ya está publicado y se encuentra un fallo menor:** **no borrar ni volver a subir** (se pierden vistas y las plataformas penalizan el contenido repetido). La corrección se aplica al vídeo siguiente. Solo se reemplaza si el fallo es grave (texto cortado, imagen en blanco, audio roto) **y** lleva menos de 30 min con menos de 50 vistas.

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

## Referencias rápidas
- Instagram: máximo 5 hashtags; la palabra clave en la primera frase del texto.
- YouTube: título de 5-10 palabras con la palabra clave delante; 3 hashtags.
- TikTok: la primera frase hace de título; 4-5 hashtags.
- Kit de textos de cada vídeo: `PUBLICAR.md`.

## Gameplay propio de GTA 6 (desde el 19 nov)
- **SÍ se puede usar el gameplay que grabe Albert** con su consola. La política de vídeos de Rockstar permite que los fans suban su gameplay. Lo que NO: tráileres o vídeos oficiales de Rockstar, filtraciones o datamining.
- **Reglas al grabar:**
  1. **Radio APAGADA.** Las emisoras llevan canciones con derechos que Content ID detecta; en el reel va solo nuestra música, la voz y los efectos.
  2. **Sin spoilers de la historia** las primeras semanas (sobre todo el final), aunque se permita.
  3. **Nada de "masacres" de NPC en los primeros segundos**: YouTube desmonetiza la violencia gráfica pensada para impactar al principio del vídeo.
  4. Grabar en la mayor calidad posible (en PS5 y Xbox, la función de capturar/compartir) y pasarme el clip original, sin recomprimir por WhatsApp.
- Su política está pensada para uso "no comercial": cuando el canal se monetice, revisar la política vigente.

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

## Consejos de crecimiento ya dados a Albert
- Constancia: 1 vídeo al día (o 4-5 por semana), en las 3 plataformas, **siempre desde el archivo original** (sin marcas de agua de otra red).
- **No borrar** vídeos que van lentos. **No comprar** seguidores.
- TikTok: calentar la cuenta 10-15 min al día; responder a comentarios con vídeo; descripciones con lo que la gente busca.
- YouTube: títulos con palabra clave; listas de reproducción; más adelante, un vídeo largo.
- Instagram: Historias con encuesta al subir cada reel; Reels de prueba para probar ganchos; fijar los 3 mejores reels.
- Comunidad: responder a todo en la primera hora, comentario fijado, comentar en cuentas grandes de gaming, colaboraciones más adelante.
- Aprovechar momentos (el 19 nov con GTA 6) y noticias de la semana.
- Los primeros ~30 vídeos son de aprendizaje.

## Enviar archivos grandes a Albert (18 nov)
- Por el chat el límite es **400 MB**. Para más: **Google Drive** con subida reanudable (`curl` a `www.googleapis.com/upload/drive/v3/files?uploadType=resumable`).
- El conector de Drive no sirve para archivos enormes. Albert pega un **Access token temporal** (OAuth Playground, permiso `drive.file`, empieza por `ya29.`, dura 1 hora) en el formulario seguro; nunca en el chat.
- Carpeta del vídeo largo: "GNews – Vídeo largo GTA 6" (id `1rIxPOCGfe_pgiRMw1X_Qazvt8lcgzyD6`).
- Albert NO quiere versiones comprimidas: siempre el original.
- Subida de archivos grandes a Drive: con `curl -T` (en streaming). Con `--data-binary @archivo` falla por memoria en vídeos de más de 1 GB.
- **Vídeo largo de un directo (21 nov):** `albertesonrrei/largo_directo.py` (16:9, 60 fps): avance de ~40 s, capítulos con rótulo, voz grave E solo en ~8 frases, **zoom al chat** cuando dicen algo gracioso (OCR con tesseract para encontrarlos; zoom con `zoompan`, no con scale+crop, que recorta mal). Si se para un render con SIGTERM, ffmpeg cierra los tramos a medias como si estuvieran completos: comprobar duraciones antes de unir.
- **Para que Albert me pase vídeos grandes (permanente, 20 nov):** enlace de Drive con "Cualquier persona con el enlace". En el entorno "Reel" están permitidos `drive.google.com` y `drive.usercontent.google.com`. Descarga: `https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t` con curl. Para directos, mejor el enlace de Twitch.

## Entrega del 7.º directo (30 nov · GTA 6 + Rocket League) — 3 dic
- Largos: GTA 6 "Atraco un banco con un lanzagranadas" (14:30) y Rocket League "Paso de perder 0-5 a ganar 4-0" (12:21), ambos 1440p a -14 LUFS. Avance → saludo (cuando ya se ve la cámara) → capítulos. Textos en `PUBLICAR_vod7_largos.md`.
- El saludo del RL salió del principio del directo (pantalla de GTA): en ese tramo, marco sin logo (`marco_tramos`).
- 8 clips de 11-25 s, sin "POV:", textos en `PUBLICAR_vod7_clips.md`. Configs en `albertesonrrei/configs/vod7/clips/`.
- Flujo que funciona: largo GTA → largo RL → clips en bucle secuencial (8 clips ≈ 10 min). Nunca a la vez.
- Un fotograma negro suelto en el control de calidad puede ser solo un fundido de cámara del juego: mirar varios instantes antes de rehacer nada.
- Drive: si Albert rechaza el formulario del token, se entregan los clips por el chat y los largos quedan pendientes de subir.

## Análisis con vidIQ (3 dic, canal conectado: @albertesonrrei, 59 subs, 78 vídeos)
Datos de YouTube Studio vía vidIQ (noviembre vs octubre). Se gastaron 40 de 150 créditos.
- **Shorts = casi todo el canal:** 6,2 K visitas en nov (vs 42 en oct), 97 % del feed de Shorts. Casi cada Short da un "suelo" de 900-1.400 visitas, así que **más Shorts = más visitas**.
- **Duración (confirma <25 s):** los de 15-17 s se ven al 80-150 % (se repiten): "Nunca llegaré a Diamante" 15 s = 32 K (112 %); "siempre me la paran" 16 s = 149 %. Los de 30-49 s se quedan en 46-63 %. Porsche (47 s): a los 12 s queda el 66 % y a los 23 s el 45 %.
- **Lo que mejor funciona:** frustración identificable de Rocket (Diamante 32 K, Gritos y ansiedad 1,7 K); historia de GTA con el chat (Porsche: 2,6 % de likes, el mejor); vida real (fontanero 1,35 K, "quiero ser padre" 1,1 K). El POV del camión tuvo una media normal (1,2 K, 46 %).
- **Vídeos largos casi sin alcance:** 2-40 visitas cada uno. Con 59 subs YouTube no los empuja. En el de NOOB SSL, el 84 % se va antes del 10 % del vídeo (~1:50); en el de Mi primer día, la mitad se va en el primer minuto.
- **Conversión baja:** ~1-2 subs por cada 1.000 visitas; 0 compartidos en todos.
- **Público:** España 25 %, México 21 %, Argentina 18 %, Colombia/Chile/Perú ~7 % cada uno. Edad 25-34 = 44 %, 35-44 = 25 %. Hombres 79 %.
- **Horas (muestra pequeña, hora de España):** más actividad de suscriptores el jueves 15-21 h y el domingo 9-12 h.
- **Monetización:** muy lejos (59/1.000 subs, 7 h de 4.000).

## Nueva estrategia (3 dic, aprobada por Albert: "me gustan todos los cambios")
Sale del análisis con vidIQ de arriba. Ya está en `CLAUDE.md`.
1. **2 Shorts al día** en vez de 1. Cada Short tiene un suelo de ~1.000 visitas, así que doblar Shorts dobla visitas. De cada directo salen 8-10 clips: hay material.
2. **Un solo vídeo largo por directo**, el del mejor juego. El tiempo que se ahorra va a más clips (3-4 microclips de 10-15 s por directo).
3. **Avance del largo de 10-15 s, sin saludo delante:** avance → primer capítulo → saludo de su directo → resto. Motivo: la mitad se iba en el primer minuto.
4. **Prueba de horario durante 2 semanas (hasta ~17 dic):** un Short a las 19:00 y otro a las 21:30 (España). Después, comparar con vidIQ (`channel_analytics` por vídeo y por día) y quedarse con la mejor hora.
5. **Más suscriptores:** cada Short enlazado a su vídeo largo con "vídeo relacionado"; comentario fijado con una pregunta que haga comentar.
- **Clips: ideal 15-20 s** (máximo 25).
- **Revisar con vidIQ cada 1-2 semanas** y apuntar aquí qué cambia. 110 créditos restantes hasta el 3 ene (cada consulta ~5; la auditoría completa, 10).

## Análisis de la competencia con vidIQ (3 dic)
Se gastaron 30 créditos (quedan ~80 hasta el 3 ene). Fuentes: Shorts en español que más superan la media de su canal (GTA 6 y Rocket League), Reels y TikToks de streamers de GTA 6 en español, y canales parecidos.
- **Canales parecidos que crecen:** serraddor (Rocket League + Fortnite, 2,75 K subs, +48 % de subs en 30 días) y Rikiimaru12 (clips de streamers, 9,2 K, +440 % de visitas). Casi todos los del nicho son de Shorts.
- **Duración:** los Shorts de Rocket que despegan duran **8-21 s** (Alsuro 8 s = 1,9 M; serraddor casi todos 8-15 s). En GTA 6 hay más variedad (7-50 s).
- **Pantalla partida en Instagram y TikTok:** casi todos los Reels y TikToks de GTA 6 que despegan llevan **cara del streamer grande arriba y juego abajo** (Rubius en flotador 274 K; IlloJuan con la radio 4,1 M; Willyrex con el Ferrari 227 K). La reacción de la cara vende.
- **Títulos de Rocket que funcionan:** frases cortas y naturales, como dichas por él, con 💀🫩🗣️: "Es como que dices tía🤦", "y pierdo de las dos formas", "soy malísimo", "estuvo cerca dice...". Y **títulos que piden acción**: "Envíaselo a tu bro que hace lo mismo" (117 K), "¿Cuál prefieres?" (63 K), "¿Aura o no?", "¿Qué opináis, chat?". Esto ataca justo su problema de 0 compartidos.
- **Títulos de GTA que funcionan:** QUIÉN + QUÉ HACE + "en GTA 6" + emoji ("Caí en moto ENCIMA de un NPC en GTA 6 💀", "Auron ATRACA una JOYERÍA… y era una CAFETERÍA ☕"), con giro final.
- **Temas de GTA 6 que petan:** la **radio del juego** (reacciones a canciones: 4,1 M, 138 K, 71 K), el **realismo y los detalles** (gráficos, destrucción, animales), el **drama con Lucía** ("se le raya 💔" = 1,2 M) y los **NPC haciendo locuras**.
- **Recopilaciones "Top 3 momentos" (50-90 s):** funcionan en canales de clips de GTA 6 (562 K, 225 K, 41 K).
- **El "POV:" lo siguen usando clips que funcionan** (276 K, 295 K). La regla de no ponerlo es de Albert: se mantiene.
- **serraddor anuncia su directo en los Shorts:** "TODOS los días a las 17:30 🇪🇸 en directo", "ÚNETE AL DIRECTO".

## Reglas nuevas por la competencia (3 dic, Albert: "aplícalo todo")
- Pantalla partida (`"formato": "partida"` en `compilacion.py`: títulos arriba, cámara 1080x640, partida 1080x984 debajo, subtítulos justo bajo la costura; recorte de la partida en `JUEGO_P` o `"box_partida"` por momento) en 2-3 clips por directo para TikTok/Instagram. Prueba: `configs/vod7/clips/cfg_lanzagranadas_partida.json`. Con la cámara del VOD (216x163 px en 720p) se ve algo blanda: mejorará si graba en local.
- Microclips de Rocket de 8-15 s; cada clip pide compartir u opinar; títulos de Rocket como frase suya; temas GTA (radio, realismo, Lucía, NPC); un "Top 3 del directo" a la semana (prueba); horario del directo en las descripciones (falta que Albert lo diga).
- **Twitch solo guarda el VOD a 720p60** (6,4 Mbps): su cámara queda en 216x163 px. Recomendado: grabar también en local con OBS (ver abajo).

## Cómo debería grabar (recomendaciones del 3 dic)
1. **Grabación local en OBS además del directo** (Ajustes → Salida → Grabación): 1080p 60 fps, MKV (luego "Remux" a MP4), calidad alta (CQP/CRF ~18-20). Mucha más calidad que el VOD de Twitch.
2. **Pistas de audio separadas** (Grabación → Pistas 1-4): 1 = todo mezclado, 2 = su micro, 3 = juego, 4 = música/Spotify. Permite quitar la música por el copyright, subir su voz y oír bien a la IA o a los amigos.
3. **Cámara grabada aparte a 1080p** con el plugin "Source Record" de OBS: la pantalla partida y las miniaturas salen nítidas.
4. **Marcadores en los momentos buenos**: un atajo de "marcador" en Twitch o crear clips en directo. Así se encuentran los momentos antes.
5. Mandar los archivos por Google Drive (una carpeta por directo).
- **Guía de OBS para Albert:** `GUIA_OBS.md` (3 dic). **Juega en consola con capturadora** (portátil con Intel Iris Xe: QuickSync; probar 10 min antes por si pierde fotogramas; HDR apagado, capturadora a 1080p60, audio de la capturadora separado; el chat de grupo de PlayStation va mezclado con el juego). Resumen:
  - Lienzo a 1080p y Twitch reescalado a 720p.
  - Grabación MKV con VBR 12000 y pistas 1-4 (1 = todo, 2 = micro, 3 = juego/Discord, 4 = música).
  - Cámara aparte con Source Record a 6000 Kbps.
  - Grabar automáticamente al emitir; decir "¡CLIP!" en voz alta en los momentos buenos (buscar "clip" en la transcripción).
  - Subir los 2 .mkv a Drive, una carpeta por directo.
  - Si no hay grabación local, se descarga el VOD de Twitch como siempre.
- **Días de directo (3 dic):** sobre todo viernes, sábado y domingo a las 23:00 (España); a veces entre semana. Va en la descripción de cada Short (línea fija en `CLAUDE.md`).

## Efecto vórtice en las reacciones (4 dic, regla de Albert)
- Pidió "el efecto que deforma la cara como hacen muchos streamers". La primera prueba fue una cara hinchada (bulto); **eligió el VÓRTICE** (espiral).
- **Cuándo:** solo en sus **reacciones en silencio**, cuando se queda callado con cara de tonto: le matan, le meten gol, falla algo, oye algo absurdo. Para encontrarlas, buscar en la transcripción huecos de 2-4 s justo después del fallo o de la muerte.
- **Cómo:** zoom a su cara a pantalla grande (en "juego" aparece encima de la partida; en "partida" dentro de la cámara grande), el vórtice crece, aguanta y vuelve, en ~2-2,5 s.
- **Intensidad:** 0.45 le pareció fuerte y 0.7 deja la cara como una espiral irreconocible. **Aprobado: `VORTICE = 0.32`.**
- **Código:** `compilacion.py` → `vortice()`, `cara_grande()`; config por momento `"reacciones": [[s, dur]]`; por clip `"cara": [0.48, 0.38]` (vod7). Opcional: `"vortice": 0.32` para cambiar la intensidad.
- Con la cámara del VOD (216x163 px) la cara a pantalla grande se ve blanda. Con la cámara grabada aparte en 1080p (Source Record) saldrá nítida.
- **El vórtice también va en los vídeos largos** (Albert, 4 dic, a partir del próximo directo). **Pendiente técnico:** `largo_directo.py` monta con ffmpeg y aún no lo tiene. Plan:
  1. Añadir `"reacciones": [[segundo, dur]]` en `extras.json` (o en `preparar()` de `configs/vod6/comun.py`).
  2. Renderizar esos 2-2,5 s aparte con las mismas funciones de `compilacion.py` (`cara_grande` + `vortice`, `VORTICE = 0.32`), en 2560x1440: su cara a pantalla grande encima de la partida.
  3. Superponerlos en el tramo con `overlay` y `enable='between(t,a,b)'`.
  - Máximo ~3-4 reacciones por vídeo largo, en los silencios después de morir, del gol en contra o del fallo.

## Entrega del 7.º directo rehecho con las reglas nuevas (4 dic)
- **Largo de GTA rehecho** (14:17, 1440p, -14,4 LUFS): avance de 14 s, después el 1.er capítulo, luego el saludo y el resto. Drive: archivo `1gX8ugvizryxDSZRxIR_X35tFq5L_FwgH`, carpeta de siempre.
- **Error del avance:** el tramo del ejército (4035-4041) era la pantalla de "ELIMINADO" en negro y luego todo negro. **Revisar siempre los fotogramas del avance**: tiene que haber acción hasta el final, no fundidos a negro.
- **11 clips nuevos** (9 + 2 en pantalla partida), con vórtice en bachata, hijo, ping y técnica final. Textos y orden de publicación de los 17 Shorts en `PUBLICAR_vod7_clips2.md`.
- **Top 3:** sticker `"tipo": "numero"` (número gigante amarillo con brillo rosa). La caja blanca de `"texto"` se veía pequeña.
- **Escenas de noche** (bachata, la cabra): `"brillo": 1.7`. Revisar con el mosaico de control antes de entregar.
- **Reinicio del entorno a mitad de render:** el archivo queda corrupto ("moov atom not found"). Comprobar con ffprobe y volver a renderizar.

## Quejas del 4 dic: clip congelado y cortes demasiado rápidos
- **Bachata congelada:** sus fotogramas se sacaron a medias (254 de 796) cuando Albert paró la preparación, y `M()` reutilizó la carpeta porque solo miraba si existía. Ahora `M()` (`configs/vod7/preparar_clips.py`) guarda `inicio.txt` y comprueba cuántos fotogramas hay: si faltan o ha cambiado el corte, los vuelve a sacar. **Revisar los clips con varios fotogramas seguidos**: un mosaico de una sola imagen no detecta que esté congelado.
- **Cortes muy rápidos:** antes el corte acababa 0,35 s después de la última palabra y se perdía el desenlace. Ahora `corte()` deja ~1 s antes y ~2 s después, y si sigue hablando solo añade frases completas (que acaben en . ? ! o una risa). Una primera versión acababa a mitad de frase ("coche es lo…") y se corrigió.
- Con los márgenes nuevos, los clips de varios momentos crecen ~2-3 s por momento: ajustar los puntos de inicio para seguir por debajo de 25 s.
- **Re-entrega de los 20 clips del 7.º directo con los cortes nuevos (4 dic):** comprobados con `freezedetect` (`crop=1080:690:0:950,freezedetect=n=0.002:d=1.2`). Solo saltó "20.000 dólares": el juego estaba ~7 s en negro tras morir. Arreglo: mientras está en negro, **su cara en grande sin vórtice** (`"reacciones": [[s, dur, 0]]`; el 3.er valor es la intensidad, 0 = solo zoom a la cara) y corte al acabar "Tenía 20.000 dólares".
- Para cumplir < 25 s con los márgenes nuevos: en "suscriptor" se quitó la frase de relleno del principio; en "fontanero", `despues=0.8` en la 1.ª parte (`M(..., antes=, despues=)`).

## Correcciones de Albert al largo de GTA (4 dic) → reglas
- **Gancho:** quería que empezara con "Tengo un cadáver en el maletero y doce cervezas. Nada puede salir mal" con voz grave. `largo_directo.py` ahora aplica la voz grave en el avance si la frase cabe entera. El avance se corta con márgenes pequeños: `corte(t0, t1, 0.15, 0.4)`; un 3.er valor `False` lo deja tal cual para trozos sin palabras.
- **Falta de contexto en capítulos** (su queja principal): empezar donde se plantea la situación y acabar con el desenlace. Ejemplos de este directo:
  - la señora que llora (357);
  - "nos tapamos la carita, entramos aquí" antes de la joyería;
  - ver el atropello;
  - entrar al banco con el lanzagranadas;
  - alargar hasta "puedo entrar en un banco y llevarme pasta";
  - el escape a pie antes del trozo del coche;
  - "¿escuchan un pedazo de rugido?" antes de Bigfoot.
- **Zoom al chat** cuando un mensaje le hace reír ("Antes de que se enfríe" de omar_fdez). Buscar en el VOD el mensaje que provoca la risa.
- **Zoom al gameplay:** nuevo en `largo_directo.py` (`zoom_juego`), usando el mismo zoompan que el chat pero con centro y zoom propios.
- **Vórtice en el largo:** nuevo en `largo_directo.py` (`reacciones`). Saca los fotogramas del VOD, hace la cara en grande + vórtice (820 px con borde rosa) con las funciones de `compilacion.py` y lo superpone.
- **Títulos de capítulo:** si Albert pide uno, se pone tal cual ("Raúl se vuelve comunista por culpa del chat"; Raúl es un personaje del juego).
- **Logo:** el wordmark "GTA 6" hecho a mano le pareció horrible; quiere el **original**. Descargado de raw.githubusercontent.com (homarr-labs/dashboard-icons); jsdelivr está bloqueado.
- Con todo el contexto añadido el vídeo pasa de 14 a 16,5 min. Se quitó "Secuestro a un pana", el capítulo más flojo.

## Reedición de los clips del 7.º directo (4 dic, Albert)
- **El vórtice va A LA VEZ que la voz grave** (no en un silencio aparte): automático en `compilacion.py` (`cargar_config`) y en `preparar()` del largo. Se desactiva con `"vortice_en_grave": false` en el config.
- **Mejor ~20 s que 15 s**: los clips de 14-15 s se quedaban sin contexto. Alargados bigfoot (empieza en "¿Qué es eso?"), portería, hijo, pinga, ping; la bachata empieza 2 s antes con la radio sonando (antes de eso había 2 s de pantalla gris de cambio de cámara: **revisar siempre el primer segundo**).
- **Nunca acabar a mitad de frase**: lanzagranadas ("¿Quién…"), fontanero ("Desatasco…"), veintemil y cabra cortaban en seco. `M(..., fin=...)` fija el final a mano justo tras la última frase completa.

## Primer directo con la guía de OBS (5 dic)
- No se grabó: al darle a emitir OBS no graba solo; hay que pulsar también "Iniciar grabación" o marcar Ajustes → General → "Grabar automáticamente al emitir". Ese directo se hace con el VOD de Twitch. Recordárselo antes de los próximos directos.
