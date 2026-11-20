import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from nebli import varredura_lateral as V

AULA = ['NEBLI', 'Primeiro ano', 'Segundo semestre', 'UC03', 'P3', 'Imunologia', '49 Ativação B']
CAM = {
    1: AULA,  # comentado
    2: AULA,  # mesma aula
    3: AULA[:-1] + ['45 Ativação T'],  # mesma matéria
    4: AULA[:5] + ['Microbiologia', '30 Vírus'],  # mesma prova
    5: AULA[:4] + ['P4', 'Patologia', '70 Neoplasia'],  # mesma UC
    6: ['NEBLI', 'Primeiro ano', 'Primeiro semestre', 'UC01', 'P1', 'Bioquímica', '04 pH'],  # resto
}


class VarreduraTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.reg = Path(self.tmp.name) / 'reg.json'
        self.p = mock.patch.object(V, 'REGISTRO', self.reg)
        self.p.start()
        self.pasta = Path(self.tmp.name) / 'comentarios-teste'
        self.pasta.mkdir()
        rodada = {'itens': [{'nid': 1, 'criterio_lateral': {'texto': 'lacuna se acerta pela raiz de outra palavra da frente',
                                                            'dimensao': 'lacuna'}, 'similares': {'corrigidos': [2]}}]}
        (self.pasta / 'RODADA.json').write_text(json.dumps(rodada))
        self.rodada = rodada

    def tearDown(self):
        self.p.stop()
        self.tmp.cleanup()

    def fila(self, **kw):
        with mock.patch.object(V, 'notas_nebli', return_value=CAM):
            return V.montar_fila(self.pasta, **kw)

    def test_ordem_por_proximidade(self):
        s = self.fila(lote=10)
        self.assertEqual([f['nid'] for f in s['lote']], [2, 3, 4, 5, 6])
        self.assertEqual([f['faixa'] for f in s['lote']], [0, 1, 2, 3, 4])
        self.assertEqual(s['obrigatorios'], [2, 3, 4, 5, 6])  # tudo cabe no lote mínimo
        self.assertEqual(len(s['criterios']), 1)

    def test_tres_verificacoes_e_pronto(self):
        for k in range(3):
            self.fila()
            dec = {'2': {'decisao': 'bom', 'evidencia': ''}}
            (self.pasta / 'varredura-decisoes.json').write_text(json.dumps(dec))
            pasta_k = self.pasta.parent / f'comentarios-teste{k}'
            if k:
                pasta_k.mkdir()
                for f in ('RODADA.json', 'varredura-decisoes.json'):
                    (pasta_k / f).write_text((self.pasta / f).read_text())
            V.registrar(pasta_k if k else self.pasta)
        reg = V.carregar()
        self.assertEqual(reg['notas']['2']['passadas'], 3)
        self.assertTrue(reg['notas']['2']['pronto'])
        s = self.fila(lote=10)
        self.assertNotIn(2, [f['nid'] for f in s['lote']])  # pronta sai da fila

    def test_mesma_rodada_conta_uma_vez(self):
        self.fila()
        (self.pasta / 'varredura-decisoes.json').write_text(json.dumps({'2': {'decisao': 'incerto', 'evidencia': ''}}))
        V.registrar(self.pasta)
        V.registrar(self.pasta)
        self.assertEqual(V.carregar()['notas']['2']['passadas'], 1)

    def test_trava(self):
        self.fila()
        self.assertTrue(V.problemas(self.pasta, self.rodada))  # sem registro
        crit = V.carregar()['criterios'][0]['id']
        dec = {'2': {'decisao': 'defeito', 'evidencia': 'oligo na frente entrega few', 'criterios': [crit]},
               '4': {'decisao': 'defeito', 'evidencia': 'mesma raiz na pista da linha', 'criterios': [crit]},
               '3': {'decisao': 'bom', 'evidencia': ''}, '5': {'decisao': 'bom', 'evidencia': ''},
               '6': {'decisao': 'bom', 'evidencia': ''}}
        (self.pasta / 'varredura-decisoes.json').write_text(json.dumps(dec))
        V.registrar(self.pasta)
        self.assertTrue(any('4' in p for p in V.problemas(self.pasta, self.rodada)))  # 4 sem correção
        self.rodada['varredura_pendentes'] = {'4': 'precisa de figura nova'}
        self.assertEqual(V.problemas(self.pasta, self.rodada), [])

    def test_rodizio_entre_aulas(self):
        cam = {1: AULA, 7: AULA[:-1] + ['50 Outra'], 2: AULA, 8: AULA, 9: AULA[:-1] + ['50 Outra'], 10: AULA[:-1] + ['50 Outra']}
        rodada = {'itens': [{'nid': 1}, {'nid': 7}]}
        fila = V.ordenar(V.carregar(), cam, [cam[1], cam[7]], excluir=[1, 7])
        decks = [f['deck'][-8:] for f in fila]
        self.assertNotEqual(decks[0], decks[1])  # alterna entre as duas aulas

    def test_defeito_sem_criterio_recusado(self):
        self.fila()
        (self.pasta / 'varredura-decisoes.json').write_text(json.dumps({'2': {'decisao': 'defeito', 'evidencia': 'x'}}))
        self.assertTrue(V.registrar(self.pasta)['erros'])

    def test_continuar_usa_fila_guardada(self):
        self.fila()
        with mock.patch.object(V, 'notas_nebli', return_value=CAM):
            s = V.montar_fila(None, continuar=True, lote=2)
        self.assertEqual([f['nid'] for f in s['lote']][:2], [2, 3])  # mesma ordem guardada; o lote mínimo vale também na retomada


if __name__ == '__main__':
    unittest.main()
