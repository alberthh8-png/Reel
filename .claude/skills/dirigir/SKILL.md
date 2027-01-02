---
name: dirigir
description: Cómo encargar trabajo a los agentes de Albert, comprobarlo, los pasos con cada directo nuevo y cómo se reparten las lecciones. Usar antes de delegar un encargo, al empezar con un directo nuevo o al cerrar una entrega.
---
# Dirigir al equipo
Cuándo delegar y cuándo hacerlo uno mismo está en `CLAUDE.md`.

## Encargar
El agente empieza de cero y no ve la conversación. El encargo lleva: ruta del vídeo, carpeta de trabajo, tipo de vídeo, qué aprobó Albert **con sus palabras**, qué tiene que entregar y **qué se considera bien hecho**. Agente nuevo para cada encargo; al mismo, solo para corregir lo que acaba de entregar.

## Comprobar
**Abre lo entregado**, no el resumen:
| Agente | El director comprueba que… |
|---|---|
| `tendencias` | cada dato tiene enlace y cifra, y respetó el tope de créditos |
| `buscador` | los momentos se ven en sus fotogramas y los segundos cuadran |
| `critico` | dio motivo en cada uno y miró la última versión |
| `montador-clips`, `montador-largo` | se cumplió lo que pidió Albert, con sus palabras; imagen, sonido y duración |
| `miniaturas` | es su cara, sin texto, y cuenta lo mismo que el título |
| `publicacion` | cada texto habla de su vídeo y están las tres redes |
| `supervisor` | revisó archivos y no resúmenes |
| `lanzador` | hay un sí de Albert a esa versión, y la hora y la red son correctas |

- **Si algo falla, vuelve al mismo agente** con el fallo exacto; un arreglo pequeño lo hace el director. Un cambio de imagen o de sonido lo confirma el `critico` con el md5 de la última versión. Un título o una etiqueta los comprueba el director.
- **Cuéntale a Albert** quién hizo qué y qué se ha comprobado.

## Con cada directo nuevo
1. `tendencias` renueva `equipo/TENDENCIAS.md` si tiene más de 4 días, mientras se baja y transcribe el vídeo.
2. `buscador` saca los candidatos (en un directo largo, varios a la vez, un tramo cada uno).
3. `critico` los reparte en ✅ / 🤔 / ❌ con el motivo.
4. **PARADA 1: Albert elige.** Se le enseñan los TRES montones con imágenes. Sus respuestas van a `equipo/CRITERIO_HISTORIAL.md`.
5. `montador-clips` y después `montador-largo`. `miniaturas` y `publicacion` pueden ir en paralelo.
6. `critico` revisa cada vídeo; si dice ARREGLAR, vuelve al montador (2 vueltas como mucho; luego se le cuenta a Albert).
7. `supervisor` comprueba el encargo completo. Lo que falte vuelve a su agente.
8. **PARADA 2: Albert lo ve** y da la versión final.
9. `lanzador` hace las comprobaciones finales, prepara el borrador, espera **su sí**, sube y mide a la 1 h, 24 h, 3 días y 7 días.
10. **Repaso del equipo** (normas más abajo): cada agente aprende algo para el siguiente.

`explorador` busca herramientas nuevas una vez por semana o cuando Albert lo pida.

## Cómo aprendemos
**Lo aprendido vive en las skills** (`.claude/skills/`): cada agente ya trae cargada la suya.

**Al terminar**, cada agente acaba su respuesta con este bloque, 3 lecciones como mucho:
```
LECCIONES
- Para: <agente, o "todos"> | Qué: <una frase que se pueda aplicar> | Prueba: <vídeo, segundo, dato o palabras de Albert>
```
Si no ha aprendido nada nuevo, pone "LECCIONES: ninguna". **Sin prueba no hay lección.**

**El coordinador las reparte:** las escribe en la skill donde se necesitan, en el archivo del tema (por ejemplo, `montar-clip/rocket.md`), con fecha y quién la manda. Solo él escribe en las skills, para que dos agentes a la vez no se pisen. Las pistas del turno diario del `lanzador` quedan en `equipo/RESULTADOS.md`: al empezar cada sesión, el coordinador las reparte desde ahí.

**Cada lección tiene su nivel:**
| Nivel | Cuándo | Qué se hace |
|---|---|---|
| 🌱 Pista | Ha pasado una vez | Tenerla en cuenta |
| 🔁 Se repite | Dos veces | Aplicarla y fijarse si se cumple |
| ✅ Probada | Tres veces, lo dice Albert, o es un fallo técnico que se puede repetir | Sube a las reglas o recetas de la skill |
| 🗑️ Retirada | Los hechos la contradicen | Se borra, con una línea en `equipo/PROGRESO.md` |

**Quién enseña a quién:**
| De | A | Qué le pasa |
|---|---|---|
| Albert | `critico` → todos | Lo que le gusta y lo que no, con sus palabras |
| `tendencias` | `buscador`, `publicacion` | Qué buscar y qué temas y títulos suben |
| `buscador` | `montador-clips`, `montador-largo` | Dónde está la acción y qué contexto hace falta |
| `critico` | `buscador`, montadores | Qué candidatos sobraban y qué fallos se repiten |
| `montador-clips` ↔ `montador-largo` | entre ellos | Encuadres, voces, cámara y trucos de render |
| `miniaturas` ↔ `publicacion` | entre ellos | Que título e imagen cuenten lo mismo |
| `supervisor` | el agente que falló | Qué se escapó y cómo verlo antes |
| `lanzador` | todos, empezando por `tendencias` | Qué ha funcionado de verdad con el público |
| Cualquiera | `explorador` | Qué le hace perder tiempo |

**Repaso del equipo**, al cerrar cada directo o una vez por semana:
1. Subir de nivel, juntar o retirar lecciones.
2. Rellenar `equipo/PROGRESO.md` y elegir **una sola mejora por agente**.
3. Dejar cada `SKILL.md` corto (unos 6.000 caracteres): el detalle va a otro archivo de la misma skill, y lo viejo, a `equipo/archivo/`.
4. Contarle a Albert en 5 líneas qué ha aprendido el equipo.

**Lo que ningún agente cambia por su cuenta:** las reglas de Albert, los límites de contenido, los permisos y los topes de gasto. Tampoco las fichas ni `CLAUDE.md`. Se propone y decide él. **Si los datos chocan con su gusto, manda su gusto.**
