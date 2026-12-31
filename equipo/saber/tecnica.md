# Técnica común: ordenador, descargas y entregas
Lo leen los agentes que bajan, transcriben o renderizan. Lo propio de cada oficio está en su cuaderno.

## Reglas de máquina
- **Un solo render a la vez** (clips o largo, nunca los dos): falta memoria, ffmpeg muere y deja trozos rotos. Mira antes si hay otro: en Windows `tasklist | grep -i ffmpeg`; en Linux `pgrep -af "compilacion.py|largo_directo.py|ffmpeg"`.
- En Windows se escribe `python`, no `python3`. El ordenador de Albert: 12 hilos, 16 GB de RAM (~7 libres), sin tarjeta gráfica.
- Trabajo (vídeos, transcripciones, fotogramas) en el scratchpad, nunca en el repo. Los vídeos no van a GitHub (`entrega_clips_*/` está en `.gitignore`).
- Claves y tokens: solo por el formulario seguro o variable de entorno. Nunca en el chat ni en el código.
- No borres lo que no hayas creado tú sin preguntar.

## Windows
- **Programas:** Python 3.12, ffmpeg (winget `Gyan.FFmpeg`) y con pip: `numpy pillow opencv-python ai-edge-litert requests yt-dlp`.
- **`PYTHONUTF8=1`** en las variables de entorno del usuario: sin eso, 79 de los 130 configs salen con las tildes mal o no se abren.
- **Clave de ElevenLabs:** variable de usuario `ELEVENLABS_API_KEY`, que lee `albertesonrrei/clave_eleven.py` (en la nube no hace falta: la pone el proxy). La guarda Albert a mano; nunca en el chat ni en el código.
- Probado en Windows: voz de Leónidas, Scribe y el montaje de clips en crudo. **Sin probar:** `compilacion.py` completo, un largo, `/v1/music`, `/v1/sound-generation` y `recortar_cabeza.py`.
- `drawtext` cierra ffmpeg en este ordenador: la hora se pone con PIL. Con dos salidas de ffmpeg, `-fps_mode passthrough` en cada una (si no, duplica fotogramas).
- Python no trae zonas horarias (`tzdata`): para la hora de España, `+01:00` en invierno y `+02:00` en verano.

## Grabaciones de OBS de Albert
- Pistas: 1 = todo; 2 = su micro; 3 = juego y alertas; 4 = música; 5 = lector del chat y Discord (fuera del directo). Comprueba cuáles suenan de verdad.
- La cámara puede venir aparte (`… CAMARA.mkv`), boca abajo y sin audio: se gira y se sincroniza. El .mp4 y el .mkv son lo mismo.
- GTA 6 oscuro y sin color = HDR de la PS5 activado.

## Bajar y transcribir
- **Para un clip suelto, bajar solo el trozo** (7 dic): `yt-dlp -N 6 -f 720p60-1 --download-sections "*INI-FIN" -o video.mp4 https://www.twitch.tv/videos/ID` (200 s en ~1 min) y `transcribir.py video.mp4 tr`. En el preparar, `OFF = INI` y `D(t) = t - OFF` para escribir los tiempos del directo. **Ojo: Twitch ya no da `720p60`**: los formatos son `720p60-0` (3,4 Mbps) y **`720p60-1` (Source, 6 Mbps)**; mirar con `--list-formats` si falla.
- VOD entero de Twitch: `yt-dlp -N 6 -f 720p60-1` (~9 GB) + audio aparte (`-f Audio_Only`). **Twitch solo guarda 720p60**: su cámara queda en 216x163 px, blanda. Con la grabación local de OBS (1080p + cámara aparte) sale nítido: pregúntale siempre si la tiene.
- **Drive:** listar con el conector (`parentId = '…'`); bajar con `curl -L -o x "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`. Si no baja, no está compartido con enlace.
- **Comprobar siempre el tamaño de lo bajado de Drive:** si está bloqueado ("Quota exceeded"), curl acaba "bien" con una página de 2 KB.
- "Quota exceeded" se pasa solo (hasta 24 h). No se esquiva con descargas por trozos.
- **Scribe** (ElevenLabs) del directo **entero** en trozos de 30 min, **de uno en uno** (en paralelo da 429). Leer la transcripción completa para elegir. Etiquetas útiles: `[música electrónica]`, `[voz distorsionada]`, `[ríe]`. En los directos con grabación local, buscar "clip" (Albert dice "¡CLIP!" en los momentos buenos).
- Scribe con solo juego de GTA: `language_code=eng` (en automático se queda en bucle).
- **Webs bloqueadas en el entorno:** knowyourmeme, meming.world, imgflip, wikimedia (tampoco con WebFetch). Si hace falta una imagen de meme, **pedírsela a Albert por el chat** (la manda y llega como archivo).

## Entregar
- Por el chat, hasta 400 MB. Más grande: **Google Drive**, original sin comprimir. Carpeta de los vídeos: `1BinSfc4TvhRceJXA-ADpIf5tEcM-JKOb`; la de "Grabaciones para Claude", donde sube él: `1XOO9fz4XAu06EEv4EhRx2hmReEvukbAZ`.
- Subir a Drive: token por el formulario (`request_credential`, www.googleapis.com, ~1 h, permiso `drive.file`: sube, pero no lista ni lee) y `curl -T` reanudable (`--data-binary @` falla con más de 1 GB). Si Albert no quiere el formulario, no se insiste.
- **Tutorial del token de Drive para Albert (19 dic, lo pidió):** developers.google.com/oauthplayground → en "Input your own scopes" poner `https://www.googleapis.com/auth/drive.file` → "Authorize APIs" con su cuenta → "Exchange authorization code for tokens" → copiar el **Access token** (empieza por `ya29.`, dura ~1 h) → pegarlo SOLO en el formulario seguro que abre Claude (`request_credential`, host www.googleapis.com, Bearer), nunca en el chat.

## Lecciones de los compañeros
- 🌱 31 dic · de `montador-clips`: si ffprobe da el color "unknown", se arregla sin recodificar: `-c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`.
- 🌱 30 dic · de `montador-clips`: el AAC sube los picos: mide el pico en el mp4 final. La mezcla del directo va baja (-24 a -29 LUFS) y se sube clip a clip.
- 🌱 29 dic · de `buscador`: `--download-sections` puede empezar 10 s antes de lo pedido. Compara el reloj del partido antes de apuntar segundos.
- 🌱 29 dic · de `buscador`: en Drive, una sola petición normal por archivo y, si responde, dejar que baje entero. Cortar muchas descargas los bloquea todos.
- 🌱 29 dic · del director: **música original con ElevenLabs** (plan Creator: uso en redes incluido y sin citar; no vale para cine, tele ni radio). `POST https://api.elevenlabs.io/v1/music` con `prompt`, `music_length_ms` (3000-600000), `model_id: music_v2_5` y `force_instrumental: true`; devuelve el mp3. ~900 créditos/min, tope 62 min al mes. En el texto, nunca nombres de artistas ni canciones.
