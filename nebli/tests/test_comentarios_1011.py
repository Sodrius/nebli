from nebli.rodada_comentarios import fala_pendente
from nebli.qualidade_comentarios import negrito_traducao


def test_comentario_novo_apos_justificativa_atribuida():
    antigo='imagem ruim CORRIGIDO 22/10/26 (Claude): figura trocada pela das camadas'
    assert not fala_pendente(antigo)
    assert fala_pendente(antigo+'<br><br>NEGRITO')=='NEGRITO'
    assert fala_pendente('pedido<br>CORRIGIDO, 10, 11, 26.')==''


def test_traducao_preserva_destaque_visivel_sem_impor_palavra():
    assert not negrito_traducao('<b>NK</b> kills {{c1::cells}}','NK mata {{c1::células}}')
    assert negrito_traducao('<b>NK</b> kills {{c1::cells}}','NK <b>mata</b> {{c1::células}}')
    assert not negrito_traducao('<b>NK</b> kills {{c1::cells}}','NK mata {{c1::<b>células</b>}}')
    assert negrito_traducao('Name {{c1::cell}}','Nome {{c1::célula}}')
