"""F-20261112-CLAUDE-04: projeção de revisões/dia pelo padrão de uso real."""
import unittest

from nebli.projecao import observe, project, project_usage

DIA = 86400


class ObservaUso(unittest.TestCase):
    def test_ritmo_de_novos_e_respostas_por_card(self):
        cut = 100 * DIA
        ms = lambda dias_atras, h=0: int((cut - dias_atras * DIA - DIA + h * 3600) * 1000)
        # 3 cards novos começados nos últimos 30 dias (2 respostas no 1º dia cada), 1 antigo
        firsts = [(1, ms(5, 1)), (2, ms(10, 1)), (3, ms(20, 1)), (9, ms(200, 1))]
        answers = [(1, ms(5, 1), 0), (1, ms(5, 2), 0), (2, ms(10, 1), 0), (2, ms(10, 2), 0), (3, ms(20, 1), 0), (3, ms(20, 2), 0),
                   (9, ms(3, 1), 1), (9, ms(3, 2), 2), (9, ms(1, 1), 1)]  # card 9: dia 3 com erro (2 respostas), dia 1 (1)
        u = observe(answers, firsts, cutoff=cut, window_days=30)
        self.assertAlmostEqual(u['new_per_day'], 3 / 30)
        self.assertAlmostEqual(u['answers_per_day'], 9 / 30)
        self.assertAlmostEqual(u['answers_per_new_card'], 2.0)
        self.assertAlmostEqual(u['answers_per_review_card'], 1.5)
        self.assertEqual(observe(answers, firsts, cutoff=cut, window_days=7)['new_per_day'], 1 / 7)


class Suspensoes(unittest.TestCase):
    """15/11 (Davi): “tem que considerar a taxa de cards que suspendo”."""
    def test_taxas_e_historico(self):
        cut = 100 * DIA
        ms = lambda dias_atras, h=0: int((cut - dias_atras * DIA - DIA + h * 3600) * 1000)
        firsts = [(1, ms(5, 1)), (2, ms(10, 1)), (3, ms(20, 1))]
        answers = [(1, ms(5, 1), 0), (2, ms(10, 1), 0), (3, ms(20, 1), 0), (3, ms(2, 1), 1)]
        u = observe(answers, firsts, cutoff=cut, window_days=30, suspended={3, 99}, seen_suspended=1)
        self.assertAlmostEqual(u['suspended_after_per_day'], 1 / 30)  # card 3: respondido e suspenso; 99 nunca respondido
        self.assertAlmostEqual(u['suspend_per_appearance'], 1 / 4)    # 4 dias-card na janela
        self.assertAlmostEqual(u['suspend_on_sight'], 1 / 4)          # 1 suspenso ao ver para 3 começados
        self.assertEqual(len(u['history_new']), 29)
        self.assertEqual(u['history_new'][-5], 1)   # card 1 começado há 5 dias (ordem: mais antigo → ontem)
        self.assertEqual(u['history_review'][-2], 1)

    def test_suspender_reduz_a_carga_futura(self):
        cards = [(i, 2, 2, 100, 0, 0, 1) for i in range(10)] + [(i + 10, 0, 0, 0, 0, 0, 0) for i in range(4)]
        logs = [(i, 1, 3, 1, 1, 0) for i in range(5)] + [(i, 2, 3, 1, 1, 1) for i in range(30)]
        u = dict(window=30, new_per_day=2, answers_per_day=10, answers_per_review_card=1.0, answers_per_new_card=1.0,
                 suspend_per_appearance=0.1, suspend_on_sight=0.5)
        r = project_usage(cards, logs, u, today=101, now=0, horizon=20)
        self.assertTrue(r['with_suspensions'])
        self.assertLess(r['total'][-1], r['total_without_suspensions'][-1])
        self.assertEqual(r['new_pool_days'], 1)  # 4 novos, metade suspensa ao ver, 2/dia
        self.assertEqual(r['new_pool_days_without_suspensions'], 2)
        c = r['capacity']  # teto: carga = fixo + novos/dia × por_novo (Davi, 15/11: "quanto suspender para até 500/dia")
        for d in range(20):
            self.assertAlmostEqual(c['fixed'][d] + 2 * c['per_new'][d], r['total'][d], delta=0.2)
        sem = project_usage(cards, logs, u, today=101, now=0, horizon=20, with_suspensions=False)
        self.assertEqual(sem['total'], r['total_without_suspensions'])


class IntervaloCresceSemDados(unittest.TestCase):
    """Davi, 15/11: "acho que em um momento teria que atingir um platô". Coleção jovem não tem revisão com intervalo
    > 30 d; a faixa sem dados não pode copiar os dias absolutos da vizinha (prendia o card em ~40 d para sempre)."""
    def test_card_de_40_dias_nao_volta_a_cada_40(self):
        logs = [(i, 1, 3, 3, 1, 0) for i in range(5)] + [(100 + i, 2, 3, 40, 20, 1) for i in range(30)]  # 20 d → 40 d
        cards = [(1, 2, 2, 0, 0, 0, 40)]
        r = project(cards, logs, today=0, now=0, new_per_day=0, horizon=365, finite_pool=False)
        self.assertLessEqual(round(sum(r['daily'])), 3)  # 40 → ~95 → ~330 (×2), não 9 vezes a cada 40 d


class ProjecaoUso(unittest.TestCase):
    def dados(self):
        cards = [(i, 2, 2, 100, 0, 0, 1) for i in range(10)] + [(i + 10, 0, 0, 0, 0, 0, 0) for i in range(4)]
        logs = [(i, 1, 3, 1, 1, 0) for i in range(5)] + [(i, 2, 3, 1, 1, 1) for i in range(30)]
        return cards, logs

    def test_novos_continuam_no_ritmo_e_respostas_por_card(self):
        cards, logs = self.dados()
        u = dict(window=30, new_per_day=2, answers_per_day=10, answers_per_review_card=1.5, answers_per_new_card=2.0)
        r = project_usage(cards, logs, u, today=101, now=0, horizon=10)
        self.assertTrue(r['available'])
        self.assertEqual(r['new'], [2] * 10)  # o estoque de 4 novos não para o ritmo: decks novos continuam chegando
        base = project(cards, logs, today=101, now=0, new_per_day=2, horizon=10, finite_pool=False)
        self.assertEqual(r['review'], [round(v * 1.5, 1) for v in base['daily']])
        self.assertEqual(r['learn'], [4.0] * 10)
        self.assertEqual(r['total'], [round(a + b, 1) for a, b in zip(r['review'], r['learn'])])
        self.assertNotIn('cumulative', r)
        self.assertEqual(r['new_pool'], 4)
        self.assertEqual(r['new_pool_days'], 2)

    def test_sem_historico_nao_inventa(self):
        u = dict(window=30, new_per_day=1, answers_per_day=1, answers_per_review_card=1, answers_per_new_card=1)
        self.assertFalse(project_usage([], [], u, today=0, now=0)['available'])


if __name__ == '__main__':
    unittest.main()
