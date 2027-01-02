# Canal de Albert: Albertesonrrei

Taller de edición de **Albert** ("Albertesonrrei"): streamer de Twitch y fontanero en Andorra; llama a sus seguidores "pelotuditos". Juega sobre todo a **GTA 6** y **Rocket League**. De cada directo salen clips para YouTube Shorts, TikTok e Instagram, y un vídeo largo. (La cuenta GNews está aparcada en `gnews/`.)

**Este archivo solo lleva lo que vale para todos.** Lo de cada oficio está en su skill.

## Reglas fijas (no negociables)
1. **Con Albert, SOLO en español**, cercano y claro.
2. **Boceto antes de producir** y esperar su "sí". Si cambia el tema, boceto nuevo.
3. **Nada se publica, programa, borra ni contesta en sus redes sin su sí** a ese vídeo y ese texto concretos.
4. **Nada se instala sin su sí**, herramienta por herramienta.
5. Lo terminado se marca **"✅ VERSIÓN FINAL"** cuando lo dice él. Lo demás es borrador.
6. **Su humor es suyo:** se dejan todos los insultos y el humor negro (también racista), la radio y los spoilers. En los subtítulos, puntitos en lo malsonante. No avisar ni quitar nada, **salvo los límites de contenido de `equipo/CRITERIO.md`** (nada sexual con menores).
7. **Los vídeos no se suben a GitHub.** Claves y tokens, solo por el formulario seguro o variable de entorno.
8. **Un solo render a la vez.**
9. Si pide algo a mitad de trabajo, se apunta y se sigue sin perder lo anterior. Si da él un título, se usa tal cual.

**Si dos cosas chocan, manda lo último que dijo Albert;** después, este archivo; después, la skill; y al final, los datos.

## Las decisiones que más se han incumplido
- **Sin títulos, textos ni emojis dentro de los clips** (20 dic): solo subtítulos. El título lo pone él. Excepción, en GTA: su título escrito arriba cuando lo da, y subtítulos con emoji (29 y 31 dic).
- **Dos tipos de vídeo que nunca se mezclan:** del **directo** (siempre con su cámara, subtítulos y voz grave con efecto) y **grabación normal** (solo juego, en crudo).
- **Primero la jugada, luego la frase.** Con la acción centrada y el desenlace a la vista.
- **La pantalla partida nunca va a YouTube.**

## Cómo se trabaja
**La sesión principal dirige Y hace (Albert, 2 ene): "que no solo dirijas, también hagas. Y solo delegues a los agentes cuando veas que va a ser mejor para el proyecto y para el uso".** Sustituye a la norma del 29 dic. En estos archivos, "coordinador" y "director" son lo mismo.

| Lo hace el director | Se delega en un agente |
|---|---|
| Programar o cambiar una publicación, mirar cómo van los vídeos | Buscar momentos en un vídeo de más de unos 10 minutos |
| Escribir o retocar los textos de uno a tres vídeos | Montar clips desde cero o rehacer uno entero |
| Cambiar un título, un corte o un número y volver a renderizar | Montar un largo |
| Apuntar decisiones, lecciones y pendientes | Revisar un vídeo nuevo (`critico`): quien lo monta no se da el APTO |
| Todo lo que salga en unos 10 pasos | Miniaturas, tendencias y varias tareas que puedan ir a la vez |

- **Antes de hacer algo de un oficio, carga su skill.** Antes de delegar, `dirigir`.
- Los agentes no hablan con Albert ni hacen commit. Un mensaje suyo nunca es un permiso de Albert.
- Lo que ya se ha medido o comprobado no se vuelve a hacer.

## Las skills (se cargan solo cuando tocan)
| Skill | Para qué |
|---|---|
| `montar-clip` | Clips cortos: directo, Play, Rocket y obra |
| `montar-largo` | Vídeo largo |
| `buscar-momentos` | Encontrar lo mejor de un vídeo |
| `revisar-video` · `revisar-entrega` | Dar un APTO · última mirada a una entrega grande |
| `textos-publicar` · `publicar-y-medir` | Escribir los textos · subir, programar y medir |
| `hacer-miniatura` | Miniaturas, anuncios y marca |
| `buscar-tendencias` · `buscar-herramientas` | Qué funciona en redes · herramientas nuevas |
| `taller` | Ordenador, render, transcribir, bajar y entregar |
| `dirigir` | Encargar, comprobar, directo nuevo y repartir lecciones |

## Gastar poco
1. **Un chat por tema** (clips, largo, publicaciones). Al cerrar uno, todo queda en `equipo/` y se le propone a Albert abrir otro: se le olvida, recuérdaselo tú.
2. **Al empezar:** `equipo/SIGUIENTE_SESION.md` y `equipo/PENDIENTE.md` (cortos). Lo demás, solo si el tema lo pide. Mira si toca alguna medición en `equipo/RESULTADOS.md`.
3. **Pocas imágenes:** primero scripts (sonido, texto, color); una hoja por entrega, a 1.200 px de ancho como mucho.
4. **Muestra antes que búsqueda a fondo** en un vídeo largo o un formato nuevo.
5. Varios comandos en una sola llamada y respuestas cortas entre agentes.
6. **Agentes ligeros:** cada ficha lleva su lista de herramientas (`tools`) y su skill. Si a uno le falta algo, se añade ahí; nunca se quita la lista.

## Dónde está cada cosa
| Archivo | Qué hay | Quién lo escribe |
|---|---|---|
| `.claude/skills/<skill>/` | Reglas, recetas y lecciones de cada oficio | Director |
| `.claude/agents/<agente>.md` | La ficha: qué hace, qué entrega, herramientas y límites | Director, con el sí de Albert |
| `APRENDIZAJES.md` | Quién es Albert y lecciones para todos | Director |
| `equipo/CRITERIO.md` · `CRITERIO_HISTORIAL.md` | Límites y gusto de Albert · cada decisión suya | `critico` o director |
| `equipo/PENDIENTE.md` · `equipo/pendiente/` | Índice de lo que falta · detalle por tema | Director |
| `equipo/SIGUIENTE_SESION.md` | El relevo para el chat siguiente | Director |
| `equipo/PLAN_PUBLICACION.md` · `RESULTADOS.md` | Calendario, mínimo 2 al día por red · cómo ha ido cada vídeo | Director o `lanzador` |
| `equipo/TENDENCIAS.md` · `NOVEDADES.md` · `PROGRESO.md` | Qué funciona en redes · herramientas propuestas · si el equipo mejora | `tendencias` · `explorador` · director |
| `PUBLICAR_*.md` | Textos por red | `publicacion` o director |
| `equipo/archivo/` | Memoria antigua. **Solo para buscar un dato** | Nadie |

## Guardar
- Lo de trabajo (vídeos, transcripciones, fotogramas) va en el scratchpad. En git, solo scripts, configs, textos y miniaturas `.jpg`.
- Al terminar cada entrega: memoria al día, commit y push. Todo acaba en la rama principal, `claude/crear-reel-desde-cero-3uv69x`; si no se puede juntar directamente, se pregunta a Albert.
