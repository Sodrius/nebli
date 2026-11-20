"""Motor da projeção FSRS (20/11). Contas sem coleção; a conferência com a coleção real é o
`python3 -m nebli.projecao_fsrs conferir|backtest` (99,7% dos S iguais aos do Anki; backtest −0,8% em 28 dias)."""
import random
import unittest

from nebli import projecao_fsrs as F

W = [0.0434, 0.2328, 0.7486, 0.9503, 6.641, 0.4978, 3.0754, 0.0849, 1.5927, 0.3555, 0.5362, 1.5483, 0.0432,
     0.3307, 1.8812, 0.5849, 1.829, 0.6439, 0.127, 0.2446, 0.2283]  # preset NEBLI em 20/11


class FSRSTest(unittest.TestCase):
    def setUp(self):
        self.f = F.FSRS(W, retention=0.9)

    def test_retencao_no_intervalo(self):
        self.assertAlmostEqual(self.f.r(10, 10), 0.9, places=6)
        self.assertEqual(self.f.interval(12.4), 12)
        self.assertEqual(self.f.interval(0.2), 1)  # mínimo de 1 dia

    def test_lembrar_aumenta_esquecer_diminui(self):
        s, d = 10.0, 5.0
        self.assertGreater(self.f.step(s, d, 10, 3)[0], s)
        self.assertLess(self.f.step(s, d, 10, 1)[0], s)
        self.assertGreater(self.f.step(s, d, 10, 1)[1], d)  # errar deixa mais difícil

    def test_replay_e_esquecer(self):
        st = F.replay(self.f, [(0, 3, 0, 1), (1, 3, 1, 3), (4, 3, 1, 9)])
        self.assertEqual(st[2], 4)
        self.assertIsNone(F.replay(self.f, [(0, 3, 0, 1), (2, 0, 4, 0)]))  # "esquecer" zera

    def test_fsrs5_aceito(self):
        f5 = F.FSRS(W[:19])
        self.assertEqual(len(f5.w), 21)
        self.assertAlmostEqual(f5.r(5, 5), 0.9, places=6)


class SimulacaoTest(unittest.TestCase):
    beh = dict(first=[(1, .5), (3, .5)], learn=[(1, .3), (3, .7)], relearn=[(1, .2), (3, .8)],
               recall=[(3, .9), (4, .1)], skip=0.0)

    def test_sem_cards_sem_carga(self):
        res = F.simular([], {}, self.beh, [], start=0, horizon=10, runs=2)
        self.assertEqual(F.faixa(res)[0], [0] * 10)

    def test_coorte_finita_cai(self):
        f = F.FSRS(W)
        res = F.simular([], {0: [f] * 300}, self.beh, [], start=0, horizon=200, runs=4)
        med = F.faixa(res)[0]
        self.assertGreater(med[0], 300)  # 1º dia: cada novo tem ≥ 1 resposta
        self.assertGreater(sum(med[1:30]), sum(med[170:199]))  # sem novos, a carga cai

    def test_suspensao_reduz(self):
        f = F.FSRS(W)
        plan = {0: [f] * 300}
        keep = F.simular([], plan, self.beh, [], start=0, horizon=120, runs=3)
        surv = F.sobrevivencia([(0, True)] * 50 + [(60, False)] * 50)  # metade suspensa no 1º dia
        cut = F.simular([], plan, self.beh, surv, start=0, horizon=120, runs=3)
        self.assertLess(sum(F.faixa(cut, 0)[0]), 0.75 * sum(F.faixa(keep, 0)[0]))

    def test_kaplan_meier(self):
        surv = F.sobrevivencia([(0, True), (5, False), (5, False), (10, True)])
        self.assertAlmostEqual(surv[0], 0.75)
        self.assertAlmostEqual(surv[10], 0.0)

    def test_plano_respeita_estoque(self):
        st = dict(fs_of=lambda c: F.FSRS(W))
        plan, pool = F.plano_novos(st, list(range(100)), 30, 0, 50, rng=random.Random(0))
        self.assertEqual(pool, 100)
        self.assertEqual(sum(len(v) for v in plan.values()), 100)
        self.assertEqual(max(plan), 3)

    def test_fatores_de_intervalo(self):
        f = F.FSRS(W)
        rng = random.Random(0)
        self.assertEqual(F._ivl(rng, f, 10, 'rev', {}), 10)
        self.assertEqual(F._ivl(rng, f, 10, 'rev', {(20, 'rev'): [1.5]}), 15)


if __name__ == '__main__':
    unittest.main()
