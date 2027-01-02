# Mejorar el canal de Twitch (2 ene 2027)
**Pedido de Albert:** "centrásemos en mejorar mi canal de Twitch… overlay, alertas, sobre todo emoticonos que no tengo, emblemas para suscripciones… vayan acorde a lo que jugamos". Después: "Quería preparar un tráiler para el canal" (se entiende que el de Twitch; no lo ha confirmado).
**Estado (2 ene, segunda ronda):**
- **Emotes ELEGIDOS por Albert: 1 Guiño, 3 Apolo, 4 Fake, 6 VAR y 7 Ping, "y ya está".** Hechos sin créditos en `albertesonrrei/marca/twitch/emotes/` (PNG de 896 px para subir con ajuste automático, y 112/56/28). Entregados; falta su visto bueno. Los otros 5 quedan fuera.
- **Emblemas:** los de la primera propuesta (A, B y C) no le valen: los quiere "más chulos, rollo rangos de un juego". Boceto nuevo `boceto_rangos.jpg`: 1 escudos de taller (recomendado), 2 núcleos de tuerca, 3 calaveras fontaneras. **Falta que elija.** Después, exportar a 72/36/18 px (menos de 25 KB).
- **Paneles:** quiere cambiarlos todos ("son antiguos"). Boceto `boceto_paneles.jpg`: 1 tarjetas (recomendado) o 2 barras; 8 paneles, 6 nuevos. Textos en `PUBLICAR_twitch_paneles.md`. **Falta que elija.**
- **Escena en directo:** el boceto le gusta. Falta montarla (marco, fondo del chat y pasos para OBS).
- **Alertas y tráiler:** propuestos, sin respuesta.
- Scripts: `albertesonrrei/configs/twitch/` (`boceto.py`, `emotes_rangos.py` y `paneles.py`). Gastado: 0 créditos.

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
