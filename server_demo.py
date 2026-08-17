from http.server import HTTPServer, BaseHTTPRequestHandler
import time

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Simula un poquito de trabajo
        time.sleep(0.02)
        content = b"OK"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format, *args):
        # Evitar spam en la consola
        return

def run_server(host="127.0.0.1", port=8000):
    server = HTTPServer((host, port), SimpleHandler)
    print(f"Servidor escuchando en http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDeteniendo servidor...")
    finally:
        server.server_close()

if __name__ == "__main__":
    run_server()
