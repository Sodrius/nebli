import unittest

from nebli.rodada_comentarios import fala_pendente


class FalaTests(unittest.TestCase):
    def test_pendente_depois_do_ultimo_marcador(self):
        self.assertEqual(fala_pendente("imagem ruim CORRIGIDO, 24, 10, 26. cloze grande"), "cloze grande")
        self.assertEqual(fala_pendente("imagem ruim CORRIGIDO, 24, 10, 26."), "")
        self.assertEqual(fala_pendente("melhorei VISTO, 01, 11, 26."), "")
        self.assertEqual(fala_pendente("bom card"), "bom card")
        self.assertEqual(fala_pendente("faltou organizador CORRIGIDO 22/10/26 (Claude): organizador criado (ce-camadas)"), "")


class DeckOrigemMovidoTests(unittest.TestCase):
    def test_recupera_deck_eliminado_sem_reduzir_revisao_a_amostra(self):
        from nebli.rodada_comentarios import decks_destaques
        itens = [{"destaques": [{"did": 1, "cid": 10}]}]
        def A(acao, **kw):
            if acao == 'deckNamesAndIds': return {'novo': 2}
            if acao == 'getDecks': return {'novo': [10]}
            if acao == 'findCards':
                self.assertEqual(kw['query'], 'did:2')
                return [10, 11, 12]
            raise AssertionError(acao)
        d = decks_destaques(A, itens)['1']
        self.assertEqual(d['did_atual'], 2)
        self.assertEqual(d['cards'], [10, 11, 12])

    def test_destinos_divergentes_ou_card_ausente_nao_encerram_origem(self):
        from nebli.rodada_comentarios import decks_destaques
        itens = [{"destaques": [{"did": 1, "cid": 10}, {"did": 1, "cid": 11}]}]
        for destinos in ({'a': [10], 'b': [11]}, {'a': [10]}, {}):
            def A(acao, **kw):
                return {'a': 2, 'b': 3} if acao == 'deckNamesAndIds' else destinos
            self.assertIsNone(decks_destaques(A, itens)['1']['nome'])


class V19Tests(unittest.TestCase):
    """F-20261112-CLAUDE-03: card reescrito na rodada é filho de Modelo elogiado; MODELOS-AUTORAL lido nesta rodada."""

    def _rodada(self, tmp, item, lido=True):
        import json
        from nebli import rodada_comentarios as rc
        r = {"modelos_sha256": rc._sha(rc.MODELOS), "itens": [item], "sync": True}
        (tmp / "RODADA.json").write_text(json.dumps(r))
        if lido:
            d = {"leitura_sha256": {"flashcards/projeto/MODELOS-AUTORAL.md": rc._sha(rc.MODELOS)},
                 "leitura_aprendizados": {"flashcards/projeto/MODELOS-AUTORAL.md": ["x" * 60, "y" * 60]}}
            (tmp / "exemplares-lidos.json").write_text(json.dumps(d))
        A = lambda acao, **kw: []
        return dict((nome.split(":")[0] + ("|v19" if "v19" in nome else ""), ok) for nome, ok in rc.verificar(tmp, A))

    def test_reescrito_sem_modelo_reprova_e_com_modelo_passa(self):
        import tempfile
        from pathlib import Path
        from nebli.gates import modelos_por_tipo
        tipo, nids = next((t, n) for t, n in modelos_por_tipo().items() if n)
        base = {"nid": 1, "corrigido": True, "reescrito": True, "modelo": {"tipo": tipo, "nid": "0"}, "tab": "pendente: Anki aberto"}
        with tempfile.TemporaryDirectory() as d:
            res = self._rodada(Path(d), base)
            self.assertFalse(next(ok for k, ok in res.items() if k.startswith("[duro] passo 6 (v19)")))
            base["modelo"]["nid"] = sorted(nids)[0]
            res = self._rodada(Path(d), base)
            self.assertTrue(next(ok for k, ok in res.items() if k.startswith("[duro] passo 6 (v19)")))
            res = self._rodada(Path(d), dict(base, reescrito=None))
            self.assertFalse(next(ok for k, ok in res.items() if k.startswith("[duro] passo 6 (v19)")))

    def test_leitura_obrigatoria(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            res = self._rodada(Path(d), {"nid": 1, "corrigido": True, "reescrito": False}, lido=False)
            self.assertFalse(next(ok for k, ok in res.items() if k.startswith("[duro] leitura v19")))


if __name__ == "__main__":
    unittest.main()


class FamiliasTests(unittest.TestCase):
    """26/11: diagnóstico escrito uma vez por família e copiado aos itens; caso particular do item é preservado."""

    def test_espalha_sem_sobrescrever(self):
        import json, tempfile
        from pathlib import Path
        from nebli.rodada_comentarios import familias
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "RODADA.json").write_text(json.dumps({"itens": [{"nid": 1}, {"nid": 2, "causa": "própria"}, {"nid": 3}]}))
            (p / "familias.json").write_text(json.dumps({"negrito": {"nids": [1, 2], "causa": "c" * 50,
                                                                     "modelo": {"tipo": "T4", "nid": "1793784423639"}}}))
            n, sem = familias(p)
            r = {i["nid"]: i for i in json.loads((p / "RODADA.json").read_text())["itens"]}
            self.assertEqual(r[1]["causa"], "c" * 50)
            self.assertEqual(r[2]["causa"], "própria")
            self.assertEqual(r[2]["modelo"]["nid"], "1793784423639")
            self.assertEqual(sem, [3])
            self.assertEqual(n, 3)


class FamiliasVaziasTests(unittest.TestCase):
    def test_dict_em_branco_conta_como_vazio(self):
        from nebli.rodada_comentarios import _vazio
        self.assertTrue(_vazio({"busca": "", "nids": []}))
        self.assertFalse(_vazio({"busca": "x", "nids": []}))


class ImagemPerdidaTests(unittest.TestCase):
    """27/11: verso reescrito do zero levou embora a figura em 4 cards; 29/11: pedido de imagem retirado por Davi."""

    def test_figura_que_some_sem_troca_reprova(self):
        from nebli.revisao_feedback import imagens_perdidas
        antes = {'Text': 'x', 'Extra': 'old line<br><img src="pt81-infiltrado.png">'}
        depois = {'Text': 'x', 'Extra': 'new line'}
        self.assertTrue(imagens_perdidas(antes, depois, {}))
        self.assertEqual(imagens_perdidas(antes, depois, {'imagem': {'troca': True}}), [])

    def test_pedido_de_imagem_retirado_por_davi_passa(self):
        from nebli.revisao_feedback import comandos_cumpridos
        ev = {'imagem': {'motivo': 'Davi pediu para retirar os pedidos sem figura encontrada', 'retirado_por_davi': True}}
        self.assertEqual(comandos_cumpridos({'Text': 'a'}, {'Text': 'a'}, ['imagem'], ev), [])

class InspecaoImagemPendenteTests(unittest.TestCase):
    def test_figura_trocada_com_inspecao_pendente_nao_encerra_comando(self):
        from nebli.revisao_feedback import comandos_cumpridos
        antes = {'Extra': '<img src="antiga.jpg">'}
        depois = {'Extra': '<img src="nova.jpg">'}
        ev = {'imagem': {'motivo': 'Painel novo escolhido pelo alvo anatômico da lacuna.',
                         'inspecao': 'PENDENTE: abrir prancha final a390px'}}
        self.assertIn('imagem: inspeção visual explicitamente pendente',
                      comandos_cumpridos(antes, depois, ['imagem'], ev))

    def test_figura_trocada_com_painel_inspecionado_pode_encerrar(self):
        from nebli.revisao_feedback import comandos_cumpridos
        antes = {'Extra': '<img src="antiga.jpg">'}
        depois = {'Extra': '<img src="nova.jpg">'}
        ev = {'imagem': {'motivo': 'Painel novo escolhido pelo alvo anatômico da lacuna.',
                         'inspecao': 'Painel final aberto a390px; alvo e rótulo conferidos.'}}
        self.assertEqual(comandos_cumpridos(antes, depois, ['imagem'], ev), [])
