"""Testes dos 12 gates do pipeline v20 (reforma de 12/11/2026): cada gate reprova o caso ruim e passa o bom; nada passa no vazio."""
import json
import os
import time
import unittest
import tempfile
from pathlib import Path

from unittest.mock import patch

from nebli import gates_v20 as g
from nebli import lista


def setUpModule():
    # Estes testes fixam as regras da lista versão 2; a versão 3 (26/11) tem os seus em test_gates_v21.py.
    global _v2
    _v2 = patch.object(lista, "exige_v3", lambda run, d=None: False)
    _v2.start()


def tearDownModule():
    _v2.stop()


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
         "itens": itens, "laminas_sem_conteudo": {}, "versao": 2}
    d.update(kw)
    return d


def _item(i, fonte="lamina", ref="1", bloco="B1", fora=""):
    return {"id": i, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": f"relação que Davi tem de lembrar no item {i}", "tipo": "T1", "fora": fora,
            "porque": "o mecanismo que a fonte dá para esta relação"}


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
            (run / "busca").mkdir()
            (run / "busca" / "secoes.jsonl").write_text(json.dumps({"tag": "#AK::T", "arquivo": "busca/s.txt"}) + "\n")
            (run / "busca" / "s.txt").write_text("# tag\n")
            (run / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": ["#AK::T"], "decisoes": {}}))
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
            radio = "2026-uc03-radiologia-84-principios-radioterapia"
            gy = {"entries": base + [_entry("g", ["L1"], "Small doses kill few cells, forming the survival curve {{c1::shoulder}}")], "compartilhados": {}}
            self.assertTrue(g.g10_foco(run, dict(gy, lesson=radio))[1])  # na radioterapia, dose (Gy) é grandeza física
            self.assertFalse(g.g10_foco(run, dict(clin, lesson=radio))[1])  # tratamento continua clínica na radioterapia

    def test_g11_revisao_ausente_desatualizada_ou_aberta_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d)
            plan = {"selection_hash": "h1", "entries": [_entry("au", ["L1"], origin="Autoral")]}
            self.assertFalse(g.g11_revisao(run, plan)[1])
            rev = {"revisor": {"identidade": "sonnet", "execucao": "x1"}, "plan_hash_final": "h1",
                   "cards": [{"key": "au", "veredito": "corrigir", "profundidade": "explica", "resolucao": ""}], "completude": []}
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


class Versao2Tests(unittest.TestCase):
    """F-20261116-CLAUDE-03: planejamento completo página a página, porquê em todo item de mecanismo, HY do tema decidido,
    profundidade de cada autoral julgada. Lista sem `versao` (corrida antiga) não muda."""

    def _fontes(self, run, paginas, categoria="aula", fid="F9"):
        (run / "fontes" / "aula").mkdir(parents=True, exist_ok=True)
        (run / "fontes" / "aula" / "fala.txt").write_text("".join(f"\n===== página {n} =====\n{'texto da fala com conteúdo ' * 3}" for n in paginas))
        return {"arquivos": [{"id": fid, "categoria": categoria, "estado": "lido", "original": "/x/Transcrição.pdf", "texto": "fontes/aula/fala.txt"}]}

    def test_pagina_da_fala_sem_item_reprova_e_coberta_ou_com_motivo_passa(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d); (run / "fontes").mkdir()
            f = self._fontes(run, [1, 2, 3])
            base = [_item("L1", ref="1") | {"porque": "porque a fonte explica o mecanismo inteiro"}]
            ruim = _lista(base + [_item("T1", fonte="transcricao", ref="fala p. 1") | {"arquivo": "F9", "porque": "x" * 30}], versao=2)
            _run(d, ruim, f)
            self.assertTrue(any("F9" in p and "[2, 3]" in p for p in lista.problemas(run)))
            bom = _lista(base + [_item("T1", fonte="transcricao", ref="fala p. 1-2") | {"arquivo": "F9", "porque": "x" * 30}], versao=2,
                         paginas_sem_conteudo={"F9": {"3": "repete a lâmina 1 (L1)"}})
            _run(d, bom, f)
            self.assertEqual(lista.problemas(run), [])
            antiga = dict(ruim); antiga.pop("versao")
            _run(d, antiga, f)
            (run / "etapas").mkdir(exist_ok=True)
            (run / "etapas" / "lista-congelada.meta.json").write_text(json.dumps({"sha256": "x", "em": lista.CORTE_V2 - 10}))
            self.assertEqual(lista.problemas(run), [])  # corrida congelada antes de 16/11 segue pela regra dela

    def test_arquivo_da_uc_sem_trecho_reprova_e_item_sem_porque_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d); (run / "fontes").mkdir()
            f = self._fontes(run, [10, 11], categoria="uc")
            item = _item("R1", fonte="resumo", ref="resumo p. 10") | {"arquivo": "F9", "porque": ""}
            _run(d, _lista([item], versao=2), f)
            probs = lista.problemas(run)
            self.assertTrue(any("trechos['F9']" in p for p in probs))
            self.assertTrue(any("'porque' ausente" in p for p in probs))
            _run(d, _lista([item | {"porque": "a enzima só age com o cofator ligado"}], versao=2, trechos={"F9": "10-11"}), f)
            self.assertTrue(any("[11]" in p for p in lista.problemas(run)))
            _run(d, _lista([item | {"porque": "a enzima só age com o cofator ligado", "ref": "resumo pp. 10-11"}], versao=2, trechos={"F9": "10-11"}), f)
            self.assertEqual(lista.problemas(run), [])

    def test_g5_hy_do_tema_sem_decisao_ou_entra_fora_do_plano_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1")], versao=2))
            (run / "busca" / "secoes").mkdir(parents=True)
            (run / "busca" / "secoes" / "s.txt").write_text("# tag (3 notas)\n111 1-HighYield frente a\n222 2-RelativelyHighYield frente b\n333 5-LowYield frente c\n")
            (run / "busca" / "secoes.jsonl").write_text(json.dumps({"tag": "#AK::T", "arquivo": "busca/secoes/s.txt"}) + "\n")
            plan = {"entries": [_entry("ak1", ["L1"], src="111")]}
            (run / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": ["#AK::T"], "decisoes": {"111": "entra"}}))
            self.assertFalse(g.g5_anking(run, plan)[1])  # 222 sem decisão
            (run / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": ["#AK::T"], "decisoes": {"111": "entra", "222": "entra"}}))
            self.assertFalse(g.g5_anking(run, plan)[1])  # 222 'entra' e não está no plano
            (run / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": ["#AK::T"], "decisoes": {"111": "entra", "222": "fora: tratamento, aula de processo"}}))
            self.assertTrue(g.g5_anking(run, plan)[1])
            (run / "busca" / "varredura-anking.json").unlink()
            self.assertFalse(g.g5_anking(run, plan)[1])

    def test_g11_autoral_sem_profundidade_ou_descritivo_aberto_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1")], versao=2))
            plan = {"entries": [_entry("au1", ["L1"], origin="Autoral")], "selection_hash": "h"}
            rev = {"revisor": {"identidade": "sonnet", "execucao": "x"}, "plan_hash_final": "h",
                   "cards": [{"key": "au1", "veredito": "ok"}], "completude": []}
            (run / "revisao.json").write_text(json.dumps(rev))
            self.assertFalse(g.g11_revisao(run, plan)[1])
            rev["cards"][0].update(profundidade="descreve", veredito="corrigir")
            (run / "revisao.json").write_text(json.dumps(rev))
            self.assertFalse(g.g11_revisao(run, plan)[1])
            rev["cards"][0].update(resolucao="frente reescrita com o mecanismo e a lacuna no nome")
            (run / "revisao.json").write_text(json.dumps(rev))
            self.assertTrue(g.g11_revisao(run, plan)[1])


class EtapasTests(unittest.TestCase):
    """F-20261116-CLAUDE-04: etapas consecutivas; nenhuma ferramenta roda com etapa anterior vermelha; lista v2 obrigatória em corrida nova."""

    def test_exigir_recusa_com_etapa_anterior_vermelha(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1")], versao=2))
            with self.assertRaises(SystemExit):
                g.exigir(run, 4, acao="busca")  # leitura e fontes não feitas
            g.exigir(run, 1, acao="abrir")  # nada antes da etapa 1

    def test_lista_sem_versao_reprova_em_corrida_nova_e_passa_em_legado(self):
        with tempfile.TemporaryDirectory() as d:
            sem_versao = _lista([_item("L1")]); sem_versao.pop("versao")
            run = _run(d, sem_versao)
            self.assertTrue(any("versao" in p for p in lista.problemas(run)))
            (run / "etapas").mkdir()
            (run / "etapas" / "lista-congelada.meta.json").write_text(json.dumps({"sha256": "x", "em": lista.CORTE_V2 - 10}))
            self.assertEqual(lista.problemas(run), [])


class Consolidacao20_11Tests(unittest.TestCase):
    """20/11: média do deck, figura repetida e conferência final viram trava em corrida nova; corrida antiga não reabre."""

    def _corrida(self, tmp, em):
        run = Path(tmp)
        (run / "etapas").mkdir(parents=True, exist_ok=True)
        (run / "etapas" / "lista-congelada.meta.json").write_text(json.dumps({"em": em}))
        return run

    def test_media_alta_reprova_so_em_corrida_nova(self):
        longo = "word " * 40 + "{{c1::alvo}}"
        p = {"entries": [_entry(f"a{i}", ["L1"], longo, origin="Autoral") for i in range(3)]}
        for e in p["entries"]:
            e["fields"]["Extra"] = "because " * 20
        self.assertGreater(g.media_autorais(p), g.MEDIA_MAX)
        with tempfile.TemporaryDirectory() as t:
            nova = self._corrida(t, g.CORTE_20_11 + 1)
            (nova / "plan.json").write_text(json.dumps(p))
            self.assertIn("média de", g.g7_forma(nova, p)[0])
        with tempfile.TemporaryDirectory() as t:
            antiga = self._corrida(t, g.CORTE_20_11 - 1)
            (antiga / "plan.json").write_text(json.dumps(p))
            self.assertNotIn("média de", g.g7_forma(antiga, p)[0])
        curto = {"entries": [_entry("a", ["L1"], "Short front with {{c1::alvo}}", origin="Autoral")]}
        self.assertLess(g.media_autorais(curto), g.MEDIA_MAX)

    def test_figura_repetida_reprova_e_ganho_declarado_passa(self):
        img = '<img src="fig-a.png">'
        p = {"entries": [_entry("a", ["L1"], "X {{c1::um}}", origin="Autoral"), _entry("b", ["L1"], "Y {{c1::dois}}", origin="Autoral")]}
        for e in p["entries"]:
            e["fields"]["Extra"] = img
        self.assertEqual(g.figuras_repetidas(p), {"fig-a.png": ["a", "b"]})
        p["entries"][1]["figura_repetida_ok"] = "ganho: mesma peça, pergunta de relação"
        self.assertEqual(g.figuras_repetidas(p), {})
        q = {"entries": [_entry("a", ["L1"], "X {{c1::um}}", origin="Autoral"), _entry("b", ["L1"], "Y {{c1::dois}}", origin="Autoral")]}
        q["entries"][0]["fields"]["Extra"] = '<img src="fig-a.png">'
        q["entries"][1]["fields"]["Extra"] = '<img src="fig-a-recorte2.png">'
        self.assertEqual(g.figuras_repetidas(q), {})

    def test_conferencia_final_ausente_aberta_ou_com_falta_reprova(self):
        with tempfile.TemporaryDirectory() as t:
            run = Path(t)
            self.assertTrue(g.conferencia_final(run))
            (run / "conferencia-final.json").write_text(json.dumps({"veredito": "", "itens_sem_card": []}))
            self.assertTrue(g.conferencia_final(run))
            (run / "conferencia-final.json").write_text(json.dumps({"veredito": "cabe na aula", "itens_sem_card": ["L7"]}))
            self.assertTrue(g.conferencia_final(run))
            (run / "conferencia-final.json").write_text(json.dumps({"veredito": "cabe na aula", "itens_sem_card": []}))
            self.assertEqual(g.conferencia_final(run), [])


class FiguraLaminaTests(unittest.TestCase):
    """F-20261120-CLAUDE-14: a figura declara a lâmina de onde saiu, e ela bate com o slide do card."""

    def _run(self, vistas):
        d = Path(tempfile.mkdtemp())
        (d / "etapas").mkdir()
        (d / "etapas" / "lista-congelada.meta.json").write_text(
            json.dumps({"em": g.CORTE_FIGURA_LAMINA + 10}))
        (d / "imagens-vistas.json").write_text(json.dumps(vistas, ensure_ascii=False))
        return d

    def _plan(self, src, evid):
        return {"entries": [{"key": "k", "origin": "Autoral", "evid": evid,
                             "fields": {"Extra": f'<img src="{src}">'}}]}

    def test_figura_de_outra_lamina_reprova(self):
        d = self._run({"pt-x.png": {"lamina": 5}})
        pend = g.figura_sem_lamina(d, self._plan("pt-x.png", "Slide 4"))
        self.assertTrue(any("lâmina 5" in p and "slide 4" in p for p in pend), pend)

    def test_figura_sem_declaracao_reprova(self):
        d = self._run({})
        pend = g.figura_sem_lamina(d, self._plan("pt-x.png", "Slide 4"))
        self.assertTrue(any("sem lâmina declarada" in p for p in pend), pend)

    def test_figura_da_lamina_certa_passa(self):
        d = self._run({"pt-x.png": {"lamina": 4}})
        self.assertEqual(g.figura_sem_lamina(d, self._plan("pt-x.png", "Slide 4")), [])
