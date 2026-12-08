# Guía de OBS: grabar los directos con más calidad

Sirve para que, además del directo en Twitch, se te guarde en el PC una grabación mucho mejor.
Así los clips y los vídeos salen nítidos, tu cara se ve bien en la pantalla partida y puedo separar tu voz, el juego y la música.
Se configura **una sola vez** (unos 15 minutos). Los nombres de los menús son los de OBS en español.

---

## Paso 0 · Consola y capturadora (tu caso)
1. **En la PS5/Xbox:** Ajustes → Pantalla y vídeo:
   - **HDR: desactivado** (Ajustes → Pantalla y vídeo → Salida de vídeo → HDR). Con HDR, la imagen llega a OBS oscura y sin color en los juegos HDR, como GTA 6 (Rocket League no usa HDR y por eso se ve bien). Comprobado en la prueba del 8 dic.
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
| Pistas de audio | Marca **1, 2, 3, 4 y 5** |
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

## Paso 4 · Audio: qué va al directo, qué oyes solo tú y qué me llega a mí
**Idea clave:** el "Audio del escritorio" graba TODO lo que suena en el PC (Discord y Speech Chat incluidos). Se cambia por una **"Captura de audio de aplicación"** por programa, y así se elige qué entra y qué no. Necesita OBS 28 o más nuevo y Windows 10/11 actualizado.

### 4.1 · Preparar
1. **Música en un navegador y Speech Chat en OTRO.** Por ejemplo, YouTube en **Chrome** y Speech Chat en **Edge**. Si los dos van en el mismo navegador, OBS no los puede separar.
2. **Ajustes → Audio → Avanzado → Dispositivo de monitorización:** tus **auriculares**.
3. **Quitar "Audio del escritorio"**: en Ajustes → Audio pon "Audio del escritorio" en **Desactivado**, o bórralo de la escena.
4. **Borrar el micro antiguo** de la escena (clic derecho → Eliminar). Si sigue encendido, tu voz se duplica con eco. Si algún día falla el voice mode, se vuelve a añadir.

### 4.2 · Añadir las fuentes nuevas
**+** en Fuentes → **Captura de audio de aplicación**. En cada una pon **"Prioridad de coincidencia de ventana: El ejecutable debe coincidir"**, para que no se pierda al cambiar de pestaña.
- **"Música"** → la ventana de Chrome (`chrome.exe`).
- **"Speech Chat"** → la ventana de Edge (`msedge.exe`).
- **"Discord"** → `Discord.exe`. Es opcional: si no quieres que se grabe, no lo añadas.

**Alertas (Overlay y TriggerFyre):** doble clic en cada una → marca ✅ **"Controlar el audio mediante OBS"**. Si no, su sonido iba por el audio del escritorio y, al quitarlo, se perdería.

### 4.3 · Pistas y monitorización
**Mezclador de audio → ⚙️ → Propiedades de audio avanzadas:**

| Fuente | Monitorización | Pistas | Resultado |
|---|---|---|---|
| Micro (voice mode) | Desactivada | **1 y 2** | Directo ✅ · tu voz aparte para mí |
| Capturadora (juego) | La que tengas ahora | **1 y 3** | Directo ✅ · lo oyes ✅ |
| Overlay (alertas) | **Monitorizar y salida** | **1 y 3** | Directo ✅ · lo oyes ✅ |
| TriggerFyre | **Monitorizar y salida** | **1 y 3** | Directo ✅ · lo oyes ✅ |
| Música (Chrome) | Desactivada | **1 y 4** | Directo ✅ · la oyes ✅ (Windows) |
| Speech Chat (Edge) | Desactivada | **solo 5** | Directo ❌ · lo oyes ✅ (Windows) · grabado para mí |
| Discord | Desactivada | **solo 5** | Directo ❌ · lo oyes ✅ (Windows) · grabado para mí |

¿Por qué funciona? A Twitch solo va la **pista 1**, así que lo que está **solo en la 5** no sale en el directo. Speech Chat y Discord los sigues oyendo normal por Windows, y quedan grabados en la pista 5. Así sé qué te dijo el chat o tu amigo cuando reaccionas, para el contexto de los clips.

### 4.3b · Volumen del micro (voice mode)
- **Voice mode: entrada 100 y salida 100** (escala 0-200; 100 = sin tocar). Por encima de 100 la voz satura en los gritos y eso no se arregla al editar.
- **Windows** (Configuración → Sonido → Entrada → tu micro): ~**80-100**.
- **En OBS**: hablando normal, la barra del micro en lo **amarillo** (~-15 a -10 dB); gritando, que **no llegue al rojo**. Si se queda corta (le pasó a Albert el 8 dic): Windows a 100, el control del mezclador de OBS al máximo (0 dB; ese control solo baja, nunca sube) y un filtro **"Ganancia"** de +6 a +15 dB **encima** del Limitador en la lista de filtros. No subir el voice mode.
- **Filtro "Limitador"** en el micro (clic derecho → Filtros → + → Limitador, **umbral -3 dB**): evita que los gritos saturen en el directo y en la grabación.

### 4.4 · Comprobar
- **Ajustes → Salida → Emisión → Pista de audio: 1.**
- **Ajustes → Salida → Grabación → Pistas de audio: 1, 2, 3, 4 y 5** marcadas.
- En el mezclador, al hablar el Speech Chat se mueve su barra, pero la de Twitch no cambia. La prueba de verdad es la del paso 8: la escucho yo pista por pista.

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
3. Durante esos 2 minutos: pon música en Chrome, haz que Speech Chat lea un mensaje, lanza una **alerta de prueba**, habla y **pega un grito** (para comprobar que no satura).
4. Súbelos a Drive tal cual y dímelo: miro la imagen, las 5 pistas de audio (que el Speech Chat NO esté en la pista 1) y la calidad, y te digo si está listo.

## Si el directo va a tirones (sobre todo al saltar alertas)
El portátil (Iris Xe) hace a la vez el directo, la grabación, la cámara aparte, las alertas (navegador) y Chrome/Edge/Discord. Por orden, de lo que más ayuda a lo que menos:
1. **Mirar qué falla:** Ver → Estadísticas durante una alerta de prueba. "Perdidos por renderizado" = la gráfica no llega; "por codificación" = el codificador no llega; "perdidos (red)" = internet.
2. **OBS como administrador** (clic derecho en el icono → Ejecutar como administrador; o Propiedades → Compatibilidad → siempre). Da prioridad a OBS en la gráfica: suele quitar los tirones de render en gráficas integradas.
3. **Ajustes → Vídeo → FPS: 30** para GTA 6 (la PS5 lo saca a 30: a 60 se graban fotogramas repetidos). La mitad de trabajo para todo. En Rocket League se puede probar 60.
4. **Source Record en QuickSync, no x264** (x264 tira del procesador), y **la cámara a 1280x720 y 30 FPS**. Si aun así va justo, quitar Source Record.
5. **Alertas (Overlay y TriggerFyre):** en sus propiedades, "Usar FPS personalizados" = **30**, tamaño **1920x1080** (no más), y alertas de vídeo cortas y ligeras. Ajustes → Avanzado: aceleración por hardware de la fuente del navegador **activada**.
6. **Emisión en QuickSync** (nunca x264) y, si va a 30 FPS, ~4500 Kbps.
7. **Audio a 48 kHz** en OBS (Ajustes → Audio) y en Windows (micro y auriculares → Propiedades → Avanzado → 48000 Hz).
8. **Windows:** enchufado, "Máximo rendimiento", **Modo de juego activado**; cerrar pestañas que no se usen; en Discord, Ajustes → Avanzado → aceleración por hardware desactivada.
9. Si aún va justo: grabación a **8000 Kbps**.

## Problemas ya vistos (8.º directo, 5 dic)
- **Solo salió la cámara (boca abajo) y no la partida:** ese archivo era el del filtro Source Record. La grabación principal no llegó a empezar. Arreglo: **Ajustes → General → "Grabar automáticamente al emitir"** ✅, y comprobar que el **punto rojo de grabación** de abajo de OBS está encendido al empezar el directo.
- **Cámara boca abajo:** en la escena la tienes girada, pero Source Record graba la cámara "en bruto", sin el giro. No pasa nada: la giro yo al editar.
- **Un .mp4 y un .mkv iguales:** no hace falta convertir ni "remultiplexar"; sube solo el .mkv.
- **Pistas de audio vacías:** en el filtro Source Record no importa; en la grabación grande se revisan con la prueba del paso 8.

---

**Si algún día no grabas en local, no pasa nada:** me pasas el enlace del directo de Twitch y lo descargo yo como hasta ahora.
