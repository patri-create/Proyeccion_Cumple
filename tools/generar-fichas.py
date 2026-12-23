#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Monta las diapositivas del directorio Presente dentro de index.html.

Los textos están en tools/fichas.py. Este script solo los convierte en
HTML y los coloca entre las marcas FICHAS:INICIO y FICHAS:FIN.

    python3 tools/generar-fichas.py

Ojo: todo lo que haya entre esas dos marcas se reescribe. Si retocas una
ficha a mano en index.html, pásalo también a tools/fichas.py o lo
perderás en la siguiente ejecución.
"""

import html
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fichas import FICHAS                                    # noqa: E402

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
MEDIA = os.path.join(RAIZ, 'assets', 'img', 'presente')
INDEX = os.path.join(RAIZ, 'index.html')

INICIO = '    <!-- FICHAS:INICIO (generado por tools/generar-fichas.py) -->'
FIN = '    <!-- FICHAS:FIN -->'

# Iniciales para el código de archivo
SIGLAS = {
    'Familia': 'FA', 'Gurupaso': 'GU', 'Jessica': 'JE',
    'Mariluz': 'ML', 'Rober': 'RO', 'Sahily': 'SH', 'Sara': 'SR',
    'Juanki': 'JU', 'Maria': 'MA',
    'Silvia': 'SI', 'Toni': 'TO',
}

# La música cambia al entrar en la primera ficha y sigue hasta el final.
# Para dejarlo como estaba, pon MUSICA_FICHAS = None.
MUSICA_FICHAS = './assets/audio/musica-ambiente.mp3'

CANDADO = ('<svg viewBox="0 0 24 24" aria-hidden="true">'
           '<rect x="5" y="11" width="14" height="10" rx="2" />'
           '<path d="M8 11V8a4 4 0 0 1 8 0v3" /></svg>')

# Para los vídeos, el velo lleva un play con candado en lugar del candado solo
PLAY = ('<svg viewBox="0 0 24 24" aria-hidden="true" class="cover__play">'
        '<circle cx="12" cy="12" r="10" />'
        '<path d="M10 8.5l6 3.5-6 3.5z" /></svg>')


def mezclar(fichas):
    """Baraja repartiendo: nunca dos fichas seguidas de la misma persona
    si se puede evitar. Semilla fija para que el orden no cambie entre
    ejecuciones."""
    rnd = random.Random(26121996)
    por_persona = {}
    for f in fichas:
        por_persona.setdefault(f['archivo'].split('/')[0], []).append(f)
    for grupo in por_persona.values():
        rnd.shuffle(grupo)

    salida, ultima = [], None
    while any(por_persona.values()):
        # de las personas con material, la que más le quede (y no repita)
        candidatas = [p for p, g in por_persona.items() if g and p != ultima]
        if not candidatas:
            candidatas = [p for p, g in por_persona.items() if g]
        persona = max(candidatas, key=lambda p: len(por_persona[p]))
        salida.append(por_persona[persona].pop())
        ultima = persona
    return salida


def cover(etiqueta, es_video=False):
    icono = PLAY if es_video else CANDADO
    marca = ('<span class="cover__tipo">Vídeo</span>' if es_video else '')
    return (f'<span class="cover">{icono}{marca}'
            f'<span class="cover__label">Descifrar</span>'
            f'<span class="cover__hint">{html.escape(etiqueta)}</span></span>')


def fila(clave, valor, clase=''):
    c = f' class="{clase}"' if clase else ''
    return (f'            <div class="file-card__row"><dt>{html.escape(clave)}</dt>'
            f'<dd{c}>{html.escape(valor)}</dd></div>')


def seccion(f, numero, total):
    persona = f['archivo'].split('/')[0]
    codigo = f"P-{SIGLAS.get(persona, 'XX')}-{numero:03d}"
    es_video = f['tipo'] == 'video'
    ruta = './assets/img/presente/' + f['archivo']

    if es_video:
        # Con sonido y en bucle. Los controles permiten pausar y reanudar.
        medio = (f'              <video src="{ruta}" playsinline loop controls preload="metadata"></video>\n'
                 f'              <span class="shot__rec" aria-hidden="true">SEÑAL</span>')
        etiqueta = 'Vídeo interceptado · cifrado'
        clase_shot = 'shot shot--video protegido'
    else:
        medio = (f'              <img src="{ruta}" alt="" loading="lazy" />\n'
                 f'              <span class="shot__rec" aria-hidden="true">REC</span>')
        etiqueta = 'Imagen cifrada · AES-256'
        clase_shot = 'shot protegido'

    filas = [fila('Código de archivo', codigo, 'hi'),
             fila('Cómplices identificados', f['complices']),
             fila('Ubicación interceptada', f['ubicacion'])]
    if es_video:
        filas.append(fila('Método de obtención', f['metodo'], 'alerta'))

    # La primera ficha arranca la música de las fichas; el resto la hereda
    musica = (f' data-music="{MUSICA_FICHAS}"'
              if numero == 1 and MUSICA_FICHAS else '')

    return f'''
    <!-- {numero:02d} · {f['archivo']} -->
    <section class="slide slide--dossier"{musica}>
      <div class="slide__content">
        <p class="eyebrow">Directorio Presente · Archivo {numero:02d} de {total:02d}</p>

        <div class="file-card">
          <figure class="file-card__shot">
            <div class="{clase_shot}" data-click-sfx="descifrar" tabindex="0" role="button"
                 aria-label="Descifrar {'vídeo' if es_video else 'fotografía'}">
{medio}
              <span class="shot__code" aria-hidden="true">{html.escape(f['sello'])}</span>
              <span class="corner corner--tl"></span><span class="corner corner--tr"></span>
              <span class="corner corner--bl"></span><span class="corner corner--br"></span>
              {cover(etiqueta, es_video)}
            </div>
          </figure>

          <dl class="file-card__data">
{chr(10).join(filas)}
          </dl>

          <div class="file-card__report protegido" data-click-sfx="descifrar" tabindex="0" role="button"
               aria-label="Descifrar informe del analista">
            {cover('Informe protegido · Nivel 2')}
            <p class="report__label">Informe del analista</p>
            <p class="report__text">{html.escape(f['informe'])}</p>
          </div>
        </div>
      </div>
    </section>
'''


def main():
    # Comprobación de que todo el material existe
    faltan = [f['archivo'] for f in FICHAS
              if not os.path.exists(os.path.join(MEDIA, f['archivo']))]
    if faltan:
        print('ERROR, no encuentro estos archivos:')
        for f in faltan:
            print('   ', f)
        return 1

    # Material en disco que no está en ninguna ficha
    en_fichas = {f['archivo'] for f in FICHAS}
    sobran = []
    for carpeta in sorted(os.listdir(MEDIA)):
        d = os.path.join(MEDIA, carpeta)
        if not os.path.isdir(d):
            continue
        for nombre in sorted(os.listdir(d)):
            if nombre.lower().endswith(('.jpg', '.jpeg', '.png', '.mp4', '.mov')):
                rel = f'{carpeta}/{nombre}'
                if rel not in en_fichas:
                    sobran.append(rel)
    if sobran:
        print('Aviso: material sin ficha:')
        for s in sobran:
            print('   ', s)

    orden = mezclar(FICHAS)
    total = len(orden)
    bloques = [seccion(f, i + 1, total) for i, f in enumerate(orden)]

    doc = open(INDEX, encoding='utf-8').read()
    a, b = doc.index(INICIO), doc.index(FIN)
    doc = doc[:a + len(INICIO)] + '\n' + ''.join(bloques) + '\n' + doc[b:]
    open(INDEX, 'w', encoding='utf-8').write(doc)

    videos = sum(1 for f in orden if f['tipo'] == 'video')
    print(f'{total} fichas generadas ({total - videos} fotos y {videos} vídeos).')
    print('Orden:', ' · '.join(f['archivo'].split('/')[0] for f in orden[:10]), '…')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
