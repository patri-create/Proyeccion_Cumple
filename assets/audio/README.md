# Carpeta de audio

Los **efectos ya están puestos**: están generados por síntesis con
`tools/generar-sonidos.py`, así que no dependen de ninguna descarga ni
tienen problemas de licencia. La **música de fondo sigue pendiente**.

Si falta algún archivo, simplemente no suena: la presentación no se rompe.

## Música de fondo
Hay dos pistas, las dos en bucle:

| Archivo | Desde dónde suena |
|---|---|
| `musica-misterio.mp3` | Diapositiva 1, el expediente |
| `musica-ambiente.mp3` | Diapositiva 9, las fichas del Presente |
| `musica-misterio.mp3` | Diapositiva 49, vuelta al escritorio |
| `musica-animada.mp3` | Diapositiva 51, las proyecciones del futuro |
| `musica-misterio.mp3` | Diapositiva 54, la intrusión |
| `musica-ambiente.mp3` | Diapositiva 62, el directorio Futuro y el cierre |

El cambio se hace con fundido de salida y de entrada. La segunda la pone el
generador de fichas: está en `MUSICA_FICHAS`, al principio de
`tools/generar-fichas.py`, para que no se pierda al regenerar las fichas.
Cada pista va declarada con `data-music` en la diapositiva donde empieza y
las siguientes la heredan: mientras ninguna indique otra distinta, la misma
sigue sonando sin reiniciarse ni cortarse.

Para cambiar de música a partir de cierto punto, basta con poner otro
`data-music` en la diapositiva donde deba empezar; el cambio se hace con
fundido de salida y de entrada.

Suena **16 dB por debajo de los efectos**. Eso se controla con `CONFIG.musicDb`
en `js/app.js`: el volumen se calcula solo a partir del de los efectos, así
que si subes `sfxVolume` la música lo sigue manteniendo esa diferencia.

## Efectos (SFX) — ya incluidos
Se registran en `js/app.js`, objeto `SFX`. Se disparan con `data-sfx` (al entrar
en la diapositiva) o `data-click-sfx` (al pulsar un elemento).

Están sintetizados, no grabados. Para retocar alguno, edita su función en
`tools/generar-sonidos.py` y ejecuta `python3 tools/generar-sonidos.py`
(necesita numpy y ffmpeg). También puedes sustituir el `.mp3` por otro tuyo
conservando el nombre.

| Archivo | Nombre | Dónde suena |
|---|---|---|
| `sfx-retina.mp3` | `retina` | Escáner de retina (unos 9 s, marca la duración del escaneo) |
| `sfx-descifrar-documento.mp3` | `documento` | Informe de síntesis, al entrar en la diapositiva |
| `sfx-loading-skills.mp3` | `loading` | Cada barra del perfil táctico, al cargarse |
| `sfx-descifrar.mp3` | `descifrar` | Al descifrar una foto o un informe de las fichas |
| `sfx-tecla.mp3` | `type` | Cada línea que sale por una terminal, en ráfaga |
| `sfx-denegado.mp3` | `denied` | Enlace rechazado y al intentar avanzar sin autenticarse |
| `sfx-acceso.mp3` | `access` | "Acceso al archivo concedido" de la terminal |
| `sfx-alerta.mp3` | `alert` | Pregunta de seguridad |
| `sfx-revelar.mp3` | `reveal` | Bloques censurados, prueba adjunta y carpetas del escritorio |
| `sfx-click.mp3` | `click` | "Iniciar desencriptado" y envío de la respuesta |
| `sfx-beep.mp3` | `beep` | Sin uso actualmente |

**Los cambios de diapositiva son mudos a propósito**, así que los efectos de
escáner, sello y avance ya no existen. Sus funciones siguen en
`tools/generar-sonidos.py`: para recuperar alguno, vuelve a añadirlo al
diccionario `SONIDOS`, ejecuta el script y regístralo en el objeto `SFX`
de `app.js`.

## Dónde conseguir la música
- pixabay.com/music (uso libre, sin registro)
- freesound.org (requiere cuenta; revisa la licencia de cada archivo)
- incompetech.com (Kevin MacLeod, con atribución)

Busca en inglés: *spy*, *suspense loop*, *tension underscore*,
*cinematic ambient*, *heartbeat*. Que sean pistas largas y sin cambios
bruscos: se reproducen en bucle.

## Al sustituir un sonido

Si reemplazas un `.mp3` conservando el nombre, el navegador puede seguir
sirviendo el antiguo desde su caché.

Mientras trabajas, levanta la presentación con `python3 tools/servidor.py`
en lugar de `python3 -m http.server`: ese servidor pide al navegador que no
guarde nada, así que basta con recargar.

Para la versión publicada, sube `CONFIG.audioVersion` en `js/app.js` y se
descargarán todos de nuevo.

## Volumen de los vídeos

Los seis vídeos de las fichas suenan 3 dB por encima de su nivel normal. La
propiedad de volumen de un vídeo no pasa de su máximo, así que el audio se
encamina por un nodo de ganancia; el valor está en `CONFIG.videoDb`, en
`js/app.js`. Mientras un vídeo suena, la música baja a un cuarto y vuelve al
pausarlo o al salir de la ficha.
