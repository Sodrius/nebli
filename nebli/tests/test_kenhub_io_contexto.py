"""F-20261125-CLAUDE-G12: frente “_____ <contexto>” sem o núcleo; verso com o nome completo; mesma ponta nas duas máscaras."""
import io
import unittest
from unittest import mock

import numpy as np
from PIL import Image

from nebli.kenhub import io_contexto, mascara


def _regiao(w=1000, h=1000):
    m = np.zeros((h, w), bool)
    yy, xx = np.ogrid[:h, :w]
    m[(xx - 500) ** 2 + (yy - 600) ** 2 <= 40 ** 2] = True
    return m


class IOContextoTests(unittest.TestCase):
    NOME, CTX = "Plexo corioide do quarto ventrículo", "do quarto ventrículo"

    def _gerar(self, **kw):
        textos = []
        orig = mascara._rotulo
        def espia(d, caixa, linhas, *a, **k):
            textos.append(" ".join(linhas)); return orig(d, caixa, linhas, *a, **k)
        with mock.patch.object(mascara, "_rotulo", espia):
            q, r, meta = mascara.overlays((1000, 1000), _regiao(), self.NOME, cobrir=False, contexto=self.CTX, **kw)
        return q, r, meta, textos

    def test_frente_tem_contexto_e_nao_o_nucleo_verso_tem_o_nome_completo(self):
        q, r, meta, textos = self._gerar()
        frente, verso = textos          # a frente é desenhada primeiro
        self.assertIn(self.CTX, frente)
        self.assertNotIn("Plexo", frente)
        self.assertNotIn("corioide", frente)
        self.assertTrue(frente.startswith(mascara.LACUNA))
        self.assertEqual(verso, self.NOME)
        self.assertEqual((meta["texto_frente"], meta["nucleo"]), (f"{mascara.LACUNA} {self.CTX}", "Plexo corioide"))
        qa, ra = (np.asarray(Image.open(io.BytesIO(x)).convert("RGBA")) for x in (q, r))
        self.assertGreater((qa[..., 3] > 0).sum(), 5000)     # caixa da frente existe
        self.assertFalse(np.array_equal(qa, ra))

    def test_ponta_dada_e_mantida(self):
        ponta, cauda = (500.0, 560.0), (500.0, 730.0)
        _, _, meta, _ = self._gerar(ponta=ponta, cauda=cauda)
        self.assertEqual(meta["ponta"], [500.0, 560.0])

    def test_sem_contexto_a_frente_continua_sem_caixa(self):
        textos = []
        orig = mascara._rotulo
        with mock.patch.object(mascara, "_rotulo", lambda d, c, l, *a, **k: (textos.append(l), orig(d, c, l, *a, **k))[1]):
            mascara.overlays((1000, 1000), _regiao(), "Plexo corioide", cobrir=False)
        self.assertEqual(len(textos), 1)   # só o verso

    def test_contexto_tem_de_terminar_o_nome(self):
        with self.assertRaises(ValueError):
            mascara.texto_frente("Plexo corioide", "do quarto ventrículo")

    def test_seta_lida_da_mascara_antiga(self):
        q, _, meta = mascara.overlays((1000, 1000), _regiao(), "Corno", cobrir=False)
        ponta, cauda = io_contexto.seta_da_mascara(q)
        self.assertLess(abs(ponta[0] - meta["ponta"][0]) + abs(ponta[1] - meta["ponta"][1]), 3)

    def test_registro_consistente(self):
        for nid, v in io_contexto.carregar().items():
            self.assertTrue(v["nome_completo"].endswith(v["contexto"]), nid)
            self.assertEqual(f'{v["nucleo"]} {v["contexto"]}', v["nome_completo"], nid)


if __name__ == "__main__":
    unittest.main()
