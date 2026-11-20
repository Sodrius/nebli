from nebli.qualidade_comentarios import linha_nebli_em_anking


def test_reprova_hifen_e_texto_embaixo():
    assert linha_nebli_em_anking('<img src="a.png"><br>- Pooled blood lowers output')
    assert linha_nebli_em_anking('- Pooled blood lowers output')


def test_aprova_linha_acima_sem_hifen():
    assert linha_nebli_em_anking('Pooled blood lowers output<br><br><img src="a.png"><br><br>') == []
    assert linha_nebli_em_anking('') == []
