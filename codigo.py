"""Abre index.html en el navegador y le entrega la canción, la letra y los tiempos.

En VSCode: abre este archivo y pulsa el botón Ejecutar (▶), o escribe  python abrir.py
"""
import functools
import http.server
import os
import webbrowser

CARPETA = os.path.dirname(os.path.abspath(__file__))


class Servidor(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    faltan = [n for n in ("index.html", "cancion.mp3", "letra.txt", "tiempos.json")
              if not os.path.exists(os.path.join(CARPETA, n))]
    if faltan:
        print("Faltan en", CARPETA, ":", ", ".join(faltan))
        return
    manejador = functools.partial(Servidor, directory=CARPETA)
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), manejador) as servidor:
        direccion = f"http://127.0.0.1:{servidor.server_port}/index.html"
        print("Abriendo", direccion)
        print("Deja esta terminal abierta. Para cerrar: Ctrl+C")
        webbrowser.open(direccion)
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            print("\nCerrado.")


if __name__ == "__main__":
    main()