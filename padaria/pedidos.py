"""Pedidos da padaria: total do pedido, valor em reais e validade dos produtos."""
from datetime import date


def total(itens):
    """Soma preço x quantidade de cada item do pedido."""
    return round(sum(i["preco"] * i["qtd"] for i in itens), 2)


def em_reais(valor):
    """Escreve o valor como na nota: 1234.5 -> 'R$ 1.234,50'; -3 -> '-R$ 3,00'."""
    texto = f"{abs(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("-R$ " if valor < 0 else "R$ ") + texto


def vencido(validade, hoje=None):
    """True quando a data de validade já passou."""
    hoje = hoje or date.today()
    return validade > hoje
