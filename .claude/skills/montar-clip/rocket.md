# Clips de Rocket League

## Lecciones
- 🌱 29 dic · tuya: subtítulos a y=1450-1550, en grupos de 780 px como mucho y con fondo oscuro suave; si no caben, se parten (nunca letra menor de 82). El encuadre se elige para que menús y carteles queden fuera de esa franja (`preparar_var_real.py`).
- 🌱 29 dic · tuya: los subtítulos a tamaño 72 en la franja de abajo no se notan: Albert los pidió en un clip que ya los tenía. A 112, con sombra y dentro de la parte baja del juego (`configs/vod28/preparar_var_titulo.py`). Falta saber si los quiere así en todos.
- 🌱 29 dic · tuya: antes de empalmar un audio, mira el espectrograma (`showspectrumpic`); si queda un hueco, rellénalo con público limpio del mismo audio y fundidos de 20-40 ms. Después, pasa Scribe al vídeo terminado.
- 🌱 29 dic · de `critico`: la franja del cartel del gol, de lado a lado (hasta x=1280): entra más ancho en los primeros fotogramas. Tapa el nombre también fuera del encuadre, por si se mueve el recorte.
- 🌱 29 dic · tuya: para seguir una etiqueta, posiciones a mano cada 0,25 s y afinar con `cv2.matchTemplate`; en los giros bruscos, a mano fotograma a fotograma.
- 🌱 29 dic · tuya: para quitar tiempo muerto con un audio seguido, quita lo mismo de imagen y de audio, cada uno en su sitio: la imagen donde no pasa nada y el audio en un silencio.
- 🌱 29 dic · de `buscador`: el OCR no basta para tapar un nombre. Franja fija en el cartel del gol (x 330-940, y 200-260 en 1280x720) y en los avisos, y la etiqueta a mano.
- 🌱 29 dic · de `buscador`: el nombre de un jugador sale en cuatro sitios: aviso de arriba a la derecha, chat del juego arriba a la izquierda, cartel del gol y etiqueta del coche.
- 🌱 29 dic · de `critico`: en una salvada **la portería tiene que verse** en el vertical; el recorte fijo la dejó fuera (`r_calma_salvada`).
- 🌱 29 dic · tuya: Scribe coloca mal los gritos (en `pepe.wav`, 0,6 en vez de 2,4). Mide el volumen cada 0,05 s antes de sincronizar.
- 🗑️ 29 dic · anulada por Albert: ya **no se tapan los nicks** de nadie (ver `equipo/CRITERIO.md`). La receta para tapar algo en movimiento sigue en `configs/vod28/preparar_audio_viral2.py`.
- 🌱 29 dic · de `buscador`: el cartel del juego sale después de la jugada (contacto en 8003,4 y cartel en 8005). Sincroniza con el contacto visto en fotogramas.
- 🌱 29 dic · de `tendencias`: con audio viral, el toque del balón cae DENTRO del grito, ni antes ni después ("Aquí no ha entrado ni Dios": despeje en el 4,5, grito de 3,2 a 7,1).
