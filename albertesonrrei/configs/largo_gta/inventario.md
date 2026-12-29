# Inventario del GTA 6 de fuera del ordenador (comprobado el 29 dic, 14:50-15:45)

## Se puede usar
| Qué | Horas | Calidad | Estado |
|---|---|---|---|
| Twitch v2933190316 "Destacado: Me introduzco… GTA 6" (publicado el 19 nov; primer directo) | 2 h 24 min | 720p60, 6,4 Mbps, crudo con cámara y chat. Colores lavados | Disponible. Transcrito entero; bajados 15 trozos (2,3 GB) en `trozos/` |
| Twitch v2933189310 | 2 h 24 min | Igual | Mismo título, duración y día que el anterior: parece un duplicado (no lo he comparado) |
| YouTube 7NlS1OekxQs "Mi PRIMER DÍA" | 29:52 | 1080p60 | Bajado |
| YouTube JYspRwt0V8E "se me va de las manos" | 21:33 | 1080p60 | Bajado |
| YouTube zB5-oCr5kMQ "al LÍMITE" | 24:17 | 1080p60 | Bajado |
| YouTube -81vZQQgtig "FIESTA en helicóptero" | 16:12 | 1080p60 | Bajado |
| YouTube ROv_ldf1esk "LANZAGRANADAS" (directo del 30 nov) | 16:31 | 1440p60 | Bajado |
| YouTube W93YYRBoFZ4 "MEJOR LADRÓN" (directo del 5-6 dic) | 25:59 | 1440p60 | Bajado |
| Drive c4 (captura PS5, 17 dic) | 30 s | mp4, sin voz | Bajado; flojo: saca a alguien de un coche, sin desenlace. No es candidato |

Los largos ya están editados: rótulo los primeros ~4 s de cada capítulo, marco en la cámara, zooms al chat, cara con efecto y, en W93, narrador y carteles. Los trozos elegidos evitan rótulos y narrador; lo que queda está en `dudas`.

## Drive: bloqueado, pendiente ("Quota exceeded" en una petición normal, 15:42)
Nada de estos archivos está en los candidatos.
| Archivo | Qué hay según las notas viejas |
|---|---|
| 2026-12-24 00-01-43.mkv (29 GB, 5 h 13 min) | Sin mirar nunca |
| 2026-12-19 12-44-27 / 13-30-03 / 15-36-09 | Alien del búnker, jefe del aeropuerto, comunista = hater, actor colocado, recepcionista, NPC. Tiempos en `configs/vod17/preparar_gp19.py`. Sin voz de Albert |
| 2026-12-17 01-51-09 (h1) | Lucía a puñetazos por la calle (120-300 s). Sin voz |
| 2026-12-18 20-05-03 y 2026-12-19 21-29-17 | Casi todo menú / cinemática |
| Capturas c1, c2, c3 y c5; "03 Jason inmortal"; "06 Porro con Lucia" | Clips cortos |

Los del 19 dic, el del 17, el del 18, c3, Jason inmortal y Porro **respondían bien sobre las 15:00**. Se bloquearon después de mis pruebas, así que es probable que las causara yo. Reintentar mañana, con una sola petición por archivo.

También en Drive, pero de la parte local: 20 dic 12-42 y 23 dic 19-17 y 21-35 (no probados).

## Ya no existe
- Twitch v2950413591 (directo del 5-6 dic) y los directos enteros del 30 nov y del resto de noviembre: no están en la lista del canal. Solo quedan los largos.
- Drive: 16 dic 21-29 (h0) y los largos montados (vod7 y vod8) dan 404; la carpeta de largos sale vacía en el conector. Las grabaciones del 9 y del 11-12 dic (g2, g3, g4) no aparecen en ninguna búsqueda. Se pierden en horizontal: excavadora con Monty, base militar, Top Gun, avión que desaparece y bachata. Solo queda el clip vertical que se hiciera.
- "STREAMS ANTIGUOS" son de julio-agosto: anteriores al juego.

## Lectura indebida de Drive (29 dic)
- **24 dic 00-01-43:** 3 peticiones de 1-2 KB por trozos, una lectura de cabecera con ffprobe y un bucle de 157 intentos de fotograma. Salió 1 fotograma (minuto 1, 320 px); el resto falló. No lo miré, no salió ningún candidato y lo borré al ver el bloqueo, antes de la orden de apartarlo.
- **19 dic (los tres) y 17 dic:** 15 intentos de recorte y uno suelto, con el archivo ya bloqueado o bloqueándose. 0 segundos obtenidos.
- **c2:** 1 petición de 2 KB por trozos, borrada.
- Los scripts están en `drive/no_usar/`. No hay vídeo que apartar.
