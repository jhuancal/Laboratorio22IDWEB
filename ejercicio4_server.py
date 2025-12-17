from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class API(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/sumar":
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Ruta no encontrada"}).encode("utf-8"))
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(length)
            data = json.loads(body) if body else {}
        except json.JSONDecodeError:
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "JSON invalido"}).encode("utf-8"))
            return

        a = data.get("a")
        b = data.get("b")

        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "a y b tienen que ser numeros"}).encode("utf-8"))
            return

        resultado = a + b
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"suma": resultado}).encode("utf-8"))

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Disponible POST /sumar")
            return
        self.send_response(404)
        self.end_headers()

def run():
    port = 8000
    print(f"Servidor API en http://localhost:{port}")
    server = HTTPServer(("0.0.0.0", port), API)
    server.serve_forever()

if __name__ == "__main__":
    run()
