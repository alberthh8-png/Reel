---
name: buscar-momentos
description: Cómo se encuentran los mejores momentos de un directo o grabación de Albert: qué le gusta, qué queda fuera y recetas de OCR, marcador y sonido. Usar antes de buscar clips o capítulos en un vídeo.
---
# Buscar momentos
**Lee solo lo que toque:** `recetas.md` (OCR, goles, explosiones, fotogramas rápidos), `gta.md` (lecciones de GTA y la Play) y `rocket.md` (lecciones de Rocket).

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

## Lecciones que valen siempre
- 🌱 31 dic · de `montador-clips`: antes de proponer un momento del directo, mide cada pista (en `2026-12-31 02-57-38.mkv` el juego está mudo) y busca en la transcripción los nombres que no se pueden oír.
- 🔁 30 dic · de Albert: cuando prueba un truco o un arma, sigue hasta que deja de usarlo: lo mejor venía después del corte (coche naranja y patrullas). De noche, recorta el centro y acláralo para ver los golpes lejanos.
- ✅ 30 dic · del director: **las grabaciones de la Play pueden llevar su micro, con llamadas privadas.** Mira antes el volumen de cada vídeo (su voz da picos de -13 a -21 dB donde el juego va a -40) y no envíes a Scribe nada que parezca una conversación privada; avísalo.
- 🌱 30 dic · de `montador-clips`: mira qué palabra cae en el borde de cada corte, y comprueba que dos momentos que quieras unir sean de la misma carrera.
- ✅ 30 dic · de Albert: la música del juego **se queda, aunque tenga copyright** (30 dic: "no generamos nada con el canal… lo único que nos interesa son las visitas y la música ayuda mucho"). No se corta ni se cambia un momento por llevar canción. Única excepción: `n4` 7486-7618, por la letra (límite de contenido). Un momento con buena canción suma puntos.
- 🔁 30 dic · de Albert y del director: para un largo no busques clips. Los golpes de 5-15 s salieron "demasiado parecidos a los clips". Cruza cada momento con los cortos ya hechos (`configs/vod24/preparar_*.py`) y di cuántos segundos repite.
- 🌱 30 dic · tuya: mira 10 s antes y después de lo ya localizado; suele faltar el remate (corre tras su coche, `n4` 6351).
- 🌱 30 dic · de `critico`: en un choque, empieza 1,5 s antes del impacto, y cruza cada candidato con lo que Albert ya descartó en `PLAN_PUBLICACION.md`.
- 🌱 29 dic · de `critico`: apunta los momentos también por tema (fugas, trabajos, vida tranquila), no solo por nota: se ve antes qué largo está casi lleno.
- 🌱 29 dic · de `critico`: lee la transcripción entera del trozo buscando bromas con menores o edad dudosa, no solo la frase clave (F27, 3831).
- ✅ 29 dic · del director: **nunca leer por trozos un archivo de Drive en "Quota exceeded"**: es esquivar el bloqueo. Se apunta como bloqueado y se le pide a Albert por otra vía.
- ✅ 29 dic · de Albert: si la gracia está en lo que dice él, se queda SU voz; el audio viral, solo en jugadas sin frase suya.
- 🔁 29 dic · de Albert: en audios de agobio, cuenta los toques y exige un golpe final. Una salvada de un solo susto "es muy simple".
- ✅ 29 dic · de Albert: "solo con los fotogramas no te sé decir muy bien". Los candidatos se le enseñan **en vídeo**: cortes en bruto a 480p, con su número arriba y juntos por montones (51 momentos, ~2 min de máquina).
- 🌱 29 dic · del coordinador: al sacar fotogramas con `fps=1/N`, la hora sale adelantada hasta N segundos. Usar `select` con `prev_selected_t`.
