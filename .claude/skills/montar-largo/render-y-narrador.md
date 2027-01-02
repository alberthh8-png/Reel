# Narrador y render del largo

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

## Lecciones
- 🌱 30 dic · tuya: para tapar el chat, bórralo de la imagen antes de recortar y pon el panel encima: así ningún zoom lo enseña. Repasa con Scribe, solo con el micro, las frases que van en voz grave. Mide la voz de Leónidas antes de cerrar los planos (dura hasta 1,9 s más de lo calculado). Usa `wait` de cada proceso antes de unir.
- 🌱 30 dic · tuya: avisos de GTA 6 en 1080p: cartel hasta x=471, icono del navegador hasta x=392, distancia de arriba hasta y=102 y subtítulo del juego desde y~922 (905 si son dos líneas). Mira los CUATRO bordes con `--prueba` antes de renderizar (nº 10 y nº 4 del largo).
- 🌱 30 dic · tuya: si quitas imagen sin cortar la frase, alarga el golpe a cámara lenta y deja el sonido seguido. Los emojis con selector de variante (☝️, ❤️) dejan un hueco con PIL.
- 🌱 30 dic · tuya: para aclarar tomas oscuras, `lutyuv` desde el negro 16. En tiras de muchos trozos, fotogramas y muestras exactos, audio PCM en los intermedios y AAC solo al unir (69 momentos, 0 ms de desfase).
- 🌱 30 dic · tuya: para que no asomen los subtítulos del juego, la ventana acaba por encima de y=922; para quitar mapa y marcador, y=860. Prueba el encuadre con fotogramas sueltos antes del render, y que lo que vuela o choca siga entero.
- 🌱 29 dic · tuya: boceto por piezas sueltas a 480p, 3 a la vez y unión sin recodificar: 96 piezas en unos 6 minutos (`configs/largo_gta/preparar_boceto.py --solo N` rehace solo uno).
- 🌱 28 dic · de `montador-clips`: la hora sobre los fotogramas se pone con PIL, porque `drawtext` cierra ffmpeg en el ordenador de Albert.
