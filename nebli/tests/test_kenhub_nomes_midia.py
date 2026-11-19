from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from nebli.kenhub.deck import _overlay_arquivos


class NomesDeMascaraTest(unittest.TestCase):
    def test_grafia_dos_arquivos_gerados_e_usados_no_html(self):
        with TemporaryDirectory() as pasta:
            entrada = {"chave": "Teste-IO", "midia": {}}
            q, r = _overlay_arquivos(entrada, Path(pasta), b"pergunta", b"resposta", {})
            self.assertEqual((q, r), (q.lower(), r.lower()))
            self.assertEqual(entrada["midia"][q].read_bytes(), b"pergunta")
            self.assertEqual(entrada["midia"][r].read_bytes(), b"resposta")

    def test_render_reprova_referencia_que_so_existe_com_outra_caixa(self):
        from nebli.io_render import referencias_ausentes

        arquivos = {"anatomia.jpg", "estrutura-q8.png"}
        self.assertEqual(referencias_ausentes(("anatomia.jpg", "estrutura-Q8.png"), arquivos),
                         ["estrutura-Q8.png"])
        self.assertEqual(referencias_ausentes(("anatomia.jpg", "estrutura-q8.png"), arquivos), [])
