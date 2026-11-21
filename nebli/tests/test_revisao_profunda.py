import copy
import unittest

from nebli import revisao_profunda as rp


def plano(textos):
    return rp.rehash({"entries": [{"key": k, "fields": {"Text": t, "Extra": ""}, "cards": [{"n": 1}]} for k, t in textos.items()]})


class Mescla(unittest.TestCase):
    def test_vivo_corrigido_nao_volta_quando_a_revisao_nao_mexeu(self):
        antes = plano({"a": "velho", "b": "b0"})
        depois = plano({"a": "velho", "b": "b0"})
        vivo = {"a": {"fields": {"Text": "corrigido no vivo", "Extra": ""}}, "b": {"fields": {"Text": "b0", "Extra": ""}}}
        p, reg = rp.mesclar3(antes, depois, vivo)
        self.assertEqual(p["entries"][0]["fields"]["Text"], "corrigido no vivo")
        self.assertEqual(reg["do_vivo"], ["a.Text"])
        self.assertNotEqual(p["selection_hash"], antes["selection_hash"])

    def test_edicao_da_revisao_vale(self):
        antes = plano({"a": "velho"})
        depois = plano({"a": "novo pela revisão"})
        p, reg = rp.mesclar3(antes, depois, {"a": {"fields": {"Text": "velho", "Extra": ""}}})
        self.assertEqual(p["entries"][0]["fields"]["Text"], "novo pela revisão")
        self.assertEqual(reg["editados"], ["a.Text"])

    def test_conflito_quando_os_dois_mudaram(self):
        antes = plano({"a": "velho"})
        depois = plano({"a": "revisão"})
        _, reg = rp.mesclar3(antes, depois, {"a": {"fields": {"Text": "vivo", "Extra": ""}}})
        self.assertEqual(reg["conflitos"], ["a.Text"])

    def test_nota_nova(self):
        _, reg = rp.mesclar3(plano({}), plano({"n": "x"}), {})
        self.assertEqual(reg["novos"], ["n"])

    def test_hash_igual_ao_do_build(self):
        p = plano({"a": "x"})
        q = copy.deepcopy(p)
        self.assertEqual(rp.rehash(q)["selection_hash"], p["selection_hash"])


class Externas(unittest.TestCase):
    def test_edicao_alheia_e_detectada(self):
        import tempfile, json
        from pathlib import Path
        d = Path(tempfile.mkdtemp()); (d / rp.PASTA).mkdir()
        foto = {"notas": {"a": {"fields": {"Text": "v0"}}, "b": {"fields": {"Text": "b0"}}}}
        (d / rp.PASTA / "vivo.json").write_text(json.dumps(foto))
        (d / rp.PASTA / "plan-mesclado.json").write_text(json.dumps({"entries": [{"key": "a", "fields": {"Text": "minha"}}, {"key": "b", "fields": {"Text": "b0"}}]}))
        atual = {"notas": {"a": {"fields": {"Text": "minha"}}, "b": {"fields": {"Text": "comentario de Davi"}}}}
        orig = rp.vivo
        rp.vivo = lambda run, call: atual
        try:
            self.assertEqual(rp.externas(d, call=object()), ["b.Text"])
        finally:
            rp.vivo = orig


class Manifesto(unittest.TestCase):
    def test_trecho_descarte_e_prova(self):
        fontes = {"arquivos": [
            {"id": "F1", "estado": "lido", "categoria": "aula", "paginas": 3, "texto": "a.txt"},
            {"id": "F2", "estado": "lido", "categoria": "material", "paginas": 400, "texto": "b.txt"},
            {"id": "F3", "estado": "descartado", "categoria": "prova", "motivo": "outra aula"}]}
        lista = {"trechos": {"F1": "2", "F2": "10-11"}, "itens": [{"id": "P1", "fonte": "prova", "ref": "2019 q3"}, {"id": "L1", "fonte": "lamina"}]}
        m = rp.manifesto(fontes, lista)
        self.assertEqual([u["id"] for u in m["unidades"]], ["F1 p.1", "F1 p.2", "F1 p.3", "F2 p.10", "F2 p.11"])
        self.assertEqual([d["arquivo"] for d in m["descartes"]], ["F3"])
        self.assertEqual([p["id"] for p in m["provas"]], ["P1"])


BULLET = "- Lacuna que a expansão entre parênteses entrega a resposta: tirar a expansão da frente e deixá-la no verso, porque o nome do gene sai dela (lacuna; pax4)"


class Aprendizado(unittest.TestCase):
    def test_sem_secao_reprova(self):
        self.assertTrue(rp.problemas_aprendizado("# x\n", "deck-a"))

    def test_bullets_curtos_reprovam(self):
        self.assertTrue(rp.problemas_aprendizado("## 20/11 — deck-a\n- curto (lacuna; k)\n", "deck-a"))

    def test_tres_licoes_com_evidencia_passam(self):
        txt = "## 20/11/2026 — deck-a\n" + "\n".join([BULLET] * 3) + "\n## outra — deck-b\n"
        self.assertEqual(rp.problemas_aprendizado(txt, "deck-a"), [])

    def test_secao_de_outro_deck_nao_conta(self):
        txt = "## 20/11 — deck-b\n" + "\n".join([BULLET] * 3)
        self.assertTrue(rp.problemas_aprendizado(txt, "deck-a"))


MAN = {"unidades": [{"id": "F1 p.1"}, {"id": "F1 p.2"}], "provas": [{"id": "P1"}], "descartes": [{"arquivo": "F3"}]}
EST = {"aprendizado_sha": "abc"}


def auditoria(**over):
    a = {"revisor": {"execucao": "x"}, "aprendizado_lido_sha": "abc",
         "unidades": [{"id": "F1 p.1", "relacoes": [{"relacao": "r", "estado": "recuperavel", "cards": ["k"]}]},
                      {"id": "F1 p.2", "estado": "sem_conteudo", "motivo": "capa da seção"}],
         "provas": [{"id": "P1", "estado": "reconstruivel", "resposta_pelos_cards": "a resposta inteira pelos cards k e j"}],
         "descartes": [{"arquivo": "F3", "confere": True}],
         "anking": {"secoes": ["s"], "candidatos": [{"nid": 1, "decisao": "entra: item L3"}]}}
    a.update(over)
    return a


class Auditoria(unittest.TestCase):
    def test_completa_passa(self):
        self.assertEqual(rp.problemas_auditoria(auditoria(), MAN, EST), [])

    def test_pagina_pulada_reprova(self):
        a = auditoria(unidades=auditoria()["unidades"][:1])
        self.assertTrue(any("sem parecer" in p for p in rp.problemas_auditoria(a, MAN, EST)))

    def test_raso_sem_decisao_reprova(self):
        a = auditoria(unidades=[{"id": "F1 p.1", "relacoes": [{"relacao": "r", "estado": "so_verso"}]},
                                {"id": "F1 p.2", "estado": "sem_conteudo", "motivo": "capa da seção"}])
        self.assertTrue(any("sem decisão" in p for p in rp.problemas_auditoria(a, MAN, EST)))

    def test_recuperavel_sem_card_reprova(self):
        a = auditoria(unidades=[{"id": "F1 p.1", "relacoes": [{"relacao": "r", "estado": "recuperavel"}]},
                                {"id": "F1 p.2", "estado": "sem_conteudo", "motivo": "capa da seção"}])
        self.assertTrue(rp.problemas_auditoria(a, MAN, EST))

    def test_prova_nao_reconstruivel_sem_decisao_reprova(self):
        a = auditoria(provas=[{"id": "P1", "estado": "nao", "resposta_pelos_cards": "os cards não dão a rota inteira"}])
        self.assertTrue(rp.problemas_auditoria(a, MAN, EST))

    def test_sem_ler_aprendizado_reprova(self):
        self.assertTrue(rp.problemas_auditoria(auditoria(aprendizado_lido_sha="outro"), MAN, EST))

    def test_descarte_nao_reconferido_reprova(self):
        self.assertTrue(rp.problemas_auditoria(auditoria(descartes=[]), MAN, EST))


class LivroNaCache(unittest.TestCase):
    def test_descarte_com_texto_na_cache_exige_leitura(self):
        man = dict(MAN, descartes=[{"arquivo": "F3", "texto_na_cache": ".cache/fontes/UC01/x-Marzzoco.txt"}])
        self.assertTrue(any("cache" in p for p in rp.problemas_auditoria(auditoria(), man, EST)))
        a = auditoria(descartes=[{"arquivo": "F3", "confere": True, "lido_na_cache": True}])
        self.assertEqual(rp.problemas_auditoria(a, man, EST), [])


class Qualidade(unittest.TestCase):
    VIVO = {"notas": {"io1": {"modelo": "Image Occlusion", "fields": {"Image": '<img src="a.png">'}},
                      "au": {"modelo": "Cloze", "fields": {"Text": "x {{c1::y}}", "Extra": ""}}}}
    PLAN = {"entries": [{"key": "io1", "origin": "Kenhub"}, {"key": "au", "origin": "Autoral"}]}
    DECK = {"fio": "f", "duplicados": "d", "organizadores": "o", "peso_principio_exemplo": "p", "imagens": "i"}

    def q(self, io_vista=True, prof="explica"):
        ok = {"veredito": "ok", "evidencia": "e"}
        return {"revisor": {"execucao": "x"}, "aprendizado_lido_sha": "abc", "deck": self.DECK,
                "cards": {"io1": {"dimensoes": {"io": dict(ok, vista=io_vista), "imagem": {"vista": io_vista}}},
                          "au": {"profundidade": prof, "dimensoes": {d: ok for d in rp.DIM_TEXTO}}}}

    def test_completa_passa(self):
        self.assertEqual(rp.problemas_qualidade(self.q(), self.VIVO, self.PLAN, EST), [])

    def test_io_sem_previa_reprova(self):
        self.assertTrue(rp.problemas_qualidade(self.q(io_vista=False), self.VIVO, self.PLAN, EST))

    def test_autoral_sem_profundidade_reprova(self):
        self.assertTrue(rp.problemas_qualidade(self.q(prof=None), self.VIVO, self.PLAN, EST))


class Achados(unittest.TestCase):
    def test_sem_decisao_reprova(self):
        a = {"achados": [{"dimensao": "lacuna", "localizador": "k", "evidencia": "e", "proposta": "p"}]}
        self.assertTrue(rp.problemas_achados(a))

    def test_rejeitado_com_motivo_passa(self):
        a = {"achados": [{"dimensao": "lacuna", "localizador": "k", "evidencia": "e", "proposta": "p",
                          "decisao": "rejeitado", "motivo_decisao": "a pista já discrimina pelo critério do slide 12"}]}
        self.assertEqual(rp.problemas_achados(a), [])


if __name__ == "__main__":
    unittest.main()
