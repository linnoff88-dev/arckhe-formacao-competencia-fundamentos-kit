"""Relatório do dia: pedidos abertos, total em reais e o que repor.

Uso: python3 relatorio.py
"""
import json
from pathlib import Path

import estoque
import pedidos

PEDIDOS = Path(__file__).parent / "dados" / "pedidos.json"


def main():
    lista = json.loads(PEDIDOS.read_text(encoding="utf-8"))
    abertos = [p for p in lista if p["status"] == "aberto"]
    soma = sum(pedidos.total(p["itens"]) for p in abertos)
    print(f"Pedidos abertos: {len(abertos)} · total {pedidos.em_reais(soma)}")
    for p in estoque.acabando(estoque.carregar()):
        print(f"Repor: {p['nome']} (restam {p['estoque']})")


if __name__ == "__main__":
    main()
