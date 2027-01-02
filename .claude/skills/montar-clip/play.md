# Clips de grabación normal y de la Play

## Encuadre
- **`crudo.py`, `"camino"`:** el encuadre y el zoom siguen la acción. Con cámara lenta solo en el golpe, a Albert le gustaron los 6 clips del 28 dic a la primera. Plantilla: `configs/vod24/preparar_clips.py`.
- **Zoom a los subtítulos del juego:** `"zoom": [1.75, 960, 1005-540/1.75]` en `crudo.py`. Para que se lean, recorta el 1080p; ampliar el 720p los deja borrosos.
- **Recopilaciones de capturas de consola:** sin cámara ni título (el título fijo de antes ya no va), `"alejar": 1.25` (Albert: "se recortaba demasiado"), `"box"`/`"crop_x"`, sonido del juego en estéreo (`recopilacion_consola.py`).

## Clips de consola sin su voz
- Sonido **original del juego en estéreo**, sin música ni efectos, solo loudnorm, pegado con `-c:v copy`. Sin subtítulos, sin voz grave ni whoosh (`"suave": true`). Encuadre que sigue al personaje: `"crop_x"` y `"sin_cam": true`.
- **Quitar su voz:** `separate_stems` de Higgsfield (htdemucs). Audio original intacto y **solo donde habla él** (palabras de Scribe ±0,2 s, fundidos de 60 ms) el stem sin voz (`audio_sin_voz.py`). Comprobar con Scribe que no queda su voz.
- **Antes, medir el juego frente a su voz:** en las capturas con micro del 22 nov el juego estaba 17-34 dB por debajo y al subirlo sonaba robotizado. Albert se quedó con los clips **sin audio**. Si está muy bajo: avisar y pedir la captura sin micro (PS5: Ajustes → Capturas y emisiones → Capturas → sin "Incluir el audio de tu micrófono").
- **Quitar la música de la radio dejando el juego** (30 nov, clip del drift): `separate_stems` modo **four**. Motor y derrapes caen sobre todo en **other** y **bass**; la radio en vocals, drums y parte de bass/other. Mezcla que funcionó: other + bass + drums solo donde no hay bombos (energía <150 Hz por cuartos de segundo) + vocals solo en la frase del juego; estéreo + loudnorm. Comprobar con Scribe (`tag_audio_events`: "motor", no "música").
- **Clip del drift (30 nov):** Albert lo quiso **desde el principio original** y cortado justo antes de la escena del taller, con zoom al diálogo "¿Entras?". Lección: no recortar el arranque si no lo pide; acabar en el remate de la partida. El zoom a una zona fija (`"zoom_zona"`) y los fotogramas a 1920x1080 no están en `compilacion.py`: el cambio está guardado en `albertesonrrei/parches/zoom_zona_drift.patch` (`git apply`) por si vuelve a hacer falta.

## Lecciones
- 🌱 31 dic · tuya: letreros del juego: con objetivo activo, ventana desde y=100 (zoom 1,40, y 486); en peleas, revisa la franja baja cada 0,2 s («L1 CUCHILLO»). `blackdetect` con `d=0.01`: un fotograma negro suelto se escapa.
- 🌱 31 dic · de `critico`: si el remate depende de algo pequeño (la granada del 12), síguelo con zoom de la mano al golpe. Texto blanco del juego = voz que se oye; gris = de fondo. Que esté escrito no asegura que suene: pasa Scribe.
- 🌱 31 dic · tuya: **clips de la Play con título y subtítulos con emoji: `configs/play31/montar.py`** (uso en la cabecera). Ventana y=60-880 del 1080p: deja fuera los subtítulos pequeños (y≈885-955) y el minimapa.
- 🌱 31 dic · tuya: el texto español se lee del propio juego (tira de la franja de abajo, 5 fotogramas/s) y Scribe solo pone los tiempos. Al final, Scribe al vídeo terminado: enseña la sincronía y lo escrito que no se oye.
- 🌱 31 dic · tuya: en los GTA de la Play, recortar 1573x885 desde arriba quita a la vez subtítulos y minimapa, sin difuminar (`configs/bucle_directo/montar.py`).
- 🌱 31 dic · tuya: en un bucle, funde los últimos 0,5 s con el medio segundo anterior al primer trozo. El salto de la unión queda igual que entre dos fotogramas seguidos.
- 🌱 30 dic · de `buscador`: en Need for Speed, el puesto (arriba a la izquierda) y el velocímetro (abajo a la derecha) cuentan el chiste: zoom a ellos.
- 🌱 29 dic · tuya: en cinemáticas, el recorte y=60-955 del 1080p deja fuera las franjas negras y los subtítulos del juego. En planos de dos, ventana grande sobre fondo desenfocado (`configs/largo_gta/preparar_final.py`).
- 🌱 29 dic · de Albert: si la radio dice algo gracioso, la radio es el chiste: subtitúlala y no la cortes. Lo que estorbe en la imagen (menús) se tapa con cámara lenta de lo de antes (`radio_seguida()` en `configs/vod24/preparar_clips2.py`).
- 🌱 1 ene · tuya: si Scribe no entiende una voz lejana, saca la franja del subtítulo del juego a 10 fotogramas por segundo: el hueco entre dos textos iguales marca el corte.
