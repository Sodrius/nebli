from nebli.layout_imagens import problemas

def test_reprova_vazio_e_midia_ausente():
    assert problemas([])
    assert problemas([{'key':'x','naturalWidth':0,'naturalHeight':0}])

def test_css_computado_pequeno_reprova_mesmo_arquivo_grande():
    assert problemas([dict(key='x',naturalWidth=2000,naturalHeight=1000,width=150,available=370)])
    assert not problemas([dict(key='x',naturalWidth=800,naturalHeight=600,width=370,available=370)])

def test_overflow_reprova():
    assert problemas([dict(key='x',naturalWidth=800,naturalHeight=600,width=800,available=370,overflow=True)])


def test_imagem_de_acervo_tambem_reprova_largura_pequena():
    from nebli.imagens_cards import imagens_legiveis
    p={'entries':[{'key':'anking','origin':'AnKing','fields':{'Extra':'<img src="a.png" width="300">'}}]}
    assert imagens_legiveis(p)
    p['entries'][0]['fields']['Extra']='<img src="a.png" style="width:100%;max-width:300px">'
    assert imagens_legiveis(p)
    p['entries'][0]['fields']['Extra']='<img src="a.png" style="width:100%;max-width:1050px">'
    assert not imagens_legiveis(p)


def test_relatorio_de_figura_deve_ser_atual_e_nao_vazio(tmp_path):
    import json,hashlib
    from nebli.layout_imagens import verificar_arquivo
    v='<img src="a.png">'
    plan={'entries':[{'key':'a','fields':{'Extra':v}}]}
    assert verificar_arquivo(tmp_path,plan)
    report={'campos':{'a:Extra':{'sha256':hashlib.sha256(v.encode()).hexdigest(),'viewport':390,'medidas':[]}}}
    (tmp_path/'imagens-layout.json').write_text(json.dumps(report))
    assert verificar_arquivo(tmp_path,plan)
    report['campos']['a:Extra']['medidas']=[dict(key='a',naturalWidth=900,naturalHeight=600,width=370,available=370)]
    (tmp_path/'imagens-layout.json').write_text(json.dumps(report))
    assert not verificar_arquivo(tmp_path,plan)
    plan['entries'][0]['fields']['Extra']=v+'alterado'
    assert verificar_arquivo(tmp_path,plan)
