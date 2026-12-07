"""Estoque da padaria: lê dados/produtos.json e aponta o que está acabando."""
import json
from pathlib import Path

DADOS = Path(__file__).parent / "dados" / "produtos.json"


def carregar():
    """Lista de produtos: id, nome, preco, estoque e validade (AAAA-MM-DD)."""
    return json.loads(DADOS.read_text(encoding="utf-8"))


def acabando(produtos, minimo=5):
    """Produtos com estoque abaixo do mínimo, do menor para o maior."""
    baixos = [p for p in produtos if p["estoque"] < minimo]
    return sorted(baixos, key=lambda p: p["estoque"])
