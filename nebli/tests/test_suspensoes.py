"""15/11: retrato do que Davi mantém e suspende; deck suspenso por fase não conta como suspensão dele."""
import unittest

from nebli.suspensoes import mantido, taxas


def card(deck, respondido, suspenso, origem='AnKing'):
    return dict(deck=deck, respondido=respondido, suspenso=suspenso, origem=origem, cor='verde', materia='m')


class Taxas(unittest.TestCase):
    def test_deck_fechado_por_fase_fica_fora(self):
        aberto = [card('A', True, False)] * 6 + [card('A', True, True)] * 2 + [card('A', False, True)] * 2
        fase = [card('B', True, True)] + [card('B', False, True)] * 9  # 10% respondido: suspenso por fase
        t = taxas(aberto + fase)
        self.assertEqual(t[('total', '')]['suspenso ao ver'], 2)
        self.assertAlmostEqual(mantido(t[('total', '')]), 0.6)
        self.assertNotIn(('deck', 'B'), t)

    def test_por_origem(self):
        cs = [card('A', True, False, 'AnKing')] * 3 + [card('A', True, True, 'Autoral')] * 3
        t = taxas(cs)
        self.assertEqual(mantido(t[('origem', 'AnKing')]), 1.0)
        self.assertEqual(mantido(t[('origem', 'Autoral')]), 0.0)


if __name__ == '__main__':
    unittest.main()
