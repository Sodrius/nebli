"""Pipeline v21 (26/11, F-20261126-CLAUDE-01): cada trava reprova o caso ruim que Davi apontou e passa o bom; nenhuma passa no vazio."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from nebli import gates_v20 as g
from nebli import gates_v21 as v
from nebli import lista

PAGINA = "texto do livro com conteúdo de verdade sobre o mecanismo " * 8


def _item(i, **kw):
    d = {"id": i, "fonte": "lamina", "ref": "1", "bloco": "B1", "saber": f"relação que Davi tem de lembrar no item {i}",
         "tipo": "T1", "fora": "", "porque": "o VEGF liga o receptor endotelial e dispara proliferação e migração das células"}
    d.update(kw)
    return d


def _lista(itens, **kw):
    d = {"versao": 3, "o_que_a_aula_ensina": "a" * 160, "onde_se_encaixa": "b" * 70, "o_que_lembrar": "c" * 90,
         "ordem_logica": "o deck abre pelo princípio da angiogênese e só depois entra nos exemplos tumorais, porque " * 2,
         "clinica_e_tema": False, "blocos": [{"id": "B1", "laminas": [1, 2], "papel": "principio"}], "itens": itens,
         "laminas_sem_conteudo": {}, "paginas_sem_conteudo": {}, "trechos": {"LV": "10-12"}}
    d.update(kw)
    return d


def _run(d, lst, slides=None, livro_paginas=(10, 11, 12)):
    run = Path(d)
    (run / "fontes").mkdir(parents=True, exist_ok=True)
    (run / "fontes" / "slides.txt").write_text("".join(f"\n===== página {n} =====\n{t}" for n, t in (slides or {1: "VEGF e angiogênese tumoral, receptor endotelial"}).items()))
    (run / "fontes" / "livro.txt").write_text("".join(f"\n===== página {n} =====\n{PAGINA}" for n in livro_paginas))
    fontes = {"arquivos": [{"id": "LV", "categoria": "material", "estado": "lido", "original": "/x/Robbins.pdf", "texto": "fontes/livro.txt"}],
              "referencia": {"livro": "Robbins", "secao": "angiogênese", "arquivo": "LV"}}
    (run / "fontes.json").write_text(json.dumps(fontes))
    (run / "lista.json").write_text(json.dumps(lst, ensure_ascii=False))
    return run


def _livro(ref="Robbins pp. 10-12"):
    return _item("LV1", fonte="livro", ref=ref, arquivo="LV")


class ListaV3Tests(unittest.TestCase):
    def test_livro_sem_arquivo_ou_trecho_curto_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _livro()]))
            self.assertEqual(lista.problemas(run), [])
            fontes = json.loads((run / "fontes.json").read_text()); fontes["referencia"].pop("arquivo")
            (run / "fontes.json").write_text(json.dumps(fontes))
            self.assertTrue(any("referencia.arquivo" in p for p in lista.problemas(run)))
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _livro("Robbins p. 10")], trechos={"LV": "10"}))
            self.assertTrue(any("< 3 páginas" in p for p in lista.problemas(run)))

    def test_pagina_do_livro_sem_item_so_com_repete_de_item_que_existe(self):
        # o caso da 81 (2 itens do Abbas): página com texto não some com motivo vago
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _livro("Robbins p. 10")], paginas_sem_conteudo={"LV": {"11": "detalhe, pouco relevante", "12": "repete L1"}}))
            probs = lista.problemas(run)
            self.assertTrue(any("LV p. 11" in p for p in probs), probs)
            self.assertFalse(any("LV p. 12" in p for p in probs))
            run = _run(d, _lista([_item("L1"), _livro("Robbins p. 10")], paginas_sem_conteudo={"LV": {"11": "repete L99", "12": "repete L1"}}))
            self.assertTrue(any("LV p. 11" in p for p in lista.problemas(run)))

    def test_lamina_com_texto_nao_e_sem_conteudo(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _livro()], laminas_sem_conteudo={"2": "capa"}),
                       slides={1: "VEGF", 2: "Angiogênese: brotamento a partir de vênulas, degradação da membrana basal, migração " * 2})
            self.assertTrue(any("lâmina 2" in p for p in lista.problemas(run)))
            run = _run(d, _lista([_item("L1"), _livro()], laminas_sem_conteudo={"2": "capa"}), slides={1: "VEGF", 2: "Aula 7"})
            self.assertEqual(lista.problemas(run), [])

    def test_item_que_e_lista_exige_elementos(self):
        with tempfile.TemporaryDirectory() as d:
            tri = _item("L1", saber="tríade da inflamação crônica: o que a define no tecido", tipo="T4")
            run = _run(d, _lista([tri, _livro()]))
            self.assertTrue(any("parece lista" in p for p in lista.problemas(run)))
            run = _run(d, _lista([tri | {"elementos": ["infiltrado linfomononuclear", "destruição tecidual", "fibrose"]}, _livro()]))
            self.assertEqual(lista.problemas(run), [])

    def test_ordem_logica_e_versao_3_obrigatorias(self):
        with tempfile.TemporaryDirectory() as d:
            lst = _lista([_item("L1"), _livro()], ordem_logica="curta")
            lst.pop("versao")
            probs = lista.problemas(_run(d, lst))
            self.assertTrue(any("versao': 3" in p for p in probs))
            self.assertTrue(any("ordem_logica" in p for p in probs))

    def test_congelar_gera_planejamento_md_e_gate3_confere_o_hash(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _livro()]))
            lista.congelar(run)
            md = (run / "PLANEJAMENTO.md").read_text()
            self.assertIn("## Ordem lógica do deck", md)
            self.assertIn("## Bibliografia", md)
            self.assertIn("LV1", md)
            self.assertIsNone(lista.planejamento_ok(run))
            (run / "PLANEJAMENTO.md").unlink()
            self.assertFalse(g.g3_lista(run)[1])


class BuscaV21Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.run_ = _run(self.tmp.name, _lista([_item("L1"), _livro()]))
        (self.run_ / "busca").mkdir()
        top = [{"acervo": "AnKing", "nid": 111, "sim": 0.8, "frente": "a"}, {"acervo": "AnKing", "nid": 222, "sim": 0.78, "frente": "b"},
               {"acervo": "AnKing", "nid": 333, "sim": 0.77, "frente": "c"}, {"acervo": "AnKing", "nid": 444, "sim": 0.7, "frente": "d"},
               {"acervo": "Histology", "nid": 555, "sim": 0.71, "frente": "e"}, {"acervo": "BlueLink", "nid": 666, "sim": 0.5, "frente": "f"},
               {"acervo": "NEBLI-vivo", "nid": 777, "sim": 0.9, "frente": "g"}]
        linhas = [{"chave": "L1", "consulta": "vegf", "top": top}, {"chave": "LV1", "consulta": "vegf livro", "top": []}]
        (self.run_ / "busca" / "semantica.jsonl").write_text("\n".join(json.dumps(x) for x in linhas) + "\n")
        v._META = {"111": {"frente": "VEGF binds VEGFR2 on endothelial cells to drive angiogenesis", "extra": ""},
                   "222": {"frente": "Bevacizumab treatment of patients with colorectal cancer", "extra": ""},
                   "333": {"frente": "Tuberous sclerosis presents with ash leaf spots", "extra": ""},
                   "444": {"frente": "Pheochromocytoma secretes catecholamines episodically", "extra": ""},
                   "555": {"frente": "Endothelial cells line capillaries", "extra": ""}}
        self.addCleanup(setattr, v, "_META", None)
        self.plan = {"entries": [{"key": "ak111", "src": "111", "origin": "AnKing", "itens": ["L1"],
                                  "fields": {"Text": "VEGF binds VEGFR2 on endothelial cells to drive {{c1::angiogenesis}}"}}]}

    def _dec(self, d):
        (self.run_ / "busca" / "decisoes.json").write_text(json.dumps({"decisoes": d}))
        return v.b2_decisoes(self.run_, self.plan)

    def test_b1_item_sem_consulta_propria_reprova(self):
        self.assertEqual(v.b1_busca_por_item(self.run_), [])
        lst = _lista([_item("L1"), _item("L2"), _livro()])
        (self.run_ / "lista.json").write_text(json.dumps(lst))
        self.assertTrue(v.b1_busca_por_item(self.run_))

    def test_b2_exige_top3_anking_e_externo_acima_do_limiar(self):
        # 27/11: top-5 AnKing (444 é o 4º e entra), todo externo ≥ 0,68; BlueLink abaixo; NEBLI-vivo é sh()
        self.assertEqual(set(v.exigidos(self.run_)), {"111", "222", "333", "444", "555"})
        self.assertTrue(any("sem decisão" in p for p in self._dec({"111": "entra"})))

    def test_b2_motivo_conferido_no_texto(self):
        ok = {"111": "entra", "222": "clinica", "333": "nao-relacionado", "444": "nao-relacionado", "555": "repete:ak111"}
        self.assertEqual(self._dec(ok), [])
        # “clinica” num card de mecanismo, “nao-relacionado” num card cujas palavras estão na aula, motivo livre: reprovam
        for ruim in ({"111": "clinica"}, {"555": "nao-relacionado"}, {"333": "fora: detalhe de sítio, epidemiologia"},
                     {"222": "repete:ak999"}, {"555": "repete:ak111", "111": "repete:ak111"}):
            with self.subTest(ruim=ruim):
                self.assertTrue(any("não sustenta" in p for p in self._dec(ok | ruim)))

    def test_b2_entra_fora_do_plano_e_repete_autoral_reprovam(self):
        self.assertTrue(self._dec({"111": "entra", "222": "entra", "333": "nao-relacionado", "555": "repete:ak111"}))
        self.plan["entries"].append({"key": "au1", "origin": "Autoral", "itens": ["L1"],
                                     "fields": {"Text": "Endothelial cells line capillaries {{c1::x}}"}})
        self.assertTrue(self._dec({"111": "entra", "222": "clinica", "333": "nao-relacionado", "444": "nao-relacionado", "555": "repete:au1"}))

    def test_b2_outra_aula_so_com_deck_que_existe(self):
        anki = lambda acao, **p: ["NEBLI::UC03::P2::Patologia::83 Imunologia dos tumores"]
        self.assertIsNone(v.conferir_motivo("333", "outra-aula: imunologia dos tumores", self.plan, self.run_, {}, anki))
        self.assertTrue(v.conferir_motivo("333", "outra-aula: cardiologia avançada", self.plan, self.run_, {}, anki))
        self.assertTrue(v.conferir_motivo("333", "outra-aula: imunologia dos tumores", self.plan, self.run_, {}, None))

    def test_b2_outra_aula_nao_vale_para_achado_forte_de_item_desta_aula(self):
        anki = lambda acao, **p: ["NEBLI::UC03::P2::Patologia::83 Imunologia dos tumores"]
        erro = v.conferir_motivo("111", "outra-aula: imunologia dos tumores", self.plan, self.run_, {}, anki)  # sim 0,80 no item L1
        self.assertIn("é desta aula", erro)

    def test_b2_externos_todos_acima_do_limiar_e_secao_inteira(self):
        top = [{"acervo": "Histology", "nid": 901, "sim": 0.75}, {"acervo": "Histology", "nid": 902, "sim": 0.70}]
        (self.run_ / "busca" / "semantica.jsonl").write_text(json.dumps({"chave": "L1", "consulta": "x", "top": top}) + "\n")
        (self.run_ / "busca" / "secoes").mkdir()
        (self.run_ / "busca" / "secoes" / "s.txt").write_text("# t\n903 - card sem HY\n904 1-HighYield card HY\n")
        (self.run_ / "busca" / "secoes.jsonl").write_text(json.dumps({"tag": "T", "arquivo": "busca/secoes/s.txt"}) + "\n")
        (self.run_ / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": ["T"]}))
        self.assertEqual(set(v.exigidos(self.run_)), {"901", "902", "903", "904"})

    def test_s1_secao_do_ranking_obrigatoria_na_varredura(self):
        self.assertTrue(v.s1_secoes_sugeridas(self.run_))  # sem o arquivo de sugeridas
        (self.run_ / "busca" / "secoes-sugeridas.json").write_text(json.dumps({"secoes": {"T": 3, "U": 1}}))
        (self.run_ / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": []}))
        self.assertTrue(any("fora da varredura" in p for p in v.s1_secoes_sugeridas(self.run_)))
        (self.run_ / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": ["T"]}))
        self.assertTrue(any("sem leitura" in p for p in v.s1_secoes_sugeridas(self.run_)))
        (self.run_ / "busca" / "secoes.jsonl").write_text(json.dumps({"tag": "T"}) + "\n")
        self.assertEqual(v.s1_secoes_sugeridas(self.run_), [])  # U tem só 1: não obriga

    def test_b2_clinica_em_portugues_do_osler(self):
        v._META = {"666": {"frente": "Câncer de Mama. São indicações de radioterapia adjuvante: cirurgia conservadora", "extra": ""},
                   "777": {"frente": "A melanina absorve a luz ultravioleta antes do núcleo", "extra": ""}}
        self.assertIsNone(v.conferir_motivo("666", "clinica", self.plan, self.run_, {}, None))   # conduta clínica em PT
        self.assertTrue(v.conferir_motivo("777", "clinica", self.plan, self.run_, {}, None))     # mecanismo em PT não é clínica
        v._META["888"] = {"frente": "", "extra": ""}                                               # nota indexada só com imagem
        self.assertIsNone(v.conferir_motivo("888", "nao-relacionado", self.plan, self.run_, {}, None))
        self.assertTrue(v.conferir_motivo("888", "clinica", self.plan, self.run_, {}, None))
        self.assertTrue(v.conferir_motivo("999", "nao-relacionado", self.plan, self.run_, {}, None))  # fora do índice continua reprovando


class PorqueOrganizadorExplicaTests(unittest.TestCase):
    def test_p1_autoral_de_mecanismo_aponta_o_trecho_causal_do_card(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _livro()]))
            texto = {"Text": "Without new vessels a neoplasm stops at about 2 mm: diffusion no longer feeds its centre, and the cells "
                             "die by {{c1::apoptosis}}", "Extra": "Making vessels is a condition to grow"}
            e = {"key": "au1", "origin": "Autoral", "itens": ["L1"], "fields": texto}
            self.assertTrue(v.p1_porque_no_card(run, {"entries": [e]}))                          # nada apontado
            e["porque_no_card"] = "o card explica o limite de difusão"                            # não está no card
            self.assertTrue(v.p1_porque_no_card(run, {"entries": [e]}))
            e["porque_no_card"] = "a neoplasm stops at about 2 mm"                                 # está, mas sem ligação causal
            self.assertTrue(v.p1_porque_no_card(run, {"entries": [e]}))
            e["porque_no_card"] = "stops at about 2 mm: diffusion no longer feeds its centre"   # o porquê, literal
            self.assertEqual(v.p1_porque_no_card(run, {"entries": [e]}), [])
            # o caso real da AN14: frente em PT, porquê no verso em inglês — passa apontando o trecho
            e2 = {"key": "au2", "origin": "Autoral", "itens": ["L1"], "porque_no_card": "o antro perde o estímulo motor vagal e o piloro não se abre bem, por isso",
                  "fields": {"Text": "Depois de uma vagotomia troncular, o antro perde o estímulo motor vagal e o piloro não se abre bem, "
                                     "por isso se associa uma {{c1::piloroplastia}}"}}
            self.assertEqual(v.p1_porque_no_card(run, {"entries": [e2]}), [])

    def test_o1_lista_sem_organizador_completo_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            tri = _item("L1", elementos=["infiltrado linfomononuclear", "destruição tecidual", "fibrose"])
            run = _run(d, _lista([tri, _livro()]))
            parcial = {"entries": [{"key": "au1", "origin": "Autoral", "itens": ["L1"],
                                    "fields": {"Text": "Na inflamação crônica há {{c1::infiltrado linfomononuclear}}"}}]}
            self.assertTrue(v.o1_organizadores(run, parcial))
            org = {"entries": [{"key": "au1", "origin": "Autoral", "itens": ["L1"],
                                "fields": {"Text": "Tríade: {{c1::infiltrado linfomononuclear}}, {{c2::destruição tecidual}} e {{c3::fibrose}}"}}]}
            self.assertEqual(v.o1_organizadores(run, org), [])

    def test_r1_explica_sem_trecho_literal_do_card_reprova(self):
        with tempfile.TemporaryDirectory() as d:
            run = _run(d, _lista([_item("L1"), _livro()]))
            plan = {"entries": [{"key": "au1", "origin": "Autoral", "itens": ["L1"],
                                 "fields": {"Text": "O VEGF liga o receptor endotelial e as células {{c1::migram}} para formar o broto."}}]}
            rev = {"cards": [{"key": "au1", "profundidade": "explica", "evidencia_porque": "explica bem o mecanismo"}]}
            (run / "revisao.json").write_text(json.dumps(rev))
            self.assertTrue(v.r1_explica_provado(run, plan))
            rev["cards"][0]["evidencia_porque"] = "liga o receptor endotelial e as células migram"
            (run / "revisao.json").write_text(json.dumps(rev))
            self.assertEqual(v.r1_explica_provado(run, plan), [])

    def test_corrida_antiga_nao_reabre(self):
        with tempfile.TemporaryDirectory() as d:
            lst = _lista([_item("L1")]); lst["versao"] = 2
            run = _run(d, lst)
            (run / "etapas").mkdir()
            (run / "etapas" / "lista-congelada.meta.json").write_text(json.dumps({"sha256": "x", "em": lista.CORTE_V3 - 10}))
            self.assertFalse(v.aplica(run))
            self.assertEqual(v.montagem(run, {"entries": []}), [])


class NegritoV21Tests(unittest.TestCase):
    """26/11: o lint obrigava o negrito que Davi corrigia; vale o padrão aprovado em 25/11."""

    def test_padrao_aprovado_passa_e_antigo_reprova(self):
        from nebli.lint_cards import check_v21_destaques
        antes = "Parietal cell secretion is stimulated by {{c1::parasympathetic}} innervation"
        depois = "<u>Parietal cell</u> secretion is stimulated by {{c1::<b>parasympathetic</b>}} innervation"
        self.assertEqual(check_v21_destaques(depois), [])
        self.assertTrue(check_v21_destaques(antes))
        self.assertTrue(check_v21_destaques("Parietal cell secretion is stimulated by {{c1::<b>parasympathetic</b>}} innervation"))

    def test_from_plan_v21_nao_cobra_mais_as_regras_antigas(self):
        from nebli import lint_cards
        with tempfile.TemporaryDirectory() as d:
            e = {"key": "au1", "origin": "Autoral", "motivo": "R-detalhe: lâmina 3", "fields": {"Text": "<u>Parietal cell</u> secretion is stimulated by {{c1::<b>parasympathetic</b>}} innervation", "Extra": "Vagal ACh acts on M3"}}
            p = Path(d) / "plan.json"
            p.write_text(json.dumps({"pipeline_versao": 21, "entries": [e]}))
            msgs = [m for _, _, _, issues in lint_cards.from_plan(p) for _, m in issues]
            self.assertFalse(any("negrito manual dentro do cloze" in m or "sem negrito de contexto" in m for m in msgs), msgs)


if __name__ == "__main__":
    unittest.main()


class ProporcaoAutoralTests(unittest.TestCase):
    """F-20261127-CLAUDE-01: a 85 saiu com 56 autorais em 75 cards; o deck-modelo 70 tem 49%."""

    def _plan(self, aut, ak, sh=0):
        es = [{"key": f"au{i}", "origin": "Autoral", "cards": [{"ord": 0}]} for i in range(aut)]
        es += [{"key": f"ak{i}", "origin": "AnKing", "cards": [{"ord": 0}]} for i in range(ak)]
        return {"entries": es, "compartilhados": {str(i): {"n_cards": 1} for i in range(sh)}}

    def test_deck_85_reprova(self):
        self.assertTrue(v.a1_proporcao_autoral(None, self._plan(56, 19)))

    def test_modelo_70_passa(self):
        self.assertEqual(v.a1_proporcao_autoral(None, self._plan(37, 38)), [])

    def test_associadas_contam(self):
        self.assertEqual(v.a1_proporcao_autoral(None, self._plan(40, 10, sh=35)), [])


class AssociadaNoDeckTests(unittest.TestCase):
    """F-20261127-CLAUDE-01: “sempre puxar pra si quando fizer novo deck”."""

    def _A(self, notas, cards):
        def A(acao, **p):
            if acao == "notesInfo":
                return [notas[n] for n in p["notes"]]
            if acao == "cardsInfo":
                return [cards[c] for c in p["cards"]]
            raise AssertionError(acao)
        return A

    def test_fora_do_deck_e_suspensa(self):
        from nebli.puxar_suspensos import fora_do_deck
        plan = {"deck": "NEBLI::Primeiro ano::Segundo semestre::UC03::P4::BM::85 X", "lesson_id": "aula85",
                "compartilhados": {"1": {}, "2": {}, "3": {}, "4": {}}}
        D = plan["deck"]
        notas = {1: {"noteId": 1, "tags": [], "cards": [11]}, 2: {"noteId": 2, "tags": [], "cards": [21]},
                 3: {"noteId": 3, "tags": [], "cards": [31]}, 4: {"noteId": 4, "tags": ["NEBLI::reavaliar::aula85"], "cards": [41]}}
        cards = {11: {"deckName": "NEBLI::Primeiro ano::Primeiro semestre::UC02::12 DNA", "queue": -1},
                 21: {"deckName": D, "queue": -1}, 31: {"deckName": D, "queue": 0}, 41: {"deckName": D, "queue": -1}}
        fora, susp = fora_do_deck(self._A(notas, cards), plan)
        self.assertEqual((fora, susp), ([1], [2]))

    def test_puxar_move_e_dessuspende(self):
        from nebli.puxar_suspensos import puxar_para_aula
        chamadas = []
        def A(acao, **p):
            chamadas.append(acao)
            return [] if acao == "findCards" else None
        nota = {"noteId": 1, "tags": ["NEBLI::uc02-12"], "cards": [11, 12]}
        cs = [{"cardId": 11, "deckName": "NEBLI::Primeiro ano::Primeiro semestre::UC02::12 DNA", "queue": -1},
              {"cardId": 12, "deckName": "NEBLI::Primeiro ano::Primeiro semestre::UC02::12 DNA", "queue": -1}]
        feitos = puxar_para_aula(A, nota, cs, "NEBLI::Primeiro ano::Segundo semestre::UC03::P4::BM::85 X", "aula85", lambda **k: None)
        self.assertEqual(feitos, [11, 12])
        self.assertIn("changeDeck", chamadas)
        self.assertIn("unsuspend", chamadas)
        self.assertNotIn("addTags", chamadas)  # suspensão por fase (deck antigo todo suspenso) não é de Davi

    def test_retirada_nao_puxa(self):
        from nebli.puxar_suspensos import puxar_para_aula
        nota = {"noteId": 1, "tags": ["NEBLI::retirado::x"], "cards": [11]}
        self.assertEqual(puxar_para_aula(lambda *a, **k: None, nota, [{"cardId": 11, "deckName": "A", "queue": -1}], "B", "x", lambda **k: None), [])


class ClinicaLabTests(unittest.TestCase):
    """27/11 (UC03 63): card de tabela de valores de referencia e clinico; card de mecanismo continua reprovando 'clinica'."""

    def test_valor_de_referencia_e_clinica(self):
        self.assertIsNotNone(v.CLINICA_LAB.search("Proteins, serum: Albumin"))
        self.assertIsNotNone(v.CLINICA_LAB.search("Glucose, serum (2-hr postprandial)"))
        self.assertIsNotNone(v.CLINICA_LAB.search("Creatinine clearance, urine"))

    def test_mecanismo_nao_e_clinica(self):
        self.assertIsNone(v.CLINICA_LAB.search("Type I interferons downregulate protein synthesis"))
        self.assertIsNone(v.CLINICA_LAB.search("Dectin-1 recognises beta-glucan of the fungal wall"))


class ClinicaFarmacoTests(unittest.TestCase):
    """29/11 (UC03 63): card de fármaco ou de conduta é clínico mesmo sem as palavras de clínica (o nome do remédio é que diz)."""

    def test_farmaco_e_conduta_sao_clinica(self):
        for texto in ("Rituximab may reactivate hepatitis B", "Qual o objetivo da TARV: carga viral indetectavel",
                      "Corticosteroid use predisposes to candidiasis", "Pneumococcal vaccine in risk groups",
                      "Interferon beta protects the blood brain barrier", "Etanercept, a decoy receptor"):
            self.assertTrue(v.CLINICA_FARMACO.search(texto), texto)

    def test_mecanismo_nao_e_clinica(self):
        for texto in ("Dectin-1 reads beta-glucan on the fungal wall", "PKR phosphorylates eIF-2 and stops translation",
                      "The inflammasome kills the cell that assembled it", "Mincle reads mannose-rich sugar"):
            self.assertFalse(v.CLINICA_FARMACO.search(texto), texto)
