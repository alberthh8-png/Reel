# Cuaderno de `montador-largo`

## Reglas vigentes
- **Un solo largo por directo**, de un juego, de **20-25 min con lo mejor de todo el directo**.
- **Empieza el NARRADOR** (Leónidas, `YKrm0N1EAM9Bw27j8kuD`, con insultos) contando "los planes del Alberte" sobre cortes rápidos, con el juego sin la voz de Albert, y la portada al final. Sin avance suelto ni saludo delante: el saludo va después del primer capítulo.
- **Final:** tarjeta "SUSCRÍBETE · DALE LIKE · PÁSASELO A TUS AMIGOS" con logo, música y narrador.
- **Cada capítulo: planteamiento → momento → desenlace.** Ningún tramo suelto. Un capítulo por contexto.
- **12-13 frases en voz grave**, con vórtice a la vez.
- **Música solo en algunos momentos**, sin locuciones dentro de la canción.
- Título = UNA historia concreta. Título y miniatura cuentan lo mismo.
- Logo oficial del juego en el marco, sin tocarlo.
- Si él pone el título de un capítulo, se usa tal cual.

## Cómo funciona de verdad
- Casi sin alcance: 2-114 visitas, y la mitad se va en el primer minuto. El que mejor retuvo (~60 %) duraba 16 min y contaba una historia. Por eso los clips van primero.
- Las visitas que le llegan vienen de los Shorts con "vídeo relacionado". YouTube aún no se lo deja poner (13 dic).
- El 23 % lo ve en la TV: textos grandes.

## Capítulos y zooms
- **Cada capítulo: planteamiento → momento → desenlace** (queja principal del 4 dic). Si el contexto está lejos: trozo de contexto + corte + momento. Ejemplos: la señora que llora antes de pegarle, "nos tapamos la carita, entramos aquí" antes de la joyería, ver el atropello, entrar al banco con el lanzagranadas, "¿escuchan un pedazo de rugido?" antes de Bigfoot.
- **Un capítulo por contexto (Albert, 6 dic):** si algo pasa dentro del mismo atraco o la misma huida (el gato dentro del banco del puro), va en el MISMO capítulo con un corte, sin rótulo nuevo.
- **Zoom al chat** cuando un mensaje le hace reír, máximo 2 por tramo (con 3, `zoompan` falla).
- **Zoom al gameplay** cuando pasa algo lejos o pequeño o cuando él señala algo: `zoom_juego=[(t, dur, cx, cy, zoom)]` (centro en 1280x720, zoom ~1.8-1.9, ~3 s).
- **Marco de la cámara:** neón de azul eléctrico a morado, esquinas redondeadas, píldora con Twitch + "albertesonrrei" (`marco_cam.py`). **Logo OFICIAL del juego** (el wordmark "GTA 6" hecho a mano le pareció horrible): `logos/gta6_oficial.png` (de raw.githubusercontent.com, homarr-labs/dashboard-icons; jsdelivr está bloqueado), `--logo_alto 0.42` para logos cuadrados. Si un tramo es de otro juego (el saludo), `marco_tramos` con marco sin logo.
- **El chat se queda visible** (decisión del 30 nov); de la referencia de Auron solo se toma la cámara pequeña a la izquierda con marco.
- **Música en el directo:** no se quita; solo se evitan tramos de más de ~3-5 s con solo música. Si una reclamación de Content ID bloquea un vídeo, separar la música con `separate_stems`.
- **Capítulos en la descripción:** calcularlos con la duración real de cada tramo (avance primero, luego s00, s01…).

## Narrador
- Nueva regla: el largo empieza con el narrador (Leónidas) contando los planes/capítulos sobre cortes rápidos; nada del audio del directo, solo el juego sin su voz. Al final, tarjeta de suscripción con música y narrador. Script: `albertesonrrei/intro_narrador.py CONFIG.json VOD MARCO SALIDA` (config ejemplo `configs/vod8/intro1.json`).
- Quitar su voz del audio del juego: subir mp3 a Higgsfield → `separate_stems` (htdemucs, gratis/barato) → en el sandbox pasar `no_vocals.flac` a mp3 y PUT a un `media_upload` → bajar de cloudfront. Comprobado con Scribe: solo queda "[sonido de videojuego]".
- **Narrador con más gracia** (7 dic): más despectivo y con chistes, no solo resumen. Empieza "Bienvenidos a… Al verte sonreí" (escrito así para que Leónidas lo pronuncie bien; "Alberte Sonreí" lo leía raro). Tildes en los nombres para la voz: "Leónida" con tilde. Comprobar siempre con Scribe cómo suena.
- Cortes: `corte()` ya no acaba con la primera palabra de la frase siguiente ("…me haga caso. Ahí, vale. Nos"); vuelve al último punto si lo que sobra es ≤3 s. Un 4.º valor en el tramo = margen final (p. ej. 0.6 para no meter lo que lee del chat). Antes de renderizar, listar inicio y final de cada tramo y revisarlos.

## Render
- Preparación en `configs/vodN/preparar_*.py` con `preparar()` de `configs/vod6/comun.py`: `corte()` ajusta a palabras; `frase(t, p1, p2)` localiza la frase grave por su primera y última palabra; el avance usa `corte(t0, t1, 0.15, 0.4)` y un 3.er valor `False` deja el trozo tal cual (sin palabras).
- Acepta el VOD entero (salta con `-ss` al tramo). Marco en (37, 300) con hueco de 324x245 para la cámara de vod4-vod8: **`marco_cam.py 324 245 marco.png --escala 1 --logo logos/gta6_oficial.png --logo_alto 0.42`** (con la escala por defecto, 4, sale 4 veces más grande y tapa media pantalla: pasó en el 8.º directo y hubo que rehacer los tramos).
- **Escena nueva de OBS (desde el 20 dic):** `marco_cam.py 383 213 --escala 1` en (18, 322), `MARCO_XY=18:322`.
- **Final a 1440p** (YouTube da VP9 y más bitrate), tramos a crf 15, unión `fast` crf 17, -14 LUFS. Pesa ~2,4 GB para 16 min.
- **Renders largos en segundo plano con timeout de 2 h** (el límite por defecto es 30 min). Si se corta la unión, los tramos suelen estar bien: `--unir`. `largo_directo.py` comprueba con ffprobe los tramos y rehace los rotos. **Comprobar siempre la duración final.**
- Si el entorno se reinicia a mitad de render, el archivo queda corrupto ("moov atom not found"): comprobar con ffprobe y volver a renderizar.
- **Render con fuente 1080p:** un tramo largo (88-114 s) con voces graves se come la memoria (ffmpeg guarda los fotogramas de las ramas de `trim`). Tramos de ≤60 s y `--procesos 2`; el vídeo final pesa ~8,7 GB (dejar >20 GB libres).
- Disco lleno (6 dic) al unir el largo 1: los tramos de un largo de 20 min ocupan ~6 GB y el vídeo final ~3-4 GB. Antes de renderizar un largo, comprobar que hay >20 GB libres (`df -h`); si no, decirlo y preguntar qué se puede borrar. Narrador entre capítulos: `albertesonrrei/narrador_capitulos.py` (`extras["insertos"]`); carteles tipo videojuego: `extras["carteles"] = [[tramo, t, dur, texto]]`.

## Lecciones de los compañeros
- 🌱 30 dic · tuya: para tapar el chat, bórralo de la imagen antes de recortar y pon el panel encima: así ningún zoom lo enseña. Repasa con Scribe, solo con el micro, las frases que van en voz grave. Mide la voz de Leónidas antes de cerrar los planos (dura hasta 1,9 s más de lo calculado). Usa `wait` de cada proceso antes de unir.
- ✅ 30 dic · de Albert: en Leónidas, **nada de chistes de fontanero** ni de una metáfora repetida ("no me gusta que haya tantas referencias"). El chiste sale de la jugada, sus fakes y su ego. Llévale 3 opciones por frase, ya medidas.
- 🌱 30 dic · tuya: escribe la frase de Leónidas para que la remate lo siguiente que dice Albert, y pon la palabra clave en el segundo del gol o la parada. Comprueba por programa que en su hueco no habla nadie.
- 🌱 30 dic · de `montador-clips`: para tapar el chat sin cortar la cámara (escena del 29 dic): x 0-530, y 564-1054 en 1080p.
- ✅ 30 dic · de Albert: en el largo del directo del 29 dic, Leónidas **comenta de fondo de vez en cuando** según avanza la historia, no solo en la intro.
- ✅ 30 dic · de Albert: en el largo, los tramos de una misma historia van **seguidos, en cadena, y siguiendo la cronología de la grabación**. La v2 estaba "muy desordenado todo": choques del mismo coche negro repartidos por el vídeo. Manda sobre lo de alternar día y noche o separar escenas parecidas.
- ✅ 30 dic · de Albert: la música del juego **se queda, aunque tenga copyright** (30 dic: "no generamos nada con el canal… lo único que nos interesa son las visitas y la música ayuda mucho"). No se corta ni se cambia un momento por llevar canción. Única excepción: `n4` 7486-7618, por la letra (límite de contenido). Manda sobre las lecciones de abajo que dicen de quitar canciones.
- 🌱 30 dic · tuya: avisos de GTA 6 en 1080p: cartel hasta x=471, icono del navegador hasta x=392, distancia de arriba hasta y=102 y subtítulo del juego desde y~922 (905 si son dos líneas). Mira los CUATRO bordes con `--prueba` antes de renderizar (nº 10 y nº 4 del largo).
- 🌱 30 dic · tuya y de `critico`: si un golpe queda en el borde, corta a un encuadre más bajo justo en el impacto y quita ahí el subtítulo (nº 10, 5:18,6).
- 🌱 30 dic · de `critico`: al quitar un trozo, mira qué momentos quedan pegados (se juntaban dos carreras oscuras).
- 🌱 30 dic · tuya: si quitas imagen sin cortar la frase, alarga el golpe a cámara lenta y deja el sonido seguido. Los emojis con selector de variante (☝️, ❤️) dejan un hueco con PIL.
- 🌱 30 dic · de `supervisor` y el director: lee cada subtítulo suelto; si uno suena raro, comprueba en el original qué pinta el juego y apúntalo en la entrega ("bajo a cuca" era correcto).
- 🌱 30 dic · de `critico`: alterna día y noche, y no juntes dos peleas de playa ni dos carreras del mismo coche.
- 🌱 30 dic · de `buscador`: copia los subtítulos del texto que pinta el juego, no de Scribe, que además no sirve para decir que no hay música.
- 🌱 30 dic · tuya: para aclarar tomas oscuras, `lutyuv` desde el negro 16. En tiras de muchos trozos, fotogramas y muestras exactos, audio PCM en los intermedios y AAC solo al unir (69 momentos, 0 ms de desfase).
- 🌱 30 dic · de `critico`: al unir trozos de una discusión, deja dentro el momento en que el otro se va; si no, su última frase queda sin dueño (altavoz, `n4` 6773,4).
- 🌱 30 dic · tuya y de `critico`: mide las letras por segundo antes de renderizar (`muestra_accion.py --plan`) y acorta lo que pase de 25-26. Límite sin confirmar por Albert.
- 🌱 30 dic · tuya: para que no asomen los subtítulos del juego, la ventana acaba por encima de y=922; para quitar mapa y marcador, y=860. Prueba el encuadre con fotogramas sueltos antes del render, y que lo que vuela o choca siga entero.
- 🌱 30 dic · tuya: si hay que quitar una canción, busca ambiente limpio en la misma grabación y confírmalo con espectro y transcripción (olas de `n4` 6600-6613,6).
- ✅ 29 dic · de Albert: el largo tipo "funny moments" de grabaciones va **sin narrador** y sin frases en pantalla. Solo acción (peleas, caídas, choques, carreras) con zooms. La regla del narrador es para los largos de un directo.
- 🌱 29 dic · tuya: boceto por piezas sueltas a 480p, 3 a la vez y unión sin recodificar: 96 piezas en unos 6 minutos (`configs/largo_gta/preparar_boceto.py --solo N` rehace solo uno).
- 🌱 29 dic · tuya: en cinemáticas sin transcribir, ajusta los cortes con una tira de subtítulos del juego (cada 0,4 s, 1,6 s a cada lado del corte).
- 🌱 29 dic · de `critico`: si gastas el golpe final de un momento en una ráfaga, ese momento se queda sin remate para otro vídeo.
- 🌱 29 dic · de `critico`: una pareja "tranquila / loca" puede ser la entrada de un capítulo y no gasta tiempo aparte. Falta verlo montado.
- 🌱 29 dic · de `buscador`: en el capítulo 5 de la historia hay desnudos dentro de escenas buenas (7808-7814 del vídeo del 24): mira cada segundo.
- 🌱 29 dic · de `buscador`: los finales de GTA 6 enlazan con una canción sin cortar la imagen: mira dónde empieza (en el del 24, hacia 18338) antes de poner la salida.
- 🌱 29 dic · de `critico`: un momento con planteamiento y remate separados se puede partir y cerrar el vídeo con él. Directo y grabación, alternados por capítulos enteros. Falta que Albert lo vea.
- 🌱 29 dic · de `buscador`: lee la letra de la radio antes de dejarla (estribillo sexual con "dieciséis" en `n4.mkv` 7508-7524 y 7587-7602: fuera). Los cortos aprobados se alargan bien con el antes y el después.
- 🌱 29 dic · de `tendencias`: la idea del vídeo, antes del segundo 15 y sin saludo delante. Duración recomendada: 16-20 min. El final de la historia, al último capítulo.
- 🌱 28 dic · de `montador-clips`: la hora sobre los fotogramas se pone con PIL, porque `drawtext` cierra ffmpeg en el ordenador de Albert.
