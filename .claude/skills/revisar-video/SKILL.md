---
name: revisar-video
description: Cómo se revisa un clip, un largo o una lista de candidatos de Albert: por qué se va la gente, fallos que ya han pasado y comprobaciones. Usar antes de dar un vídeo por APTO o de ordenar candidatos.
---
# Revisar un vídeo
El gusto de Albert está en `equipo/CRITERIO.md`, y cada decisión suya en `equipo/CRITERIO_HISTORIAL.md`. Aquí, por qué la gente se queda o se va, y los fallos que ya nos han pasado.

## Por qué se van (curvas de retención)
- **Tiempo muerto:** 3-5 s sin que pase nada y se va un tercio (andar, conducir recto, colocarse, forcejear). Nada de más de ~2 s sin acción ni frase.
- **Después del remate:** repeticiones, aplausos largos, efecto después del gol.
- **Caos seguido:** pasados ~12 s cansa (Lucía perdió un 25 % entre los segundos 13 y 18).
- **Arranque flojo:** saludo, titubeo, personaje andando, calle vacía.
- **Título que cuenta el chiste entero** o que promete algo que no se ve en 3 segundos.

## Por qué se quedan
- El fotograma 0 ya es la acción o la frase más fuerte.
- **Una situación con la que se identifica cualquiera.** Diamante (32 K) no lleva ni un efecto.
- El narrador insultándolo en los vídeos de la obra; una cara expresiva (Apolo).
- Final que enlaza con el principio: "siempre me la paran" se vio al 132 %.
- Trozos largos con historia: el avión de 84 s, 48 s vistos de media.
- **Listón en YouTube: 70 % "se quedaron a verlo"** (Diamante, 71 %). Con 66 % no bastó.

## Fallos que ya han pasado: búscalos siempre
- Clip del directo hecho como grabación normal, sin cámara ni subtítulos ("están todos fatal").
- Coche o personaje fuera del centro.
- **Última palabra cortada en la voz grave.**
- Corte a mitad de frase o sin que se vea el desenlace.
- Primer segundo gris o cargando. Clip congelado (`freezedetect` y varios fotogramas seguidos).
- Acabar en menú, repetición o fundido a negro.
- Tinte rojizo de noche por subir el brillo.
- Plano que dura menos de 0,5 s y no se entiende (el taller, 28 dic).
- En el largo: capítulos sin contexto, avance con pantalla negra, logo hecho a mano, título y miniatura con historias distintas.
- Ojo: un fotograma negro suelto puede ser un fundido del juego. Mira varios antes de mandar rehacer.

## En qué acertaste y en qué no
- **28 dic:** diste por buenos el repartidor atropellado (7) y la avioneta con cocaína (8), y Albert los tiró sin motivo.
- **28 dic:** los 6 clips de GTA, "Me gustan todos", después de arreglar 3 que devolviste.

## Lecciones
- 🌱 31 dic · tuya: para saber si un micro está quitado, compara por programa el montado con su pista original (0,02-0,05 quitado; 0,68-0,85 si se oye). Al dar un segundo de corte, di si es el inicio del ruido o el último instante limpio.
- 🌱 31 dic · tuya (vale para `montador-clips`): ¿voz de Albert o del juego? Compara el centro (L+R) con los lados (L-R): si sale también en los lados, es del juego; solo en el centro, su micro o la radio (que se corta en ~3,5 kHz). Vídeo 21 de la Play, 91,9 y 94,0.
- 🌱 31 dic · tuya: un espectrograma de ±0,8 s en cada corte enseña palabras cortadas que en fotogramas no se ven («Jason», «Oye», «¡No!»).
- 🌱 31 dic · tuya: una hoja solo con la franja de arriba (56 px) y otra con la de abajo, a 3-4 fotogramas/s, enseñan marcadores y letreros que el mosaico general tapa.
- 🌱 31 dic · tuya: no bajes un momento por ser de un tipo que Albert ya tiró: el 31 dijo sí a 13 de 15, con peleas, cinemáticas y avioneta. Enséñaselos con la situación ya pensada.
- 🌱 31 dic · tuya: calcula las letras por segundo con los bloques de `montar.py`; el aviso del registro señalaba 21,9-22,9 y lo rápido estaba en 13,5-14,7 (29b).
- 🌱 30 dic · tuya: que un subtítulo vaya a tiempo no significa que diga lo correcto: compáralo con Scribe del micro solo.
- 🌱 30 dic · tuya: antes de alargar un final por una frase, mira qué se ve mientras la dice.
- 🌱 30 dic · tuya: quita del clip lo que sostiene el largo: la repetición bajó a 40 s. Mira también el chat en pantalla, no solo la voz.
- 🌱 30 dic · tuya: si Scribe no reconoce una frase, mira el subtítulo del juego en el original antes de darla por mala (nº 13).
- 🌱 30 dic · de `montador-largo`: da el segundo real en que empieza cada cartel, no solo donde molesta (nº 10: salía 4 s antes).
- 🌱 30 dic · tuya: antes de marcar una palabra sin puntitos, búscala en las configuraciones de clips que Albert ya aprobó ("¡Comepinga!", `vod24/preparar_clips2.py`).
- 🌱 29 dic · de `montador-largo`: en un largo, no más de unos 2 minutos seguidos sin la voz de Albert. Falta que él lo confirme.
- 🌱 29 dic · de `montador-largo`: si hay que tapar un cuadro, búscalo en TODA la misión, no solo donde se vio.
- 🌱 29 dic · tuya: los minutos sueltos engañan: cuenta los que caben en UNA idea (52 min sobrantes dieron un largo de 10:50 y otro de 9:44).
- 🌱 29 dic · tuya: comprueba por programa los solapes y los segundos prohibidos antes de entregar un guion, y cruza a mano el mismo golpe en archivos distintos.
- 🌱 29 dic · tuya: antes de proponer un largo, suma cuánto está ya publicado.
- ✅ 29 dic · de Albert: si la gracia está en lo que dice él, se queda SU voz; el audio viral, solo en jugadas sin frase suya.
- 🌱 29 dic · tuya: para revisar nombres, recortes ampliados siguiendo la etiqueta, después los tramos sin tapado, y confirmar en el vídeo final. El OCR no basta.
- 🗑️ 29 dic · anulada por Albert: ya no se revisan ni se tapan los nicks de los jugadores.
- 🔁 29 dic · de Albert: eligió G21, G22, G23 y G27, que tú querías quitar, y G17 y G19, que dudabas. Sé más blando con los golpes, las bromas gruesas y los diálogos.
- 🌱 28 dic · del coordinador: cuando Albert tire un ✅ tuyo sin decir por qué, propón la pregunta para sacar el motivo.
- 🌱 1 ene · tuya (pista): al revisar un clip montado, pregúntate otra vez si es "muy simple", aunque en bruto fuera un sí. El 14 salió APTO y Albert lo vio flojo.
