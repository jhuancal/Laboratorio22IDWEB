import json

LIBROS = [
    {"id": 1, "titulo": "La Odisea", "autor": "Homero", "anio": 1400}
]
NEXT_ID = 2

def json_response(start_response, data, status="200 OK"):
    start_response(status, [("Content-Type", "application/json")])
    return [json.dumps(data).encode("utf-8")]

def not_found(start_response, msg="No encontrado"):
    start_response("404 Not Found", [("Content-Type", "application/json")])
    return [json.dumps({"error": msg}).encode("utf-8")]

def parse_body(environ):
    try:
        length = int(environ.get("CONTENT_LENGTH", "0"))
    except ValueError:
        length = 0
    body = environ["wsgi.input"].read(length) if length > 0 else b""
    return body.decode("utf-8")

def app(environ, start_response):
    global NEXT_ID
    metodo = environ.get("REQUEST_METHOD", "GET")
    path = environ.get("PATH_INFO", "/")

    if metodo == "GET" and path == "/libros":
        return json_response(start_response, LIBROS)

    if metodo == "GET" and path.startswith("/libros/"):
        try:
            libro_id = int(path.split("/")[-1])
        except ValueError:
            return not_found(start_response, "ID invalido")
        for libro in LIBROS:
            if libro["id"] == libro_id:
                return json_response(start_response, libro)
        return not_found(start_response, "Libro no encontrado")

    if metodo == "POST" and path == "/libros":
        raw = parse_body(environ)
        try:
            data = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            start_response("400 Bad Request", [("Content-Type", "application/json")])
            return [json.dumps({"error": "JSON invalido"}).encode("utf-8")]

        titulo = data.get("titulo")
        autor = data.get("autor")
        anio = data.get("anio")

        if not titulo or not autor or anio is None:
            start_response("400 Bad Request", [("Content-Type", "application/json")])
            return [json.dumps({"error": "Campos requeridos: titulo, autor, anio"}).encode("utf-8")]

        libro = {"id": NEXT_ID, "titulo": titulo, "autor": autor, "anio": anio}
        LIBROS.append(libro)
        NEXT_ID += 1
        return json_response(start_response, libro, status="201 Created")

    return not_found(start_response)



