#!/usr/bin/env python3
"""
DropML PRO — Servidor Railway
Proxy para Shopee e Mercado Livre + serve o frontend.
"""

import os
import json
import urllib.request
import urllib.error
from http.server import HTTPServer, BaseHTTPRequestHandler

# Railway injeta a variável PORT automaticamente
PORT = int(os.environ.get("PORT", 8765))
HTML_FILE = os.path.join(os.path.dirname(__file__), "dropml-pro.html")


class Handler(BaseHTTPRequestHandler):

    def log_message(self, fmt, *args):
        print(f"[{self.address_string()}] {fmt % args}", flush=True)

    def send_cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS, PUT, DELETE")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Requested-With")

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_cors()
        self.end_headers()

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._serve_html()
        elif self.path.startswith("/shopee"):
            path = self.path[len("/shopee"):]
            self._proxy("https://partner.shopeemobile.com" + path)
        elif self.path.startswith("/ml"):
            path = self.path[len("/ml"):]
            auth = self.headers.get("Authorization", "")
            self._proxy("https://api.mercadolibre.com" + path,
                        extra_headers={"Authorization": auth})
        elif self.path == "/health":
            self._json(200, {"status": "ok", "service": "DropML PRO"})
        else:
            self.send_error(404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length) if length else b""

        if self.path.startswith("/shopee"):
            path = self.path[len("/shopee"):]
            self._proxy("https://partner.shopeemobile.com" + path,
                        method="POST", body=body)
        elif self.path.startswith("/ml"):
            path = self.path[len("/ml"):]
            auth = self.headers.get("Authorization", "")
            self._proxy("https://api.mercadolibre.com" + path,
                        method="POST", body=body,
                        extra_headers={"Authorization": auth,
                                       "Content-Type": "application/json"})
        else:
            self.send_error(404)

    def do_PUT(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length) if length else b""
        if self.path.startswith("/ml"):
            path = self.path[len("/ml"):]
            auth = self.headers.get("Authorization", "")
            self._proxy("https://api.mercadolibre.com" + path,
                        method="PUT", body=body,
                        extra_headers={"Authorization": auth,
                                       "Content-Type": "application/json"})
        else:
            self.send_error(404)

    def _serve_html(self):
        if not os.path.exists(HTML_FILE):
            self._json(500, {"error": f"{HTML_FILE} não encontrado"})
            return
        with open(HTML_FILE, "rb") as f:
            content = f.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_cors()
        self.end_headers()
        self.wfile.write(content)

    def _proxy(self, url, method="GET", body=None, extra_headers=None):
        try:
            headers = {
                "Content-Type": "application/json",
                "User-Agent": "DropML-PRO/1.0",
            }
            if extra_headers:
                headers.update({k: v for k, v in extra_headers.items() if v})

            req = urllib.request.Request(url, data=body, headers=headers, method=method)
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = resp.read()
                status = resp.status
                ct = resp.headers.get("Content-Type", "application/json")

            self.send_response(status)
            self.send_header("Content-Type", ct)
            self.send_header("Content-Length", str(len(data)))
            self.send_cors()
            self.end_headers()
            self.wfile.write(data)

        except urllib.error.HTTPError as e:
            err_body = e.read()
            self.send_response(e.code)
            self.send_header("Content-Type", "application/json")
            self.send_cors()
            self.end_headers()
            self.wfile.write(err_body)

        except Exception as e:
            err = json.dumps({"error": str(e)}).encode()
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.send_cors()
            self.end_headers()
            self.wfile.write(err)

    def _json(self, status, obj):
        body = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_cors()
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print(f"🚀 DropML PRO rodando na porta {PORT}", flush=True)
    # Railway exige bind em 0.0.0.0
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    server.serve_forever()
