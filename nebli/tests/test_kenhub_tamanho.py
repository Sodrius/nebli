"""Gate de tamanho do Kenhub (27/11): reprova o caso de hoje (figura quadrada com margem branca, CSS com reserva fixa em px sob zoom de 160%)
e aprova o recortado / o CSS novo. Figura sintética: nenhum arquivo do Kenhub entra no repositório."""
import unittest

import numpy as np
from PIL import Image

from nebli.kenhub import recorte, tamanho

# CSS do modelo “NEBLI Kenhub Referência v1” em 26/11 (o que Davi tinha)
CSS_REF_HOJE = """.card{margin:0;padding:4px;text-align:center;background:#fff}.nightMode .card,.night_mode .card{background:#222}.ref-wrap img{max-width:100%;max-height:calc(100vh - 8px);width:auto;height:auto}
/* visual azul 26/11 */
.card{background:#d2d1cd!important}
.ref-wrap img{max-height:calc(100vh - 200px)!important}
.kh-com{background:#fff;color:#111;border-radius:8px;padding:10px 16px;margin:8px auto 0!important;max-width:900px;font-size:24px;line-height:1.35;text-align:center}
@media(max-width:600px){.kh-com{font-size:21px}.ref-wrap img{max-height:calc(100vh - 230px)!important}}
"""
CSS_REF_27 = """.card{margin:0;padding:4px;text-align:center}
.ref-wrap img{display:block;margin:0 auto;max-width:100%;width:auto;height:auto;max-height:calc(100vh - 112px)!important}
.kh-com{background:#fff;padding:6px 14px;margin:6px auto 0!important;max-width:860px;font-size:20px;line-height:1.3;text-align:center}
"""
CSS_REF_NOVO = """.card{margin:0;padding:4px;text-align:center}
.ref-wrap img{display:block;margin:0 auto;max-width:100%;width:100%;object-fit:contain;height:calc(100vh - 112px)!important;max-height:none!important}
.kh-com{background:#fff;padding:6px 14px;margin:6px auto 0!important;max-width:860px;font-size:20px;line-height:1.3;text-align:center}
@media(max-width:600px){.kh-com{font-size:17px}.ref-wrap img{height:calc(100vh - 150px)!important}}
"""
CSS_IO_HOJE = """#kh-img img { max-height: calc(100vh - 12px); }
#kh-card.com #kh-img img{max-height:calc(100vh - 215px)!important}
#kh-card.com #kh-topo + #kh-wrap #kh-img img{max-height:calc(100vh - 279px)!important}
#kh-card #kh-extra{padding:10px 16px;font-size:24px!important;line-height:1.35!important;margin:8px auto 0!important}
"""


def figura(margem=True):
    """1000×1000 branca com a estrutura (retângulo salmão) e o selo azul ‘KEN HUB’ no canto; com margem a estrutura ocupa ~45% da altura."""
    im = np.full((1000, 1000, 3), 255, np.uint8)
    if margem:
        im[250:700, 150:850] = (225, 150, 140)          # 700×450
    else:
        im[10:990, 10:990] = (225, 150, 140)
    im[930:990, 932:990] = (28, 163, 244)                # selo
    im[978:990, 800:925] = (120, 120, 120)               # crédito
    return Image.fromarray(im)


class TamanhoFigura(unittest.TestCase):
    def test_reprova_figura_com_margem_branca(self):
        prob = tamanho.verificar_imagem(figura(True))
        self.assertTrue(any("altura" in p for p in prob), prob)

    def test_aprova_figura_recortada(self):
        f = figura(True)
        plano = recorte.planejar([f, f])
        rec = recorte.aplicar(f, plano)
        self.assertLess(rec.height, 600)
        self.assertEqual(tamanho.verificar_imagem(rec), [])

    def test_recorte_preserva_o_selo_no_canto(self):
        f = figura(True)
        rec = recorte.aplicar(f, recorte.planejar([f]))
        a = np.asarray(rec)
        sub = a[-90:, -90:]
        azul = ((sub[..., 2].astype(int) - sub[..., 0]) > 60).sum()
        self.assertGreater(azul, 3000)                  # o quadrado azul do selo está lá

    def test_figura_cheia_aprova_sem_recorte(self):
        self.assertEqual(tamanho.verificar_imagem(figura(False)), [])


class TamanhoCss(unittest.TestCase):
    def test_reprova_css_de_hoje(self):
        prob = tamanho.verificar_css(CSS_REF_HOJE, "referencia")
        self.assertTrue(any("notebook-60" in p and "altura explícita" in p for p in prob), prob)

    def test_reprova_css_de_27_11_tamanho_em_desacordo(self):
        """O CSS aplicado em 27/11 (calibrado para 160%) deixava a figura no tamanho do arquivo: Davi, 28/11, “tamanho em desacordo”."""
        prob = tamanho.verificar_css(CSS_REF_27, "referencia")
        self.assertTrue(any("altura explícita" in p for p in prob), prob)

    def test_aprova_css_novo(self):
        self.assertEqual(tamanho.verificar_css(CSS_REF_NOVO, "referencia"), [])

    def test_io_de_hoje_reprova(self):
        prob = tamanho.verificar_css(CSS_IO_HOJE, "io")
        self.assertTrue(any("altura explícita" in p for p in prob), prob)

    def test_teto_resolvido_com_calc_e_zoom(self):
        teto, vh = tamanho.teto_altura(CSS_REF_HOJE, "referencia", "com-comentario", "notebook-60")
        self.assertAlmostEqual(vh, 1500.0)
        self.assertAlmostEqual(teto, 1300.0)
        teto, vh = tamanho.teto_altura(CSS_REF_HOJE, "referencia", "com-comentario", "celular")   # @media(max-width:600px) vale no celular
        self.assertAlmostEqual(teto, 614.0)

    def test_reserva_que_nao_cabe_o_comentario_reprova(self):
        css = CSS_REF_NOVO.replace("calc(100vh - 112px)", "calc(100vh - 20px)")
        prob = tamanho.verificar_css(css, "referencia")
        self.assertTrue(any("rola" in p for p in prob), prob)

    def test_sem_teto_de_altura_reprova(self):
        prob = tamanho.verificar_css(".ref-wrap img{max-width:100%}", "referencia")
        self.assertTrue(any("sem teto" in p for p in prob), prob)


if __name__ == "__main__":
    unittest.main()
