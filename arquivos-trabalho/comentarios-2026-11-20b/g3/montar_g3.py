"""G3 da rodada 20/11b: monta propostas-G3.json, novas-G3.json e relatorio-anking-G3.json e confere com revisao_feedback."""
import json, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P.parents[1]))
from nebli.revisao_feedback import conferir, hash_campos, comandos_cumpridos  # noqa

R = json.loads((P / 'RODADA.json').read_text())
IT = {i['nid']: i for i in R['itens']}
ST = 'display:block;width:100%;max-width:850px;height:auto;margin:12px auto'
def IMG(f): return f'<img src="{f}" style="{ST}">'
def PT(*pares): return '<b>Em português</b><br>' + '<br>'.join(f'{a} = {b}' for a, b in pares) + '<br><br>'
PROPS, NOVAS, AK = [], [], []

def item(nid, campos, estado, comandos, ev, reescrito, modelo, rf, causa, prevencao, criterio, memoria, midia=(), familia='', **extra):
    p = dict(nid=nid, grupo='G3', campos=campos, estado=estado, pendente_motivo=extra.pop('pendente_motivo', ''), comandos=comandos,
             comandos_evidencias=ev, reescrito=reescrito, modelo=modelo, familia=familia,
             similares={'busca': extra.pop('busca', 'leitura do deck vivo da aula (notesInfo em lote) procurando o mesmo defeito; varredura lateral fica com o principal'), 'nids': [], 'corrigidos': []},
             causa=causa, prevencao=prevencao, criterio_lateral=criterio, memoria=memoria, midia=list(midia))
    if reescrito:
        p['revisao_feedback'] = rf
    p.update(extra)
    PROPS.append(p)

SEM = 'sem_validacao: correção do executor, ainda sem X/gostei de Davi'

# 1 ---------------------------------------------------------------- colo secundariamente retroperitoneal (escape imagem)
n = 1790974689756
item(n, {'Extra': 'They lost their mesentery when it fused to the posterior wall in development, so they are fixed there<br>Cecum, transverse and sigmoid colon keep a mesentery and stay intraperitoneal<br><br>'
          + PT(('secondarily retroperitoneal', 'secundariamente retroperitoneal')) + IMG('coment2011b-moore-colo-fusao-mesocolo.png') + '<br><br>'},
     'corrigido', ['imagem'],
     {'imagem': {'motivo': 'Figura da manhã (colo descendente em verde numa vista anterior com o peritônio retirado) não mostrava a relação cobrada; entrou o painel D da Moore 5.24, que mostra o mesocolo já fundido ao peritônio parietal e o colo agora secundariamente retroperitoneal.',
                 'inspecao': 'Moore fig. 5.24 (PDF estava espelhado na vertical; corrigido e conferido o texto). Painel D recortado e ampliado 3x (720x927): rótulos Colo descendente (agora secundariamente retroperitoneal), Mesentério (fundido com o peritônio parietal), Fáscia de fusão; legíveis a 390 px (~16 px).',
                 'layout_alterado': True}},
     False, {'tipo': 'T5', 'nid': '1790972069911'}, {},
     'A correção da manhã trocou a figura por outra figura do Kenhub em que o colo aparece colorido mas o peritônio foi removido: o card cobra uma relação com o peritônio (fusão do mesocolo), e nenhuma das duas figuras mostrava peritônio nem mesocolo. Foi escolhida pelo alvo nominal (colo descendente) e não pela relação.',
     {'gate': '', 'nao_mecanizavel': 'Saber se a figura mostra a relação do card (fusão do mesocolo, não só o órgão) exige ler a figura contra a frase; nome de arquivo e destaque verde não provam.',
      'indicacao': 'Em card de relação (retroperitoneal, fundido, drena para), a figura precisa mostrar os dois termos da relação e não só a estrutura citada.',
      'exemplo': 'colo descendente verde em vista anterior sem peritônio → Moore 5.24D, mesocolo fundido ao peritônio parietal'},
     {'texto': 'Figura mostra a estrutura citada mas não a relação que a lacuna cobra (peritônio, fusão, trajeto ausentes)', 'dimensao': 'imagem'},
     {'como_melhorou': 'Figura passa a mostrar o mecanismo (fusão do mesocolo) que o verso descreve.', 'evidencia': {'comando:imagem': 'Moore 5.24D aberta e conferida'}, 'validacao_davi': SEM},
     midia=['coment2011b-moore-colo-fusao-mesocolo.png'], familia='imagem-sem-relacao')

# 2 ---------------------------------------------------------------- células caliciformes do colo (negrito + imagem)
n = 1791023303067
T = 'In the <b>colon</b>, <u>long straight crypts</u> are lined by absorptive cells and many {{c1::<b>goblet</b>}} cells'
E = 'Colonocytes absorb water and electrolytes, so the feces dry out<br>Goblet-cell mucus lubricates them and shields the epithelium<br><br>' + PT(('goblet cells', 'células caliciformes')) + IMG('coment2011b-junq-cripta-colo-caliciformes.png') + '<br><br>'
item(n, {'Text': T, 'Extra': E}, 'corrigido', ['imagem'],
     {'imagem': {'motivo': 'A micrografia antiga tinha 253 px (ilegível ampliada); entrou o recorte da Junqueira 15.35, cripta do intestino grosso com as células caliciformes cheias de muco entre células absortivas.',
                 'inspecao': 'Junqueira 12a ed., p. 308, fig. 15.35 (PAS), recorte 410x606: caliciformes roxas e escuras alinhadas dos dois lados do lúmen, absortivas claras entre elas; alvo visível a 390 px sem rótulo.', 'layout_alterado': True}},
     True, {'tipo': 'T5', 'nid': '1791023354943'},
     {'lacunas': [{'resposta': '<b>goblet</b>', 'pista': 'long straight crypts are lined by absorptive cells and many',
                   'alternativa': 'enteroendocrine', 'porque_nao': 'Células enteroendócrinas são poucas e esparsas; many ao lado de absortivas e cripta reta do colo só cabe para caliciformes.'}],
      'destaques': {'Text': [{'trecho': 'colon', 'funcao': 'Situa o órgão: o objeto da pergunta, que separa este card dos de delgado e estômago.'},
                             {'trecho': 'goblet', 'funcao': 'Nome a lembrar em negrito dentro da lacuna, como nas edições de Davi (cerebelo medial, mastócito).'}],
                    'Extra': [{'trecho': 'Em português', 'funcao': 'Rótulo do bloco de tradução do termo-resposta em inglês (regra F5 de 20/11).'}]},
      'clareza': 'Contexto (colo) primeiro, atributo observável sublinhado (criptas longas e retas) e lacuna no nome da célula; tirado o mainly, que era absoluto falso porque as absortivas também são numerosas.'},
     'O card tinha o negrito só dentro da lacuna (goblet) e nada que dirigisse o olhar para o órgão nem para a pista; além disso dizia mainly goblet, o que a Junqueira não sustenta (abundância, não maioria).',
     {'gate': 'excesso_negrito', 'nao_mecanizavel': 'Se o negrito cai no discriminante é julgamento; o gate só mede excesso.',
      'indicacao': 'Pista sublinhada e nome em negrito; o objeto (órgão) pode levar negrito; nunca só a resposta destacada.',
      'exemplo': '…lined mainly by {{c1::<b>goblet</b>}} cells → In the <b>colon</b>, <u>long straight crypts</u> … many {{c1::<b>goblet</b>}} cells'},
     {'texto': 'Único destaque do card está dentro da lacuna; contexto e pista ficam sem marcação ao bater o olho', 'dimensao': 'negrito_sublinhado'},
     {'como_melhorou': 'Destaque no órgão, sublinhado na pista morfológica, figura focal grande.', 'evidencia': {'negrito': 'padrão das edições de Davi', 'comando:imagem': 'Junqueira 15.35'}, 'validacao_davi': SEM},
     midia=['coment2011b-junq-cripta-colo-caliciformes.png'], familia='negrito-pista-nome')

# 3 ---------------------------------------------------------------- bandeira vermelha IO ramo lateral
n = 1792328896320
item(n, {}, 'corrigido', [], {}, False, {'tipo': '', 'nid': ''}, {},
     'A bandeira vermelha foi posta por Davi em 22/10/2026 17:20 (mod do card) junto do comentário “ficou mt zuado”; o conteúdo já foi refeito (IO do Netter com máscara sobre o rótulo, conferido hoje: círculo na ponta do ramo lateral, caixa cobre Lateral branch). Faltava devolver a cor por falta de histórico.',
     {'gate': '', 'nao_mecanizavel': 'Recuperar cor anterior exige abrir backups .colpkg pela data; a rodada anterior olhou só de 05/11 em diante.',
      'indicacao': 'Bandeira vermelha sem histórico: abrir os backups anteriores à data de modificação do card (sqlite em backups/*.colpkg, zstd) antes de declarar pendência.',
      'exemplo': 'backup 2026-10-18 flags=5 → backup 2026-10-25 flags=1 (mod 22/10)'},
     {'texto': 'Bandeira vermelha sem cor anterior declarada pendente sem abrir os backups anteriores à data da marcação', 'dimensao': 'io'},
     {'como_melhorou': 'Histórico achado: backup de 18/10 com flag 5 (rosa), backup de 25/10 já com 1. Proposta: devolver 3 (verde), porque a regra vigente da UC07 (F-20261111-CODEX-01) pinta todo IO de verde e o rosa de 18/10 era cor do pipeline antigo, não de Davi; se o principal preferir a cor literal, é 5.',
      'evidencia': {'bandeira-vermelha': 'backups 2026-10-18-21.35.41 (flags 5) e 2026-10-25-17.44.24 (flags 1) lidos por sqlite'}, 'validacao_davi': SEM},
     bandeira=3, bandeira_historico={'2026-10-18': 5, '2026-10-25': 1, 'marcada_em': '2026-10-22T17:20:40', 'regra_atual_io_uc07': 3})

# 4 ---------------------------------------------------------------- via direta (AnKing traduzido, NEGRITO)
n = 1792347664967
T = 'A {{c1::<u>inibição</u>}} do <b>globo pálido interno</b> resulta em <u>excitação</u> do núcleo {{c2::<b>ventral lateral</b>}} <i>ipsilateral</i> do tálamo, na via direta dos núcleos da base'
E = ('The internal pallidum tonically inhibits the thalamus, so silencing it lets VL excite the motor cortex<br>This is the direct pathway, which facilitates movement<br><br>'
     + IMG('1bd04ff0f66e0be30896ada3d7bb11b4.webp') + IMG('f3c95794c4ead37fa0655ee3e12187fe.webp') + '<br><br>')
item(n, {'Text': T, 'Extra': E}, 'corrigido', [], {}, True, {'tipo': 'T1', 'nid': '1791631347467'},
     {'lacunas': [{'resposta': '<u>inibição</u>', 'pista': 'resulta em excitação do núcleo',
                   'alternativa': 'ativação', 'porque_nao': 'Ativar o globo pálido interno, que é inibitório, frearia ainda mais o tálamo; só a inibição dele produz a excitação visível na frase.'},
                  {'resposta': '<b>ventral lateral</b>', 'pista': 'na via direta dos núcleos da base',
                   'alternativa': 'ventral anterior', 'porque_nao': 'O VA também recebe o pálido, mas o AnKing original e a aula cobram o VL como relé motor da via direta; risco de segunda resposta registrado para o revisor.'}],
      'destaques': {'Text': [{'trecho': 'globo pálido interno', 'funcao': 'Destaque do AnKing original (globus pallidus internus) preservado: é o agente cuja inibição muda o tálamo.'},
                             {'trecho': 'ventral lateral', 'funcao': 'Nome a lembrar em negrito, como no original (VL nucleus em negrito) e nas edições de Davi.'}],
                    'Extra': []},
      'clareza': 'Tradução refeita do AnKing: desinibe (raiz que soletrava inibição) voltou a excitação como na fonte; contexto da via direta no fim, agente e efeito visíveis, nomes curtos nas lacunas.'},
     'A tradução tirou o negrito do globo pálido interno que o AnKing tinha e trocou excitation por desinibe, cuja raiz entregava a lacuna inibição; o único negrito era o tema (via direta).',
     {'gate': 'destaque_anking', 'nao_mecanizavel': 'A raiz da resposta escondida num verbo traduzido (desinibe → inibição) só aparece tapando a lacuna.',
      'indicacao': 'Na tradução de AnKing, preservar o destaque da fonte e conferir que nenhuma palavra traduzida contém a raiz da lacuna.',
      'exemplo': 'Na <b>via direta</b>, a {{c1::inibição}} … desinibe → A {{c1::<u>inibição</u>}} do <b>globo pálido interno</b> resulta em <u>excitação</u>'},
     {'texto': 'Tradução de AnKing perde o negrito da fonte ou põe na frase uma palavra com a raiz da resposta', 'dimensao': 'negrito_sublinhado'},
     {'como_melhorou': 'Destaques da fonte de volta, raiz entregue removida, verso com o porquê sem ponto e vírgula.', 'evidencia': {'negrito': 'AnKing 1481162353700 lido'}, 'validacao_davi': SEM},
     familia='negrito-pista-nome')
AK.append(dict(nid=n, fonte='AnKing 1481162353700', campo='Text,Extra', antes=IT[n]['antes_campos']['Text'] + ' || ' + IT[n]['antes_campos']['Extra'], depois=T + ' || ' + E,
               motivo='comentário NEGRITO: tradução recupera o negrito e o sublinhado da fonte (GPi, VL, inhibition/excitation); verso sem ponto e vírgula com o porquê'))

# 5 ---------------------------------------------------------------- tálamo em corte coronal (escrita)
n = 1792439182903
T = 'Num corte coronal do encéfalo, a <u>maior massa</u> de substância cinzenta subcortical, na parede lateral do terceiro ventrículo, é o {{c1::<b>tálamo</b>}}'
E = 'The internal capsule separates it from the lentiform nucleus, lateral to it<br>Caudate, putamen, pallidum and hippocampus are smaller gray masses here<br><br>' + IMG('kh-thalamus.jpg') + '<br><br>'
item(n, {'Text': T, 'Extra': E}, 'corrigido', ['escrita'],
     {'escrita': {'motivo': 'Frente dizia neste nível sem nível nenhum (card de corte lido sozinho) e o verso em português listava estruturas; agora o corte e a posição (parede do III ventrículo) estão na frente e o verso em inglês dá a relação com a cápsula interna.'}},
     True, {'tipo': 'T5', 'nid': '1791023354943'},
     {'lacunas': [{'resposta': '<b>tálamo</b>', 'pista': 'maior massa de substância cinzenta subcortical, na parede lateral do terceiro ventrículo',
                   'alternativa': 'hipotálamo', 'porque_nao': 'O hipotálamo também forma a parede do III ventrículo, mas embaixo e pequeno; maior massa subcortical do corte (Kenhub, nível do tálamo) só cabe ao tálamo.'}],
      'destaques': {'Text': [{'trecho': 'tálamo', 'funcao': 'Nome a lembrar em negrito dentro da lacuna; a pista (maior massa) fica sublinhada.'}], 'Extra': []},
      'clareza': 'Contexto (corte coronal) primeiro, critério de tamanho e posição visíveis, lacuna no nome; verso diz a relação lateral (cápsula interna) e os vizinhos menores em inglês.'},
     'O card foi copiado do texto do Kenhub (corte coronal no nível do tálamo) mantendo o dêitico neste nível, que só faz sentido junto da figura do quiz; lido sozinho no deck, não diz de que corte fala.',
     {'gate': '', 'nao_mecanizavel': 'Dêitico (neste nível, nesta figura, aqui) herdado da legenda só se percebe lendo o card fora da fonte.',
      'indicacao': 'Frase copiada de legenda do Kenhub: trocar neste nível/nesta vista pelo plano e pela referência anatômica explícitos.',
      'exemplo': 'A maior massa … neste nível é o tálamo → Num corte coronal do encéfalo, a maior massa … na parede lateral do III ventrículo'},
     {'texto': 'Frente com dêitico herdado de legenda (neste nível, nesta vista) sem dizer o plano ou a referência', 'dimensao': 'lacuna'},
     {'como_melhorou': 'Card faz sentido sozinho; verso em inglês com a relação.', 'evidencia': {'comando:escrita': 'frente reescrita a partir do texto Kenhub txt:3'}, 'validacao_davi': SEM},
     familia='contexto-deitico')

# 6 ---------------------------------------------------------------- IO espaço subdural → organizadores (nota antiga preservada)
n = 1792572870740
item(n, {}, 'corrigido', [], {}, False, {'tipo': 'T4', 'nid': '1792713403703'}, {},
     'Davi pediu para trocar o IO do espaço subdural por um organizador das meninges e espaços com tudo e figura com setas; o deck tinha só o organizador das hemorragias (1794495625017) e avulsos, sem a sequência anatômica completa das camadas.',
     {'gate': '', 'nao_mecanizavel': 'Saber que a aula precisa de um organizador do conjunto (camadas e espaços) é leitura do deck inteiro contra a fonte.',
      'indicacao': 'Pedido de organizador cria nota nova com a lista inteira da fonte (Kenhub resumo: 3 meninges, 4 espaços), em notas de até 3 lacunas por índice, e preserva a antiga.',
      'exemplo': 'IO Espaço subdural → Meninges cranianas (3 lacunas) + Espaços meníngeos (c1 2, c2 2)'},
     {'texto': 'Conjunto da aula (camadas e espaços) só aparece em IO avulsos, sem organizador na ordem anatômica', 'dimensao': 'organizador'},
     {'como_melhorou': 'Duas notas novas (g3-meninges-membranas, g3-meninges-espacos) com figura do Kenhub rotulada em português.', 'evidencia': {'comentario': 'novas-G3.json'}, 'validacao_davi': SEM},
     nota_antiga={'suspender': True, 'motivo': 'Davi pediu “troca esse IO”; a identificação do espaço subdural continua no IO 1792439724498 da mesma aula (duplicata) e no organizador novo. Nota não é apagada; o principal suspende se concordar.'},
     novas=['g3-meninges-membranas', 'g3-meninges-espacos'])
DECK06 = 'NEBLI::Primeiro ano::Segundo semestre::UC07::P1::Anatomia::06 Meninges, ventrículos e líquor::02 Espaços meníngeos'
TAGS06 = ['NEBLI::2026-uc07-anatomia-06-meninges-ventriculos-liquor', 'NEBLI::cor::2026-uc07-anatomia-06-meninges-ventriculos-liquor::rosa', 'NEBLI::escopo::aula', 'NEBLI::origem::Autoral']
TM = ('<div data-nebli-organizacao="true"><b>Meninges cranianas</b>, de fora para dentro:<br><br><u>Espessa</u>, duas lâminas: {{c1::<b>dura-máter</b>}}<br>'
      '<u>Trabéculas</u>: {{c1::<b>aracnoide</b>}}<br><u>Aderida</u> ao encéfalo: {{c1::<b>pia-máter</b>}}</div>')
EM = 'Dura is the tough pachymeninx, and its two layers part only to enclose the venous sinuses<br>Arachnoid trabeculae cross the CSF-filled space down to the pia<br><br>' + IMG('coment2011b-meninges-tres-kenhub.png') + '<br><br>'
TE = ('<div data-nebli-organizacao="true"><b>Espaços meníngeos</b>, de fora para dentro:<br><br>Junto ao <u>osso</u>: {{c1::<b>extradural</b>}}<br>Abre por <u>clivagem</u>: {{c1::<b>subdural</b>}}<br>'
      'Com <u>líquor</u>: {{c2::<b>subaracnóideo</b>}}<br>Junto ao <u>córtex</u>: {{c2::<b>subpial</b>}}</div>')
EE = 'Also called epidural<br>Only the subarachnoid space is real<br>In the skull the others open only when blood dissects them<br><br>' + IMG('coment2011b-meninges-espacos-kenhub.png') + '<br><br>'
NOVAS.append(dict(key='g3-meninges-membranas', parent=n, deck=DECK06, modelName='NEBLI AnKing independente - v3', fields={'Text': TM, 'Extra': EM},
                  tags=TAGS06 + ['NEBLI::author::u7an06-meninges-org'], suspender=False, origem_anking=None,
                  motivo='Comentário de Davi em 1792572870740: organizador das meninges e espaços com tudo + figura com setas do Kenhub. Lista da fonte (Kenhub, Meninges cranianas, resumo: dura, aracnoide, pia). Dividido em duas notas porque nomes dos espaços soletram as membranas (subaracnóideo → aracnoide).',
                  revisao_feedback={'lacunas': [
                      {'resposta': '<b>dura-máter</b>', 'pista': 'Espessa , duas lâminas', 'alternativa': 'aracnoide', 'porque_nao': 'A aracnoide é fina e de uma camada; só a dura é espessa e tem lâminas periosteal e meníngea.'},
                      {'resposta': '<b>aracnoide</b>', 'pista': 'Trabéculas', 'alternativa': 'pia-máter', 'porque_nao': 'A pia não forma trabéculas; as trabéculas saem da aracnoide e cruzam o espaço subaracnóideo até a pia.'},
                      {'resposta': '<b>pia-máter</b>', 'pista': 'Aderida ao encéfalo', 'alternativa': 'aracnoide', 'porque_nao': 'A aracnoide passa por cima dos sulcos como véu; a pia acompanha a superfície e desce nos sulcos.'}],
                      'destaques': {'Text': [{'trecho': 'Meninges cranianas', 'funcao': 'Título que nomeia o eixo do organizador (as três membranas, de fora para dentro).'},
                                             {'trecho': 'dura-máter', 'funcao': 'Nome a lembrar em negrito na lacuna; a pista da linha fica sublinhada.'},
                                             {'trecho': 'aracnoide', 'funcao': 'Nome a lembrar em negrito na lacuna; a pista Trabéculas está sublinhada.'},
                                             {'trecho': 'pia-máter', 'funcao': 'Nome a lembrar em negrito na lacuna; a pista Aderida está sublinhada.'}], 'Extra': []},
                      'clareza': 'Título com o eixo, linha vazia, pista de uma ou duas palavras por linha, resposta de uma palavra, três lacunas num índice, ordem anatômica da fonte.'}))
NOVAS.append(dict(key='g3-meninges-espacos', parent=n, deck=DECK06, modelName='NEBLI AnKing independente - v3', fields={'Text': TE, 'Extra': EE},
                  tags=TAGS06 + ['NEBLI::author::u7an06-espacos-anat-org'], suspender=False, origem_anking=None,
                  motivo='Mesmo pedido: os quatro espaços meníngeos do resumo do Kenhub (epidural/extradural, subdural, subaracnóideo, subpial), c1 e c2 com duas lacunas cada (máximo 3 por índice). Pistas anatômicas, não hemorragia, para não repetir o organizador 1794495625017.',
                  revisao_feedback={'lacunas': [
                      {'resposta': '<b>extradural</b>', 'pista': 'Junto ao osso', 'alternativa': 'subdural', 'porque_nao': 'O subdural fica entre dura e aracnoide, longe do osso; junto ao crânio, por fora da dura, só o extradural.'},
                      {'resposta': '<b>subdural</b>', 'pista': 'Abre por clivagem', 'alternativa': 'extradural', 'porque_nao': 'O extradural se abre descolando a dura do osso; a clivagem na camada de células da borda dural é o que cria o subdural.'},
                      {'resposta': '<b>subaracnóideo</b>', 'pista': 'Com líquor', 'alternativa': 'subpial', 'porque_nao': 'O líquor e as artérias cerebrais correm só no subaracnóideo; o subpial é uma fenda junto ao córtex sem líquor circulante.'},
                      {'resposta': '<b>subpial</b>', 'pista': 'Junto ao córtex', 'alternativa': 'subaracnóideo', 'porque_nao': 'O subaracnóideo fica entre aracnoide e pia; o único espaço colado ao córtex, por baixo da pia, é o subpial.'}],
                      'destaques': {'Text': [{'trecho': 'Espaços meníngeos', 'funcao': 'Título que nomeia o eixo (os quatro espaços, de fora para dentro).'},
                                             {'trecho': 'extradural', 'funcao': 'Nome a lembrar em negrito; a pista osso fica sublinhada.'},
                                             {'trecho': 'subdural', 'funcao': 'Nome a lembrar em negrito; a pista clivagem fica sublinhada.'},
                                             {'trecho': 'subaracnóideo', 'funcao': 'Nome a lembrar em negrito; a pista líquor fica sublinhada.'},
                                             {'trecho': 'subpial', 'funcao': 'Nome a lembrar em negrito; a pista córtex fica sublinhada.'}], 'Extra': []},
                      'clareza': 'Título com o eixo, pista de uma ou duas palavras sem a raiz do nome (nenhuma linha cita dura, aracnoide ou pia), resposta de uma palavra, dois índices de duas lacunas.'}))

# 7 ---------------------------------------------------------------- raízes do nervo espinal (imagem)
n = 1792588686964
E = ('The dorsal root carries sensory input and contains the <b>sensory ganglion</b>. The ventral root carries motor output, and together they form a mixed spinal nerve.<br><br>'
     + IMG('coment2011b-raizes-espinais-kenhub.png') + '<br><br>')
item(n, {'Extra': E}, 'corrigido', ['imagem'],
     {'imagem': {'motivo': 'A figura antiga era um corte transversal sem nenhum rótulo, com só a raiz anterior em verde: não mostrava a posterior nem o gânglio que o card e o verso contrastam.',
                 'inspecao': 'Kenhub cap-441 (corte transversal com nervos espinais), recorte focal 760x630, linhas inglesas apagadas; rótulos Raiz anterior (motora), Raiz posterior (sensitiva), Gânglio sensitivo nos pontos das setas do Kenhub; texto de 30 px, legível a 390 px.', 'layout_alterado': True}},
     False, {'tipo': 'T4', 'nid': '1792659588301'}, {},
     'A figura de 31/10 escolhida pelo destaque verde da raiz anterior mostrava só um dos dois lados de um card de contraste anterior × posterior, sem rótulo; a imagem não ensinava o que o card cobra.',
     {'gate': 'imagens_cards.imagens_batem', 'nao_mecanizavel': 'Card de contraste pede figura com os dois termos; o gate confere pertinência por nome, não se os dois lados aparecem.',
      'indicacao': 'Organizador de dois termos (anterior × posterior) leva figura em que os dois aparecem nomeados.',
      'exemplo': 'raiz anterior em verde sem rótulo → raiz anterior, posterior e gânglio rotulados'},
     {'texto': 'Card de contraste entre dois termos com figura que mostra ou nomeia só um deles', 'dimensao': 'imagem'},
     {'como_melhorou': 'Figura com as duas raízes e o gânglio nomeados.', 'evidencia': {'comando:imagem': 'cap-441 recortado e rotulado'}, 'validacao_davi': SEM},
     midia=['coment2011b-raizes-espinais-kenhub.png'], familia='imagem-sem-relacao')

# 8 ---------------------------------------------------------------- secretina (escape imagem)
n = 1792659602979
E = ('Made mainly by S cells of the <b>duodenal</b> mucosa when acid arrives from the stomach<br>Acts mainly on pancreatic <b>duct</b> cells, whose bicarbonate neutralizes that acid<br><br>'
     + IMG('coment2011b-apostila-secretina-ducto.png') + '<br><br>')
item(n, {'Extra': E}, 'corrigido', ['imagem'],
     {'imagem': {'motivo': 'A figura da manhã mostrava só onde a secretina nasce (células S do duodeno), não o que a lacuna cobra (bicarbonato do pâncreas); entrou o esquema da Apostila Guia UC08 (aula 7) com a secretina agindo no ducto e a CCK no ácino.',
                 'inspecao': 'Apostila-uc08.pdf p. 28, figura 498x263 ampliada 2x (996x526): CCK → ácino, Secretina → ducto extralobular; texto principal ~11 px a 390 px, rótulo DUCTO EXTRALOBULAR menor (limite de legibilidade, sem outra fonte melhor achada).', 'layout_alterado': True}},
     False, {'tipo': 'T5', 'nid': '1791625434333'}, {},
     'A manhã resolveu o pedido de comentário (onde) e pôs uma figura da origem da secretina; o card cobra o efeito no pâncreas, então a figura respondia à metade que não é a lacuna. Recorte de desenho com texto cortado na borda (Mu… cel…).',
     {'gate': '', 'nao_mecanizavel': 'Qual metade da relação a figura mostra (origem × alvo) exige ler a lacuna.',
      'indicacao': 'Em card de hormônio, a figura mostra o alvo cobrado pela lacuna (célula e órgão onde age), não só onde é feito.',
      'exemplo': 'S cells → Secretin → esquema secretina → ducto pancreático, CCK → ácino'},
     {'texto': 'Figura mostra a origem do sinal quando a lacuna cobra o efeito no órgão-alvo', 'dimensao': 'imagem'},
     {'como_melhorou': 'Figura passa a mostrar o alvo (ducto) e o contraste com a CCK (ácino).', 'evidencia': {'comando:imagem': 'apostila p. 28 aberta'}, 'validacao_davi': SEM},
     midia=['coment2011b-apostila-secretina-ducto.png'], familia='imagem-sem-relacao',
     busca='fontes olhadas: AnKing 1482021886990 (só imagens Sketchy), lâmina fi12 p. 3 (célula ductal já usada em 1794500222460 e 1794500222959; painel do receptor sem fluxo de HCO3-), Junqueira cap. 16 (sem figura da relação), Kenhub atlas pâncreas (só anatomia), Apostila Guia p. 28')
AK.append(dict(nid=n, fonte='AnKing 1482021886990', campo='Extra', antes=IT[n]['antes_campos']['Extra'], depois=E, motivo='comando de imagem: figura da origem (células S) trocada pela do alvo (ducto pancreático)'))

# 9 ---------------------------------------------------------------- fossa romboide (múltiplo)
n = 1792696996782
T = 'Sob o cerebelo, a face dorsal da ponte e da metade superior do bulbo forma o <u>assoalho do quarto ventrículo</u>, a fossa {{c1::<b>romboide</b>}}'
E = 'Superior and inferior cerebellar peduncles frame its diamond shape<br>Nuclei under it raise the facial colliculus and hypoglossal trigone<br><br>' + IMG('coment2011b-fossa-romboide-kenhub.png') + '<br><br>'
item(n, {'Text': T, 'Extra': E}, 'corrigido', ['comentario', 'escrita', 'imagem', 'multiplos'],
     {'comentario': {'motivo': 'O verso abria repetindo a frente (Formed by the dorsal pons and upper medulla); agora diz por que tem forma de losango (pedúnculos) e o que faz os relevos (núcleos dos nervos cranianos).'},
      'escrita': {'motivo': 'Frente tinha dois-pontos no meio e negrito com sublinhado em dorsal; agora começa pelo contexto (sob o cerebelo), sublinha a pista (assoalho do IV ventrículo) e o nome fica em negrito.'},
      'imagem': {'motivo': 'O atlas de 16/11 tinha 35 rótulos em letra de 8 px a 390 px e não nomeava a fossa; entrou recorte focal do mesmo atlas do Kenhub com só a fossa e o bulbo rotulados em português.',
                 'inspecao': 'khatlas-3187 recortado (vista posterior do tronco, cerebelo removido), 720x715, linhas inglesas apagadas; rótulos Fossa romboide e Bulbo, parte superior em 30 px, legíveis a 390 px.', 'layout_alterado': True},
      'multiplos': {'motivo': 'Comando r cumprido nas três dimensões: frente reescrita, verso com o porquê e figura focal nova.'}},
     True, {'tipo': 'T5', 'nid': '1790981519924'},
     {'lacunas': [{'resposta': '<b>romboide</b>', 'pista': 'assoalho do quarto ventrículo',
                   'alternativa': 'interpeduncular', 'porque_nao': 'A fossa interpeduncular está na face anterior do mesencéfalo; no assoalho do quarto ventrículo, face dorsal da ponte e do bulbo, só a romboide.'}],
      'destaques': {'Text': [{'trecho': 'romboide', 'funcao': 'Nome a lembrar em negrito na lacuna; a pista assoalho do quarto ventrículo fica sublinhada.'}], 'Extra': []},
      'clareza': 'Contexto (sob o cerebelo) e as duas faces que formam o assoalho visíveis, lacuna de uma palavra no fim; sem dois-pontos nem losango, que traduziria o nome.'},
     'Em 16/11 trocou-se só a figura (bulbo destacado → atlas inteiro do tronco) sem olhar legibilidade nem o resto do card; o verso repetia a frente e a frente tinha dois-pontos e destaque na palavra de posição.',
     {'gate': 'imagens_cards.imagens_legiveis', 'nao_mecanizavel': 'Atlas grande em largura total passa no gate de tamanho e fica ilegível no celular; e verso que repete a frente só se vê lendo.',
      'indicacao': 'Atlas com dezenas de rótulos: recortar a região do alvo e rotular só o que o card e o verso citam; reler frente e verso juntos ao trocar a figura.',
      'exemplo': 'khatlas-3187 inteiro (35 rótulos) → recorte da fossa com 2 rótulos PT'},
     {'texto': 'Atlas inteiro com dezenas de rótulos no verso, letra ilegível a 390 px e alvo sem nome próprio', 'dimensao': 'imagem'},
     {'como_melhorou': 'Três dimensões refeitas.', 'evidencia': {'comando:multiplos': 'frente, verso e figura mudaram'}, 'validacao_davi': SEM},
     midia=['coment2011b-fossa-romboide-kenhub.png'], familia='atlas-ilegivel')

# 10 --------------------------------------------------------------- saída dos nervos espinais (negrito)
n = 1792697136205
T = ('<b>Saída dos nervos espinais</b><br><br>Nervos cervicais <u>C1–C7</u>: {{c1::<b>acima</b>}} da vértebra de mesmo número<br>Nervo C8: entre as vértebras C7 e T1<br>'
     'Nervos <u>T1–L5</u>: {{c1::<b>abaixo</b>}} da vértebra de mesmo número')
EX = IT[n]['antes_campos']['Extra']
item(n, {'Text': T}, 'corrigido', [], {}, True, {'tipo': 'T4', 'nid': '1794688823157'},
     {'lacunas': [{'resposta': '<b>acima</b>', 'pista': 'Nervos cervicais C1–C7', 'alternativa': 'abaixo', 'porque_nao': 'C1 sai entre o occipital e o atlas, acima de C1; os cervicais seguem essa numeração até C7, por isso saem acima.'},
                  {'resposta': '<b>abaixo</b>', 'pista': 'Nervos T1–L5', 'alternativa': 'acima', 'porque_nao': 'O oitavo cervical sem vértebra própria desloca a regra; de T1 em diante cada nervo sai abaixo da vértebra de mesmo número.'}],
      'destaques': {'Text': [{'trecho': 'Saída dos nervos espinais', 'funcao': 'Título que nomeia o eixo do organizador (onde cada grupo sai).'},
                             {'trecho': 'acima', 'funcao': 'Resposta em negrito na lacuna; a pista C1–C7 fica sublinhada, como no Mesos e no cerebelo medial.'},
                             {'trecho': 'abaixo', 'funcao': 'Resposta em negrito na lacuna; a pista T1–L5 fica sublinhada.'}],
                    'Extra': [{'trecho': 'C1', 'funcao': 'Gancho do verso: C1 sai entre occipital e atlas, o que explica oito nervos para sete vértebras.'}]},
      'clareza': 'Estrutura e lacunas de 19/11 preservadas (nervo vs vértebra explícito); só o destaque muda: faixa de nervos sublinhada como pista e a posição em negrito como resposta.'},
     'O card só tinha negrito no título; as faixas C1–C7 e T1–L5, que são a pista, e as respostas ficavam sem destaque, então o olho não achava a regra.',
     {'gate': 'excesso_negrito', 'nao_mecanizavel': 'Negrito ausente no discriminante não é medido; o gate mede excesso.',
      'indicacao': 'Organizador: título em negrito, pista de cada linha sublinhada, resposta em negrito na lacuna (edições de Davi).',
      'exemplo': 'Nervos cervicais C1–C7: {{c1::acima}} → Nervos cervicais <u>C1–C7</u>: {{c1::<b>acima</b>}}'},
     {'texto': 'Organizador com negrito só no título: pista e resposta de cada linha sem destaque', 'dimensao': 'negrito_sublinhado'},
     {'como_melhorou': 'Pista sublinhada, resposta em negrito.', 'evidencia': {'negrito': 'padrão do Mesos aceito por Davi depois de 20/11'}, 'validacao_davi': SEM},
     familia='negrito-pista-nome')

# 11 --------------------------------------------------------------- cripta tonsilar (escape imagem)
n = 1794313583505
E = ('Crypts enlarge antigen-contact area<br>The pharyngeal tonsil is mainly covered by respiratory epithelium, so squamous epithelium is not a rule for every tonsil<br><br>'
     + IMG('coment2011b-kh-cripta-tonsilar.jpg') + '<br><br>')
item(n, {'Extra': E}, 'corrigido', ['imagem'],
     {'imagem': {'motivo': 'O recorte da manhã era uma micrografia borrada só com letras (C, E, LN, GC) e sem mostrar a cripta como invaginação a partir da superfície; entrou a lâmina do Kenhub com a cripta tonsilar em verde descendo da superfície entre folículos, rotulada em português.',
                 'inspecao': 'Kenhub histologia (surface invagination, palatine tonsil), recorte 870x810: cripta verde da superfície ao fundo, folículos dos dois lados, etiqueta Cripta tonsilar ~30 px; legível a 390 px. A outra nota com a mesma lâmina (1795150773408) está suspensa na Histologia 10, não no deck 67 onde o card é estudado.', 'layout_alterado': True}},
     False, {'tipo': 'T1', 'nid': '1792695019413'}, {},
     'A manhã trocou por uma figura da Junqueira com abreviaturas soltas e baixa resolução (736 px de JPEG ampliado); o leitor não vê de onde a cripta nasce nem a ligação com a boca, que é o porquê do card, e as letras não se leem no celular.',
     {'gate': 'imagens_cards.imagens_legiveis', 'nao_mecanizavel': 'Rótulo por abreviatura e borrão de compressão passam no tamanho em pixels, mas não ensinam.',
      'indicacao': 'Histologia: preferir lâmina com o alvo destacado e nomeado por extenso (Kenhub) a micrografia com abreviaturas de legenda.',
      'exemplo': 'Junqueira 14-12b (C, E, LN, GC) → Kenhub cripta tonsilar em verde rotulada'},
     {'texto': 'Micrografia com o alvo indicado só por abreviatura de legenda, sem nome e com borrão de compressão', 'dimensao': 'imagem'},
     {'como_melhorou': 'Cripta destacada e nomeada.', 'evidencia': {'comando:imagem': 'lâmina Kenhub aberta'}, 'validacao_davi': SEM},
     midia=['coment2011b-kh-cripta-tonsilar.jpg'], familia='atlas-ilegivel')

# 12 --------------------------------------------------------------- septo urorretal (NEGRITO)
n = 1794322620145
T = 'In the embryo, the urorectal septum separates the cloaca into a <u>ventral</u> {{c1::<b>urogenital sinus</b>}} and a <u>dorsal</u> {{c2::<b>anorectal canal</b>}}'
E = ('The ventral part gives rise to the <b>bladder</b> and most of the urethra<br>The dorsal part forms the <b>rectum</b> and upper anal canal<br><br>'
     + PT(('urogenital sinus', 'seio urogenital'), ('anorectal canal', 'canal anorretal')) + IMG('bc10-cloaca-septacao.png') + '<br><br>')
item(n, {'Text': T, 'Extra': E}, 'corrigido', [], {}, True, {'tipo': 'T3', 'nid': '1792175047836'},
     {'lacunas': [{'resposta': '<b>urogenital sinus</b>', 'pista': 'separates the cloaca into a ventral', 'alternativa': 'allantois', 'porque_nao': 'A alantoide sai da cloaca para o pedículo do embrião; a metade ventral que o septo separa é o seio urogenital.'},
                  {'resposta': '<b>anorectal canal</b>', 'pista': 'and a dorsal', 'alternativa': 'rectum', 'porque_nao': 'O reto é o derivado definitivo; o compartimento dorsal recém-separado é o canal anorretal, que dá reto e canal anal superior.'}],
      'destaques': {'Text': [{'trecho': 'urogenital sinus', 'funcao': 'Nome a lembrar em negrito na lacuna; a pista ventral fica sublinhada.'},
                             {'trecho': 'anorectal canal', 'funcao': 'Nome a lembrar em negrito na lacuna; a pista dorsal fica sublinhada.'}],
                    'Extra': [{'trecho': 'bladder', 'funcao': 'Gancho do derivado ventral, que liga o seio urogenital à bexiga.'},
                              {'trecho': 'rectum', 'funcao': 'Gancho do derivado dorsal, que liga o canal anorretal ao reto.'},
                              {'trecho': 'Em português', 'funcao': 'Rótulo do bloco de tradução dos dois termos-resposta em inglês (regra F5).'}]},
      'clareza': 'Embriologia dita na frente, agente (septo) visível, pistas ventral e dorsal sublinhadas, nomes em negrito nas lacunas; verso com o derivado de cada lado em linhas.'},
     'O negrito estava no agente (urorectal septum) e nada destacava ventral × dorsal, que é o que separa as duas respostas; faltava também dizer que é embriologia.',
     {'gate': 'excesso_negrito', 'nao_mecanizavel': 'Se o negrito está no discriminante (ventral × dorsal) é julgamento.',
      'indicacao': 'Par que se opõe: sublinhar o critério de cada lado e pôr os nomes em negrito.',
      'exemplo': 'The <b>urorectal septum</b> … ventral {{c1::urogenital sinus}} → <u>ventral</u> {{c1::<b>urogenital sinus</b>}}'},
     {'texto': 'Negrito no agente comum enquanto o critério que separa as duas respostas (ventral × dorsal) fica sem destaque', 'dimensao': 'negrito_sublinhado'},
     {'como_melhorou': 'Destaque no discriminante e nos nomes; tradução no verso.', 'evidencia': {'negrito': 'padrão das edições de Davi'}, 'validacao_davi': SEM},
     familia='negrito-pista-nome')

# 13 --------------------------------------------------------------- corpo geniculado lateral (comentário)
n = 1794421451626
E = 'It relays retinal input through the optic radiation to the visual cortex of the calcarine sulcus<br>"<b>L</b>ateral = <b>L</b>ight", "<b>M</b>edial = <b>M</b>usic"<br><br><img src="kh-corpus-geniculatum-laterale.jpg" style="' + ST + '"><br><br>'
item(n, {'Extra': E}, 'corrigido', ['comentario'],
     {'comentario': {'motivo': 'Verso era metatexto (as the professor says) com regra de altura; agora diz para onde o corpo geniculado lateral manda a informação (radiação óptica → córtex do sulco calcarino) e recupera o mnemônico do AnKing original.'}},
     False, {'tipo': 'T5', 'nid': '1791625434333'}, {},
     'Na tradução do AnKing o Extra original (Lateral = Light, Medial = Music) foi trocado por uma frase atribuída ao professor, sem o porquê.',
     {'gate': '', 'nao_mecanizavel': 'Metatexto (as the professor says) só se reconhece lendo o verso.',
      'indicacao': 'Verso de núcleo de relé diz de onde vem e para onde vai a informação; mnemônico do AnKing preservado.',
      'exemplo': 'Lateral = eye (higher)…, as the professor says → relays … to the calcarine cortex + Lateral = Light'},
     {'texto': 'Verso com metatexto sobre a aula ou o professor em vez do fato e do porquê', 'dimensao': 'verso'},
     {'como_melhorou': 'Verso com destino e mnemônico.', 'evidencia': {'comando:comentario': 'AnKing 1481418712049 lido'}, 'validacao_davi': SEM},
     familia='verso-porque')
AK.append(dict(nid=n, fonte='AnKing 1481418712049', campo='Extra', antes=IT[n]['antes_campos']['Extra'], depois=E, motivo='comando de comentário: mnemônico original de volta + destino pela radiação óptica'))

# 14 --------------------------------------------------------------- cápsula interna (imagem)
n = 1794421452253
E = 'A small lacunar infarct there gives pure motor hemiparesis<br><br>' + IMG('coment2011b-kh-corticoespinal-capsula.jpg') + '<br><br>'
item(n, {'Extra': E}, 'corrigido', ['imagem'],
     {'imagem': {'motivo': 'A figura do AnKing mostrava os ramos da cápsula interna e o território da artéria cerebral média, mas não as fibras corticoespinais; entrou o recorte do Kenhub com o trato corticoespinal descendo do córtex motor e passando pela perna posterior.',
                 'inspecao': 'khatlas-693 (trato corticoespinal), recorte 705x510: Motor cortex, Corona radiata, Corticospinal tract, Posterior limb of internal capsule; letra ~25 px, legível a 390 px.', 'layout_alterado': True}},
     False, {'tipo': 'T6', 'nid': '1790981521328'}, {},
     'A figura do AnKing ilustrava outra relação (território da ACM e partes da cápsula) e não o trajeto das fibras que o card cobra.',
     {'gate': 'imagens_cards.imagens_batem', 'nao_mecanizavel': 'Figura que mostra a estrutura de chegada mas não o que passa por ela exige ler a frase.',
      'indicacao': 'Card de trajeto: a figura mostra o feixe passando pela estrutura, não só a estrutura.',
      'exemplo': 'cápsula interna com território da ACM → trato corticoespinal pela perna posterior'},
     {'texto': 'Card de trajeto com figura que mostra a estrutura mas não o feixe que passa por ela', 'dimensao': 'imagem'},
     {'como_melhorou': 'Figura do trajeto.', 'evidencia': {'comando:imagem': 'khatlas-693 recortado'}, 'validacao_davi': SEM},
     midia=['coment2011b-kh-corticoespinal-capsula.jpg'], familia='imagem-sem-relacao')
AK.append(dict(nid=n, fonte='AnKing (Kaplan Neuroscience)', campo='Extra', antes=IT[n]['antes_campos']['Extra'], depois=E, motivo='comando de imagem: figura da ACM trocada pelo trajeto corticoespinal do Kenhub'))

# 15 --------------------------------------------------------------- mesotélio (comentário + imagem)
n = 1794688531431
T = 'O <b>peritônio</b> é revestido por um epitélio pavimentoso simples que mantém o líquido de <u>deslizamento das vísceras</u>: o {{c1::<b>mesotélio</b>}}'
E = 'Its flat cells keep a thin serous film, so organs glide as the gut moves<br>Pleura and pericardium share this lining<br><br>' + IMG('coment2011b-kh-mesotelio-peritonio.jpg') + '<br><br>'
item(n, {'Text': T, 'Extra': E}, 'corrigido', ['comentario', 'imagem'],
     {'comentario': {'motivo': 'O verso descrevia camadas (parietal × visceral); agora diz por que o mesotélio importa (filme seroso que faz as vísceras deslizarem) e onde mais ele está.'},
      'imagem': {'motivo': 'O card não tinha figura; entrou lâmina do Kenhub com o mesotélio do peritônio visceral destacado em verde sobre o conjuntivo.',
                 'inspecao': 'Kenhub histologia, mesothelium of the visceral peritoneum, recorte ampliado 800x587: linha verde de células achatadas na superfície; alvo visível a 390 px (sem rótulo).', 'layout_alterado': True}},
     True, {'tipo': 'T5', 'nid': '1792659604802'},
     {'lacunas': [{'resposta': '<b>mesotélio</b>', 'pista': 'epitélio pavimentoso simples que mantém o líquido de deslizamento das vísceras',
                   'alternativa': 'endotélio', 'porque_nao': 'Endotélio é o epitélio pavimentoso simples dos vasos; o que reveste a serosa e mantém o líquido entre as vísceras é o mesotélio.'}],
      'destaques': {'Text': [{'trecho': 'peritônio', 'funcao': 'Objeto do card: situa a serosa de que se fala.'},
                             {'trecho': 'mesotélio', 'funcao': 'Nome a lembrar em negrito na lacuna; a função (deslizamento) fica sublinhada como pista.'}], 'Extra': []},
      'clareza': 'Sem ponto e vírgula: uma frase com o órgão, o tipo de epitélio e a função que levam ao nome no fim; verso com o porquê.'},
     'O verso só nomeava as camadas, sem o porquê; o card não tinha figura de um conceito visual (epitélio) e a frente juntava duas frases com ponto e vírgula.',
     {'gate': '', 'nao_mecanizavel': 'Se o verso explica ou só descreve exige leitura.',
      'indicacao': 'Card de tecido: verso diz o que o tecido faz por ser assim; figura com o alvo destacado.',
      'exemplo': 'parietal layer lines the wall… → flat cells keep a thin serous film, so organs glide'},
     {'texto': 'Verso descreve partes ou camadas sem dizer para que servem nem por quê', 'dimensao': 'verso'},
     {'como_melhorou': 'Verso com função e figura.', 'evidencia': {'comando:comentario': 'verso reescrito', 'comando:imagem': 'Kenhub mesotélio'}, 'validacao_davi': SEM},
     midia=['coment2011b-kh-mesotelio-peritonio.jpg'], familia='verso-porque')

# 16 --------------------------------------------------------------- drenagem do líquido peritoneal (escrita)
n = 1794688544363
T = 'Pela <u>gravidade</u>, o líquido peritoneal do andar inframesocólico desce à pelve pelos sulcos {{c1::<b>paracólicos</b>}} e pelo espaço infracólico {{c1::<b>esquerdo</b>}}'
E = 'The oblique root of the mesentery closes the right infracolic space below<br>In women it pools in the rectouterine pouch, the lowest point<br><br><img src="nebli-uc08-an13-fig18-drenagem.png" style="' + ST + '"><br><br>'
item(n, {'Text': T, 'Extra': E}, 'corrigido', ['escrita'],
     {'escrita': {'motivo': 'Frente dizia divisão esquerda do andar inframesocólico (expressão que a lâmina não usa como nome) com lacuna num lado sem o porquê; agora diz espaço infracólico (nome da lâmina 17), cobra também os sulcos paracólicos e o verso explica por que o direito não drena.'}},
     True, {'tipo': 'T2', 'nid': '1792713403703'},
     {'lacunas': [{'resposta': '<b>paracólicos</b>', 'pista': 'desce à pelve pelos sulcos', 'alternativa': 'paravesicais', 'porque_nao': 'As fossas paravesicais já estão na pelve; os canais verticais que levam o líquido do abdome até ela, ao lado dos colos, são os sulcos paracólicos.'},
                  {'resposta': '<b>esquerdo</b>', 'pista': 'espaço infracólico', 'alternativa': 'direito', 'porque_nao': 'O espaço infracólico direito é fechado embaixo pela raiz oblíqua do mesentério; só o esquerdo se abre direto para a pelve (lâmina 18).'}],
      'destaques': {'Text': [{'trecho': 'paracólicos', 'funcao': 'Nome a lembrar em negrito na lacuna; a causa (gravidade) fica sublinhada.'},
                             {'trecho': 'esquerdo', 'funcao': 'Lado a lembrar em negrito na lacuna, mesmo índice dos paracólicos porque são o mesmo trajeto.'}], 'Extra': []},
      'clareza': 'Causa (gravidade) e origem (andar inframesocólico) visíveis, as duas vias da lâmina 18 no mesmo índice; o porquê do lado esquerdo vai ao verso.'},
     'A frente copiava a lâmina (divisão esquerda) e punha a lacuna num lado sem nada que o explicasse, o que é chute de 50%; o porquê (raiz do mesentério) não aparecia.',
     {'gate': '', 'nao_mecanizavel': 'Lacuna binária (direito/esquerdo) sem mecanismo exige leitura do card como aluno.',
      'indicacao': 'Lacuna de lado (direito/esquerdo) só com o mecanismo que decide o lado no card, na frente ou no verso.',
      'exemplo': 'pela divisão {{c1::esquerda}} → sulcos {{c1::paracólicos}} e espaço infracólico {{c1::esquerdo}} + raiz do mesentério no verso'},
     {'texto': 'Lacuna binária (lado, mais/menos) sem o mecanismo que decide a resposta em nenhum lugar do card', 'dimensao': 'lacuna'},
     {'como_melhorou': 'Trajeto completo com o porquê.', 'evidencia': {'comando:escrita': 'lâminas 17-18 da aula (lista L18)'}, 'validacao_davi': SEM},
     familia='verso-porque')

# 17 --------------------------------------------------------------- células do líquido peritoneal (escape comentário)
n = 1794688544613
E = 'Fluid rises with breathing to the diaphragmatic lymphatics, so these cells meet whatever leaks from the gut<br>Neutrophils pour in only once peritonitis starts<br><br>'
item(n, {'Extra': E}, 'corrigido', ['comentario'],
     {'comentario': {'motivo': 'O verso da manhã dava a composição (filtrado de plasma) e o vizinho, mas não por que macrófagos e linfócitos estão ali; agora diz o caminho do líquido (sobe com a respiração aos linfáticos do diafragma) e o que essas células encontram.'}},
     False, {'tipo': 'T1', 'nid': '1791625434983'}, {},
     'A manhã moveu para o verso a composição que saiu da frente (água, proteínas, eletrólitos): foi reorganização, não explicação. Davi marcou w de novo porque o verso continuava sem responder por que há células de defesa no líquido.',
     {'gate': '', 'nao_mecanizavel': 'Verso que recebe o que saiu da frente parece mudança mas não responde por quê; só a leitura pega.',
      'indicacao': 'Ao cortar algo da frente, não despejar no verso: o verso responde a pergunta que a frente deixa (por que essas células, o que fazem).',
      'exemplo': 'It is a plasma filtrate… → Fluid rises with breathing to the diaphragmatic lymphatics, so these cells meet whatever leaks from the gut'},
     {'texto': 'Verso recebe a informação cortada da frente (composição, lista) em vez de explicar o fato cobrado', 'dimensao': 'verso'},
     {'como_melhorou': 'Verso com o porquê e o trajeto do líquido (lâmina 18).', 'evidencia': {'comando:comentario': 'verso reescrito'}, 'validacao_davi': SEM},
     familia='verso-porque')

# 18 --------------------------------------------------------------- mesos (escape imagem)
n = 1794688823157
E = 'A double peritoneal fold carries each organ’s vessels and nerves from the posterior wall<br>The appendix has its own fold, the mesoappendix<br><br>' + IMG('coment2011b-kh-mesos-tres.png') + '<br><br>'
item(n, {'Extra': E}, 'corrigido', ['imagem'],
     {'imagem': {'motivo': 'A foto de cadáver mostrava só o mesentério e a raiz dele; o organizador cobra três mesos. Entrou a vista anterior do Kenhub (atlas 612) com mesocolo transverso, mesentério e mesocolo sigmoide rotulados em português nos pontos das setas do Kenhub.',
                 'inspecao': 'khatlas-612 recortado sem a coluna de rótulos, linhas inglesas apagadas, 720x798; três rótulos PT em 30 px com seta para cada meso; legível a 390 px.', 'layout_alterado': True}},
     False, {'tipo': 'T4', 'nid': '1792659588301'}, {},
     'Em 17/11 e na manhã de 20/11 a correção olhou só o negrito (pedido em texto) e deixou a figura de um meso só num organizador de três; Davi então pediu imagem.',
     {'gate': '', 'nao_mecanizavel': 'Comparar os itens do organizador com o que a figura nomeia é leitura.',
      'indicacao': 'Organizador com figura: todo item com lacuna aparece nomeado na figura.',
      'exemplo': 'foto só do mesentério → atlas com os três mesos rotulados'},
     {'texto': 'Organizador de vários itens com figura que mostra só um deles', 'dimensao': 'imagem'},
     {'como_melhorou': 'Figura com os três mesos.', 'evidencia': {'comando:imagem': 'khatlas-612 rotulado'}, 'validacao_davi': SEM},
     midia=['coment2011b-kh-mesos-tres.png'], familia='imagem-sem-relacao')

# ---------------------------------------------------------------- conferência
erros = []
for p in PROPS:
    it = IT[p['nid']]
    rb = dict(it['antes_campos']); rb.update(p['campos'])
    cmds = [c for t in it['tipos'] if t.startswith('comando:') for c in t[8:].split(',')]
    e = comandos_cumpridos(it['antes_campos'], rb, sorted(set(p['comandos']) & set(cmds)), p['comandos_evidencias'])
    if set(cmds) - set(p['comandos']): e.append(f'comando sem tratar {set(cmds) - set(p["comandos"])}')
    if p['reescrito']:
        rf = dict(p['revisao_feedback']); rf['sha256'] = hash_campos({k: rb[k] for k in ('Text', 'Extra') if k in rb})
        e += conferir({k: rb[k] for k in ('Text', 'Extra') if k in rb}, rf)
    if e: erros.append((p['nid'], e))
for nv in NOVAS:
    rf = dict(nv['revisao_feedback']); rf['sha256'] = hash_campos(nv['fields'])
    e = conferir(nv['fields'], rf)
    if e: erros.append((nv['key'], e))
for f in {m for p in PROPS for m in p['midia']}:
    assert (P / 'img' / f).is_file(), f
print('erros:', erros)
(P / 'propostas-G3.json').write_text(json.dumps(PROPS, ensure_ascii=False, indent=1))
(P / 'novas-G3.json').write_text(json.dumps(NOVAS, ensure_ascii=False, indent=1))
(P / 'relatorio-anking-G3.json').write_text(json.dumps(AK, ensure_ascii=False, indent=1))
print(len(PROPS), 'propostas;', len(NOVAS), 'novas;', len(AK), 'AnKing')
