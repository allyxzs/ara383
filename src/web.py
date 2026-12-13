#!/usr/bin/env python3
"""Despachante web minimo do ARA 383.

O nucleo matematico e todo em FriCAS (src/ara383.input); este
arquivo so escuta em 127.0.0.1:3830 e repassa as rotas para o
executavel, porque o FriCAS de linha de comando nao expoe um
servidor HTTP. Nenhuma conta e feita aqui.
"""
import json
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

RAIZ = Path(__file__).resolve().parent.parent
BIN = RAIZ / "bin" / "ara383"
ROTAS_API = {"resumo", "eisenstein", "delta", "tau", "jota", "dimensoes"}
PADRAO = {"eisenstein": "8", "delta": "12", "tau": "7", "dimensoes": "12"}


def rodar(*args):
    r = subprocess.run([str(BIN), *args], capture_output=True, text=True,
                       timeout=300)
    return r.stdout


class Manipulador(BaseHTTPRequestHandler):
    def responder(self, codigo, corpo, tipo="application/json; charset=utf-8"):
        dados = corpo.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            self.responder(200, rodar("pagina"), "text/html; charset=utf-8")
        elif url.path.startswith("/api/"):
            rota = url.path[len("/api/"):]
            if rota not in ROTAS_API:
                self.responder(404, json.dumps({"erro": "rota desconhecida"}))
                return
            qs = parse_qs(url.query)
            n = qs.get("n", [PADRAO.get(rota, "8")])[0]
            if not n.isdigit() or not (0 <= int(n) <= 30):
                self.responder(400, json.dumps(
                    {"erro": "n deve ser inteiro entre 0 e 30"}))
                return
            if rota in ("eisenstein", "delta", "tau") and int(n) < 1:
                self.responder(400, json.dumps(
                    {"erro": "n deve ser inteiro entre 1 e 30"}))
                return
            self.responder(200, rodar("api", rota, n).strip())
        else:
            self.responder(404, json.dumps({"erro": "rota desconhecida"}))

    def do_POST(self):
        self.responder(405, json.dumps({"erro": "metodo nao permitido"}))

    do_PUT = do_POST
    do_DELETE = do_POST

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 3830
    HTTPServer(("127.0.0.1", porta), Manipulador).serve_forever()
