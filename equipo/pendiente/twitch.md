# Mejorar el canal de Twitch (2 ene 2027)
**Pedido de Albert:** "centrásemos en mejorar mi canal de Twitch… overlay, alertas, sobre todo emoticonos que no tengo, emblemas para suscripciones… vayan acorde a lo que jugamos". Después: "Quería preparar un tráiler para el canal" (se entiende que el de Twitch; no lo ha confirmado).
**Estado (2 ene, séptima ronda). Gastado: 0 créditos.** Todo lo aprobado está en `albertesonrrei/marca/twitch/LISTO_PARA_SUBIR/`, con la guía `COMO_SUBIRLO.md`. Medidas y pesos comprobados. **Lo sube Albert; falta que lo suba.** Copia para él, sin los de caras: escritorio, `Streams/Canal de Twitch` (con `COMO SUBIRLO.txt` y `TEXTOS DE LOS PANELES.txt`).
- **Aprobado:**
  - Emotes sin caras: **44 Bolazo, 45 Siniestro, 47 Muerto, 49 Botín, 51 Último segundo y 53 Copa** ("me gusta mucho"). Reparto propuesto: suscriptores 44, 45, 47, 6 VAR y 7 Ping; seguidores 51 y 53; bits de 1.000, 49.
  - **Paneles de neón** ("me encantan"), 8 a 320x200. Textos y bio en `PUBLICAR_twitch_paneles.md`.
  - **Emblemas de suscriptor** ("perfectos"): Bestia negra, Deportivo, Supercoche y Leyenda, para 1, 3, 6 y 12 meses.
  - **Escudos de cristal** para los bits y **Albertines**, moneda A.
- **Regla de los emotes (2 ene):** "no quiero que tengan mi cara ni del Apolo", sino lo que pasa en el directo. Los de cara que había elegido antes (1, 3, 4, 20, 23, 24 y 27) están aparte en `con_caras_opcional/`: preguntado dos veces, sin respuesta. No entran en el reparto.
- **Huecos libres:** 3 de seguidores, nivel 2, nivel 3, bits de 5.000 y 10.000, y 5 animados.
- **Descartado:** los demás emotes, la piñata ("dejamos eso aparte", no volver a proponerla), monedas B y C, coches de lado, Tartana y Tuneado.
- **Escena del directo, hecha (2 ene, la pidió él):** `C:/Albert/Grabaciones/escena_obs/` (marco, chat neón, colección para importar, dos vistas previas y `COMO PONER LA ESCENA.txt`). **Falta que la importe y la pruebe**, y su opinión.
  - **Cambios suyos (2 ene):** el chat "que no tenga fondo, que simplemente aparezca ahí en la pantalla debajo de mí"; el neón del marco le gusta; la cámara, a la izquierda y en medio, como ahora. Hecho: **una sola escena, `DIRECTO`**. Su colección "Sin Título" no se ha tocado.
  - Chat propio (`configs/twitch/escena/chat.html`): sin fondo, con contorno negro; **letra 5, Redondita, elegida por él el 2 ene** (Arial Rounded; las otras cinco siguen en `chat.html`, en `ESTILO`, y se rehace con `montar_escena.py`); lee en anónimo, usa sus coches y escudos, y cada mensaje se va a los 90 s. Con el chat lleno, pisa algo del minimapa de GTA. El chat antiguo (StreamElements) se quita recortando 500 px por la izquierda de "Overlay y alertas": **sin comprobar si alguna alerta sale por ese lado**.
  - **La colección .json lleva las claves de StreamElements: nunca a git ni a Drive.** Se rehace con `configs/twitch/escena/montar_escena.py CARPETA`.
  - Su OBS (2 ene): lienzo de 1280x720 a 60 FPS, cámara girada 180° en (287,5; 374).
- **Alertas (2 ene): MONTADAS, falta que las ponga en su OBS y las pruebe.** Pasos: `C:/Albert/Grabaciones/escena_obs/COMO PONER LAS ALERTAS.txt`.
  - **Cómo van:** una página local (`escena_obs/alertas/alertas_neon.html`, fuente Navegador de 1280x720) que lee el chat en anónimo, como el chat neón. Suscripciones, regalos, bits y raids salen solos. **Seguidor y tren del hype**, leyendo los mensajes del bot de StreamElements ([Chat Alerts](https://docs.streamelements.com/chatbot/modules/chatalerts)): los textos tienen que pegarse tal cual están en la guía. No se sube nada a las alertas de Twitch. Hay que apagar en StreamElements las de seguidor, sub, bits y raid, y dejar las donaciones. Para probar, Albert escribe `!alerta ...` en su chat (solo le hace caso a él).
  - **Su colección de OBS ya está importada** ("Albertesonrrei Neon", la usa desde el 2 ene a las 13:00): no volver a darle un .json; los cambios del chat y de las alertas entran con "Actualizar".
  - **Aprobado por él:** raid, seguidor (coche naranja con el nombre en la matrícula), coche negro ("me gusta mucho, se ve semi-realista") y **tren del hype en 5 niveles** ("sí, me gusta").
  - **Coche azul rehecho** (se quejó: "se ve como de dibujo, muy mal"): vídeo nuevo de Higgsfield con el del negro como referencia y sin el dibujo del emblema. Se borraron unas manchas que parecían letras de marca. **Aprobado: "chulísimo el azul".**
  - **Coche morado rehecho** ("le pasa lo mismo al morado"): hipercoche morado con luces en Y magenta, alerón con remates dorados y llamas al salir (`coche_ley3.mp4`, Higgsfield, con el azul como referencia de cámara; el primer intento salió azul oscuro y con letras, descartado). Ya está dentro de las alertas. **Aprobado: "me gusta"** (muestra: `C:/Albert/Grabaciones/alertas/muestra_coches_2.mp4`). Quedan unos 734 créditos de Higgsfield.
  - **Bits:** escudo por cantidad (1, 100, 1.000, 5.000, 10.000 y 25.000). Montados, sin respuesta clara.
  - **Comprobado:** lectura de cada aviso, cola, regalos sin repetir, nombres de 25 letras, tren solo al subir de nivel y que nadie más pueda lanzarlas. **Sin comprobar:** en su OBS, con su gráfica (el tren 5 pesa 12 MB), con avisos reales del bot y el sonido, que nadie ha escuchado.
  - **Receta para Higgsfield:** `magi_2` a 5 s y 1080p = 12,5 créditos, con sonido. Fondo "flat solid chroma key green (#00B140), no floor, no horizon", cámara fija. **Para que no parezca dibujo, usar de referencia un vídeo ya aprobado (`video_references` con su job_id) y no el emblema.** Revisar siempre banderas y letras.
  - **Gastado en alertas: unos 240 créditos** (quedan 760). Originales en `C:/Albert/Grabaciones/alertas/`. Scripts: `configs/twitch/alertas/` y `configs/twitch/escena/`.
  - **Albert pregunta si se pueden configurar en Twitch (2 ene): sí, propuesto, falta su sí.** Las Alertas de Twitch ([ayuda](https://help.twitch.tv/s/article/alerts-by-twitch-css)) tienen seguidor, sub por meses, regalos, bits, raid y tren por nivel exacto. Admiten .webm hasta 100 MB (1 GB en total para afiliados) y HTML/CSS propio **sin JavaScript**: la matrícula se movería con `@keyframes` y las clases `has-animation`/`playing`. Sin el bot ni la página local. Por probar: transparencia, sonido del vídeo y nombres largos (sin JavaScript no se encogen solos). Usarlas da 2 huecos extra de emotes animados durante 60 días. Si no convence, sigue valiendo la página local.
- **Siguiente:** tráiler, propuesto y sin respuesta.
- **Limpieza (2 ene, a petición suya):** borrados mis bocetos y descartes. Si hace falta alguno, está en git, commit `559945d`. Los 5 emotes que faltaban los movió él a la raíz de `Streams` (1, 3, 4, 6 y 7): no se han tocado.
- **Scripts** (`albertesonrrei/configs/twitch/`, con una carpeta temporal): `dibujos.py` y `traseras.py` (piezas); `boceto_emblemas.py` (tiene `captura()`); `emotes_v4.py`; `hoja_traseras.py`; `paneles_neon.py CARPETA final`; `exportar_emblemas.py CARPETA subs|bits`. Los de la moneda A, VAR y Ping (`emotes_v2.py` y `emotes_rangos.py`), en `559945d`.
- **Escena que le gustó:** cámara a la izquierda con su marco neón (`marco_cam.py`), chat debajo con fondo oscuro, franja de abajo libre y alertas arriba a la derecha.

## La piñata de Twitch (leído el 2 ene)
Activa en todos los canales con bits y suscripciones desde el 7 dic 2026 ([ayuda](https://help.twitch.tv/s/article/pinata?language=en_US), [blog](https://blog.twitch.tv/en/2026/12/07/pinatas-are-live-time-to-take-a-swing/)). Sale cuando quiere Twitch, no la lanza el streamer. El chat tiene 5 min (hasta 15) para romperla con bits, subs o subs regaladas. Si la rompen, **todos los que están en el chat** ganan el emote del canal 24 h, para usarlo en todo Twitch. Se sube en el Panel de creador; si no, sale FeelingGoated. **La ayuda no dice si admite GIF:** por eso hay versión fija.

## Cómo está su canal (visto sin sesión, 2 ene)
- 533 seguidores, botón de suscripción. Sin insignia de verificado: se supone **afiliado**, sin confirmar. Meta pública: 4/10 suscripciones nuevas y 790/10.000 bits.
- Emotes: 5 genéricos (parecen los gratis de Twitch). Emblemas: los de serie, de 1, 2, 3 y 6 meses. Marca nueva ya puesta en foto y banner.
- 2 paneles (Tienda de puntos y Donaciones, los dos de StreamElements) con un **logo antiguo y el nombre mal escrito ("Albertesonrei")**. La bio no dice horario ni juegos. En la cabecera sale un directo de 11 min, no un tráiler.
- Escena (directo del 28-29 dic, `v2972566295`): cámara a la izquierda sin marco y chat debajo, pequeño, sin fondo y encima del menú del juego. Alertas: Overlay y TriggerFyre (`GUIA_OBS.md`).
- Calendario: torneíto de Rocket el sábado 2 ene y Minecraft con seguidores el domingo 3.

## Datos oficiales de Twitch (leídos el 2 ene)
- **Huecos de afiliado** ([Emote Slots](https://help.twitch.tv/s/article/emote-slots?language=en_US)): 5 fijos de nivel 1 (6.º con 10 puntos de sub, 7.º con 20… hasta 20), 5 animados aparte, 1 de nivel 2, 1 de nivel 3 y 3 por bits (1.000, 5.000 y 10.000). **Más 5 gratis para seguidores** ([Follower Emotes](https://help.twitch.tv/s/article/follower-emotes?language=en_US)).
- **Formato** ([requisitos](https://help.twitch.tv/s/article/emote-guidelines?language=en_US)): PNG cuadrado transparente, 112 a 4096 px, menos de 1 MB (o 28/56/112 a mano, menos de 100 KB). Animados: GIF, 60 fotogramas como mucho, 1 MB, sin más de 3 destellos por segundo. Revisión manual salvo 60 días de directo en un año como afiliado.
- **Normas** ([Emote Guidelines](https://safety.twitch.tv/s/article/Emote-Policy?language=en_US)): también valen para el nombre. Fuera: palabrotas, insultos a alguien, drogas, sexual, banderas políticas, letras sueltas y **cosas de juegos, películas, famosos o fotos ajenas**. Por eso no van Jason, Lucía, Clive, WASTED, los rangos de Rocket, Shrek, Dafoe, etc.: se dibuja algo propio.
- **Emblemas** ([guía](https://help.twitch.tv/s/article/subscriber-badge-guide?language=en_US)): PNG transparente de 18, 36 y 72 px, 25 KB como mucho. Huecos hasta 1 año al empezar, y un año más que su antigüedad. El de fundador no se cambia.
- **Tráiler y paneles** ([Channel Page Setup](https://help.twitch.tv/s/article/channel-page-setup?language=en_US)): hasta 60 s, MP4 H.264/AAC, hasta 1080p60 y 10 Mbps, **música con permiso**; pasa revisión. Paneles: 320 px de ancho, menos de 2,9 MB. Bio: 300 caracteres.

## Ideas que siguen en pie (sin respuesta)
- **Alertas** (4 s, sin tapar el centro, sonidos propios): seguidor = VAR; suscripción = se abre la válvula; bits = tuerca; raid = coche, "Mantengan la calma".
- **Escenas:** Inicio (bucle hecho, falta su opinión), Directo, Pausa, Torneo y Final.
- **Tráiler** (45-55 s, horizontal, solo directos con cámara y música libre): "¿De qué trabajas? Soy fontanero" (vod7), VAR (`r4_var_real`), atraco con lanzagranadas (vod7), Apolo en Fortnite (vod6), primer suscriptor del mes (vod7) y cierre con horario. Antes de montar: su sí, pasar `critico` y mirar que no salga ningún menor en nada delicado.

## Lo que tiene que hacer él
Subir emotes, emblemas, paneles, bio y tráiler en su panel de Twitch, y poner alertas y escenas en StreamElements/OBS. Se le prepara todo con los pasos.
