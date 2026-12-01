"""Regressão do fallback que desenhava setas sobre cores de fundo, sem alvo."""
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw
from nebli.kenhub.estilo_azul2 import regiao_estrita

class AlvoEstritoTests(unittest.TestCase):
    def imagem(self,cor):
        p=Path(self.tmp.name)/'imagem.png'
        im=Image.new('RGB',(100,100),'white'); ImageDraw.Draw(im).rectangle((20,20,80,80),fill=cor); im.save(p)
        return p
    def setUp(self):self.tmp=tempfile.TemporaryDirectory()
    def tearDown(self):self.tmp.cleanup()
    def test_azul_da_fossa_nao_e_alvo(self):
        with self.assertRaisesRegex(ValueError,'sem alvo verde estrito'):
            regiao_estrita(self.imagem((90,180,185)))
    def test_cabecalho_verde_claro_nao_e_alvo(self):
        with self.assertRaisesRegex(ValueError,'sem alvo verde estrito'):
            regiao_estrita(self.imagem((205,225,218)))
    def test_verde_do_kenhub_e_alvo(self):
        self.assertGreater(regiao_estrita(self.imagem((59,180,90)),margem=0).sum(),100)

if __name__=='__main__': unittest.main()
