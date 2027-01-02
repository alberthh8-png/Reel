---
name: montar-largo
description: Cómo se monta un vídeo largo de YouTube de Albert (20-25 min del directo, o acción de GTA 6): estructura, capítulos, narrador Leónidas, música y render. Usar antes de planear o montar un largo.
---
# Montar un vídeo largo
Carga `taller` antes de renderizar. **Cuando toque:** `render-y-narrador.md` (Leónidas, scripts, marco, render) y `lecciones.md` (casos del largo de GTA 6: cortes, canciones, subtítulos).

## Reglas vigentes
- **Un solo largo por directo**, de un juego, de **20-25 min con lo mejor de todo el directo**.
- **Empieza el NARRADOR** (Leónidas, `YKrm0N1EAM9Bw27j8kuD`, con insultos) contando "los planes del Alberte" sobre cortes rápidos, con el juego sin la voz de Albert, y la portada al final. Sin avance suelto ni saludo delante: el saludo va después del primer capítulo.
- **Final:** tarjeta "SUSCRÍBETE · DALE LIKE · PÁSASELO A TUS AMIGOS" con logo, música y narrador.
- **Cada capítulo: planteamiento → momento → desenlace.** Ningún tramo suelto. Un capítulo por contexto.
- **12-13 frases en voz grave**, con vórtice a la vez.
- **Música solo en algunos momentos**, sin locuciones dentro de la canción.
- Título = UNA historia concreta. Título y miniatura cuentan lo mismo.
- Logo oficial del juego en el marco, sin tocarlo.
- Si él pone el título de un capítulo, se usa tal cual.

## Cómo funciona de verdad
- Casi sin alcance: 2-114 visitas, y la mitad se va en el primer minuto. El que mejor retuvo (~60 %) duraba 16 min y contaba una historia. Por eso los clips van primero.
- Las visitas que le llegan vienen de los Shorts con "vídeo relacionado". YouTube aún no se lo deja poner (13 dic).
- El 23 % lo ve en la TV: textos grandes.

## Capítulos y zooms
- **Cada capítulo: planteamiento → momento → desenlace** (queja principal del 4 dic). Si el contexto está lejos: trozo de contexto + corte + momento. Ejemplos: la señora que llora antes de pegarle, "nos tapamos la carita, entramos aquí" antes de la joyería, ver el atropello, entrar al banco con el lanzagranadas, "¿escuchan un pedazo de rugido?" antes de Bigfoot.
- **Un capítulo por contexto (Albert, 6 dic):** si algo pasa dentro del mismo atraco o la misma huida (el gato dentro del banco del puro), va en el MISMO capítulo con un corte, sin rótulo nuevo.
- **Zoom al chat** cuando un mensaje le hace reír, máximo 2 por tramo (con 3, `zoompan` falla).
- **Zoom al gameplay** cuando pasa algo lejos o pequeño o cuando él señala algo: `zoom_juego=[(t, dur, cx, cy, zoom)]` (centro en 1280x720, zoom ~1.8-1.9, ~3 s).
- **Marco de la cámara:** neón de azul eléctrico a morado, esquinas redondeadas, píldora con Twitch + "albertesonrrei" (`marco_cam.py`). **Logo OFICIAL del juego** (el wordmark "GTA 6" hecho a mano le pareció horrible): `logos/gta6_oficial.png` (de raw.githubusercontent.com, homarr-labs/dashboard-icons; jsdelivr está bloqueado), `--logo_alto 0.42` para logos cuadrados. Si un tramo es de otro juego (el saludo), `marco_tramos` con marco sin logo.
- **El chat se queda visible** (decisión del 30 nov); de la referencia de Auron solo se toma la cámara pequeña a la izquierda con marco.
- **Música en el directo:** no se quita; solo se evitan tramos de más de ~3-5 s con solo música. Si una reclamación de Content ID bloquea un vídeo, separar la música con `separate_stems`.
- **Capítulos en la descripción:** calcularlos con la duración real de cada tramo (avance primero, luego s00, s01…).

## Lo que ha dicho Albert y lecciones que valen siempre
- ✅ 30 dic · de Albert: en Leónidas, **nada de chistes de fontanero** ni de una metáfora repetida ("no me gusta que haya tantas referencias"). El chiste sale de la jugada, sus fakes y su ego. Llévale 3 opciones por frase, ya medidas.
- 🌱 30 dic · de `montador-clips`: para tapar el chat sin cortar la cámara (escena del 29 dic): x 0-530, y 564-1054 en 1080p.
- ✅ 30 dic · de Albert: en el largo del directo del 29 dic, Leónidas **comenta de fondo de vez en cuando** según avanza la historia, no solo en la intro.
- ✅ 30 dic · de Albert: en el largo, los tramos de una misma historia van **seguidos, en cadena, y siguiendo la cronología de la grabación**. La v2 estaba "muy desordenado todo": choques del mismo coche negro repartidos por el vídeo. Manda sobre lo de alternar día y noche o separar escenas parecidas.
- ✅ 30 dic · de Albert: la música del juego **se queda, aunque tenga copyright** (30 dic: "no generamos nada con el canal… lo único que nos interesa son las visitas y la música ayuda mucho"). No se corta ni se cambia un momento por llevar canción. Única excepción: `n4` 7486-7618, por la letra (límite de contenido). Manda sobre las lecciones de abajo que dicen de quitar canciones.
- 🌱 30 dic · de `critico`: al quitar un trozo, mira qué momentos quedan pegados (se juntaban dos carreras oscuras).
- 🌱 30 dic · tuya y de `critico`: mide las letras por segundo antes de renderizar (`muestra_accion.py --plan`) y acorta lo que pase de 25-26. Límite sin confirmar por Albert.
- ✅ 29 dic · de Albert: el largo tipo "funny moments" de grabaciones va **sin narrador** y sin frases en pantalla. Solo acción (peleas, caídas, choques, carreras) con zooms. La regla del narrador es para los largos de un directo.
