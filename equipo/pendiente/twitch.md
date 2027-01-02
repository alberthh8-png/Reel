# Mejorar el canal de Twitch (2 ene 2027)
**Pedido de Albert:** "centrásemos en mejorar mi canal de Twitch… overlay, alertas, sobre todo emoticonos que no tengo, emblemas para suscripciones… vayan acorde a lo que jugamos". Después: "Quería preparar un tráiler para el canal" (se entiende que el de Twitch; no lo ha confirmado).
**Estado (2 ene, séptima ronda). Gastado: 0 créditos.** Todo lo aprobado está en `albertesonrrei/marca/twitch/LISTO_PARA_SUBIR/`, con la guía `COMO_SUBIRLO.md`. Medidas y pesos comprobados. **Lo sube Albert; falta que lo suba.**
- **Aprobado:**
  - Emotes sin caras: **44 Bolazo, 45 Siniestro, 47 Muerto, 49 Botín, 51 Último segundo y 53 Copa** ("me gusta mucho"). Reparto propuesto: suscriptores 44, 45, 47, 6 VAR y 7 Ping; seguidores 51 y 53; bits de 1.000, 49.
  - **Paneles de neón** ("me encantan"), 8 a 320x200. Textos y bio en `PUBLICAR_twitch_paneles.md`.
  - **Emblemas de suscriptor** ("perfectos"): Bestia negra, Deportivo, Supercoche y Leyenda, para 1, 3, 6 y 12 meses.
  - **Escudos de cristal** para los bits y **Albertines**, moneda A.
- **Regla de los emotes (2 ene):** "no quiero que tengan mi cara ni del Apolo", sino lo que pasa en el directo. Los de cara que había elegido antes (1, 3, 4, 20, 23, 24 y 27) están aparte en `con_caras_opcional/`: preguntado dos veces, sin respuesta. No entran en el reparto.
- **Huecos libres:** 3 de seguidores, nivel 2, nivel 3, bits de 5.000 y 10.000, y 5 animados.
- **Descartado:** los demás emotes, la piñata ("dejamos eso aparte", no volver a proponerla), monedas B y C, coches de lado, Tartana y Tuneado.
- **Siguiente:** montar la escena en directo, cuyo boceto le gustó (marco de cámara, fondo del chat y pasos para OBS). Después, alertas y tráiler, propuestos y sin respuesta.
- **Ojo:** el 2 ene a las 11:32 desaparecieron de `emotes/` 5 PNG grandes (quizá los movió Albert). Hay copia en `LISTO_PARA_SUBIR/` y en git.
- **Scripts** (`albertesonrrei/configs/twitch/`, todos con una carpeta temporal): `dibujos.py` y `traseras.py` (piezas); `emotes_v4.py`; `paneles_neon.py CARPETA final`; `exportar_emblemas.py CARPETA subs|bits`. Los de rondas descartadas se quedan por si se quiere volver atrás.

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

## Primera propuesta (manda el estado de arriba)
- **Emotes, por orden:** 1 Guiño, 2 Clip, 3 Apolo, 4 Fake, 5 NoEntra, 6 VAR, 7 Ping, 8 Fuga, 9 Casi (diamante roto), 10 Calma (coche). Seguidores gratis: 1, 2, 3, 8 y 9. Suscriptores: 4, 5, 6, 7 y 10. Segunda tanda, animados: 11 coco bailando, 12 Apolo moviendo la cabeza, 13 micro cabreado (Leónidas), 14 copa del torneo.
- **Emblemas:** A fontanero (recomendada), B Apolo, C diamantes. 6 dibujos: 1, 2, 3, 6, 9 y 12 meses.
- **Alertas** (4 s, sin tapar el centro, sonidos propios): seguidor = VAR; sub = se abre la válvula; bits = tuerca; raid = coche "Mantengan la calma".
- **Escenas:** Inicio (bucle hecho, falta su opinión), Directo (marco neón y chat con fondo), Pausa, Torneo y Final.
- **Paneles:** Horario, Torneos, Normas, Tienda y Donaciones, con el logo nuevo. Bio nueva.
- **Tráiler (45-55 s, horizontal, solo directos con cámara, música libre):** "¿De qué trabajas? Soy fontanero" (vod7), VAR (`r4_var_real`), atraco con lanzagranadas (vod7), Apolo en Fortnite (vod6), primer suscriptor del mes (vod7) y cierre con horario. Antes de montar: confirmar con él, pasar `critico` y mirar que no salga ningún menor en nada delicado.
- **Coste:** 2 créditos por imagen (nano_banana_pro 2K, consultado); tiene 999,8. Emotes (10) + emblemas (6): unos 40-60 créditos con repeticiones. Alertas, escenas, paneles y tráiler: con scripts, 0 créditos o casi.

## Lo que tiene que hacer él
Subir emotes, emblemas, paneles, bio y tráiler en su panel de Twitch, y poner alertas y escenas en StreamElements/OBS. Se le prepara todo con los pasos.
