import os, socket, logging
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "1.0"

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code = 200 if self.path in ("/", "/health") else 404
        self.send_response(code)
        self.end_headers()
        msg = f"ShopStatus v{VERSION} on {socket.gethostname()}: {code}\n"
        self.wfile.write(msg.encode())

port = int(os.getenv("PORT", "8000"))
HTTPServer(("0.0.0.0", port), Handler).serve_forever()
