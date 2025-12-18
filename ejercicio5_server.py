from wsgiref.simple_server import make_server

def app(environ, start_response):
    path = environ.get("PATH_INFO", "/")

    if path == "/":
        start_response("200 OK", [("Content-Type", "text/plain; charset=utf-8")])
        return [b"Inicio"]

    if path == "/saludo":
        start_response("200 OK", [("Content-Type", "text/plain; charset=utf-8")])
        return [b"Hola mundo desde WSGI"]

    start_response("404 Not Found", [("Content-Type", "text/plain; charset=utf-8")])
    return [b"Ruta no encontrada"]

if __name__ == "__main__":
    server = make_server("0.0.0.0", 8000, app)
    print("WSGI corriendo en http://localhost:8000")
    server.serve_forever()



