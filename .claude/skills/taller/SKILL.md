---
name: taller
description: El ordenador de Albert y lo técnico común: un render a la vez, Windows, ffmpeg, pistas de OBS, Scribe, ElevenLabs, descargas de Twitch y Drive y entregas. Usar antes de renderizar, transcribir, bajar o entregar vídeos.
---
# Taller: ordenador y técnica común
Para bajar vídeos, transcribir con Scribe o entregar por Drive: `bajar-y-entregar.md`.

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

## Lecciones
- 🌱 31 dic · de `montador-clips`: si ffprobe da el color "unknown", se arregla sin recodificar: `-c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`.
- 🌱 30 dic · de `montador-clips`: el AAC sube los picos: mide el pico en el mp4 final. La mezcla del directo va baja (-24 a -29 LUFS) y se sube clip a clip.
- 🌱 29 dic · del director: **música original con ElevenLabs** (plan Creator: uso en redes incluido y sin citar; no vale para cine, tele ni radio). `POST https://api.elevenlabs.io/v1/music` con `prompt`, `music_length_ms` (3000-600000), `model_id: music_v2_5` y `force_instrumental: true`; devuelve el mp3. ~900 créditos/min, tope 62 min al mes. En el texto, nunca nombres de artistas ni canciones.
