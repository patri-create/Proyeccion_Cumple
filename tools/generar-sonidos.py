#!/usr/bin/env python3
"""
Genera por síntesis los efectos de sonido de la presentación.

No descarga nada: todo se construye con osciladores y ruido, que es
justo la estética de consola que pide el expediente.

Uso:
    python3 tools/generar-sonidos.py

Escribe los .mp3 en assets/audio/. Requiere numpy y ffmpeg.
Para retocar un sonido, cambia su función y vuelve a ejecutarlo.
"""

import os
import subprocess
import wave
import numpy as np

SR = 44100                      # frecuencia de muestreo
AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, '..', 'assets', 'audio')


# ----------------------------------------------------------------- utilidades

def t(dur):
    """Vector de tiempo de `dur` segundos."""
    return np.linspace(0, dur, int(SR * dur), endpoint=False)


def sine(freq, dur, fase=0.0):
    return np.sin(2 * np.pi * freq * t(dur) + fase)


def square(freq, dur, duty=0.5):
    x = (t(dur) * freq) % 1.0
    return np.where(x < duty, 1.0, -1.0)


def saw(freq, dur):
    return 2.0 * ((t(dur) * freq) % 1.0) - 1.0


def sweep(f0, f1, dur, forma='sine'):
    """Barrido de frecuencia de f0 a f1 (logarítmico)."""
    ts = t(dur)
    k = np.log(f1 / f0) / dur if f0 > 0 else 0
    fase = 2 * np.pi * f0 * (np.exp(k * ts) - 1) / k if k else 2 * np.pi * f0 * ts
    return np.sin(fase) if forma == 'sine' else np.sign(np.sin(fase))


def noise(dur, semilla=0):
    rng = np.random.default_rng(semilla)
    return rng.uniform(-1, 1, int(SR * dur))


def env(x, ataque=0.005, caida=0.0, sostenido=1.0, release=0.05):
    """Envolvente ADSR sencilla, en segundos."""
    n = len(x)
    e = np.ones(n)
    na, nd, nr = int(SR * ataque), int(SR * caida), int(SR * release)
    na, nd, nr = min(na, n), min(nd, n), min(nr, n)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nd:
        e[na:na + nd] = np.linspace(1, sostenido, nd)
    if na + nd < n - nr:
        e[na + nd:n - nr] = sostenido
    if nr:
        e[n - nr:] = np.linspace(e[n - nr - 1] if n - nr > 0 else 1, 0, nr)
    return x * e


def decay(x, tau=0.08):
    """Caída exponencial: lo que da el punto seco de un pitido."""
    return x * np.exp(-t(len(x) / SR) / tau)


def lowpass(x, corte):
    """Filtro paso bajo de un polo."""
    a = 1 - np.exp(-2 * np.pi * corte / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc)
        y[i] = acc
    return y


def highpass(x, corte):
    return x - lowpass(x, corte)


def lowpass_var(x, cortes):
    """Paso bajo cuya frecuencia de corte cambia muestra a muestra.
    Es lo que permite imitar el carro de un escáner moviéndose."""
    a = 1 - np.exp(-2 * np.pi * np.asarray(cortes) / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += a[i] * (v - acc)
        y[i] = acc
    return y


def bandpass(x, bajo, alto, polos=2):
    """Paso banda. Con un solo polo la pendiente es muy suave y se cuela
    demasiado agudo, así que por defecto encadena dos."""
    y = x
    for _ in range(polos):
        y = lowpass(y, alto)
    return highpass(y, bajo)


def triangular(dur, pasadas):
    """Posición del carro: va y viene `pasadas` veces, de 0 a 1."""
    ts = t(dur)
    return np.abs(((ts / dur * pasadas) % 1.0) * 2 - 1)


def pad(x, antes=0.0, despues=0.02):
    return np.concatenate([np.zeros(int(SR * antes)), x, np.zeros(int(SR * despues))])


def mezcla(*partes):
    n = max(len(p) for p in partes)
    out = np.zeros(n)
    for p in partes:
        out[:len(p)] += p
    return out


def guardar(nombre, x, pico=0.72):
    """Normaliza, pasa a 16 bits, escribe WAV y lo convierte a MP3."""
    x = np.nan_to_num(x)
    m = np.max(np.abs(x))
    if m > 0:
        x = x / m * pico
    # rampa final para que no chasquee al cortar
    n = min(len(x), int(SR * 0.006))
    x[-n:] *= np.linspace(1, 0, n)

    wav = os.path.join(SALIDA, nombre + '.wav')
    mp3 = os.path.join(SALIDA, nombre + '.mp3')
    with wave.open(wav, 'w') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((x * 32767).astype('<i2').tobytes())

    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav,
                    '-codec:a', 'libmp3lame', '-b:a', '96k', mp3], check=True)
    os.remove(wav)
    print(f"  {nombre+'.mp3':26} {len(x)/SR:.2f} s   {os.path.getsize(mp3)/1024:5.1f} KB")


# ------------------------------------------------------------------- sonidos

def sfx_beep():
    """Pitido corto de consola."""
    x = decay(square(1320, 0.09, duty=0.35) * 0.6 + sine(1320, 0.09) * 0.4, 0.025)
    return pad(lowpass(x, 5200))


def sfx_click():
    """Tic seco de pulsación."""
    x = decay(noise(0.02, 1) * 0.6 + sine(2400, 0.02) * 0.4, 0.006)
    return pad(highpass(x, 900))


def sfx_tecla():
    """Golpe de tecla del terminal. Muy discreto: suena muchas veces."""
    x = decay(noise(0.012, 2), 0.004)
    return pad(highpass(x, 1800) * 0.5, despues=0.01)


def sfx_siguiente():
    """Barrido suave al cambiar de diapositiva."""
    n = lowpass(noise(0.28, 3), 2600)
    n = highpass(n, 400)
    barrido = sweep(300, 1500, 0.28) * 0.25
    return pad(env(n * 0.7 + barrido, ataque=0.04, release=0.18))


def sfx_denegado():
    """Zumbido de rechazo: dos golpes graves y desafinados."""
    def golpe():
        g = square(92, 0.17, duty=0.5) * 0.6 + square(97, 0.17, duty=0.5) * 0.4
        return env(lowpass(g, 1400), ataque=0.004, release=0.05)
    hueco = np.zeros(int(SR * 0.07))
    return pad(np.concatenate([golpe(), hueco, golpe()]))


def sfx_retina():
    """Escáner de retina: motor, carro que va y viene, y lámpara.

    Nada de barridos sintéticos: el carro es ruido filtrado cuya banda
    se desplaza, que es lo que de verdad suena como un escáner.
    """
    dur, pasadas = 1.45, 3
    ts = t(dur)
    pos = triangular(dur, pasadas)

    # Carro: la banda de ruido sube y baja con la posición
    carro = lowpass_var(noise(dur, 11), 600 + 2400 * pos)
    carro = lowpass(carro, 5000)          # quita el siseo más fino
    carro = highpass(carro, 350) * 1.8

    # Motor paso a paso: zumbido grave con ondulación
    motor = lowpass(noise(dur, 12), 190) * 0.55
    motor *= 1 + 0.4 * np.sin(2 * np.pi * 46 * ts)

    # Lámpara: hilo agudo y constante, apenas audible
    lampara = np.sin(2 * np.pi * (3050 + 90 * pos) * ts) * 0.07

    # Chasquidos al cambiar de sentido
    clics = np.zeros(len(ts))
    for k in range(1, pasadas):
        i = int(len(ts) * k / pasadas)
        golpe = decay(noise(0.025, 13 + k), 0.005)
        clics[i:i + len(golpe)] += highpass(golpe, 1200)[:len(clics) - i] * 0.5

    x = carro * 0.55 + motor + lampara + clics
    return pad(env(x, ataque=0.09, release=0.22))


def sfx_acceso():
    """Acceso concedido: tres notas ascendentes y cola brillante."""
    notas = [(659, 0.10), (880, 0.10), (1319, 0.34)]
    partes, pos = [], 0.0
    for f, d in notas:
        x = sine(f, d) * 0.6 + sine(f * 2, d) * 0.2 + square(f, d, 0.25) * 0.12
        partes.append(pad(decay(x, 0.16), antes=pos, despues=0))
        pos += d * 0.82
    cola = pad(decay(sine(2637, 0.5) * 0.12, 0.2), antes=0.22, despues=0)
    return pad(mezcla(*partes, cola))


def sfx_escaner():
    """Entrada a la ficha: una sola pasada de carro, breve y discreta."""
    dur = 0.6
    ts = t(dur)
    pos = np.linspace(0, 1, len(ts))          # una pasada, sin volver

    carro = lowpass_var(noise(dur, 14), 500 + 2200 * pos)
    carro = lowpass(carro, 4600)
    carro = highpass(carro, 300) * 1.7
    motor = lowpass(noise(dur, 15), 170) * 0.45
    motor *= 1 + 0.35 * np.sin(2 * np.pi * 40 * ts)

    # Obturador al final de la pasada
    obturador = np.zeros(len(ts))
    golpe = decay(noise(0.03, 16), 0.006)
    i = len(ts) - len(golpe)
    obturador[i:] += highpass(golpe, 900) * 0.6

    x = carro * 0.5 + motor + obturador
    return pad(env(x, ataque=0.05, release=0.14))


def sfx_sello():
    """Sello contra el papel: madera sobre mesa, nada de retumbe.

    Son dos modos resonantes que se apagan enseguida, más el golpe seco
    y un poco de roce de papel. Sin cola grave.
    """
    dur = 0.18
    madera = (np.exp(-t(dur) / 0.028) * np.sin(2 * np.pi * 186 * t(dur)) * 0.6
              + np.exp(-t(dur) / 0.016) * np.sin(2 * np.pi * 437 * t(dur)) * 0.4)
    impacto = decay(bandpass(noise(0.05, 6), 250, 3000), 0.008)
    papel = decay(bandpass(noise(0.10, 17), 2000, 6000), 0.03) * 0.10
    return pad(mezcla(madera * 1.3, impacto * 0.6, papel))


def sfx_revelar():
    """Desclasificar: roce seco, como retirar una tira de tinta.

    Sin glissando ni nota: eso era lo que lo hacía sonar a videojuego.
    """
    roce = decay(bandpass(noise(0.13, 18), 700, 3200), 0.04) * 0.8
    base = decay(np.sin(2 * np.pi * 190 * t(0.13)), 0.03) * 0.55
    return pad(mezcla(roce, base))


def sfx_alerta():
    """Pregunta en pantalla: un aviso discreto, no una alarma.

    Dos senoides en quinta, ataque suave y nada de onda cuadrada.
    """
    dur = 0.55
    x = (np.sin(2 * np.pi * 523.25 * t(dur)) * 0.55
         + np.sin(2 * np.pi * 784.0 * t(dur)) * 0.35
         + np.sin(2 * np.pi * 1046.5 * t(dur)) * 0.10)
    return pad(env(decay(x, 0.26), ataque=0.03, release=0.2))


SONIDOS = {
    'sfx-beep':       sfx_beep,
    'sfx-click':      sfx_click,
    'sfx-tecla':      sfx_tecla,
    'sfx-siguiente':  sfx_siguiente,
    'sfx-denegado':   sfx_denegado,
    'sfx-retina':     sfx_retina,
    'sfx-acceso':     sfx_acceso,
    'sfx-escaner':    sfx_escaner,
    'sfx-sello':      sfx_sello,
    'sfx-revelar':    sfx_revelar,
    'sfx-alerta':     sfx_alerta,
}


if __name__ == '__main__':
    os.makedirs(SALIDA, exist_ok=True)
    print("Generando efectos de sonido:")
    for nombre, fn in SONIDOS.items():
        guardar(nombre, fn())
    print("Listo.")
