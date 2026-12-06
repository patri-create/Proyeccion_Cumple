# Carpeta de audio

Los **efectos ya están puestos**: están generados por síntesis con
`tools/generar-sonidos.py`, así que no dependen de ninguna descarga ni
tienen problemas de licencia. La **música de fondo sigue pendiente**.

Si falta algún archivo, simplemente no suena: la presentación no se rompe.

## Música de fondo
Se asigna en `index.html`, atributo `data-music` de cada `<section class="slide">`.
Una diapositiva sin `data-music` hereda la música de la anterior sin cortes.

| Archivo | Diapositivas |
|---|---|
| `musica-intro.mp3` | 01 Acceso denegado · 02 Acceso concedido · 03 Perfil |
| `musica-tension.mp3` | 04 Capacidades |
| `musica-misterio.mp3` | 05 Documento censurado |

(La numeración es la del *deck*; la portada de inicio no cuenta como diapositiva.)

## Efectos (SFX) — ya incluidos
Se registran en `js/app.js`, objeto `SFX`. Se disparan con `data-sfx` (al entrar
en la diapositiva) o `data-click-sfx` (al pulsar un elemento).

Están sintetizados, no grabados. Para retocar alguno, edita su función en
`tools/generar-sonidos.py` y ejecuta `python3 tools/generar-sonidos.py`
(necesita numpy y ffmpeg). También puedes sustituir el `.mp3` por otro tuyo
conservando el nombre.

| Archivo | Nombre | Dónde suena |
|---|---|---|
| `sfx-tecla.mp3` | `type` | Cada línea que sale por una terminal, en ráfaga |
| `sfx-denegado.mp3` | `denied` | Enlace rechazado y al intentar avanzar sin autenticarse |
| `sfx-acceso.mp3` | `access` | "Acceso al archivo concedido" de la terminal |
| `sfx-alerta.mp3` | `alert` | Pregunta de seguridad |
| `sfx-revelar.mp3` | `reveal` | Al desclasificar un bloque, la prueba adjunta o abrir un directorio |
| `sfx-beep.mp3` | `beep` | Fases del escaneo de retina |
| `sfx-click.mp3` | `click` | "Iniciar desencriptado" y envío de la respuesta |

**Los cambios de diapositiva son mudos a propósito.** Estos tres quedan
registrados en `app.js` pero sin disparar; para recuperarlos, pon
`data-sfx="scan"` (o `"stamp"`) en la `<section>` que quieras, o
`CONFIG.navSfx = 'next'`:

| Archivo | Nombre |
|---|---|
| `sfx-escaner.mp3` | `scan` |
| `sfx-sello.mp3` | `stamp` |
| `sfx-siguiente.mp3` | `next` |

## Dónde conseguir la música
- pixabay.com/music (uso libre, sin registro)
- freesound.org (requiere cuenta; revisa la licencia de cada archivo)
- incompetech.com (Kevin MacLeod, con atribución)

Busca en inglés: *spy*, *suspense loop*, *tension underscore*,
*cinematic ambient*, *heartbeat*. Que sean pistas largas y sin cambios
bruscos: se reproducen en bucle.
