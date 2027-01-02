---
name: montar-clip
description: Cómo se monta un clip corto vertical de Albert (directo, GTA o grabación de la Play, Rocket, obra): reglas, encuadre, subtítulos, voz grave y scripts. Usar antes de montar o corregir cualquier clip.
---
# Montar un clip corto
Carga `taller` si vas a transcribir o renderizar. **Lee solo el archivo que toque:**
| Encargo | Archivo |
|---|---|
| Clip del directo (cámara, voz grave, memes, `compilacion.py`) | `directo.md` |
| Grabación normal o de la Play (solo juego, `crudo.py`, `play31/montar.py`) | `play.md` |
| Rocket: salvadas, audio viral, tapar cosas en movimiento | `rocket.md` (si es del directo, también `directo.md`) |
| Vídeo de su trabajo | `obra.md` |

## Reglas vigentes
- **SIN títulos, textos ni emojis en el vídeo (Albert, 20 dic): el título lo pone él.** Solo subtítulos. Manda sobre cualquier receta de abajo.
- **Dos tipos, nunca mezclados:**
  - **Directo** (su cámara y su voz): `compilacion.py`, siempre con cámara, subtítulos karaoke y voz grave + efecto de cara.
  - **Grabación normal** (solo juego): `crudo.py`, en crudo, con el sonido del juego y zoom a los subtítulos del juego.
- **Por red:** YouTube, `"juego"` (nunca pantalla partida). TikTok e Instagram, `"juego"` o `"partida"`: 2-3 por directo en partida, sobre todo reacciones de GTA.
- **Duración:** historias, lo que necesiten (30-85 s) sin tiempo muerto; un solo chiste, 18-22 s; microclip de 10-15 s (Rocket, 8-15) solo si se entiende entero. Caos seguido, 12 s como mucho.
- **Ritmo:** fotograma 0 = la situación; nada de más de 2 s sin acción ni frase; trayectos cortados o a ×2; si se puede, el final enlaza con el principio.
- **Cortes con aire:** ~1 s antes y ~2 s después, con SU reacción y nunca la repetición. Frases completas. El desenlace se tiene que ver.
- **Voz grave "E" en UNA frase** (el insulto o el humor negro). En la pantalla partida de GTA para TikTok e Instagram, 2-3.
- **Efectos de cara:** vórtice, aplastada e hinchada, cambiando de un clip a otro, a la vez que la voz grave. `temblor` solo cuando se enfada. Ningún otro.
- **Insultos y humor negro, todos.** En los subtítulos, puntitos en lo malsonante.
- **Rocket del directo:** como cualquier clip del directo. La fórmula de Instagram (13-21 s, rabia o charla con el colega, corte en seco en el grito) solo si la pide.
- **Rocket con audio viral (29 dic, lo pidió él):** fuera el sonido del directo y encima un audio de TikTok de peleas, gritos o insultos que case con la jugada, con su cara y el audio subtitulado. Plantilla: `configs/vod28/preparar_audio_viral.py` (cada frase cae en su segundo).
- **Rocket "en crudo" para TikTok:** jugadas casi sin editar, con su sonido. El audio viral lo pone él.
- **Excepciones que pidió él (29 dic):** en GTA con diálogo, **subtítulos grandes con un emoji al final** según lo que digan; y una **frase suya escrita arriba** cuando él la da ("No sé por qué los NPC me odian tanto… / Yo conduciendo:", "La misión más rara que he hecho"). Plantilla: `configs/vod24/preparar_clips2.py`.
- **Zoom a los textos de abajo cada vez que habla alguien** (29 dic), si no van ya en grande.
- **Recopilaciones:** como mucho efectos y música de fondo bajita.
- **Solo con su sí en el boceto:** narrador, y lo que lleva algo encima del vídeo ("Top 3", mensajes del chat). Las imágenes de memes, en los del directo, ya las pide él (30 dic): `"memes"` en el cfg.

## Lecciones que valen para todos los clips
- 🔁 31 dic · de `critico`: **ninguna frase mordida.** En cada corte, espectrograma de ±0,5 s y la hora a la que el juego pone y quita su subtítulo; mira también gritos de fondo y radio de la policía. Pasó en 5 de 7 clips. Varios trozos seguidos de menos de 1 s, mejor uno continuo.
- 🌱 31 dic · tuya: si un menú corta la frase, alarga solo el sonido encima de la imagen siguiente; el mismo truco suma un fondo (`lluvia()` en `play31/clips_61214.py`). Al bajar o parchear su voz, pon debajo ambiente del mismo vídeo.
- 🌱 31 dic · del director: dos montadores no tocan `montar.py` a la vez, y el informe se entrega cuando el render ha acabado.
- 🌱 31 dic · de `critico`: no corrijas una palabra solo por gramática (26: «loquita» pasó a «loquito» sin prueba). Si dudas, deja lo que oyó Scribe y pregunta.
- 🌱 30 dic · de `critico`: Scribe adelanta la primera palabra tras un silencio (hasta 2,4 s) y el subtítulo destripa el golpe: compara cada palabra con el micro antes de renderizar. El primer trozo empieza 0,1 s antes de la primera frase buena, y el final deja 0,2-0,25 s tras la última palabra.
- 🌱 30 dic · de `montador-largo`: mide las letras por segundo de los subtítulos antes de renderizar y acorta lo que pase de 25-26: en la hoja de fotogramas no se nota.
- 🌱 29 dic · tuya: imagen y sonido por separado desde el primer render: cambiar la música no obliga a repetirlo. Antes de poner música, mira el espectrograma por si el juego ya lleva.
- ✅ 29 dic · de Albert: si la gracia está en lo que dice él, se queda SU voz; el audio viral, solo en jugadas sin frase suya.
- 🌱 29 dic · de `critico`: subtítulos por encima de y≈1550 y sin pasar de x≈930; más abajo pueden taparlos la descripción y los botones de TikTok. Medida aproximada: falta verlo en el móvil con Pepe.
- 🌱 29 dic · tuya: para añadir título o subtítulos a un clip aprobado, rehaz solo la imagen y copia el audio (`-c:a copy`). Con título de tres líneas, baja el juego 155 px.
- 🌱 29 dic · de `critico`: si Scribe duda de un nombre propio, no se escribe ("Fran").
- 🌱 29 dic · tuya: tapa el nombre hasta que sale de la pantalla, no hasta el gol. Para arreglar un clip ya aprobado, trabaja en copia y compara el md5 del audio.
- 🌱 29 dic · de `critico`: el subtítulo no enseña el remate antes de que suene, y no se cambia el orden de una narración (`r_alexis_fallo`).
- 🔁 29 dic · de Albert: en GTA vuelve a querer **título escrito arriba**, siempre suyo y con situación ("Cada vez que…", "A veces solo me apetece…", "Mi carrera promedio:"). Pregúntaselo en cada boceto; no lo inventes.
- 🌱 29 dic · de Albert: **guarda la sorpresa para el final**. No enseñes el coche destrozado antes del remate.
- 🌱 28 dic · de `critico`: un plano clave de menos de 0,5 s no se entiende (el taller). Déjalo respirar.
- 🌱 28 dic · de `critico`: la cámara lenta, solo en el golpe; en el resto sobra (el taxi).
- 🌱 1 ene · de Albert (pista, 1 caso): si el momento acaba en una frase graciosa, corta al terminarla. En el 1 de la Play quitó los 7 s que venían detrás.
