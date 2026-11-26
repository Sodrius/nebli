import unittest
from nebli.revisao_feedback import conferir, comandos_cumpridos, hash_campos


class RevisaoFeedback(unittest.TestCase):
    def test_gate11_exige_parecer_do_texto_final_em_lista_nova(self):
        import json,tempfile
        from pathlib import Path
        from nebli.gates_v20 import g11_revisao
        campos={'Text':'<b>IL-12</b> activates NK cells to release {{c1::IFN-γ}}','Extra':''}
        parecer={'sha256':hash_campos(campos),'lacunas':[dict(resposta='IFN-γ',pista='IL-12',alternativa='IL-2',porque_nao='IL-2 favorece expansão de clones T; o produto efetor de NK induzido por IL-12 é IFN-γ.')],'destaques':{'Text':[dict(trecho='IL-12',funcao='Destaca o estímulo que define a citocina efetora a recuperar.')],'Extra':[]},'clareza':'A célula NK e seu estímulo estão visíveis; a lacuna recupera a citocina efetora produzida, sem depender do deck.'}
        with tempfile.TemporaryDirectory() as d:
            run=Path(d);(run/'lista.json').write_text(json.dumps({'revisao_feedback':1}))
            plan={'selection_hash':'h','entries':[{'key':'au','origin':'Autoral','fields':campos}]}
            rev={'plan_hash_final':'h','revisor':{'identidade':'revisor','execucao':'teste'},'cards':[{'key':'au','veredito':'ok','profundidade':'explica','evidencia_porque':'IL-12 activates NK cells to release IFN-γ'}]}  # v21: “explica” com trecho literal
            def gravar(): (run/'revisao.json').write_text(json.dumps(rev))
            gravar();self.assertFalse(g11_revisao(run,plan)[1])
            rev['cards'][0]['revisao_feedback']=parecer
            gravar();self.assertTrue(g11_revisao(run,plan)[1])
            campos['Extra']='Verso editado depois do parecer'
            self.assertFalse(g11_revisao(run,plan)[1])

    def test_excesso_na_primeira_linha_e_em_blocos(self):
        from nebli.qualidade_comentarios import excesso_negrito
        self.assertTrue(excesso_negrito('<b>Water follows epithelial secretion</b>: {{c1::secretory}}'))
        self.assertTrue(excesso_negrito('<div><b>Water follows epithelial secretion</b>: {{c1::secretory}}</div>'))
        self.assertFalse(excesso_negrito('<b>Rotavirus diarrhea mechanisms</b><br>Water follows <b>electrolytes</b>: {{c1::secretory}}'))

    def test_excesso_respeita_irmaos_visiveis(self):
        from nebli.qualidade_comentarios import excesso_negrito
        self.assertFalse(excesso_negrito('<b>Limites do forame omental</b>:<br><b>anterior</b>: ligamento {{c1::hepatoduodenal}}<br><b>posterior</b>: {{c1::veia cava inferior}}<br><b>superior</b>: {{c2::fígado}}<br><b>inferior</b>: parte superior do {{c2::duodeno}}'))
    def test_nao_aprova_vazio_ou_parecer_obsoleto(self):
        self.assertTrue(conferir({'Text': 'Novo'}, {}))
        self.assertTrue(conferir({'Text': 'Novo'}, {'sha256': hash_campos({'Text': 'Velho'})}))

    def test_negrito_precisa_corresponder_ao_html(self):
        campos = {'Text': '<b>NK cells</b> release {{c1::IFN-γ}} after IL-12 stimulation'}
        parecer = {'sha256': hash_campos(campos), 'lacunas': [dict(resposta='IFN-γ', pista='IL-12 stimulation', alternativa='IL-2', porque_nao='IL-2 favorece expansão clonal, não o produto efetor induzido por IL-12.')], 'destaques': {'Text': [dict(trecho='NK cells', funcao='Situa a célula produtora da citocina que será recuperada.')]}, 'clareza': 'A frente identifica a célula produtora, o estímulo e a citocina resultante, sem depender do título do deck.'}
        self.assertEqual(conferir(campos, parecer), [])
        parecer['destaques']['Text'][0]['trecho'] = 'IL-12'
        self.assertTrue(conferir(campos, parecer))

    def test_comando_nao_some_por_mudanca_cosmetica_alheia(self):
        a = {'Text': 'Mesmo', 'Extra': '<img src="a.png">'}
        self.assertTrue(comandos_cumpridos(a, a, ['escrita'], {'escrita': {'motivo': 'Um comentário existente não demonstra correção da frente.'}}))
        self.assertTrue(comandos_cumpridos(a, a, ['imagem'], {'imagem': {'motivo': 'A figura ainda não foi aberta para conferir o alvo.'}}))

    def test_imagem_requer_figura_e_inspecao(self):
        a = {'Extra': '<img src="a.png">'}
        b = {'Extra': '<img src="b.png">'}
        self.assertEqual(comandos_cumpridos(a, b, ['imagem'], {'imagem': {'motivo': 'A figura nova mostra a estrutura pedida em vista posterior.', 'inspecao': 'Vista posterior aberta e rótulo conferido.'}}), [])

    def test_tabela_pedida_cumpre_comando_de_imagem(self):
        a = {'Extra': 'Both terms imply malignancy'}
        b = {'Extra': 'Both terms imply malignancy<table><tr><td>gland</td><td>adenoma</td></tr></table>'}
        ev = {'imagem': {'motivo': 'Davi pediu tabela de nomes; a tabela da fonte entrou no verso.',
                         'inspecao': 'Render a 390 px: letra 18 px, sem corte lateral.', 'layout_alterado': True}}
        self.assertEqual(comandos_cumpridos(a, b, ['imagem'], ev), [])
        self.assertTrue(comandos_cumpridos(b, b, ['imagem'], ev))  # mesma tabela de antes não conta


if __name__ == '__main__':
    unittest.main()
