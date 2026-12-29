# Relevo para el chat siguiente (30 dic 2026)
Lee solo `CLAUDE.md`, este archivo y la parte del largo en `PENDIENTE.md`. No leas el archivo antiguo ni los guiones que no se piden.

## Tarea: MUESTRA de 2 minutos del largo de acción de GTA 6
**Lo que pidió Albert (29 dic), literal:**
- "quiero que sea solo con fragmentos fuera de camara royo funy moments del detras de camara con zooms en los momentos como siempre peleas, caidas ,choques, carreras"
- "y quita a leonidas"
- "usa los subtitulos con emojis traducidos de lo que dicen si lo hacen en ingles en los momentos randoms o graciosos como en el reel de la carrera"

**Qué es:** vídeo horizontal de YouTube. Sin su cámara, sin narrador y sin historia hablada. Zoom en cada golpe, sonido del juego, subtítulos en español con emojis solo en lo gracioso. Fuera: tigre, taxi, golpe y pelea, bolsa y vuelta de campana.

**Cómo:** UN `montador-largo` nuevo, sin buscar nada más. Muestra a 720p de ~2 min, y se le enseña a Albert. Con su sí al estilo, un `buscador` nuevo rastrea el resto (9 h) y se hace el largo, de 10-12 min sin relleno.

**Material ya localizado** (`albertesonrrei/configs/largo_gta/`):
- `candidatos_grabaciones.json`: `coche_inmortal`, `carrera`, `huida_patinete_azotea`, `altavoz`, `pelea_familia_playa`, `playa_cocoteo`, `npc_me_odian`.
- `mezcla.json`: golpes y muertes sin cámara: M01, M09, M10, M14, B1-B4, C1-C6, C01, C02, C03, C15, C16 y C20. M01 es la misma caída que el final de `huida_patinete_azotea`: una sola vez.
- **Modelo de subtítulos, emojis y zooms:** `configs/vod24/preparar_clips2.py` (la carrera).
- **Sonido prohibido:** radio de `2026-12-20 12-42-54.mkv` entre 7486 y 7618 (letra sexual con "dieciséis"); canciones de `coche_inmortal` (535-637).

**Vídeos, en `C:\Albert\Grabaciones`** (no borrar): `2026-12-20 12-42-54` (n4), `2026-12-23 21-35-03` (n2), `2026-12-23 19-17-08` (n3) y `2026-12-24 00-01-43`. En `gta_directos/`, sus largos y trozos con cámara (para otros vídeos). En `bocetos/`, el primer boceto, descartado.

## Lo demás, por orden
1. **30 dic, 13:00:** comprobar que entran en YouTube los cuatro en espera y el short del final (`PENDIENTE.md`): el del final sale ese día a las 16:00; el VAR, el 1 ene.
2. **Clips para el 5-12 ene:** 8 de GTA en `configs/largo_gta/serie.md` y 8 de Rocket por buscar. En un chat aparte.
3. **Serie de largos:** `serie.md`. No montar otro hasta ver a los 7 días la retención del primero.
