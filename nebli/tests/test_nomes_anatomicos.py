import unittest
from nebli.nomes_anatomicos import nome_minimo, problemas

class NomesAnatomicosTests(unittest.TestCase):
    def test_nome_minimo_sem_perder_direcao(self):
        self.assertEqual(nome_minimo('Funículo posterior da medula espinal'), 'Funículo posterior')
        self.assertEqual(nome_minimo('Núcleo gracilis da medula espinal'), 'Núcleo gracilis da medula espinal')
        self.assertEqual(nome_minimo('Sulco anterolateral da medula espinal'), 'Sulco anterolateral da medula espinal')  # registrado em io_contexto.json (G12)
        self.assertEqual(nome_minimo('Funículo anterior'), 'Funículo anterior')

    def test_qualificador_necessario_nao_e_removido(self):
        for name in ['Artéria espinal anterior', 'Núcleo motor do nervo facial',
                     'Fibras aferentes proprioceptivas para a medula espinal cervical']:
            self.assertEqual(nome_minimo(name), name)

    def test_osso_discriminante_permanece(self):
        a = nome_minimo('Lâmina perpendicular do osso etmoide')
        b = nome_minimo('Lâmina perpendicular do osso palatino')
        self.assertNotEqual(a,b)
        self.assertIn('etmoide',a)
        self.assertIn('palatino',b)

    def test_camper_scarpa_nao_repetem_inversao(self):
        self.assertTrue(problemas([(1,'Camada profunda da fáscia superficial de revestimento (fáscia de Camper)')]))
        self.assertEqual(nome_minimo('Camada superficial da fáscia superficial de revestimento (fáscia de Scarpa)'), 'Fáscia de Scarpa')

    def test_gate_reprova_regressao_e_vazio(self):
        self.assertTrue(problemas([]))
        self.assertTrue(problemas([(1,'Funículo posterior da medula espinal')]))
        self.assertEqual(problemas([(1,'Funículo posterior')]), [])
