from nebli.qualidade_comentarios import negrito_contexto, step2_only
from nebli.spec_lib import dicas
from nebli.verificador_casos import forma_das_lacunas
from nebli.gates import inducao_clozes


def test_negrito_tem_que_continuar_visivel_em_cada_criterio():
    assert negrito_contexto('<div data-nebli-organizacao="true"><b>Title</b><br>Effect: {{c1::<b>name</b>}}</div>') == [2]
    assert not negrito_contexto('<div data-nebli-organizacao="true"><b>Title</b><br><b>Effect</b>: {{c1::name}}</div>')


def test_only_step2_nao_confunde_conceito_com_tag_compartilhada():
    assert step2_only([{'noteId':1,'tags':['#AK_Step2_v12::x','#AK_Step1_v12::x']}, {'noteId':2,'tags':['#AK_Other::Only_Step_2']}]) == [2]


def test_escolha_literal_sem_iniciais_sobrevive_ao_gerador_e_gates():
    t='<div data-nebli-organizacao="true"><b>Mediators</b><br>A: {{c1::histamine}}<br>B: {{c1::leukotrienes}}<br>C: {{c1::cytokines}}<br>D: {{c1::tryptase}}</div>'
    pref='Davi, 05/11: retirar iniciais neste organizador; comentário preservado.'
    assert dicas(t,pref)==t
    e={'key':'mediators','origin':'Autoral','organizador':True,'fields':{'Text':t},'dicas_preferencia_davi':pref}
    assert not any('sem a dica' in p for p in forma_das_lacunas(e))
    assert inducao_clozes({'pipeline_versao':9,'entries':[e]})[0][1]
    assert dicas(t)==t


def test_sigla_curta_nao_recebe_inicial_que_revela_a_resposta():
    t='{{c1::IgE}} {{c1::IgG/IgM}} {{c1::GLP-1}}'
    assert dicas(t)==t
    e={'fields':{'Text':'<div data-nebli-organizacao="true">{{c1::IgE::I…}}</div>'}}
    assert any('sigla curta' in p for p in forma_das_lacunas(e))


def test_stats_identificam_io_pelo_modelo_e_pelo_contrato_de_campos():
    from nebli.stats_formatos import tipo
    assert tipo({'Image':'x.png','Question Mask':'q.svg'},'Enhanced')=='identificacao-visual'
    assert tipo({'Imagem Frente':'x.jpg'},'NEBLI Kenhub')=='identificacao-visual'
    assert tipo({'Text':'<div data-nebli-organizacao="true">{{c1::a}}</div>'},'Cloze')=='organizador'
    assert tipo({'Front':'What causes this?'},'Basic')=='pergunta-resposta'


def test_stats_nao_confundem_estudo_temporario_com_aprovacao_da_nota():
    from nebli.stats_formatos import suspensao_observada
    s=suspensao_observada({'id':1,'queue':2,'odid':50},{'1':60})
    assert s['suspenso'] and s['ativo_temporario_no_filtrado']
    assert suspensao_observada({'id':1,'queue':-1,'odid':0},{})['suspenso']
    assert not suspensao_observada({'id':1,'queue':2,'odid':0},{})['suspenso']


def test_conjunto_misto_nao_exige_iniciais_reveladoras_para_siglas():
    t='<div data-nebli-organizacao="true"><b>Effectors</b><br>I: {{c1::IgE}}<br>II: {{c1::IgG/IgM}}<br>III: {{c1::immune complexes}}<br>IV: {{c1::T cells}}</div>'
    e={'key':'mixed','origin':'Autoral','organizador':True,'fields':{'Text':t}}
    assert inducao_clozes({'pipeline_versao':9,'entries':[e]})[0][1]
    assert not any('sem a dica' in p for p in forma_das_lacunas(e))


def test_gate_do_badge_reprova_vazio_sobreposicao_e_saida_da_tela():
    from nebli.qualidade_comentarios import badge_layout_ok
    assert not badge_layout_ok({})
    base={'encontrado':True,'coracao_visivel':True,'bandeira_visivel':True}
    assert not badge_layout_ok(dict(base,gap=-5))
    assert badge_layout_ok(dict(base,gap=12))
    assert not badge_layout_ok(dict(base,coracao_visivel=False,gap=12))
    assert badge_layout_ok(dict(base,bandeira_visivel=False,gap=None))


def test_quatro_alvos_sem_preferencia_local_nao_recebem_iniciais():
    t='<div data-nebli-organizacao="true"><b>Sites</b><br>A: {{c1::skin}}<br>B: {{c1::hair}}<br>C: {{c1::nails}}<br>D: {{c1::mucosa}}</div>'
    e={'key':'sites','origin':'Autoral','organizador':True,'fields':{'Text':t}}
    assert dicas(t)==t
    assert inducao_clozes({'pipeline_versao':16,'entries':[e]})[0][1]
    assert not any('sem a dica' in p for p in forma_das_lacunas(e))
    assert dicas('{{c1::skin::tissue}}')=='{{c1::skin::tissue}}'


def test_gate_reprova_inicial_em_nova_autoria():
    e={'key':'hint','origin':'Autoral','fields':{'Text':'<b>Skin</b>: {{c1::epidermis::e…}}'}}
    assert not inducao_clozes({'pipeline_versao':16,'entries':[e]})[0][1]
    e['fields']['Text']='<b>Skin</b>: {{c1::epidermis::layer}}'
    assert inducao_clozes({'pipeline_versao':16,'entries':[e]})[0][1]


def test_inducao_nao_certifica_plano_vazio():
    assert not inducao_clozes({'pipeline_versao':16,'entries':[]})[0][1]


def test_negrito_seletivo_em_vez_da_frase_toda():
    from nebli.qualidade_comentarios import excesso_negrito
    assert excesso_negrito('<b>Rotavirus diarrhea</b><br><b>NSP4 raises enterocyte Ca²⁺</b>: {{c1::secretory}}<br><b>Lactase loss leaves luminal lactose</b>: {{c1::osmotic}}')
    assert not excesso_negrito('<b>Rotavirus diarrhea</b><br><b>NSP4</b> raises enterocyte Ca²⁺: {{c1::secretory}}<br><u>Lactase loss</u> leaves luminal lactose: {{c1::osmotic}}')
    assert not negrito_contexto('<div data-nebli-organizacao="true"><b>Fungi</b><br><i>Oval yeasts</i> in macrophages: {{c1::Histoplasma}}</div>')


def test_tamanho_da_figura_e_medido_no_render_sem_passar_no_vazio():
    from nebli.qualidade_comentarios import figura_render_legivel
    assert not figura_render_legivel({})
    m={'loaded':True,'width':180,'available':382,'natural_width':1200,'viewport':390}
    assert not figura_render_legivel(m)
    assert figura_render_legivel(dict(m,width=382))
    assert not figura_render_legivel(dict(m,width=382,clipped=True))
    assert figura_render_legivel(dict(m,width=200,natural_width=200))


def test_excesso_negrito_linha_inteira_1792677737476():
    from nebli.qualidade_comentarios import excesso_negrito
    antes = '<b>Viral genome organization</b><br><br><b>Separate nucleic-acid molecules</b>: {{c2::segmented}}<br><b>Two complementary strands per molecule</b>: {{c2::double-stranded}}'
    depois = '<b>Viral genome</b> organization<br><br>Genome split into <b>separate</b> molecules: {{c2::segmented}}<br><b>Two</b> complementary strands per molecule: {{c2::double-stranded}}'
    assert excesso_negrito(antes)
    assert not excesso_negrito(depois)
    # modelos elogiados não reprovam
    assert not excesso_negrito('<b>Memory</b> {{c2::T-cell}} trafficking<br><br><b>Lymph-node</b> homing: {{c1::central memory}}<br><b>Peripheral-tissue</b> surveillance: {{c1::effector memory}}')
    assert not excesso_negrito('Mesentery of the stomach:<br>- <b>ventral</b> mesogastrium gives the {{c1::lesser omentum}}<br>- <b>dorsal</b> mesogastrium gives the {{c1::greater omentum}}')


def test_verso_com_hifen_1790974689756():
    from nebli.qualidade_comentarios import verso_com_hifen
    assert verso_com_hifen('- Fixed to the posterior abdominal wall<br>- The cecum, transverse and sigmoid colon are intraperitoneal')
    assert not verso_com_hifen('They lost their mesentery when it fused to the posterior wall<br>Cecum, transverse and sigmoid colon stay intraperitoneal')
    assert not verso_com_hifen('Factor V Leiden resists activated protein C<br>Loss of antithrombin weakens anticoagulation')


def test_io_comentario_forma():
    from nebli.io_comentario import problemas
    assert not problemas('Largest <b>commissure</b>: links the two cerebral hemispheres', ('Corpo caloso', 'Corpus callosum'))
    assert problemas('The corpus callosum is a major commissural white-matter bundle joining the cerebral hemispheres. Its arch is a key landmark in midsagittal views.', ('Corpo caloso', 'Corpus callosum'))
    assert problemas('- Brings <b>proprioception</b> to the cerebellum')
