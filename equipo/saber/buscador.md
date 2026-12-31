# Cuaderno de `buscador`

## Cómo se elige (regla de Albert, 20 dic: "son malísimos" los elegidos leyendo la transcripción)
1. **Primero la jugada, luego la frase:** algo que pasa EN la partida (gol, salvada, fallo ridículo, explosión, muerte, algo raro) y después una reacción fuerte suya.
2. **Su reacción por el sonido, no por el texto:** picos de su voz y el chat llenándose.
3. **Fuera:** menús, marcador final, lobby, modo espectador, cargas y charla sin nada en el juego.
4. **Cada clip:** segundo 0 = la situación; en medio, la jugada; al final, su reacción y corte.
5. **Mirarlo entero** (fotogramas cada 0,5 s) y comprobar dónde queda la acción para centrarla.
6. Lista con el porqué de cada uno: elige él.

## Qué le gusta
- **Locuras con acción:** persecuciones, tiroteos, barcos, helicópteros, con planteamiento y desenlace aunque duren 40-70 s. "Muchos clips se quedan flojos y no los acabo subiendo porque me parecen muy simples."
- Si el chiste depende de algo de antes o de después, se incluye: la explosión, cómo reaparece Jason.
- En una pelea, "cuando acabe la pelea, ahí se acaba el clip".
- Si pregunta algo a alguien (la IA, un colega), **siempre la respuesta**, y solo si se oye bien.
- No le gustan los bugs del juego.
- En GTA 6: radio, realismo, animales, Lucía, NPC. En Rocket: frustración, goles, el compañero.
- Si dice "¡CLIP!", mirar ahí siempre. Si pide un momento concreto, va el primero (OCR del chat y transcripción).

## Recetas para encontrar
- **Leer subtítulos del juego sin instalar nada (28 dic):** el OCR de Windows en español (`configs/vod24/ocr.ps1`) sustituye a tesseract. `configs/vod24/mapa.py n3` saca de una grabación los subtítulos con su segundo, hojas de imágenes cada 4 s y el volumen (34 min en 32 s). `drawtext` cierra ffmpeg en este ordenador: poner la hora con PIL.
- **Rocket del directo:** `configs/vod28/mapa_rl.py` saca marcador, carteles y chat con el OCR de Windows.
- **Encontrar goles en grabaciones de Rocket sin voz (13 dic):** el volumen no sirve (audio plano). Recortar el marcador a 1 fps (`crop=340:80:790:0`), agrupar los dígitos en plantillas y sacar cuándo cambia el marcador (`configs/vod13/marcador2.py` y `goles.py`); el cartel central "¡ANOTÓ X!"/"SALVADA ÉPICA" con tesseract (`OMP_THREAD_LIMIT=1`, `--psm 11`, 4 en paralelo; sin el límite de hilos va 30 veces más lento). Mosaicos de 9 fotogramas antes de cada gol (`tiras.py`). Scribe con solo juego de GTA: `language_code=eng` (el audio va en inglés con subtítulos en castellano en pantalla).
- **Encontrar lo que dicen los NPC en grabaciones sin voz (19 dic): OCR de los subtítulos del juego.** `ocr2.py` (scratchpad; se rehace en 5 min): ffmpeg a 1 fps → `crop=1160:100:380:910,format=gray,lutyuv=y='if(gt(val,228),0,255)'` (texto negro sobre blanco) → solo los fotogramas con texto centrado (150-25.000 píxeles y centro de masa a ±260 px del centro) → ×3 y `tesseract -l spa --psm 6` con 4 procesos. Luego filtrar las líneas con palabras reales (≥70 % de palabras limpias y ≥2 de 3+ letras) y agrupar las repetidas seguidas. Va a ~4-5 veces la velocidad real (2 h 54 min en ~45 min; el cuello de botella es decodificar el 1080p60). Saca también los diálogos de misión: los NPC se reconocen por ser frases sueltas de insulto o reacción. Funciona muy bien para encontrar momentos graciosos de NPC, rehenes, testigos y conductores.
- **OCR rápido:** leer solo los fotogramas clave (`-skip_frame nokey -fps_mode passthrough`; OBS pone uno cada 2 s): ~60 veces tiempo real. Sin `passthrough`, los tiempos salen mal.
- **Explosiones en Rocket:** icono de bomba en los avisos de arriba a la derecha (`configs/vod13/bomba_feed.png`, umbral 0,9; con 0,72 sale ruido). "DISPARO" solo sale para SUS tiros. Muchas demoliciones pasan fuera de cámara: comprobarlo.
- **De qué equipo es:** el color del medidor de turbo (rojo = naranja, azul = azul) contra el lado del marcador que sube. El marcador puede ir hasta 8 s tarde.
- **Fakes:** el juego no los marca. `giros.py` ayuda (giro brusco de cámara).
- **Subtítulos de GTA:** abajo en el centro, y≈880-990 en 1080p, hasta 3 líneas.

## Lecciones de los compañeros
- 🌱 31 dic · de `montador-clips`: antes de proponer un momento del directo, mide cada pista (en `2026-12-31 02-57-38.mkv` el juego está mudo) y busca en la transcripción los nombres que no se pueden oír.
- 🌱 31 dic · de `critico`: «SALVADA ÉPICA» no asegura que se vea épica: mira 3 fotogramas (-0,5, 0 y +0,6 s) y apunta si se ve la portería.
- 🌱 31 dic · de `critico`: si alguien muere «sin saber por qué», mira los 15 s de antes, incluida la rueda de armas (12: la granada era de Jason). Apunta también si la grabación se queda quieta o muda (vídeo 12, 170,4-174).
- 🌱 31 dic · de `critico` y `montador-clips`: hay menús de menos de 1 s que no salen a 1 fotograma/s (vídeo 25 de la Play, 129,3-130,0; vídeo 20, 156,5). Mira los bordes y cada frase elegida a 3-10 por segundo.
- 🌱 31 dic · tuya: salvadas de Rocket: OCR de Windows solo en los fotogramas clave, recorte `560:130:680:150` del 1080p al doble y en gris; 10 min en ~40 s. Mira siempre los 12 s de después: el final da el tema. Datos: `C:/Albert/Grabaciones/salvadas/salvadas.json`.
- 🌱 31 dic · tuya: el modo buscador del 29 dic (7230-7676) dio 10 paradas en 7 min: es donde está el jaleo.
- 🔁 30 dic · de Albert: cuando prueba un truco o un arma, sigue hasta que deja de usarlo: lo mejor venía después del corte (coche naranja y patrullas). De noche, recorta el centro y acláralo para ver los golpes lejanos.
- ✅ 30 dic · del director: **las grabaciones de la Play pueden llevar su micro, con llamadas privadas.** Mira antes el volumen de cada vídeo (su voz da picos de -13 a -21 dB donde el juego va a -40) y no envíes a Scribe nada que parezca una conversación privada; avísalo.
- 🌱 30 dic · tuya: los vídeos seguidos de la Play se pisan: compara los subtítulos antes de sumar minutos. La rueda de armas sale justo antes del golpe final.
- 🌱 30 dic · de `montador-clips`: mira qué palabra cae en el borde de cada corte, y comprueba que dos momentos que quieras unir sean de la misma carrera.
- 🌱 30 dic · tuya: las tablas finales (goles, paradas, puntos) comprueban con datos una historia, y una hoja con el marcador cada 10 s da todos los resultados. Con `-skip_frame nokey`, 2 h 28 min en menos de 15 min. Si el micro va comprimido, el volumen no encuentra los gritos.
- ✅ 30 dic · de Albert: la música del juego **se queda, aunque tenga copyright** (30 dic: "no generamos nada con el canal… lo único que nos interesa son las visitas y la música ayuda mucho"). No se corta ni se cambia un momento por llevar canción. Única excepción: `n4` 7486-7618, por la letra (límite de contenido). Un momento con buena canción suma puntos.
- 🔁 30 dic · de Albert y del director: para un largo no busques clips. Los golpes de 5-15 s salieron "demasiado parecidos a los clips". Cruza cada momento con los cortos ya hechos (`configs/vod24/preparar_*.py`) y di cuántos segundos repite.
- 🌱 30 dic · de `montador-largo`: avisa de menús de armas y fundidos a negro dentro del trozo, y mira el espectro por si hay canción (el nº 29 la llevaba).
- 🌱 30 dic · de `critico`: si la radio cuenta algo gracioso, marca dónde empieza y acaba la frase, y que el trozo la incluya entera.
- 🌱 30 dic · tuya: en grabaciones sin su voz, las broncas de los conductores en los subtítulos del juego avisan de los golpes mejor que el volumen (2, 9, 10, 11, 17 y 18 del vídeo del 24). El pico de sonido marca menús y cargas: mejor miniaturas cada 2 s y luego 4 por segundo en lo caliente.
- 🌱 30 dic · tuya: mira 10 s antes y después de lo ya localizado; suele faltar el remate (corre tras su coche, `n4` 6351).
- 🌱 30 dic · de `critico`: en un choque, empieza 1,5 s antes del impacto, y cruza cada candidato con lo que Albert ya descartó en `PLAN_PUBLICACION.md`.
- 🌱 30 dic · del director: `n2`, `n3` y `n4` están casi agotados para acción y humor, y 5 h de historia (vídeo del 24) dieron 4 min nuevos. Para más, partidas libres.
- 🌱 30 dic · de `montador-largo`: en `n4` ya suena canción cantada desde 7232, no desde 7486.
- 🌱 30 dic · de `montador-largo`: con dos voces a la vez o música encima, haz 3 transcripciones o más y quédate con la mayoría.
- 🌱 29 dic · de `critico`: apunta los momentos también por tema (fugas, trabajos, vida tranquila), no solo por nota: se ve antes qué largo está casi lleno.
- 🌱 29 dic · tuya: las muertes se buscan por color: una pantalla muy roja delata casi todos los ELIMINADO (falla en los directos lavados). En 1080p con `eq`, pon `format=yuv420p` al principio del filtro.
- 🌱 29 dic · tuya: agranda la imagen antes de decir quién sale (una peatona no era Lucía). El juego a veces monta él mismo la comparación: el billar de Lucía y la detención de Jason van en paralelo.
- 🌱 29 dic · de `critico`: lee la transcripción entera del trozo buscando bromas con menores o edad dudosa, no solo la frase clave (F27, 3831).
- 🌱 29 dic · tuya: los largos de su YouTube se bajan a 1080p/1440p y sirven de copia. Twitch borra los directos viejos.
- 🌱 29 dic · tuya: el menú de pausa y la pantalla de guardar dicen capítulo, misión y porcentaje. Con `-skip_frame nokey` salen hojas de 160 s en unos 4 s. Mira siempre el último fotograma de cada corte: ahí se cuela la rueda de armas.
- ✅ 29 dic · del director: **nunca leer por trozos un archivo de Drive en "Quota exceeded"**: es esquivar el bloqueo. Se apunta como bloqueado y se le pide a Albert por otra vía.
- ✅ 29 dic · de Albert: si la gracia está en lo que dice él, se queda SU voz; el audio viral, solo en jugadas sin frase suya.
- 🌱 29 dic · de `montador-clips`: mira la cámara hasta 1,5 s después del gol: la reacción suele llegar ahí.
- 🌱 29 dic · tuya: los directos viejos de Twitch tienen ~6 h de Rocket sin usar (v2833040730, v2833040571, v2963483851). `yt-dlp -f sb0` baja las miniaturas del directo entero en menos de 1 MB y dice qué juego hay en cada minuto.
- 🌱 29 dic · tuya: las prórrogas son lo mejor para agobio (3 de 5). El modo buscador da una parada cada ~5 s: ideal para "Qué paradón".
- 🔁 29 dic · de Albert: en audios de agobio, cuenta los toques y exige un golpe final. Una salvada de un solo susto "es muy simple".
- 🌱 29 dic · tuya: para repasar un directo entero sin carteles, 2 fotogramas por segundo a 320x180 en hojas de 144.
- 🌱 29 dic · de `montador-clips`: en las salvadas, apunta también dónde está la portería (x, y) y si cabe en el recorte vertical.
- 🌱 29 dic · de `montador-clips`: si sale Hugo, di también si su nombre se lee dentro del recorte vertical (x 352-928), y da los segundos de los gritos mirando el volumen.
- 🌱 29 dic · tuya: para encontrar agobio en la portería, mira también los 9 s antes de cada gol encajado, no solo los carteles "SALVADA" (7894,5 y 4501,3 no tenían).
- 🌱 29 dic · tuya: Hugo puede estar en la partida sin salir en el cartel del gol. Mira las etiquetas de los coches a tamaño grande.
- 🌱 29 dic · de `tendencias`: busca salvadas con menos de 0:05 en el reloj y tandas de 2-3 paradas seguidas; ya tienen audio viral.
- ✅ 29 dic · de Albert: "solo con los fotogramas no te sé decir muy bien". Los candidatos se le enseñan **en vídeo**: cortes en bruto a 480p, con su número arriba y juntos por montones (51 momentos, ~2 min de máquina).
- 🌱 29 dic · del coordinador: al sacar fotogramas con `fps=1/N`, la hora sale adelantada hasta N segundos. Usar `select` con `prev_selected_t`.
- 🌱 28 dic · de `critico`: Albert eligió golpes e historias al volante, y tiró encargos y misiones sueltas (repartidor, avioneta, dron, Omar).
- 🌱 29 dic · de `lanzador`: Rocket con el chat de voz (rabia y colega tranquilo) hizo 49,5 K y 12,9 K en Instagram. Busca esas charlas.
