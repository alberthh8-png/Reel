# Bajar, transcribir y entregar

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

## Lecciones
- 🌱 29 dic · de `buscador`: `--download-sections` puede empezar 10 s antes de lo pedido. Compara el reloj del partido antes de apuntar segundos.
- 🌱 29 dic · de `buscador`: en Drive, una sola petición normal por archivo y, si responde, dejar que baje entero. Cortar muchas descargas los bloquea todos.
