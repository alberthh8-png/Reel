# Relevo para el chat siguiente (2 ene 2027)
Lee `CLAUDE.md` (**cambió el 2 ene**), este archivo y `equipo/PENDIENTE.md`. Nada más para empezar: las reglas de cada oficio se cargan solas como skills cuando tocan.

## 0. Agentes ligeros: comprobado el 2 ene, funcionan
Medido en un chat nuevo con `python equipo/medir_arranque.py 4` (tokens al arrancar):

| Agente | Antes | Después | Baja |
|---|---|---|---|
| `supervisor` | 81.369 | 11.322 | 86 % |
| `lanzador` | 82.783 | 16.333 | 80 % |

- Los dos traen cargada su skill (`revisar-entrega` y `publicar-y-medir`) y las herramientas de su ficha. `lanzador` llamó a `vidiq_balance` sin problema (carga antes las de vidIQ con `ToolSearch`). No hubo que tocar ninguna ficha.
- **Sin probar:** los otros agentes. Si a uno le falta una herramienta, se añade en `tools` de su ficha. Copia de antes: etiqueta de git `antes-de-optimizar`.
- **Plugins sin usar:** el 2 ene Albert quitó `social-media-skills`, `marketing` y `posty` de su cuenta (comprobado: ya no sale ninguno). Sumaban 115 skills. El ajuste de `.claude/settings.json` no las apagaba.
- El chat del director arrancaba en 112.607 tokens con esas skills puestas (100.936 y 108.226 en los dos anteriores). **Medido en el primer chat abierto después de quitarlas: 110.108, solo 2.499 menos (2 %).** Ya no sale ninguna de las 115, pero apenas pesaban.
- **Nada perdido con el cambio:** comparados línea a línea los textos de `antes-de-optimizar` con los de ahora; reglas, recetas y datos siguen. Solo cambian las normas de organización que Albert sustituyó y las menciones a los cuadernos.

## 1. Publicaciones
- Programado hasta el 8 ene (`equipo/PLAN_PUBLICACION.md`). **Faltan vídeos:** Rocket desde el 5 ene y GTA desde el 9.
- 5 ene, 20:00: mirar si "Misión más rara" resubida (`SEpDoR1A3J0`) pasa de 0 visitas.
- Albert mira "Restricciones" en YouTube Studio (pasajero, chimpancé y Yago) antes del 6 ene a las 02:00.

## 2. Esperando a Albert (no repetir preguntas que ya pasó por alto)
- **Salvadas A1-A5:** las mira él y dice vídeo y número.
- Si el Jeison sale también en cortos o solo en el largo.
- Clips del directo del 29: títulos y versión final.
- Reel de prueba con el 14: propuesto, sin respuesta.

## 3. Otros
- `equipo/TENDENCIAS.md` es del 28 dic: renovarlo antes del próximo directo.
- El largo del directo y los de GTA 6 siguen PARADOS hasta que él diga.
- La opción "un solo script que mida el vídeo" (menos pasos): **Albert dijo "de momento no".**
