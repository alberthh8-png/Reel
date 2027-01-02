# El equipo de agentes
Los agentes están en `.claude/agents/`. Albert habla solo con Claude, que es **el director**: hace él lo pequeño y solo delega cuando compensa (2 ene; el reparto está en `../CLAUDE.md`).

| Agente | Se encarga de |
|---|---|
| `explorador` | Herramientas y habilidades nuevas → `NOVEDADES.md` |
| `tendencias` | Qué se está haciendo viral en redes → `TENDENCIAS.md` |
| `buscador` | Encontrar los mejores momentos del vídeo → `candidatos.json` |
| `critico` | Filtrar CON Albert y revisar lo terminado → `CRITERIO.md` |
| `montador-clips` | Clips cortos |
| `montador-largo` | Vídeo largo de YouTube |
| `miniaturas` | Miniaturas y anuncios del vídeo |
| `publicacion` | Textos, orden y horas |
| `supervisor` | Última revisión de todo antes de entregar |
| `lanzador` | Comprobación final, subir a las redes y medir → `RESULTADOS.md` |

`CRITERIO.md` guarda el gusto de Albert: cuanto más explique por qué sí o por qué no, mejor eligen.

**Cada agente trae cargada su skill** (`.claude/skills/`) y, al acabar, deja lecciones para los demás. Las normas están en la skill `dirigir` y si mejoran o no se ve en `PROGRESO.md`.

## El bucle (Albert, 29 dic)
`tendencias` → `buscador` → `critico` → **Albert elige** → montadores → `critico` → `supervisor` → **Albert da el sí** → `lanzador` sube y mide (1 h, 24 h, 3 días, 7 días) → `RESULTADOS.md` → vuelta a `tendencias`.

Un vídeo es una pista; tres parecidos, una lección. El gusto de Albert manda sobre los datos.

## Qué le tienen que pedir a Albert
| Agente | Necesita su sí para | Puede hacer solo |
|---|---|---|
| `explorador` | Instalar, conectar o probar algo | Buscar y comparar |
| `tendencias` | Pasar de 60 créditos de vidIQ | Buscar hasta ese tope |
| `buscador` | Nada | Mirar el vídeo y sacar candidatos |
| `critico` | Descartar un momento o crear una regla | Recomendar y revisar |
| `montador-clips` | Montar un clip (boceto aprobado) | Pruebas y arreglos de lo aprobado |
| `montador-largo` | Montar el largo (capítulos aprobados) y subirlo a Drive | Proponer capítulos |
| `miniaturas` | Gastar créditos de Higgsfield | Montajes con fotogramas suyos |
| `publicacion` | Nada: solo escribe | Escribir los textos |
| `supervisor` | Nada: no cambia nada | Revisar |
| `lanzador` | Publicar, programar o cambiar algo en sus redes; pasar de 25 créditos por pasada | Comprobar, preparar borradores y medir |

Los agentes no hablan con Albert: se lo piden al coordinador, y él pregunta.
