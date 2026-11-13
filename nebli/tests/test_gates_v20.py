"""Testes dos 12 gates do pipeline v20 (reforma de 12/11/2026): cada gate reprova o caso ruim e passa o bom; nada passa no vazio."""
import json
import os
import time
import unittest
import tempfile
from pathlib import Path

from nebli import gates_v20 as g
from nebli import lista


def _run(tmp, lista_d=None, fontes_d=None, slides=None):
    run = Path(tmp)
    (run / "fontes").mkdir(parents=True, exist_ok=True)
    if slides is not None:
        (run / "fontes" / "slides.txt").write_text("".join(f"\n===== página {n} =====\n{t}" for n, t in slides.items()))
        (run / "fontes" / "slides.pdf").write_bytes(b"%PDF")
    if lista_d is not None:
        (run / "lista.json").write_text(json.dumps(lista_d, ensure_ascii=False))
    if fontes_d is not None:
        (run / "fontes.json").write_text(json.dumps(fontes_d, ensure_ascii=False))
    return run


def _lista(itens, blocos=None, **kw):
    d = {"o_que_a_aula_ensina": "a" * 160, "onde_se_encaixa": "b" * 70, "o_que_lembrar": "c" * 90, "clinica_e_tema": False,
         "blocos": blocos or [{"id": "B1", "laminas": [1, 3], "papel": "principio"}, {"id": "B2", "laminas": [4, 5], "papel": "exemplo", "ilustra": "B1"}],
         "itens": itens, "laminas_sem_conteudo": {}}
    d.update(kw)
    return d


def _item(i, fonte="lamina", ref="1", bloco="B1", fora=""):
    return {"id": i, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": f"relação que Davi tem de lembrar no item {i}", "tipo": "T1", "fora": fora}


def _entry(key, itens, texto="X {{c1::alvo}}", origin="AnKing", **kw):
    return dict(key=key, itens=itens, origin=origin, fields={"Text": texto, "Extra": ""}, cards=[{"flag": 4}], **kw)


class ListaTests(unittest.TestCase):
    def test_lamina_e_prova_sem_item_reprovam_e_prova_fora_so_por_outra_aula(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1", ref="1")]), slides={1: "conteúdo", 2: "mais conteúdo"})
            self.assertTrue(any("lâmina/página 2" in p for p in lista.problemas(run)))
            run = _run(d, _lista([_item("L1", ref="1"), _item("L2", ref="2"), _item("Q1", fonte="prova", ref="q-1", fora="detalhe sem importância nenhuma")]))
            self.assertTrue(any("outra aula" in p for p in lista.problemas(run)))
            run = _run(d, _lista([_item("L1", ref="1"), _item("L2", ref="2"), _item("Q1", fonte="prova", ref="q-1", fora="outra aula: inflamação aguda")]))
            self.assertEqual(lista.problemas(run), [])
            run = _run(d, _lista([_item("L1", ref="1"), _item("L2", ref="2"), _item("Q1", fonte="prova", ref="q-1", fora="não dado na aula: cinética de saturação não aparece nas lâminas")]))
            self.assertEqual(lista.problemas(run), [])
            run = _run(d, _lista([_item("L1", ref="1"), _item("L2", ref="2"), _item("Q1", fonte="prova", ref="q-1", fora="não dado na aula:")]))
            self.assertTrue(any("não dado na aula" in p for p in lista.problemas(run)))

    def test_saber_vago_e_lista_vazia_reprovam(self):
        with tempfile.TemporaryDirectory() as d:
            ruim = _item("L1"); ruim["saber"] = "Lâmina 1"
            self.assertTrue(any("vago" in p for p in lista.problemas(_run(d, _lista([ruim])))))
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(lista.problemas(Path(d)))  # sem lista.json

    def test_congelar_recusa_incompleta_e_congela_completa(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1")]))
            lista.congelar(run)
            self.assertTrue((run / "etapas" / "lista-congelada.json").exists())
            run2 = _run(tempfile.mkdtemp(), _lista([]), slides={1: "x"})
            with self.assertRaises(SystemExit):
                lista.congelar(run2)


class GatesV20Tests(unittest.TestCase):
    def test_g4_item_sem_card_e_item_congelado_que_some_reprovam(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _item("L2")]))
            lista.congelar(run)
            self.assertFalse(g.g4_cumprida(run, {"entries": [_entry("a", ["L1"])], "compartilhados": {}})[1])
            self.assertTrue(g.g4_cumprida(run, {"entries": [_entry("a", ["L1"]), _entry("b", ["L2"])], "compartilhados": {}})[1])
            (run / "lista.json").write_text(json.dumps(_lista([_item("L1")])))
            self.assertFalse(g.g4_cumprida(run, {"entries": [_entry("a", ["L1"])], "compartilhados": {}})[1])

    def test_g5_card_sem_item_e_autoral_sem_lacuna_reprovam(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1")]))
            self.assertFalse(g.g5_anking(run, {"entries": [_entry("a", [])], "compartilhados": {}})[1])
            self.assertFalse(g.g5_anking(run, {"entries": [_entry("au", ["L1"], origin="Autoral")], "compartilhados": {}})[1])
            self.assertTrue(g.g5_anking(run, {"entries": [_entry("au", ["L1"], origin="Autoral", lacuna="busquei em AnKing e externos; nada cobra a relação")],
                                              "compartilhados": {"9": {"itens": ["L1"]}}})[1])
            self.assertFalse(g.g5_anking(run, {"entries": [_entry("a", ["L1"])], "compartilhados": {"9": {}}})[1])

    def test_g9_resposta_repetida_reprova(self):
        p = {"entries": [_entry("a", ["L1"], "X {{c1::ATP}}"), _entry("b", ["L1"], "Y {{c1::ATP}}")]}
        self.assertFalse(g.g9_duplicata(p)[1])
        p["entries"][1]["duplicacao_ok"] = "ganho: contraste com o vizinho"
        self.assertTrue(g.g9_duplicata(p)[1])

    def test_g10_exemplo_maior_que_principio_e_clinica_reprovam(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _item("E1", ref="4", bloco="B2")]))
            ex = {"entries": [_entry("a", ["L1"]), _entry("b", ["E1"]), _entry("c", ["E1"])], "compartilhados": {}}
            self.assertFalse(g.g10_foco(run, ex)[1])
            base = [_entry(f"p{i}", ["L1"]) for i in range(10)]
            clin = {"entries": base + [_entry("t", ["L1"], "What is the treatment for shock? {{c1::IV fluids}}")], "compartilhados": {}}
            self.assertFalse(g.g10_foco(run, clin)[1])  # 1/11 = 9% > 5%
            self.assertTrue(g.g10_foco(run, {"entries": base, "compartilhados": {}})[1])
            run2 = _run(d, _lista([_item("L1")], clinica_e_tema=True, motivo_clinica="Grand Round: a clínica é o tema da aula inteira"))
            self.assertTrue(g.g10_foco(run2, clin)[1])
        with tempfile.TemporaryDirectory() as d3:
            run = _run(d3, _lista([_item("L1")]))
            base = [_entry(f"p{i}", ["L1"]) for i in range(10)]
            clin = {"entries": base + [_entry("t", ["L1"], "What is the treatment for shock? {{c1::IV fluids}}")], "compartilhados": {}}
            dose = {"entries": base + [_entry("d", ["L1"], "Loading dose = target concentration × {{c1::Vd}}")], "compartilhados": {}}
            self.assertFalse(g.g10_foco(run, dose)[1])  # fora da farmacologia, “dose” conta como clínica
            self.assertTrue(g.g10_foco(run, dict(dose, lesson="2026-uc19-farmacologia-02-x"))[1])  # na farmacologia, dose é FK
            trat = dict(clin, lesson="2026-uc19-farmacologia-02-x")
            self.assertFalse(g.g10_foco(run, trat)[1])  # tratamento continua clínica na farmacologia

    def test_g11_revisao_ausente_desatualizada_ou_aberta_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d)
            plan = {"selection_hash": "h1", "entries": [_entry("au", ["L1"], origin="Autoral")]}
            self.assertFalse(g.g11_revisao(run, plan)[1])
            rev = {"revisor": {"identidade": "sonnet", "execucao": "x1"}, "plan_hash_final": "h1",
                   "cards": [{"key": "au", "veredito": "corrigir", "resolucao": ""}], "completude": []}
            (run / "revisao.json").write_text(json.dumps(rev))
            self.assertFalse(g.g11_revisao(run, plan)[1])
            rev["cards"][0]["resolucao"] = "frente reescrita como o revisor propôs"
            (run / "revisao.json").write_text(json.dumps(rev))
            self.assertTrue(g.g11_revisao(run, plan)[1])
            self.assertFalse(g.g11_revisao(run, dict(plan, selection_hash="h2"))[1])

    def test_g3_busca_antes_de_congelar_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1")]))
            (run / "busca").mkdir()
            (run / "busca" / "anking.txt").write_text("x")
            old = time.time() - 3600
            os.utime(run / "busca" / "anking.txt", (old, old))
            lista.congelar(run)
            self.assertFalse(g.g3_lista(run)[1])
            os.utime(run / "busca" / "anking.txt", None)
            time.sleep(0.01)
            os.utime(run / "busca" / "anking.txt", (time.time() + 5, time.time() + 5))
            self.assertTrue(g.g3_lista(run)[1])

    def test_g2_arquivo_sem_decisao_e_busca_ausente_reprovam(self):
        with tempfile.TemporaryDirectory() as d:
            fontes = {"buscas": [{"onde": "drive pessoal: pasta da aula"}, {"onde": "drive pessoal: provas da UC"}, {"onde": "drive da turma: pasta da aula"}],
                      "slides": "fontes/slides.pdf", "referencia": {"livro": "Robbins", "secao": "cap. 4"},
                      "arquivos": [{"id": "F1", "categoria": "aula", "estado": "extraido", "original": "a.pdf"}]}
            run = _run(d, fontes_d=fontes, slides={1: "x"})
            self.assertFalse(g.g2_fontes(run)[1])
            (run / "fontes" / "a.txt").write_text("texto")
            fontes["arquivos"][0].update(estado="lido", texto="fontes/a.txt")
            fontes["busca_uc"] = {"termos": ["a", "b", "c"], "achados": []}
            run = _run(d, fontes_d=fontes, slides={1: "x"})
            self.assertTrue(g.g2_fontes(run)[1])


if __name__ == "__main__":
    unittest.main()
