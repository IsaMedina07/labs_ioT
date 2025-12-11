# server.py - Servidor HTTP con actualización en tiempo real
import json
import time
from http.server import HTTPServer, BaseHTTPRequestHandler


class RealTimeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Ruta principal: servir index.html
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            try:
                with open("index.html", "rb") as f:
                    self.wfile.write(f.read())
            except FileNotFoundError:
                self.send_error(404, "No se encontró index.html")
                return

        # Ruta de eventos en tiempo real
        elif self.path == "/events":
            self.send_response(200)
            self.send_header("Content-type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "keep-alive")
            self.send_header("Access-Control-Allow-Origin", "*")  # Opcional: para CORS
            self.end_headers()

            # Enviar datos cada 3 segundos
            for i in range(1000):  # Bucle largo (casi infinito)
                try:
                    # Simulamos datos (puedes reemplazarlos con sensores, APIs, etc.)
                    data = {
                        "id": i,
                        "mensaje": f"Actualización #{i + 1}",
                        "temperatura": round(20 + 15 * abs((i % 10) / 10), 2),
                        "hora": time.strftime("%H:%M:%S"),
                        "estado": "activo" if i % 2 == 0 else "en espera",
                    }

                    # Enviar como evento SSE
                    message = json.dumps(data)
                    self.wfile.write(f" {message}\n\n".encode())
                    self.wfile.flush()  # ¡Muy importante!

                    time.sleep(3)  # Esperar 3 segundos

                except (ConnectionResetError, BrokenPipeError):
                    # El cliente cerró la pestaña o perdió conexión
                    print("Cliente desconectado.")
                    break

                except Exception as e:
                    print(f"Error al enviar datos: {e}")
                    break

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")


# Iniciar servidor
if __name__ == "__main__":
    # Cambia al directorio del script
    import os

    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # Configurar servidor
    host = "0.0.0.0"  # Escucha en todas las interfaces
    port = 8000

    server = HTTPServer((host, port), RealTimeHandler)
    print(f"\n🚀 Servidor listo en http://localhost:{port}")
    print(f"🌐 Abre esta URL en tu navegador: http://localhost:{port}")
    print(f"🌐 Desde otro dispositivo: http://TU_IP_LOCAL:{port}")
    print(f"💡 Presiona Ctrl+C para detener el servidor.\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Servidor detenido.")
