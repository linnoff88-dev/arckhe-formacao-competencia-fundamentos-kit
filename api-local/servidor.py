"""API da Padaria, de treino: roda só no seu computador, sem internet e sem conta.

Uso: python3 api-local/servidor.py
Sobe numa porta livre e grava o endereço em api-local/url.txt (ex.: http://127.0.0.1:41234).
Ao subir apaga o url.txt velho; ao parar (Ctrl+C ou kill) apaga o seu.
A chave de treino é PADARIA_TOKEN (padrão "treino-123"); toda chamada manda o cabeçalho
Authorization: Bearer <chave>. A documentação está em api-local/DOCS.md.
"""
import json
import os
import signal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

AQUI = Path(__file__).parent
DADOS = AQUI.parent / "padaria" / "dados"
CHAVE = os.environ.get("PADARIA_TOKEN", "treino-123")


def ler(nome):
    return json.loads((DADOS / nome).read_text(encoding="utf-8"))


class Api(BaseHTTPRequestHandler):
    def responde(self, codigo, corpo):
        dados = json.dumps(corpo, ensure_ascii=False, indent=1).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_GET(self):
        if self.headers.get("Authorization") != f"Bearer {CHAVE}":
            return self.responde(401, {"erro": "chave ausente ou errada"})
        url = urlparse(self.path)
        partes = [p for p in url.path.split("/") if p]
        if partes == ["produtos"]:
            return self.responde(200, ler("produtos.json"))
        if len(partes) == 2 and partes[0] == "produtos" and partes[1].isdigit():
            achou = [p for p in ler("produtos.json") if p["id"] == int(partes[1])]
            return self.responde(200, achou[0]) if achou else self.responde(404, {"erro": "produto não existe"})
        if partes == ["pedidos"]:
            status = parse_qs(url.query).get("status", [None])[0]
            lista = [p for p in ler("pedidos.json") if status in (None, p["status"])]
            return self.responde(200, lista)
        return self.responde(404, {"erro": "caminho não existe; veja DOCS.md"})

    def log_message(self, *args):
        pass  # silencioso: a saída do terminal fica limpa


def parar(*_):
    raise KeyboardInterrupt


if __name__ == "__main__":
    # PADARIA_URL_ARQ troca o arquivo do endereço (o checar.py usa para não mexer no seu url.txt)
    url_arq = Path(os.environ.get("PADARIA_URL_ARQ") or AQUI / "url.txt")
    url_arq.unlink(missing_ok=True)  # endereço velho de uma vez anterior não vale mais
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), Api)
    endereco = f"http://127.0.0.1:{servidor.server_port}"
    url_arq.write_text(endereco + "\n", encoding="utf-8")
    signal.signal(signal.SIGTERM, parar)  # kill também apaga o url.txt
    print(f"API da Padaria em {endereco} (Ctrl+C para parar)", flush=True)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        servidor.server_close()
        url_arq.unlink(missing_ok=True)
