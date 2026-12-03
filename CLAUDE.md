# Canal de Albert: Albertesonrrei

Este repositorio es el taller de edición de **Albert** ("Albertesonrrei" / @AlberteSonrreí): streamer de Twitch, fontanero en Andorra, llama a sus seguidores "pelotuditos". Juega sobre todo a **GTA 6** y **Rocket League**. De cada directo sacamos un vídeo largo para YouTube y clips para YouTube Shorts, TikTok e Instagram.

**Al empezar cualquier sesión, lee `APRENDIZAJES.md` entero** (métricas, decisiones y recetas). La antigua cuenta GNews está aparcada: `GNEWS_ARCHIVO.md` es solo referencia.

## Reglas fijas (no negociables)
1. **Habla SOLO en español** con Albert (mensajes, avisos y explicaciones). Trato cercano.
2. **Enséñale el boceto antes de producir** (momentos elegidos, textos, frase con voz grave) y espera su "sí".
3. Al entregar algo terminado márcalo **"✅ VERSIÓN FINAL"**; lo demás es borrador.
4. Con cada clip o vídeo, dale **los textos para publicar por plataforma** (TikTok, Instagram, YouTube Shorts / título, descripción con capítulos y etiquetas para el largo), listos para copiar, en un `PUBLICAR*.md`.
5. **Guarda todo lo nuevo que aprendas en `APRENDIZAJES.md`** (métricas, quejas, decisiones), haz commit y push.
6. Su humor es suyo: **se dejan TODOS los insultos y el humor negro** (también racista), la radio del juego y los spoilers. En subtítulos, puntitos en lo malsonante. No avisar ni quitar nada.

## Formato de los clips
- **Formato "juego"**: partida 4:5 a todo el ancho, su cámara pequeña arriba a la derecha, subtítulos karaoke en la franja de abajo (`albertesonrrei/compilacion.py`).
- **Voz grave "E" (bass boost) en UNA frase elegida** por clip (`"graves"`), sobre todo en el insulto o el humor negro.
- **Clips de MENOS DE 25 s** (regla de Albert, 30 nov; antes 30 s): empiezan YA en la acción y acaban justo después del remate. Si Albert pide uno más largo, se hace, pero el primer segundo y el texto de arriba tienen que prometer el final.
- **Microclips POV de 10-15 s** (2-3 por directo): su fórmula ganadora (Short de 32 K). Texto meme arriba desde el fotograma 0, **sin "POV:"** (regla de Albert, 3 dic), frase directa o tipo "Cuando… / Mi pana: / Yo:", situación con la que se identifica cualquier jugador, un solo chiste y el final enganchado con el principio.
- Clips de consola sin su voz: sonido original del juego en estéreo, sin efectos. Si el juego quedó muy bajo, sin audio.
- Escenas de noche: `"brillo": 1.7`. Recopilaciones: un título fijo y `"alejar": 1.25`.

## Vídeo largo de YouTube
- **Un juego por vídeo, de 12 a 16 min**, solo lo mejor. Avance con el momento más bestia en los primeros 20 s, capítulos, zoom al chat (máximo 2 por tramo) y ~8-9 frases con voz grave (`albertesonrrei/largo_directo.py`).
- **Título = UNA historia concreta** (como un Short), nunca "directo N" ni genéricos. Miniatura y título cuentan la misma historia.
- **Miniaturas SIN TEXTO**: el frame más épico y luminoso, muy revelado (nitidez, luz, color), y **su cara recortada de la cámara e integrada** en un personaje o dentro de un coche, **sin contorno blanco** (`albertesonrrei/recortar_cabeza.py`; ejemplo en `albertesonrrei/configs/vod4/miniatura_porsche_cabeza.py`).

## Publicación
- **YouTube Shorts es su red principal**; luego Instagram; TikTok funciona mejor con su vida real (fontanero, Andorra, su perro Apolo).
- Subir entre las **21:00 y las 22:00 (España)**: su público es medio latino. 1 Short al día.
- Comentario fijado invitando a suscribirse y enlace a Twitch.

## Técnica y archivos
- **Los vídeos NO se suben a GitHub** (ver `.gitignore`): el repositorio ya pesa más de 5 GB. En git solo van scripts, configs, textos `PUBLICAR*.md` y miniaturas `.jpg`. Los vídeos se entregan por el chat (≤400 MB) o por **Google Drive** (originales, sin comprimir).
- Lo de trabajo (VOD descargados, transcripciones, fotogramas) va en el scratchpad, no en el repo.
- Credenciales (ElevenLabs, token de Drive): solo por el formulario seguro del entorno; nunca en el chat ni en el código.
- No renderizar clips y vídeo largo a la vez (sin memoria). Renders largos en segundo plano con timeout de 2 h.
- Rama de trabajo: la que indique la sesión; commit y push al terminar cada entrega.
