"""Testes dos pedidos. Rode na pasta padaria/: python3 -m unittest"""
import unittest
from datetime import date

import pedidos


class TestPedidos(unittest.TestCase):
    def test_total(self):
        itens = [{"preco": 0.9, "qtd": 10}, {"preco": 5.0, "qtd": 2}]
        self.assertEqual(pedidos.total(itens), 19.0)

    def test_total_vazio(self):
        self.assertEqual(pedidos.total([]), 0)

    def test_em_reais(self):
        self.assertEqual(pedidos.em_reais(1234.5), "R$ 1.234,50")

    def test_em_reais_negativo(self):
        self.assertEqual(pedidos.em_reais(-3), "-R$ 3,00")

    def test_vencido_ontem(self):
        self.assertTrue(pedidos.vencido(date(2026, 12, 6), hoje=date(2026, 12, 7)))

    def test_nao_vencido_amanha(self):
        self.assertFalse(pedidos.vencido(date(2026, 12, 8), hoje=date(2026, 12, 7)))


if __name__ == "__main__":
    unittest.main()
