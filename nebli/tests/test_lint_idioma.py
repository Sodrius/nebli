"""F-20261105-CODEX-01: UC07 frentePT,ExtraEN; outras corridas continuamEN."""
import unittest
from nebli.lint_cards import check

class IdiomaFrenteTest(unittest.TestCase):
    pt='Na <b>medula espinal</b>,os corpos dos neurônios estão na substância {{c1::cinzenta}}.'
    en='The <b>resident immune cell</b> of the CNS is the {{c1::microglial cell}}.'

    def mensagens(self,front,extra='',idioma='en'):
        return [m for severity,m in check('exemplo',front,extra,front_language=idioma) if severity=='dura']

    def test_padrao_ingles_preservado(self):
        self.assertTrue(any('frente em português' in m for m in self.mensagens(self.pt)))
        self.assertEqual(self.mensagens(self.en),[])

    def test_plano_portugues_aceita_frente_portuguesa(self):
        self.assertEqual(self.mensagens(self.pt,idioma='pt'),[])

    def test_plano_portugues_rejeita_frente_inglesa(self):
        self.assertTrue(any('frente em inglês' in m for m in self.mensagens(self.en,idioma='pt')))

    def test_extra_continua_ingles(self):
        self.assertIn('Extra em português',self.mensagens(self.pt,'As células da glia são responsáveis pela defesa do tecido.',idioma='pt'))


class IdiomaAnatomiaTest(unittest.TestCase):
    """27/11 (1795688937510, “deck anato tem que vir sempre em português”): o plano da AN14 sem `idioma_frente` passava frente em inglês."""
    deck_anato = 'NEBLI::Primeiro ano::Segundo semestre::UC08::P2::Anatomia::Inervação do sistema digestório'

    def plano(self, deck, texto, idioma=None):
        p = {'deck': deck, 'entries': [{'key': 'a', 'origin': 'Autoral', 'fields': {'Text': texto, 'Extra': 'Short line'}}]}
        if idioma:
            p['idioma_frente'] = idioma
        return p

    def test_anatomia_reprova_frente_inglesa_mesmo_sem_declarar(self):
        from nebli.lint_cards import idioma_problemas
        en = 'Fibers in the <b>greater splanchnic nerve</b> reach the celiac ganglion as {{c1::<b>preganglionic</b>}} fibers.'
        self.assertTrue(idioma_problemas(self.plano(self.deck_anato, en)))
        self.assertTrue(idioma_problemas(self.plano(self.deck_anato, en, idioma='en')))

    def test_anatomia_aprova_frente_portuguesa(self):
        from nebli.lint_cards import idioma_problemas
        pt = 'As fibras do <b>nervo esplâncnico maior</b> chegam ao gânglio celíaco como fibras {{c1::<b>pré-ganglionares</b>}}'
        self.assertEqual(idioma_problemas(self.plano(self.deck_anato, pt)), [])

    def test_outras_materias_continuam_em_ingles(self):
        from nebli.lint_cards import idioma_frente
        self.assertEqual(idioma_frente({'deck': 'NEBLI::UC03::P4::Patologia::70 Choque'}), 'en')


class ArtigoATest(unittest.TestCase):
    def test_frente_portuguesa_com_artigo_a_nao_vira_ingles(self):
        from nebli.lint_cards import idioma_problemas
        pt = 'A circulação posterior tem como artérias principais a vertebral, a basilar, a cerebral posterior e a comunicante {{c1::<b>posterior</b>}}'
        p = {'deck': 'NEBLI::UC07::P1::Anatomia::04 Irrigação', 'entries': [{'key': 'a', 'origin': 'Autoral', 'fields': {'Text': pt, 'Extra': 'Short line'}}]}
        self.assertEqual(idioma_problemas(p), [])
