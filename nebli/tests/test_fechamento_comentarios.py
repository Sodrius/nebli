import json
import tempfile
import unittest
from pathlib import Path

from nebli import fechamento_comentarios as fc
from nebli.revisao_feedback import hash_campos


class IrmaosTests(unittest.TestCase):
    def test_indice_novo_sem_card_e_apontado(self):
        self.assertEqual(fc.irmaos_faltando({0}, "a {{c1::x}} b {{c2::y}}"), [1])
        self.assertEqual(fc.irmaos_faltando({0, 1}, "a {{c1::x}} b {{c2::y}}"), [])
        self.assertEqual(fc.irmaos_faltando({0, 1}, "só {{c1::x}}"), [])

    def test_conferir_irmaos_le_o_vivo(self):
        def A(acao, **kw):
            if acao == "notesInfo":
                return [{"noteId": 5, "cards": [50]}]
            if acao == "cardsInfo":
                return [{"cardId": 50, "note": 5, "ord": 0}]
            raise AssertionError(acao)
        self.assertEqual(fc.conferir_irmaos(A, {5: "{{c1::a}} {{c3::b}}"}), {5: [2]})


class ReincidenciaTests(unittest.TestCase):
    def test_nid_corrigido_em_rodada_anterior_vira_reincidencia(self):
        with tempfile.TemporaryDirectory() as d:
            trab = Path(d)
            (trab / "comentarios-2026-12-01").mkdir()
            (trab / "comentarios-2026-12-01" / "RODADA.json").write_text(json.dumps({"itens": [
                {"nid": "7", "corrigido": True, "antes_campos": {"Extra": "a"}, "depois_campos": {"Extra": "b"},
                 "tipos": ["comando:imagem"], "memoria": {"como_melhorou": "trocou figura"}},
                {"nid": "8", "corrigido": "pendente: x"}]}))
            atual = trab / "comentarios-2026-12-03"; atual.mkdir()
            h = fc.historico_rodadas([7, 8, 9], atual, trabalho=trab)
            self.assertEqual(list(h), [7])
            self.assertEqual(h[7][0]["depois"], {"Extra": "b"})

    def test_gate_exige_o_que_passou(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "FECHAMENTO.md").write_text("x")
            it = {"nid": 1, "corrigido": True, "tipos": [], "reincidencia": {"rodadas": ["r"], "o_que_passou": "",
                                                                             "diferenca_agora": ""}}
            A = lambda acao, **kw: []
            self.assertTrue(fc.problemas(d, {"itens": [it]}, A))
            it["reincidencia"].update(o_que_passou="a figura anterior mostrava a artéria inteira sem o forame",
                                      diferenca_agora="a nova mostra o vaso entrando no forame transversário")
            self.assertEqual(fc.problemas(d, {"itens": [it]}, A), [])


class ImagemEIrmaoGateTests(unittest.TestCase):
    def test_imagem_sem_alvo_e_melhora_reprova_retirada_passa(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "FECHAMENTO.md").write_text("x")
            A = lambda acao, **kw: []
            it = {"nid": 1, "corrigido": True, "tipos": ["comando:imagem"],
                  "comandos_evidencias": {"imagem": {"motivo": "m" * 40}}}
            self.assertTrue(fc.problemas(d, {"itens": [it]}, A))
            it["comandos_evidencias"]["imagem"].update(alvo_visivel="seta no forame transversário de C6",
                                                       melhora="a anterior não mostrava a entrada do vaso")
            self.assertEqual(fc.problemas(d, {"itens": [it]}, A), [])
            it2 = {"nid": 2, "corrigido": True, "tipos": ["comando:imagem"],
                   "comandos_evidencias": {"imagem": {"retirado_por_davi": True}}}
            self.assertEqual(fc.problemas(d, {"itens": [it2]}, A), [])

    def test_irmao_novo_nao_declarado_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "FECHAMENTO.md").write_text("x")
            A = lambda acao, **kw: [{"noteId": 1, "cards": [10, 11]}] if acao == "notesInfo" else []
            it = {"nid": 1, "corrigido": True, "tipos": [], "cards_antes": [10]}
            self.assertTrue(fc.problemas(d, {"itens": [it]}, A))
            it["irmao_novo"] = "c2 novo pedido por Davi"
            self.assertEqual(fc.problemas(d, {"itens": [it]}, A), [])

    def test_sem_relatorio_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(fc.problemas(d, {"itens": [{"nid": 1, "corrigido": True, "tipos": []}]}, lambda a, **k: []))


class ParecerTests(unittest.TestCase):
    def _rodada(self, d, vivo_text):
        texto = "Na {{c1::<b>vertebral</b>}}, o vaso sobe pelo <u>forame transversário</u> de C6"
        ev = {"campos": {"Text": texto, "Extra": ""},
              "lacunas": [{"resposta": "vertebral", "pista": "forame transversário",
                           "alternativa": "carótida interna", "porque_nao": "a carótida não passa por forame das vértebras"}],
              "destaques": {"Text": [{"trecho": "vertebral", "funcao": "a resposta destacada dentro do cloze"}],
                            "Extra": []},
              "clareza": "Contexto: vaso do pescoço; ação: nomear; alvo: a artéria que entra no forame de C6."}
        (Path(d) / "RODADA.json").write_text(json.dumps({"itens": [
            {"nid": 1, "corrigido": True, "reescrito": True, "evidencia_proposta": ev}]}))
        vivo = {"Text": vivo_text if vivo_text is not None else texto, "Extra": ""}
        return lambda acao, **kw: [{"noteId": 1, "cards": [10],
                                    "fields": {k: {"value": v} for k, v in vivo.items()}}], vivo

    def test_vivo_igual_a_proposta_ganha_parecer_amarrado_ao_hash(self):
        with tempfile.TemporaryDirectory() as d:
            A, vivo = self._rodada(d, None)
            res = fc.parecer(d, A)
            self.assertEqual(res["emitidos"], [1], res)
            r = json.loads((Path(d) / "RODADA.json").read_text())
            self.assertEqual(r["itens"][0]["revisao_feedback"]["sha256"], hash_campos(vivo))

    def test_vivo_diferente_nao_ganha_parecer(self):
        with tempfile.TemporaryDirectory() as d:
            A, _ = self._rodada(d, "outro texto {{c1::x}}")
            res = fc.parecer(d, A)
            self.assertEqual(res["divergentes"], [1])
            r = json.loads((Path(d) / "RODADA.json").read_text())
            self.assertNotIn("revisao_feedback", r["itens"][0])


class RelatorioTests(unittest.TestCase):
    def test_tag_removida_nao_vira_deck_inteiro(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "RODADA.json").write_text(json.dumps({"itens": [
                {"nid": 1, "corrigido": True, "reescrito": False, "familia": "imagem",
                 "depois_campos": {"Text": "t", "Extra": "e"}, "memoria": {"como_melhorou": "figura nova"}}],
                "decks_destaques": {"9": {"avaliados": {"11": {"veredito": "bom", "evidencia": "negrito na resposta ok"}}}}}))
            def A(acao, **kw):
                if acao == "notesInfo":
                    return [{"noteId": 1, "cards": [10], "fields": {"Text": {"value": "t"}, "Extra": {"value": "e"}}}]
                if acao == "cardsInfo":
                    return [{"cardId": c, "note": 1, "ord": 0, "deckName": "UC::Deck"} for c in kw["cards"]]
                if acao == "findCards":
                    return [10, 11, 12, 13]
                raise AssertionError(acao)
            with mock.patch("nebli.rodada_comentarios.pendencias", lambda A: {}):
                res = fc.relatorio(d, A)
            self.assertEqual(res["decks"], [("UC::Deck", "parcial: 2/4")])
            self.assertEqual(res["abertas"], [])
            md = (Path(d) / "FECHAMENTO.md").read_text()
            self.assertIn("igual ao registrado", md)
            self.assertIn("2/4 (50%)", md)


if __name__ == "__main__":
    unittest.main()
