---
name: hacer-miniatura
description: Cómo se hacen las miniaturas de los largos de Albert (sin texto, su cara integrada, logo del juego) y las imágenes para anunciar un vídeo. Usar al hacer una miniatura, una historia de anuncio o algo con su logo.
---
# Hacer una miniatura
Su logo, el banner y el fondo de TikTok: `marca.md`.

- **Logo del juego arriba a la izquierda** (6 dic; `logos/gta6_oficial.png`, ~190 px de alto en 1280x720, sombra suave). Guardar también `_sin_logo.jpg`.
- **El clic es el punto débil de los largos:** 0,5-1,6 % en Rocket y lanzagranadas, 2,2 % en "Mejor ladrón" y 3,3 % en "Fiesta en helicóptero" (lo normal, 2-10 %). Proponer varias para "Probar y comparar" de YouTube.
- **Regla de Albert (30 nov): miniaturas SIN TEXTO.** El frame más épico y luminoso, muy revelado (nitidez, luz, sombras levantadas, saturación ×1,45, tono cálido, bloom, viñeta; borrar avisos del HUD con cv2.inpaint), y **su cara recortada e integrada** en un personaje o un coche, **sin contorno blanco**, algo más grande que la cabeza real.
  - Recorte: `recortar_cabeza.py FOTOGRAMA_CAM salida.png x0,y0,x1,y1` (recorte ajustado a la cabeza; MediaPipe selfie_multiclass con ai-edge-litert). Ejemplo: `configs/vod4/miniatura_porsche_cabeza.py`.
  - **Alternativa con IA** (Higgsfield, `nano_banana_pro` 2K 16:9; usada en vod6 y vod7): referencias = su foto en alta + un fotograma del juego; "EXACT face", cara ~40 % del alto; solo personajes originales; correcciones con `seedream_5_5`. Coste: ~4 imágenes + 1 edición por vídeo. Albert manda una foto suya en alta con la cara que encaje; no pedirle sesiones de fotos.
- **Historia para anunciar un vídeo nuevo:** `historia_video.py ILUSTRACIÓN MINIATURA salida.jpg X_CENTRO "LÍNEA 1" "LÍNEA 2" [feed]` (1080x1920: "NUEVO VÍDEO", fondo con su cara, la miniatura con play, el título y "Ya en mi canal"; con `feed` al final sale en 4:5, 1080x1350, para el feed de Instagram). Siempre las dos: historia (TikTok e historias de Instagram) y feed. Recordarle el adhesivo de enlace.

## Lecciones
- 🌱 29 dic · de `tendencias`: su cara junto a la escena y solo el logo funciona en canales pequeños (VUE1mA01f1s, ×6,3 con 3,4 K subs). Sin spoilers en la miniatura.
- 🌱 13 dic · de `publicacion`: "Mejor ladrón" tuvo el mejor clic de los tres largos medidos (2,19 %) con pocas impresiones: título e imagen contaban una sola historia.
