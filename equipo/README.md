# El equipo de agentes
Los agentes están en `.claude/agents/`. Albert habla solo con Claude (el coordinador), que reparte el trabajo.

| Agente | Se encarga de |
|---|---|
| `explorador` | Herramientas y habilidades nuevas → `NOVEDADES.md` |
| `tendencias` | Qué se está haciendo viral en redes → `TENDENCIAS.md` |
| `buscador` | Encontrar los mejores momentos del vídeo → `candidatos.json` |
| `critico` | Filtrar CON Albert y revisar lo terminado → `CRITERIO.md` |
| `montador-clips` | Clips cortos |
| `montador-largo` | Vídeo largo de YouTube |
| `miniaturas` | Miniaturas y anuncios del vídeo |
| `publicacion` | Textos, orden, horas y métricas |
| `supervisor` | Última revisión de todo antes de entregar |

`CRITERIO.md` es la memoria del equipo: cuanto más explique Albert por qué sí o por qué no, mejor eligen.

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
| `publicacion` | Publicar, programar o cambiar algo en sus redes; pasar de 40 créditos | Escribir los textos y mirar métricas |
| `supervisor` | Nada: no cambia nada | Revisar |

Los agentes no hablan con Albert: se lo piden al coordinador, y él pregunta.
