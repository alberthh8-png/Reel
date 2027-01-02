---
name: publicar-y-medir
description: Cómo se sube, programa y mide un vídeo de Albert con vidIQ en YouTube, Instagram y TikTok, y las trampas de cada paso. Usar antes de programar, cambiar o medir una publicación.
---
# Publicar y medir
**Nada sale sin el sí de Albert a ese vídeo y ese texto.** Los números van en `equipo/RESULTADOS.md`; las horas, en `equipo/PLAN_PUBLICACION.md`. Los pasos completos (comprobar, subir, medir) están en la ficha `.claude/agents/lanzador.md`.

## Su media, para comparar (29 dic, últimos 50 de cada red)
| Red | Mediana de visitas | Los mejores |
|---|---|---|
| YouTube Shorts | 1.220 | Diamante, 32 K |
| Instagram | 549 (desde el 23 nov, casi todos entre 1,3 y 2 K) | "Si Rocket League solo fuera un juego", 49,5 K |
| TikTok | 357 (los de diciembre, 400-900) | Boda, 7,8 K |

- "Se quedaron a verlo" en YouTube: media de 47,5 %; listón, 70 %.
- Seguidores el 29 dic: YouTube 66, Instagram 2.047.

## Cómo leer los datos
- Orden: cuántos se quedan, retención (más del 60 %), compartidos y guardados (más del 1 %) y seguidores nuevos.
- YouTube cuenta la visita desde el primer fotograma: mira las **visitas con interacción** (30-57 % en los suyos). Sus datos van 2-3 días por detrás.
- YouTube enseña cada Short a unas 1.200 personas y solo lo amplía si se quedan. Un día sin Short, casi 0 visitas.
- El mismo vídeo puede hacer 48 K en Instagram y 1,5 K en YouTube: no compares redes.

## Trampas de vidIQ
- `channel_mismatch`: el navegador tiene YouTube Studio abierto con otra cuenta. `extension_not_connected`: hay que abrir el navegador con la extensión.
- Al cambiar o releer un borrador, la hora de YouTube puede salir vacía: se envía otra vez antes de publicar.
- El enlace para conectar una cuenta caduca enseguida: se pide y se abre al momento.
- Desde Git Bash, el comando de subida de vidIQ se puede sustituir por `curl`: POST a `startUrl` con `x-goog-resumable: start` y PUT del archivo a la dirección que devuelve.
- Los "seguidores conectados" de Instagram vienen en hora del Pacífico: +9 h para España.
- **2.000 créditos al mes**, se renuevan el 7. Di siempre lo gastado.

## Lecciones
- 🌱 29 dic · tuya: vidIQ no enseña qué vídeo lleva un borrador. Si cambia el vídeo, haz un post nuevo y marca el viejo "NO PUBLICAR". El aviso `too_close` puede venir de ese borrador viejo.
- 🌱 29 dic · tuya: YouTube aceptó 10 subidas en un día y frenó la siguiente (`uploadLimitExceeded`). Máximo 10 al día, primero las que salen antes. El límite no sale en el `publish`, sino después, en `status` (`waitingUntil`).
- 🌱 29 dic · tuya: si se rehace un vídeo con borrador en vidIQ, el borrador se queda con la versión vieja: hay que cambiarle vídeo y textos.
- 🌱 29 dic · tuya: en YouTube, "completed" con la hora vacía es subido, no publicado. Abre el enlace sin sesión: "Private video" = aún no ha salido. La subida puede tardar minutos en `submitted`: espera, no repitas el `publish`.
- 🌱 1 ene · tuya: tras el `publish`, la hora de YouTube sale vacía también en `post_status` y `draft_get`. La que vale es `scheduledPublishAt` de `vidiq_user_videos` (5 créditos; con `search` basta una llamada). Un vídeo ya en vidIQ se reutiliza en otro post con el mismo `uploadId`.
- 🌱 29 dic · del director: si a Albert le caduca el enlace de YouTube, `vidiq_authorize_with_youtube` da uno nuevo sin tocar el borrador. Pídelo solo con él delante.
- 🌱 29 dic · tuya: YouTube puede pedir a Albert que se verifique (`verification_required`). Hazlo con horas de margen y prueba con un solo vídeo: si vuelve el mismo enlace, sigue pendiente aunque él diga que ya está.
- 🌱 29 dic · tuya: esa verificación no frena Instagram ni TikTok si publicas solo sus `publicationIds`.
- 🌱 29 dic · tuya: TikTok no se guarda en un borrador sin privacidad. Pide antes a Albert los tres ajustes (quién lo ve, comentarios, normas de música).
- 🌱 29 dic · tuya: `ready: true` no significa que estén todas las redes: la rechazada desaparece al releer. Cuenta los destinos.
- 🌱 29 dic · tuya: vidIQ no enseña al releer el título, las etiquetas ni la privacidad de YouTube. Compruébalos en el archivo antes de enviar.
- 🌱 2 ene · tuya: si la hora de YouTube sale vacía en el borrador, reenvía el destino de YouTube completo y publica con la `revision` de esa respuesta, sin releer (3 de 3).
- 🌱 2 ene · tuya: tras un corte, los archivos ya subidos valen: `vidiq_video_upload` con solo el `uploadId` dice si están `ready`.
