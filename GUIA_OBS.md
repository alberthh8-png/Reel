# Guía de OBS: grabar los directos con más calidad

Sirve para que, además del directo en Twitch, se te guarde en el PC una grabación mucho mejor.
Así los clips y los vídeos salen nítidos, tu cara se ve bien en la pantalla partida y puedo separar tu voz, el juego y la música.
Se configura **una sola vez** (unos 15 minutos). Los nombres de los menús son los de OBS en español.

---

## Paso 0 · Consola y capturadora (tu caso)
1. **En la PS5/Xbox:** Ajustes → Pantalla y vídeo:
   - **HDR: desactivado.** Con HDR, la imagen llega a OBS lavada y gris.
   - **Salida de vídeo: 1080p**, o 4K si tu capturadora lo admite (tiene "passthrough" a la tele).
   - **Rango RGB: Limitado**, el mismo que pongas en OBS.
2. **En OBS**, doble clic en la fuente de la **capturadora** (Dispositivo de captura de vídeo):
   - **Resolución/FPS:** Personalizado → **1920x1080**, **60 FPS**
   - **Modo de salida de audio:** "Capturar solo audio". Así el sonido de la consola entra en OBS como una fuente separada y se puede poner en su propia pista.
   - Si los colores salen raros: **Espacio de color 709**, **Rango Limitado**.
3. **Chat de grupo de la consola:** si hablas con amigos por el chat de PlayStation, su voz llega mezclada con el juego por la capturadora y no se puede separar. Si queréis que se os oiga claros, hablad por **Discord en el PC** (va a su propia pista).

## Paso 1 · Modo avanzado
1. Abre OBS → **Archivo → Ajustes → Salida**.
2. Arriba, en **Modo de salida**, elige **Avanzado**.

## Paso 2 · Lienzo a 1080p y Twitch a 720p
1. **Ajustes → Vídeo**:
   - **Resolución base (lienzo):** 1920x1080
   - **Resolución de salida (escalada):** 1920x1080
   - **Valores comunes de FPS:** 60
2. **Ajustes → Salida → pestaña Emisión** → **Reescalar salida**: en el desplegable del filtro elige **Bicúbico** (no "Deshabilitado") y en la casilla de al lado pon **1280x720**. Bicúbico se ve nítido y no carga mucho tu Iris Xe; Lanczos es algo más nítido pero gasta más.
   El directo de Twitch sigue igual que ahora, y la grabación del PC sale a 1080p.

## Paso 3 · Grabación en el PC
En **Ajustes → Salida → pestaña Grabación**:

| Opción | Qué poner |
|---|---|
| Ruta de grabación | Una carpeta fácil, p. ej. `Vídeos\Directos` |
| Formato de grabación | **MKV** (si se cuelga el PC, la grabación no se pierde) |
| Pistas de audio | Marca **1, 2, 3 y 4** |
| Codificador de vídeo | **QuickSync H.264** (tu Intel Iris Xe; en algunas versiones sale como "Intel QSV H.264") |
| Reescalar salida | **Sin marcar** |
| Control de frecuencia | **VBR** |
| Tasa de bits | **12000 Kbps** (máxima: 16000) |
| Intervalo de fotogramas clave | 2 s |
| Preajuste / uso objetivo | **Equilibrado** ("Balanced") |

Así ocupa unos **5-6 GB por hora**: 3 horas son unos 16 GB.

### ⚠️ Prueba antes de un directo de verdad (tu gráfica es integrada)
La Iris Xe puede con esto, pero va justa: hace a la vez el directo, la grabación y la cámara aparte.
1. **Portátil enchufado** al cargador y Windows en **"Máximo rendimiento"** (Configuración → Sistema → Energía).
2. Haz una **grabación de prueba de 10 minutos** con la emisión activada (puedes emitir sin anunciarlo o hacer solo la grabación con el juego en marcha).
3. Mira la barra de abajo de OBS (o **Ver → Estadísticas**): **"Fotogramas perdidos por codificación"** y **"…por renderizado"** deben estar en **0 % o casi**.
4. Si salen fotogramas perdidos o el directo va a tirones, quita cosas en este orden hasta que vaya fino:
   - (a) quita el filtro **Source Record** de la cámara (paso 5);
   - (b) baja la tasa de bits de la grabación a **8000**;
   - (c) en Ajustes → Vídeo, pon los FPS a **30**.

## Paso 4 · Audio en pistas separadas
1. En el panel **Mezclador de audio**, pulsa la rueda ⚙️ → **Propiedades de audio avanzadas**.
2. En la columna **Pistas**, marca solo esto:

| Fuente | Pistas |
|---|---|
| Tu micrófono | **1 y 2** |
| **Capturadora** (sonido de la consola) | **1 y 3** |
| Audio del escritorio (si lo usas) | **1 y 3** |
| Música (Spotify, navegador…) | **1 y 4** |
| Discord o llamada con amigos | **1 y 3** |

La pista 1 lleva todo mezclado (la que va a Twitch). Las demás me sirven a mí para:
- **quitar la música** si da problemas de derechos de autor;
- **subir tu voz** cuando el juego la tapa;
- **oír bien a la IA o a tus amigos**.

## Paso 5 · Tu cámara grabada aparte (plugin "Source Record")
Esto hace que la pantalla partida y las miniaturas salgan con tu cara nítida.
1. Busca en Google **"Source Record OBS plugin"**: es gratis, en la web oficial de OBS (obsproject.com → Plugins). Descarga el instalador de Windows e instálalo con OBS cerrado.
2. Abre OBS → clic derecho en la fuente de tu **cámara** → **Filtros** → **+** → **Source Record**.
3. Configúralo así:
   - **Grabar modo:** Grabación (graba solo cuando grabas en OBS)
   - **Ruta:** la misma carpeta de antes
   - **Formato:** mkv
   - **Codificador:** QuickSync H.264, **6000 Kbps**
   - **Resolución:** la de la cámara, sin reescalar (1080p si tu cámara lo da)

   En la propiedad de la cámara (doble clic), pon **Resolución 1920x1080** si la cámara la admite.

## Paso 6 · Cada directo
1. Antes de empezar, pulsa **Iniciar grabación** además de **Iniciar transmisión**. Hay una opción para que se haga solo: **Ajustes → General → "Grabar automáticamente al emitir"** ✅.
2. **Cuando pase algo gracioso, di en voz alta "¡CLIP!"**. Lo busco en la transcripción y no se me escapa ningún momento.
3. Al terminar, OBS deja en la carpeta 1 archivo grande (pantalla + audio) y 1 de la cámara.

## Paso 7 · Enviármelo
1. Sube **los dos archivos .mkv**, tal cual (no hace falta convertirlos), a Google Drive en una carpeta por directo, por ejemplo `Directo 05-12 GTA`.
2. Dime en el chat que ya está y pásame el enlace de Twitch del directo, como siempre.
3. Cuando yo lo tenga descargado, ya puedes borrarlos de Drive para que no se llene.

> **Espacio en Drive:** la cuenta gratis tiene 15 GB y un directo de 3 h ocupa unos 16-20 GB. Tienes dos opciones:
> - **Google One de 100 GB** (unos 2 €/mes).
> - **Bajar la tasa de bits del paso 3 a 8000 Kbps** (unos 3,6 GB por hora). Sigue siendo mejor que el VOD de Twitch.

## Paso 8 · Prueba de 2 minutos (hacerla una vez, antes del próximo directo)
1. Con el juego en marcha, tu cámara, el micro y algo de música, pulsa **Iniciar grabación** (no hace falta emitir), habla un poco y para a los 2 minutos.
2. En la carpeta tienen que salir **2 archivos .mkv** de la misma hora:
   - el **grande**, con la escena completa (partida + tu cámara + alertas), como se ve en Twitch;
   - el **de la cámara**, solo tu cara.
3. Súbelos a Drive tal cual y dímelo: miro la imagen, las 4 pistas de audio y la calidad, y te digo si está listo.

## Problemas ya vistos (8.º directo, 5 dic)
- **Solo salió la cámara (boca abajo) y no la partida:** ese archivo era el del filtro Source Record. La grabación principal no llegó a empezar. Arreglo: **Ajustes → General → "Grabar automáticamente al emitir"** ✅, y comprobar que el **punto rojo de grabación** de abajo de OBS está encendido al empezar el directo.
- **Cámara boca abajo:** en la escena la tienes girada, pero Source Record graba la cámara "en bruto", sin el giro. No pasa nada: la giro yo al editar.
- **Un .mp4 y un .mkv iguales:** no hace falta convertir ni "remultiplexar"; sube solo el .mkv.
- **Pistas de audio vacías:** en el filtro Source Record no importa; en la grabación grande se revisan con la prueba del paso 8.

---

**Si algún día no grabas en local, no pasa nada:** me pasas el enlace del directo de Twitch y lo descargo yo como hasta ahora.
