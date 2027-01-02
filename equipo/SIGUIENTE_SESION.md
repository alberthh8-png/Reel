# Relevo para el chat siguiente (2 ene 2027)
Lee `CLAUDE.md` (**cambió el 2 ene**), este archivo y `equipo/PENDIENTE.md`. Nada más para empezar: las reglas de cada oficio se cargan solas como skills cuando tocan.

## 0. Lo primero: medir si los agentes pesan menos
El 2 ene se cambió la forma de trabajar (sí de Albert a agentes ligeros, quitar skills sin usar, skills por tarea y que el director también haga). **Falta comprobarlo en un chat nuevo,** porque las fichas se leen al abrirlo:
1. Lanza una prueba mínima: `supervisor` ("prueba de arranque: di qué herramientas tienes, si ves una lista de skills y si tienes cargada `revisar-entrega`") y `lanzador` (lo mismo, con `publicar-y-medir`, y que llame a `vidiq_balance`, gratis).
2. Mide el arranque con `python equipo/medir_arranque.py`. **Antes: unos 83.000 tokens** (lanzador 82.783, supervisor 81.369).
3. Si a un agente le falta una herramienta, se añade en `tools` de su ficha. Si no arranca o no baja, la copia de antes está en la etiqueta de git `antes-de-optimizar`.
4. Mira si han desaparecido las skills `social-media-skills`, `marketing` y `posty`. Si siguen, las apaga Albert en la app.
5. Cuéntaselo a Albert en 3 líneas, con el antes y el después.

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
