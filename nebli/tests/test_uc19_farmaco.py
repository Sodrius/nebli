import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from nebli import uc19_farmaco as U

PLAN = {"lesson_id": "2026-uc19-farmacologia-02-farmacocinetica-i", "pipeline_versao": 18}


def entry(key, texto):
    return {"key": key, "fields": {"Text": texto}}


class UC19Farmaco(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.prep = root / "prep"; (self.prep / "questoes").mkdir(parents=True)
        (self.prep / "questoes" / "provas-uc19-02-farmacocinetica-i.txt").write_text(
            "── [Orientadoras-FC1] q1  (p.1)\ntexto\n\n── [Banco] p2q3  (p.2)\ntexto\n")
        self.run = root / "run"; (self.run / "fontes").mkdir(parents=True)
        (self.run / "fontes-decl.json").write_text(json.dumps({"uc19_aula": "02-farmacocinetica-i"}))

    def tearDown(self):
        self.tmp.cleanup()

    def checks(self, plan):
        with patch.object(U, "PREPARO", self.prep), patch.object(U.questoes_faltando, "__defaults__", (self.prep,)):
            return U.verificar(self.run, plan)

    def test_fora_da_uc19_ou_modo_prova_nao_roda(self):
        self.assertEqual(U.verificar(self.run, {"lesson_id": "2026-uc03-x", "pipeline_versao": 18}), [])
        self.assertEqual(U.verificar(self.run, {**PLAN, "modo": "prova"}), [])

    def test_questao_da_aula_ausente_reprova_e_movida_com_motivo_passa(self):
        (self.run / "fontes" / "provas-uc19.txt").write_text("── [Orientadoras-FC1] q1\n")
        r = self.checks({**PLAN, "entries": []})
        self.assertFalse(r[1][1]); self.assertIn("Banco p2q3", r[1][0])
        (self.run / "questoes-movidas.json").write_text(json.dumps(
            {"Banco p2q3": {"para": "03-farmacocinetica-ii", "motivo": "pergunta sobre biodisponibilidade oral, conteúdo da aula 03"}}))
        self.assertTrue(self.checks({**PLAN, "entries": []})[1][1])

    def test_sem_uc19_aula_reprova(self):
        (self.run / "fontes-decl.json").write_text("{}")
        self.assertFalse(self.checks({**PLAN, "entries": []})[1][1])

    def test_fonte_derivada_reprova(self):
        fake = self.run / "fontes" / "slides.pdf"; fake.write_bytes(b"x")
        with patch.dict(U.DERIVADOS, {U._sha(fake): "excertos do deck-prova antigo"}):
            r = self.checks({**PLAN, "entries": []})
        self.assertFalse(r[0][1]); self.assertIn("deck-prova", r[0][0])

    def test_conta_de_papel_reprova_e_conta_de_cabeca_passa(self):
        ruim = entry("a", "Ke = 0,693/2 = {{c1::34,65}}% per hour")
        boa = entry("b", "After 3 half-lives {{c1::12,5}}% remains; t½ ≈ {{c2::0,693}}·Vd/CL; dose {{c3::200}} mg")
        self.assertEqual(U.contas_de_papel(self.run, {"entries": [boa]}), [])
        self.assertEqual(U.contas_de_papel(self.run, {"entries": [ruim]}), ["a: 34,65"])
        (self.run / "contas-excecoes.json").write_text(json.dumps({"a": "valor literal da questão do professor, recuperado como fato e não calculado"}))
        self.assertEqual(U.contas_de_papel(self.run, {"entries": [ruim]}), [])


if __name__ == "__main__":
    unittest.main()
