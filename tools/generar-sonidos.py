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
    """Escáner: barrido ascendente con trémolo y lecho de ruido."""
    dur = 1.3
    barrido = sweep(280, 1500, dur)
    tremolo = 0.65 + 0.35 * np.sin(2 * np.pi * 11 * t(dur))
    lecho = lowpass(noise(dur, 4), 900) * 0.3
    zumbido = sine(70, dur) * 0.18
    x = barrido * tremolo * 0.55 + lecho + zumbido
    return pad(env(x, ataque=0.12, release=0.25))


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
    """Pasada de escáner sobre la ficha: ida y vuelta."""
    dur = 0.55
    ida = sweep(1500, 380, dur / 2)
    vuelta = sweep(380, 1500, dur / 2)
    x = np.concatenate([ida, vuelta]) * 0.5
    # el redondeo de dur/2 puede dejar una muestra de diferencia
    n = highpass(lowpass(noise(dur, 5), 3000), 600)[:len(x)] * 0.35
    return pad(env(x + n[:len(x)], ataque=0.03, release=0.12))


def sfx_sello():
    """Golpe de sello: impacto grave y seco."""
    cuerpo = decay(sine(68, 0.22) + sine(104, 0.22) * 0.5, 0.055)
    impacto = decay(noise(0.06, 6), 0.012)
    return pad(mezcla(cuerpo * 0.8, lowpass(impacto, 2500) * 0.6))


def sfx_revelar():
    """Desclasificar: blip ascendente suave."""
    x = sweep(420, 980, 0.2) * 0.7 + sine(1960, 0.2) * 0.12
    return pad(env(x, ataque=0.012, release=0.12))


def sfx_alerta():
    """Aviso: dos tonos alternos repetidos."""
    def tono(f, d=0.12):
        return env(square(f, d, 0.4) * 0.5 + sine(f, d) * 0.5,
                   ataque=0.006, release=0.03)
    hueco = np.zeros(int(SR * 0.05))
    seq = [tono(988), hueco, tono(740), hueco, tono(988), hueco, tono(740)]
    return pad(lowpass(np.concatenate(seq), 4200))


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
