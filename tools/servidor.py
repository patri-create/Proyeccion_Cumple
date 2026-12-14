#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Servidor local para ver la presentación mientras se trabaja en ella.

Igual que `python3 -m http.server`, pero pidiendo al navegador que no
guarde nada en caché. Así cualquier cambio en el HTML, el CSS, el JS,
las fotos o los sonidos se ve recargando sin más, sin Cmd+Shift+R y sin
tener que tocar números de versión.

    python3 tools/servidor.py

y abre http://localhost:8000

Para parar, Ctrl+C.
Esto solo afecta a tu máquina: al publicar en GitHub Pages la caché
funciona de forma normal, que es lo que interesa allí.
"""

import http.server
import os
import socketserver

PUERTO = 8000
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


class SinCache(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.abspath(RAIZ), **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def log_message(self, formato, *args):
        # Solo los errores: el registro de cada archivo no aporta nada
        if args and str(args[1]).startswith(('4', '5')):
            super().log_message(formato, *args)


class Reutilizable(socketserver.TCPServer):
    allow_reuse_address = True


if __name__ == '__main__':
    with Reutilizable(('', PUERTO), SinCache) as servidor:
        print(f'Presentación en http://localhost:{PUERTO}')
        print('Sin caché: recarga normal y verás los cambios. Ctrl+C para parar.')
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            print('\nServidor parado.')
