"""Davi, 26/11: o Tab não pode abrir repetindo o card; tem de explicar a palavra do cloze com informação nova."""
import unittest

from nebli.explicacoes import problema_abertura

CARD_MESO = {"frente": "Entre as lâminas do mesocolo transverso correm os vasos [...].",
             "verso": "Entre as lâminas do mesocolo transverso correm os vasos cólicos médios.",
             "alvo_oculto": "cólicos médios", "extra": ""}
RUIM = ("Entre as lâminas do mesocolo transverso correm as artérias e veias cólicas médias. O mesocolo transverso é a "
        "prega peritoneal que fixa o colo transverso à parede posterior do abdome, e os vasos correm dentro dela.\n\nB\n\nC")
BOM = ("Os **vasos cólicos médios** são o primeiro ramo da artéria mesentérica superior para o intestino grosso: nascem "
       "logo abaixo do pâncreas e irrigam os dois terços proximais do colo transverso, anastomosando-se com a cólica "
       "direita e a cólica esquerda pela arcada marginal.\n\nB\n\nC")
NOVOS = ["primeiro ramo da artéria mesentérica superior para o intestino grosso",
         "irrigam os dois terços proximais do colo transverso"]


class AberturaTests(unittest.TestCase):
    def test_abertura_que_repete_o_card_reprova(self):
        falha = problema_abertura(RUIM, CARD_MESO, NOVOS) or ""
        self.assertTrue("repete o card" in falha or "copia o card" in falha, falha)

    def test_copia_de_sete_palavras_reprova(self):
        card = {"frente": "A bomba de sódio e potássio troca três sódios por dois potássios a cada ATP [...]",
                "verso": "", "alvo_oculto": "hidrolisado"}
        texto = ("Hidrolisar é quebrar com água; aqui troca três sódios por dois potássios a cada ATP, o que gera "
                 "gradiente elétrico, mantém volume celular, sustenta transporte secundário, consome energia basal "
                 "considerável, ocorre em todas as células animais, depende magnésio intracelular disponível.\n\nB\n\nC")
        self.assertIn("copia o card", problema_abertura(texto, card) or "")

    def test_abertura_nova_passa(self):
        self.assertIsNone(problema_abertura(BOM, CARD_MESO, NOVOS))

    def test_abertura_nova_exigida_e_conferida(self):
        self.assertIn("≥ 2 fatos", problema_abertura(BOM, CARD_MESO, []))
        self.assertIn("não está no 1º parágrafo",
                      problema_abertura(BOM, CARD_MESO, NOVOS[:1] + ["drenam para a veia porta hepática diretamente"]))

    def test_fato_extra_fora_do_1o_paragrafo_nao_derruba(self):
        # 30/11: dois fatos válidos bastam; um terceiro declarado do 2º parágrafo não recusa o Tab
        self.assertIsNone(problema_abertura(BOM, CARD_MESO, NOVOS + ["drenam para a veia porta hepática diretamente"]))


if __name__ == "__main__":
    unittest.main()


class MetaCardTest(unittest.TestCase):
    def test_referencia_ao_extra_reprova(self):
        from nebli.explicacoes import META
        self.assertTrue(META.search("A Extra menciona apenas os neurônios motores, mas o volume também reflete a parte sensitiva."))
        self.assertTrue(META.search("Como diz o card, a lacuna é o nervo."))
        self.assertFalse(META.search("O músculo cardíaco tem discos intercalares."))
