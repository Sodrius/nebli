"""Pipeline v22 (04/12/2026): as cinco travas reprovam o erro real, passam o bom e não voltam a exigir registro."""
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from nebli import banco_exemplares as exemplares, gates_v20, gates_v22, lista

BOM = "<u>Parietal cell</u> secretion rises with {{c1::<b>vagal</b>}} input"


def _entry(key, itens, texto=BOM, origin="Autoral", **kw):
    return dict(key=key, itens=itens, origin=origin, fields={"Text": texto, "Extra": ""}, cards=[{"flag": 4}], **kw)


class Aplica(unittest.TestCase):
    def test_so_corrida_marcada(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(gates_v22.aplica(d, {"pipeline_versao": 21}))
            self.assertTrue(gates_v22.aplica(d, {"pipeline_versao": 22}))
            (Path(d) / "lista.json").write_text(json.dumps({"pipeline": 22}))
            self.assertTrue(gates_v22.aplica(d))


class Forma(unittest.TestCase):
    def test_lacuna_e_negrito_tem_de_existir_sem_justificativa(self):
        self.assertEqual(gates_v22.forma_autoral(_entry("a", [])), [])
        self.assertTrue(gates_v22.forma_autoral(_entry("a", [], "Parietal cells secrete acid")))
        self.assertTrue(gates_v22.forma_autoral(_entry("a", [], "<u>Parietal cell</u> secretion rises with {{c1::vagal}} input")))
        self.assertTrue(gates_v22.forma_autoral(_entry("a", [], "The <u>vagal</u> nerve gives {{c1::<b>vagal</b>}} input")))


class Revisao(unittest.TestCase):
    def _run(self, d, card, **kw):
        r = {"plan_hash_final": "h", "revisor": {"identidade": "x", "execucao": "y"}, "completude": [], "cards": [card]}
        r.update(kw)
        (Path(d) / "revisao.json").write_text(json.dumps(r))
        with patch.object(exemplares, "auditados", lambda: [("111", "modelo", {})]):
            return gates_v22.g5_revisao(d, {"selection_hash": "h", "entries": [_entry("a", ["L1"])]})[1]

    def test_veredito_com_exemplar_do_banco(self):
        ok = {"key": "a", "veredito": "ok", "exemplar": "111", "profundidade": "explica"}
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(self._run(d, ok))
            self.assertFalse(self._run(d, dict(ok, exemplar="999")))
            self.assertFalse(self._run(d, dict(ok, veredito="corrigir")))
            self.assertFalse(self._run(d, dict(ok, profundidade="descreve")))
            self.assertFalse(self._run(d, ok, completude=[{"item": "L2", "veredito": "falta"}]))
            self.assertFalse(self._run(d, ok, completude=None))
            self.assertFalse(self._run(d, ok, plan_hash_final="outro"))

    def test_dispensa_so_com_fala_de_davi_e_plano_exato(self):
        with tempfile.TemporaryDirectory() as d:
            plan = {"selection_hash": "h", "entries": [_entry("a", [])]}
            p = Path(d) / "dispensa-revisao.json"
            p.write_text(json.dumps({"quem": "Davi", "fala": "pode instalar", "plan_hash": "outro"}))
            self.assertFalse(gates_v22.g5_revisao(d, plan)[1])
            p.write_text(json.dumps({"quem": "executor", "fala": "pode instalar", "plan_hash": "h"}))
            self.assertFalse(gates_v22.g5_revisao(d, plan)[1])
            p.write_text(json.dumps({"quem": "Davi", "fala": "pode instalar", "plan_hash": "h"}))
            self.assertTrue(gates_v22.g5_revisao(d, plan)[1])

    def test_sem_parecer_nao_passa(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(gates_v22.g5_revisao(d, {"selection_hash": "h", "entries": [_entry("a", [])]})[1])


class Emenda(unittest.TestCase):
    def test_corrigir_item_pede_busca_so_dele_e_item_nao_some(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d); (run / "etapas").mkdir(); (run / "busca").mkdir()
            v = {"pipeline": 22, "itens": [{"id": "L1", "saber": "a", "ref": "1"}, {"id": "L2", "saber": "b", "ref": "2"}]}
            (run / "lista.json").write_text(json.dumps(v))
            (run / "etapas" / "lista-congelada.json").write_text(json.dumps(v))
            (run / "etapas" / "lista-congelada.meta.json").write_text(json.dumps({"sha256": "x", "em": 100.0}))
            (run / "busca" / "semantica.jsonl").write_text('{"chave": "L1"}\n{"chave": "L2"}\n')
            v["itens"][1]["saber"] = "b corrigido"
            (run / "lista.json").write_text(json.dumps(v))
            with patch.object(lista, "problemas", lambda r: []), patch.object(lista, "planejamento_md", lambda r: None):
                lista.emendar(run, "a foto era de outra espécie de fungo")
                self.assertEqual(json.loads((run / "etapas" / "lista-congelada.meta.json").read_text())["em"], 100.0)
                self.assertTrue(any("emenda 1" in p for p in gates_v22.buscas_pendentes(run)))
                with (run / "busca" / "semantica.jsonl").open("a") as f:
                    f.write('{"chave": "L2:e1"}\n')
                self.assertEqual(gates_v22.buscas_pendentes(run), [])
                v["itens"].pop()
                (run / "lista.json").write_text(json.dumps(v))
                with self.assertRaises(SystemExit):
                    lista.emendar(run, "tirando um item que já estava congelado")


class Banco(unittest.TestCase):
    def _fam(self, **banco):
        return {"negrito": {"nids": [str(i) for i in range(10)], "banco": banco}}

    def test_dez_comentarios_iguais_nao_viram_dez_casos(self):
        atual = {"n": {"casos": []}}
        self.assertEqual(exemplares.problemas_banco(self._fam(id="n", casos=["1", "2"], porque_estes="mostram faces diferentes do erro"), atual), [])
        self.assertTrue(exemplares.problemas_banco(self._fam(id="n", casos=["1", "2", "3"], porque_estes="mostram faces diferentes do erro"), atual))
        self.assertTrue(exemplares.problemas_banco(self._fam(), atual))
        self.assertTrue(exemplares.problemas_banco(self._fam(id="nova"), atual))
        rv = {"identidade": "revisor", "execucao": "x", "veredito": "ok"}
        b = {"1": {"nid": "1", "historico": [{"fala": "Gostei desse negrito"}]}}
        troca = dict(id="n", modelo="1", prova_modelo="gostei desse negrito")
        self.assertEqual(exemplares.problemas_banco(self._fam(revisao=rv, **troca), atual, b), [])
        self.assertTrue(exemplares.problemas_banco(self._fam(**troca), atual, b))  # sem revisor
        self.assertTrue(exemplares.problemas_banco(self._fam(revisao=rv, **dict(troca, prova_modelo="ficou ótimo")), atual, b))  # fala inventada
        cheia = {"n": {"casos": ["a", "b", "c", "d", "e"]}}
        self.assertTrue(exemplares.problemas_banco(self._fam(id="n", casos=["1"], porque_estes="mostram faces diferentes do erro"), cheia))
        self.assertEqual(exemplares.problemas_banco(self._fam(id="n", casos=["1"], sai=["a"], porque_estes="mais claro que o caso antigo a"), cheia), [])

    def test_rodada_soma_guarda_tudo_e_erro_que_volta_sobe(self):
        with tempfile.TemporaryDirectory() as d:
            raiz = Path(d); rod = raiz / "comentarios-2026-12-10"; rod.mkdir()
            itens = [{"nid": 1700000000000 + i, "fala": "negrito zuado", "antes_campos": {"Text": f"frente antiga {i}"}} for i in range(10)]
            itens[0]["reincidencia"] = {"rodadas": ["x"]}
            (rod / "RODADA.json").write_text(json.dumps({"banco": 1, "itens": itens}))
            (rod / "familias.json").write_text(json.dumps({"negrito": {"nids": [i["nid"] for i in itens],
                "banco": {"id": "n", "casos": ["1700000000000"], "porque_estes": "é o mais claro dos dez casos"}}}))
            fam = {"id": "n", "dimensao": "negrito", "prioridade": 2, "regra": "r", "fala": "f", "casos": [], "contagem": 3}
            (raiz / "familias.jsonl").write_text(json.dumps(fam) + "\n")
            with patch.object(exemplares, "FAMILIAS", raiz / "familias.jsonl"), patch.object(exemplares, "BANCO", raiz / "b.jsonl"), \
                    patch.object(exemplares, "CARTILHA", raiz / "C.md"), patch.object(exemplares, "MIDIA", raiz / "midia"):
                self.assertTrue(exemplares.gate_rodada(rod, json.loads((rod / "RODADA.json").read_text())))
                exemplares.incorporar(rod, call=lambda *a, **k: [])
                f = exemplares.familias()["n"]
                self.assertEqual((f["contagem"], f["casos"], f["reincidencias"], f["prioridade"]), (13, ["1700000000000"], 1, 1))
                self.assertEqual(len(exemplares.banco()), 10)  # o histórico guarda os dez; a família, um
                self.assertEqual(exemplares.gate_rodada(rod, json.loads((rod / "RODADA.json").read_text())), [])
                exemplares.incorporar(rod, call=lambda *a, **k: [])
                self.assertEqual(exemplares.familias()["n"]["contagem"], 13)  # rodar de novo não conta em dobro


class BancoReal(unittest.TestCase):
    def test_todo_modelo_tem_prova_e_prioridade_alta_tem_modelo(self):
        for f in exemplares.familias().values():
            if f.get("modelo"):
                self.assertIn((f.get("prova_modelo") or {}).get("tipo"), ("elogio", "edicao", "correcao-aprovada"), f["id"])
            if f["prioridade"] == 1 or f["dimensao"][:1] == "T" and f["dimensao"][1:].isdigit():
                self.assertTrue(f.get("modelo"), f["id"])

    def test_nada_do_modelos_autoral_se_perdeu_e_cartilha_curta(self):
        citados = set(exemplares.blocos_modelos(exemplares.MODELOS.read_text(encoding="utf-8")))
        self.assertEqual(citados - exemplares.nids(), set())
        self.assertLessEqual(len(exemplares.CARTILHA.read_bytes()), exemplares.CARTILHA_MAX)
        b = exemplares.banco()
        for f in exemplares.familias().values():
            for c in [f.get("modelo"), f.get("anti")] + f.get("casos", []):
                if c:
                    self.assertIn(str(c), b, f["id"])


if __name__ == "__main__":
    unittest.main()


class AvisosDestaque(unittest.TestCase):
    """06/12: o lugar do destaque. Casos reais: elogiados/editados por Davi passam; reprovados por “sublinhado”/“negrito” avisam."""

    def test_bons_de_davi_passam(self):
        from nebli.lint_cards import avisos_destaque
        for t in ("<b>Liver organization by flow</b><br><br>Blood converging on one <u>central vein</u>: {{c1::<b>classic lobule</b>}}"
                  "<br>Bile converging on one <u>portal duct</u>: {{c1::<b>portal lobule</b>}}",  # 1795111511021 “NEGRITO BOM CARD”
                  "Lesão do <u>cerebelo</u> {{c2::<b>medial</b>}} causa déficit motor {{c1::<b>bilateral</b>}} do "
                  "<u>tronco e da musculatura proximal</u>",  # 1794245993191, edição de Davi
                  BOM):
            self.assertEqual(avisos_destaque(t), [], t)

    def test_reprovados_avisam(self):
        from nebli.lint_cards import avisos_destaque
        th = "Each <b>helper T-cell pattern</b> is pushed by its own cytokine:<br><br>- Th1: {{c1::IFN-γ}}<br>- Th2: {{c1::IL-4}}"
        self.assertIn("linha sem pista", avisos_destaque(th)[0])  # 1794506376871 “sublinhado”
        acini = "Hepatic acini receive blood from <u>terminal portal venules and hepatic arterioles</u>, then drain toward {{c1::<b>central veins</b>}}."
        self.assertIn("sublinhado longo", avisos_destaque(acini)[0])  # 1792659607326 “negrito”

    def test_aviso_nao_trava(self):
        self.assertEqual(gates_v22.forma_autoral(_entry("a", ["i1"], texto="Hepatic acini receive blood from <u>terminal portal "
                         "venules and hepatic arterioles</u>, then drain toward {{c1::<b>central veins</b>}}.")), [])
