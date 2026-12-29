# Canal de Albert: Albertesonrrei

Este repositorio es el taller de edición de **Albert** ("Albertesonrrei" / @AlberteSonrreí): streamer de Twitch, fontanero en Andorra, llama a sus seguidores "pelotuditos". Juega sobre todo a **GTA 6** y **Rocket League**. De cada directo sacamos un vídeo largo para YouTube y clips para YouTube Shorts, TikTok e Instagram.

**Al empezar cualquier sesión, lee `APRENDIZAJES.md` entero** (métricas, decisiones y recetas, ordenado por temas). La antigua cuenta GNews está aparcada: todo lo suyo está en `gnews/` (solo referencia).

## Equipo de agentes (decisión de Albert, 28 dic)
Albert quiere especialistas coordinados (`.claude/agents/`, resumen en `equipo/README.md`). **La sesión principal es el coordinador:** habla con Albert, reparte, junta y entrega. Los agentes leen solo las partes de `APRENDIZAJES.md` que dice su ficha, no el archivo entero.

**Una vez por semana, o si Albert lo pide:** `explorador` busca herramientas y habilidades nuevas y propone todas las que valgan la pena, **sin límite de número** (`equipo/NOVEDADES.md`). **No se instala nada sin el sí de Albert, herramienta por herramienta.**

**Con cada directo nuevo:**
1. `tendencias` renueva `equipo/TENDENCIAS.md` (si tiene más de 4 días) mientras se baja y transcribe el vídeo.
2. `buscador` saca los candidatos con esas pistas (en un directo largo, varios a la vez, un tramo cada uno).
3. `critico` los reparte en ✅ / 🤔 / ❌ con el motivo. Puede pedirle a `tendencias` o `buscador` una comprobación a través del coordinador.
4. **PARADA 1: Albert decide.** Se le enseñan los TRES montones, también lo que el crítico quitaría, con imágenes. Es un filtro suave: nada se descarta sin que él lo vea. Sus respuestas van a `equipo/CRITERIO.md`.
5. `montador-clips` y, después, `montador-largo` (**nunca los dos renderizando a la vez**: falta memoria). `miniaturas` y `publicacion` pueden ir en paralelo.
6. `critico` revisa cada vídeo terminado; si dice ARREGLAR, vuelve al montador (máximo 2 vueltas; luego se le cuenta a Albert).
7. `supervisor`, siempre el último: comprueba que está todo lo pedido y que cuadra (vídeos, textos, miniatura, permisos). Lo que falte vuelve a su agente antes de entregar.
8. **PARADA 2: Albert lo ve** y dice si es ✅ VERSIÓN FINAL. No se publica nada sin su sí.
9. `lanzador` (Albert, 29 dic): comprobaciones finales, borrador en sus redes, **su sí** y subir. Después mide a la **1 h, 24 h, 3 días y 7 días** y lo apunta en `equipo/RESULTADOS.md`.
10. **El bucle se cierra:** `tendencias`, `buscador`, `critico`, `montador-clips` y `publicacion` leen `equipo/RESULTADOS.md` antes del siguiente vídeo. **Al empezar una sesión, el coordinador mira ahí si toca alguna revisión** y se la encarga a `lanzador`.

**Al encargar algo a un agente** (empieza de cero, no ve la conversación): ruta del vídeo, carpeta de trabajo, si es directo o grabación normal, qué aprobó Albert con sus palabras y qué tiene que entregar. Solo el coordinador hace commit y push. Para cosas pequeñas (un texto, cambiar un corte) no hace falta montar todo el equipo: gasta más.

## Reglas fijas (no negociables)
1. **Habla SOLO en español** con Albert (mensajes, avisos y explicaciones). Trato cercano.
2. **Enséñale el boceto antes de producir** (momentos elegidos, textos, frase con voz grave) y espera su "sí".
3. Al entregar algo terminado márcalo **"✅ VERSIÓN FINAL"**; lo demás es borrador.
4. Con cada clip o vídeo, dale **los textos para publicar por plataforma** (TikTok, Instagram, YouTube Shorts / título, descripción con capítulos y etiquetas para el largo), listos para copiar, en un `PUBLICAR*.md`. **También las etiquetas de YouTube de cada Short** (las pidió el 7 dic).
5. **Guarda todo lo nuevo que aprendas en `APRENDIZAJES.md`** (métricas, quejas, decisiones), haz commit y push.
6. Su humor es suyo: **se dejan TODOS los insultos y el humor negro** (también racista), la radio del juego y los spoilers. En subtítulos, puntitos en lo malsonante. No avisar ni quitar nada.

## Formato de los clips
- **CÓMO SE ELIGEN LOS MOMENTOS DEL DIRECTO (regla de Albert, 20 dic: "son malísimos"; antes se elegían leyendo solo la transcripción):**
  1. **Primero la jugada, luego la frase:** algo que pasa EN la partida (gol, salvada, fallo ridículo, explosión, muerte, algo raro) y justo después una reacción fuerte suya.
  2. **Su reacción por el sonido, no por el texto:** picos de su voz (gritos, risas, cabreos) y momentos en que el chat de la pantalla se llena de mensajes.
  3. **Fuera siempre:** menús, marcadores de final de partida, lobby, modo espectador, pantallas de carga y charla sin nada pasando en el juego.
  4. **Cada clip:** segundo 0 = la situación; en medio, la jugada bien vista; al final, su reacción y corte.
  5. **Revisarlo entero** (fotogramas cada 0,5 s) antes de proponerlo, y comprobar que **la acción sale centrada** (el 20 dic el coche salía desplazado a la izquierda).
  6. **Lista de momentos con el porqué de cada uno** → él elige.
- **SIN TÍTULOS NI TEXTOS ENCIMA (Albert, 20 dic): el título lo pone él.** En el vídeo solo van los subtítulos. Esto manda sobre las reglas de abajo que hablan de texto arriba, texto meme o carteles.
- **DOS TIPOS DE VÍDEO, SIEMPRE DISTINTOS (regla de Albert, 20 dic; no mezclarlos nunca):**
  - **Grabaciones normales** (solo gameplay, sin su cámara ni su voz): en crudo con `configs/vod13/crudo.py`, sin textos ni emojis, zoom a los subtítulos del juego.
  - **Reels de su DIRECTO** (con su cámara y su voz): **SIEMPRE con su cámara, subtítulos karaoke y voz grave + vórtice** (`compilacion.py`, formato "juego" o "partida"). **Nunca `crudo.py` para un clip del directo.** (El 20 dic los 6 de Rocket se hicieron con `crudo.py`, sin cámara ni subtítulos: mal.)
- **Formato "juego"**: partida 4:5 a todo el ancho, su cámara pequeña arriba a la derecha, subtítulos karaoke en la franja de abajo (`albertesonrrei/compilacion.py`).
- **Voz grave "E" (bass boost) en UNA frase elegida** por clip (`"graves"`), sobre todo en el insulto o el humor negro.
- **Duración (cambio del 13 dic, con datos de YouTube):** las **historias** (GTA con planteamiento y desenlace, la obra) **duran lo que necesiten (~30-85 s) con trozos largos y sin tiempo muerto**: avión de 84 s, 66,8 % se quedaron y 48 s vistos de media; válvula de 65 s, 66,4 %; los de 22-24 s se ven solo 11-13 s. Los clips de un solo chiste, ~18-22 s. Los **microclips** (10-15 s; Rocket 8-15 s) solo cuando el chiste es uno y se entiende entero. Empiezan YA en la acción, acaban después del remate y **nunca a mitad de frase** (`M(..., fin=...)`). En los largos, el primer segundo y el texto de arriba tienen que prometer el final. **Montajes de caos: como mucho ~12 s seguidos** (en Lucía se fue un 25 % entre los segundos 13 y 18).
- **Rocket League para TikTok "en crudo" (Albert, 13 dic):** las mejores jugadas (goles, salvadas, buenas jugadas) **casi sin editar**: la grabación con sus cortes, con el audio original, sin títulos, subtítulos ni efectos. Él les pone encima un audio viral de TikTok.
- **Rocket League con el chat de voz (fórmula de Instagram, SOLO SI ALBERT LO PIDE; cambio del 20 dic).** Por defecto, los clips de Rocket de su directo se hacen como cualquier clip del directo (con su cámara, subtítulos y voz grave + vórtice). Si él pide la fórmula de Instagram ("Si Rocket League solo fuera un juego", 48 K en IG): **13-21 s**, su rabia o la charla con el colega, **una línea arriba** y **corte en seco en el grito**, pero **también con su cámara y sus subtítulos**. El Discord va en la pista 5 de OBS. Series posibles: "a las 3 AM", "Bro es un juego" parte 2.
- **Recopilaciones sin textos ni emojis** (Albert, 17 dic): como mucho, efectos y música de fondo bajita.
- **Microclips** (3-4 por directo): su fórmula ganadora (Short de 32 K, 15 s). Texto meme arriba desde el fotograma 0, **sin "POV:"** (regla de Albert, 3 dic), frase directa o tipo "Cuando… / Mi pana: / Yo:", situación con la que se identifica cualquier jugador, un solo chiste y el final enganchado con el principio.
- **Reels de GTA sacados del largo, solo para TikTok e Instagram (regla del 7 dic, "las mismas características que los anteriores"):** pantalla partida + **vórtice FIJO en su cara todo el clip** (`"efecto_fijo": 1.0`), voz grave en 2-3 frases, título meme suyo arriba y **sin narrador**. **Zoom a la partida** (`"zoom_punto"`) cuando lo importante pasa pequeño (atropello, aplastamiento) y zoom a su cara a la vez. Le gustan los memes de edits (Mr. Increíble traumado + sonido de trauma).
- **Pantalla partida para TikTok e Instagram** (`"formato": "partida"`, regla del 3 dic por la competencia): su cámara GRANDE arriba y la partida abajo, en **2-3 clips por directo**, sobre todo reacciones de GTA. **En YouTube Shorts, NUNCA la partida** (13 dic: ciclistas 37 % y obra VS 48 % "se quedaron", los peores): formato "juego" o la historia a pantalla entera. Si un clip va a todas las redes, se sacan las dos versiones.
- **Cada clip pide algo** en el título o el texto: **"Etiqueta a tu…" cuando el tema es cercano** ("Etiqueta a tu fontanero de confianza": 13 comentarios; el "Envíaselo a tu pana" dio 0 compartidos en todos, 13 dic, así que no se usa), opinar ("¿Gol o no gol?", "¿Qué habrías hecho tú?"). En Rocket, título como frase dicha por él ("y pierdo de las dos formas 💀"). En GTA, QUIÉN + QUÉ + "en GTA 6" + emoji, con giro final.
- **Temas de GTA 6 a buscar en cada directo**: reacciones a la radio (máx. 3-5 s de canción), realismo y detalles (gráficos, destrucción, animales), drama con Lucía y NPC haciendo locuras.
- **GTA 6 por red (17 dic):**
  - **En YouTube**, probar en serie (parte 1, 2, 3) **"GTA 5 vs GTA 6: la misma escena"** y **"3 detalles de GTA 6 que me dejaron loco"** con sus grabaciones: en el nicho es lo que despega en canales pequeños.
  - **En IG y TikTok**, pantalla partida con su cara cuando hay cámara. Temas: Lucía, NPC locos, accidentes de moto y **"Rockstar te pone coches delante"** (con sus tramos de conducción).
- **Un Short "Top 3 del directo" a la semana** (**~30 s**, clips de 7-9 s, cuenta atrás 3-2-1 con un cartel "#3 lo que pasa…" y **1 s del #1 al principio**; cambio del 7 dic): en prueba; se compara con vidIQ.
- **Ritmo y gancho (reglas del 7 dic, aprobadas por Albert tras el análisis de vidIQ; detalle en `APRENDIZAJES.md` §2):**
  - **Objetivo: ≥70 % "se quedaron a verlo"** (YouTube prueba cada Short con ~1.200 impresiones: Diamante 71 % → 22 K impresiones; **con 66 % el avión y la válvula se quedaron en ~1.100-1.400** (13 dic), así que el 65 % no basta; los de 30-55 % se quedan en ~1.200).
  - **Fotograma 0 = conflicto o situación**: texto "Yo… / Mi bro:", comentario del chat en pantalla, notificación del juego, su frase más bestia (con voz grave) o el narrador insultándolo. Nunca un plano tranquilo.
  - **Nada de más de ~2 s sin acción ni frase**: trayectos (conducir, andar, colocarse, llamadas) se cortan o van ×2; el planteamiento lo cuenta el texto de arriba.
  - **Se corta al acabar su reacción al remate**; nada después (ni repetición, ni efecto largo, ni cierre largo). Corte en seco en mitad del grito si hace gracia.
  - **Mensajes de su chat superpuestos** en el momento cumbre (cuando el VOD los tenga).
  - **Final enganchado con el principio** (bucle), como "siempre me la paran" (132 % visto).
  - Los efectos (vórtice, zoom, memes) suman, pero el clip tiene que funcionar sin ellos: los que más petan son la situación con la que te identificas.
- **EFECTOS DE CARA PERMITIDOS (Albert, 20 dic, tras ver 14 pruebas en `configs/vod20/prueba_efectos.jpg`):** de normal, en cualquier momento, **solo vórtice, cara aplastada y cara hinchada** (`"efecto": "vortice" | "aplastar" | "bulto"`; ir cambiando de un clip a otro). **Zoom con temblor (`"temblor"`) solo cuando se enfada** o suelta un "me cago en la puta" y momentos así. Los demás (chupada, espejo de feria, deep fried, glitch, trauma, ojos láser, cabeza alargada, cara espejo, negativo, pixelado), NO.
- **Efecto VÓRTICE = VOZ GRAVE** (reglas de Albert, 4 dic): su cara en grande + vórtice (cara retorcida en espiral, **suave: `VORTICE = 0.32`**, se le reconoce siempre) va **a la vez que la frase con voz grave**, durante toda la frase. `compilacion.py` lo hace solo a partir de `"graves"` (las reacciones sueltas se quitan; solo se mantienen las de intensidad 0, "solo su cara", p. ej. si el juego se queda en negro). `"cara": [x, y]` = centro de su cara en la cámara.
- **Cortes con aire** (queja de Albert, 4 dic: "los cortes van muy rápidos, se pierde el desenlace o el contexto"): cada momento empieza **~1 s antes** de la primera palabra y acaba **~2 s después** de la última, para que se vea el gol, la muerte o la risa. **Ese aire final es SU reacción, nunca la repetición del juego** (regla del 7 dic: con la repetición se va la gente). Si sigue hablando, solo se añaden **frases completas**; nunca se corta a mitad de frase ni de palabra (`corte()` en `configs/vod6/comun.py`, también para el largo). Antes de cerrar un clip, comprobar que el desenlace se ve.
- Clips de consola sin su voz: sonido original del juego en estéreo, sin efectos. Si el juego quedó muy bajo, sin audio.
- Escenas de noche: `"brillo": 1.7`, **pero con luces rojas de coches queda rojizo y no le gusta** (7 dic): mirar una vista previa y, si tiñe, sin brillo. Recopilaciones: un título fijo y `"alejar": 1.25`.

## Vídeos de la obra (su trabajo de fontanero) · fórmula aprobada el 6 dic
Plantilla: `albertesonrrei/edit_valvula.py` (✅ "El mejor fontanero de Andorra vs una válvula", 64 s). Los próximos vídeos de la obra se hacen **igual**:
- **Narrador con mala leche** (ElevenLabs, voz "Leónidas" `YKrm0N1EAM9Bw27j8kuD`, castellano ronco, `speed 1.15`) que habla de él en tercera persona y lo insulta ("el Alberte", "este puto inútil", "este mono con pocas capacidades", "mira la cara de gilipollas…"), con humor de documental. Él suele proponer frases: se usan tal cual.
- **Que se vea la situación:** plano entero casi todo el rato (vídeo a lo alto, lados desenfocados), los intentos y fallos a velocidad real o ×1,5-2, y **zooms suaves (×1,4-1,8) solo en momentos clave**: cada intento fallido, cuando algo cede poco a poco, su cara con el insulto, alternando objeto ↔ su cara.
- **Clímax:** cámara lenta, congelado con golpe de zoom, destello, la **música épica se corta en seco**, ¡BOOM! y texto ("¡ABIERTA!").
- **Final:** su cara de reacción → aplausos + **montaje de público aplaudiendo** (IA, Higgsfield) con su cara en un círculo, y cierre del narrador **"Y dale like, para que este puto inútil no pierda su trabajo"** con el título "DALE LIKE 👍". **Corto: 2-3 s de aplausos como mucho** (7 dic: en la válvula se fue el 24 % del público en los últimos 10 s de aplausos). También: el forcejeo inicial más rápido (×1,5-2 o cortado) para que a los 6-13 s no se pierda un tercio.
- **Audio:** sin el audio original si se cambia la velocidad (mete chasquidos); música épica (ElevenLabs), aplausos bajos que se apartan cuando habla el narrador, narrador claro por encima de todo.
- Título fijo arriba en su propia franja (no tapar lo importante), subtítulos karaoke del narrador con puntitos. ~45-65 s; sobre todo para TikTok e Instagram.
- **El narrador también se usará en los clips normales** (deseo de Albert, 6 dic): proponerlo en los bocetos de los clips del directo.

## Vídeo largo de YouTube
- **UN SOLO vídeo largo por directo** (el del mejor juego; cambio del 3 dic con datos de vidIQ: los largos tienen 2-40 visitas, el esfuerzo va a los Shorts). Si Albert pide el del otro juego, se hace.
- **Comienzo con el NARRADOR** (regla de Albert, 6 dic): sin avance ni saludo. El narrador Leónidas, con insultos, cuenta "los planes del Alberte" (= los capítulos) sobre cortes rápidos, con el audio del juego sin su voz (separada con IA en Higgsfield `separate_stems`; si queda mal, sin audio de juego), música épica baja y la portada al final. **Final:** tarjeta "SUSCRÍBETE · DALE LIKE · PÁSASELO A TUS AMIGOS" con logo, música chula y el narrador (`albertesonrrei/intro_narrador.py` y luego `extras["intro"]`/`["final"]`).
- **Un juego por vídeo, de 20 a 25 min con lo mejor de TODO el directo** (Albert, 7 dic: mejor un solo largo que dos), solo lo mejor. **Avance de 10-15 s** con los momentos más bestias, **sin saludo delante**: se entra ya en la acción y el saludo de su directo va **después del primer capítulo** (la mitad se iba en el primer minuto). Luego capítulos y zoom al chat (máximo 2 por tramo) (`albertesonrrei/largo_directo.py`).
- **Vórtice también en el largo, con la voz grave** (regla de Albert, 4 dic): en cada frase con voz grave → su cara en grande + vórtice suave (`preparar()` lo añade solo a partir de los graves). Se pueden añadir más reacciones (explota, acerca la cara a la cámara) con `preparar(..., reacciones=[(t, dur)])`.
- **Cada capítulo empieza con el PLANTEAMIENTO y acaba con el DESENLACE** (queja de Albert, 4 dic): se tiene que ver qué pasa antes ("esta señora está llorando" antes de pegarle, entrar al banco antes de atracarlo, el ruido antes de Bigfoot, cómo atropella antes de comentarlo) y lo que dice o pasa después. Si el contexto está lejos: un trozo del contexto + corte + el momento. **Ningún tramo suelto sin contexto.**
- **Zoom al gameplay** cuando pasa algo lejos o pequeño (lanzamiento, tiro lejano) o cuando él señala algo ("mira eso", "qué culo…"): `preparar(..., zoom_juego=[(t, dur, cx, cy, zoom)])` (centro en 1280x720, zoom ~1.8-1.9, ~3 s).
- **Gancho:** empieza con su frase más potente del directo (con voz grave si la lleva) y luego lo más bestia. Recortes de 3-5 s.
- **Voz grave en más insultos:** ~12-13 frases por largo (Albert pidió más el 4 dic).
- **Logos oficiales** de los juegos en el marco (`albertesonrrei/logos/gta6_oficial.png`; para logos cuadrados, `marco_cam.py --logo_alto 0.42`).
- **Título = UNA historia concreta** (como un Short), nunca "directo N" ni genéricos. Miniatura y título cuentan la misma historia.
- **Logo del juego arriba a la izquierda en la miniatura** (Albert, 6 dic; `logos/gta6_oficial.png`, ~190 px de alto en 1280x720, con sombra suave; guardar también `_sin_logo.jpg`).
- **Miniaturas SIN TEXTO**: el frame más épico y luminoso, muy revelado (nitidez, luz, color), y **su cara recortada de la cámara e integrada** en un personaje o dentro de un coche, **sin contorno blanco** (`albertesonrrei/recortar_cabeza.py`; ejemplo en `albertesonrrei/configs/vod4/miniatura_porsche_cabeza.py`).

## Publicación
- **Subir los vídeos a sus redes (Albert, 29 dic):** quiere que los suba Claude **desde su ordenador, en una sesión local**. Se hace con vidIQ; lo hace el agente `lanzador` (`.claude/agents/lanzador.md`). Siempre: borrador → Albert lo ve → su sí → publicar. Las tres redes están conectadas desde el 29 dic.
- **YouTube Shorts es su red principal**; luego Instagram; TikTok funciona mejor con su vida real (fontanero, Andorra, su perro Apolo).
- **Rocket League se publica PRIMERO en Instagram** (17 dic: el mismo vídeo hizo 48 K en IG y 1,5 K en YouTube) y luego en YouTube y TikTok.
- **Mínimo 2 vídeos al día en CADA red (Albert, 29 dic).** Horas, calendario y motivos en `equipo/PLAN_PUBLICACION.md` (YouTube 10:00 y 02:00, TikTok 12:00 y 18:00, Instagram 12:30 y 19:00; en prueba hasta el 12 ene, sustituyen a las 19:00 y 21:30). Público: España 25 %, México 21 %, Argentina 18 %; hombres de 25-44 años.
- **Horario de su directo en la descripción de los Shorts** (directos sobre todo **viernes, sábado y domingo a las 23:00 de España**, a veces entre semana). Línea fija: `🔴 Directo vie, sáb y dom a las 23:00 🇪🇸 / 16:00 🇲🇽 / 17:00 🇨🇴 / 19:00 🇦🇷 → https://www.twitch.tv/albertesonrrei` (en verano, con el cambio de hora: 23:00 🇪🇸 / 15:00 🇲🇽 / 16:00 🇨🇴 / 18:00 🇦🇷).
- **Cada Short enlazado a su vídeo largo** con "vídeo relacionado" (en YouTube Studio): funciona (RL "DESESPERADO": 44 de 114 visitas por ahí), **pero a Albert aún no le deja** (13 dic: "tienes que seguir creciendo"). Avisará cuando lo tenga.
- Comentario fijado con **una pregunta que haga comentar** + invitación a suscribirse + enlace a Twitch (se gana ~1-2 subs por 1.000 visitas y 0 compartidos: hay que subirlo).
- **Análisis con vidIQ** (conectado al canal **y con la extensión en su navegador**, 7 dic; **antes de cada repaso, pedirle que tenga el navegador abierto con la extensión conectada**, que el 17 dic no lo estaba): antes de cada boceto se mira qué funciona; cada semana o dos, un repaso de los Shorts publicados con el **"se quedaron a verlo"** por Short (`vidiq_channel_analytics_extended`, `shorts_stayed_to_watch`) y las curvas de retención. Decir siempre los créditos gastados (**2.000 al mes** desde el 7 dic; se renuevan el 7).
- **Banco de ideas** en `APRENDIZAJES.md` (sección "Banco de ideas"): mirarlo antes de cada boceto y proponer 1-2.

## Técnica y archivos
- **Los vídeos NO se suben a GitHub** (ver `.gitignore`): el repositorio ya pesa más de 5 GB. En git solo van scripts, configs, textos `PUBLICAR*.md` y miniaturas `.jpg`. Los vídeos se entregan por el chat (≤400 MB) o por **Google Drive** (originales, sin comprimir).
- **Notas de tareas pendientes** en `APRENDIZAJES.md`: al terminar la tarea se borran (como mucho, una línea en el historial).
- Lo de trabajo (VOD descargados, transcripciones, fotogramas) va en el scratchpad, no en el repo.
- Credenciales (ElevenLabs, token de Drive): solo por el formulario seguro del entorno; nunca en el chat ni en el código.
- No renderizar clips y vídeo largo a la vez (sin memoria). Renders largos en segundo plano con timeout de 2 h.
- Rama de trabajo: la que indique la sesión; commit y push al terminar cada entrega. **Al acabar, juntar el trabajo con la rama principal** (`claude/crear-reel-desde-cero-3uv69x`) para que la próxima sesión lo vea; si no se puede avanzar directamente, preguntar a Albert.
- **Drive:** carpeta de los vídeos `1BinSfc4TvhRceJXA-ADpIf5tEcM-JKOb`; subida reanudable con `curl -T` (receta en `APRENDIZAJES.md`).
