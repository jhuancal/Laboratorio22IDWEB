from http.server import SimpleHTTPRequestHandler, HTTPServer
import json
import os

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/saludo":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"msg": "Hola"}).encode("utf-8"))
            return

        if self.path == "/":
            self.path = "/index.html"

        return super().do_GET()

def run():
    port = 8000
    print(f"Servidor corriendo en http://localhost:{port}")
    if not os.path.isfile("index.html"):
        print("Error: No se encontro index.html")
    server = HTTPServer(("0.0.0.0", 8000), Handler)
    server.serve_forever()

if __name__ == "__main__":
    run()


