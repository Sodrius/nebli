import json, sys, collections
sys.path.insert(0, '.')
import plano

def P(gate='', nao='', ind='', ex=''):
    return dict(gate=gate, nao_mecanizavel=nao, indicacao=ind, exemplo=ex)

FAM = {
 'verso-sem-porque': ("O verso foi escrito como descrição ou ressalva e não como o mecanismo que explica a frente; faltou perguntar por que é assim e o que causa.",
   P(nao='Julgar se o verso explica o porquê exige ler o conteúdo; o revisor calibrado cobra isso (C3).', ind='Verso de 1–3 linhas com o porquê ou a consequência que a frente não diz; número na frente pede o mecanismo do número (exemplar 1792753611767).', ex='1792753611767: ressalva sobre HBsAg → resposta T CD8 forte no adulto × tolerância no recém-nascido.')),
 'verso-longo': ("Verso com 3–5 frases de ressalva (generally, not, rather than), sem o elo causal principal; precisão defensiva no lugar do que ensina.",
   P(gate='nebli.lint_cards (verso > 51 palavras reprova)', ind='Verso profundo mas pequeno: uma linha causal e, se preciso, uma de vizinho; ressalva lateral vai ao Tab.', ex='1791630179020: PKR/OAS/eIF2α em 45 palavras → dsRNA parece replicação viral, PKR para a tradução; por isso siRNA curto.')),
 'imagem-ausente': ("Card de conceito visual entrou sem figura; a busca não olhou a lâmina da aula nem o AnKing original.",
   P(gate='nebli.gates_v20.g8_imagem (item T6 sem figura)', ind='Toda relação espacial, curva ou estrutura sai com figura real recortada no alvo (lâmina da aula > AnKing original > atlas Kenhub), conferida a 390 px.', ex='1793986733589 vWF: sem figura → lâmina 9 da aula recortada na adesão GpIb–vWF–colágeno.')),
 'imagem-ruim': ("Figura escolhida por nome ou por ser da aula, sem conferir se mostra o alvo e se é legível (título do slide, recorte cortado, foto genérica).",
   P(gate='nebli.imagens_cards.imagens_legiveis', ind='Abrir cada figura antes de entrar; recortar sem título nem logotipo; alvo do card visível e nomeado.', ex='1792173500395: lâmina com título e duas fotos → só a foto do Rhizopus com hifa vegetativa e esporangióforo.')),
 'imagem-repetida': ("O mesmo esquema foi reaproveitado em vários cards da aula por ser o primeiro achado; não havia conferência de repetição por deck.",
   P(gate='nebli.revisor_entrada (figura repetida no deck)', ind='No deck, cada card leva figura diferente; variar com atlas rotulado do Kenhub, cadáver e lâmina.', ex='4c4240…jpg em 6 cards da aula 06 → 3030 sagital, 516 superior, 169 corte, VJI, 648 vista superior.')),
 'imagem-errada': ("Figura do Kenhub escolhida pelo nome do arquivo, sem olhar a estrutura destacada.",
   P(nao='Saber se a figura mostra a estrutura certa exige olhar a imagem.', ind='Conferir a estrutura destacada e o rótulo antes de usar figura do Kenhub em card teórico.', ex='1792696996782: bulbo superior destacado → atlas do tronco com a fossa romboide nomeada.')),
 'io-comentario': ("Os IO do Kenhub foram instalados só com figura e nome; o pipeline UC07 não tinha comentário no verso do IO.",
   P(gate='nebli.io_comentario verificar (todo IO com linha no padrão) e problemas(), com teste', ind='Todo IO tem uma linha AnKing de função ou relação embaixo (MODELOS C3b).', ex='Corpo caloso: frase longa com landmark → Largest <b>commissure</b>: links the two cerebral hemispheres.')),
 'io-trocar-kenhub': ("IO feito com figura de livro e pergunta escrita, havendo figura do Kenhub da mesma estrutura.",
   P(nao='Escolha de figura; a regra do comando ficou registrada.', ind='Em IO, comando de escrita = trocar pela figura e máscara do Kenhub (C5).', ex='1792328884293: figura do Machado com pergunta → kh-arachnoidea-mater-spinalis com máscara u7.')),
 'io-seta-errada': ("A seta do IO não aponta o grupo nuclear mediano; faltou conferência visual da ponta da seta.",
   P(nao='Ponta da seta exige olhar a figura.', ind='Conferir a ponta da seta no próprio tecido; sem figura certa, retirar o IO.', ex='1792345989291 retirado (suspenso, NEBLI::retirado::seta-errada).')),
 'organizador-pedido': ("O deck tinha os avulsos, mas não o card que junta o conjunto ou o passo a passo.",
   P(gate='nebli.qualidade_comentarios.organizador_adicional', ind='Pedido de organizador em comentário cria nota nova e preserva a anterior.', ex='CRISPR: avulsos de guide RNA e template → organizadores de componentes e de passos.')),
 'card-pedido': ("Faltava card de contraste entre vizinhos que se confundem (H1 × H2).",
   P(nao='Ver o que falta no deck é julgamento de cobertura.', ind='Pares que se confundem ganham card de contraste (§T3).', ex='1791014715800 → card novo H1 × H2.')),
 'card-generico': ("O card cobrava um termo genérico sem o mecanismo que o situa.",
   P(nao='Saber se o card ensina um processo é julgamento.', ind='A frente carrega o mecanismo; a lacuna, o nome que ele induz (A1).', ex='1791910088199: macrophage-mediated injury → Th1/IFN-γ ativa o macrófago e os produtos matam a célula: necrose caseosa.')),
 'lacuna-inferivel': ("A lacuna era um verbo ou palavra que o resto da frase entrega.",
   P(gate='nebli.verificador_casos.forma_das_lacunas', ind='Lacuna no nome que se decora (B1, B3).', ex='1792753608341: can be {{c1::reactivated}} → the infection is {{c1::latent}}.')),
 'lacuna-longa': ("Lacuna com duas respostas e dica numérica.",
   P(gate='nebli.verificador_casos.forma_das_lacunas', ind='Duas respostas viram organizador com um critério por linha.', ex='1792176897656: {{c1::coccidioidomycosis and cryptococcosis::2}} → organizador por achado.')),
 'duas-respostas': ("A frente cabia TGF-β tanto quanto PDGF: o critério visível não era exclusivo.",
   P(nao='Unicidade semântica exige conhecimento do conteúdo.', ind='Critério que só a resposta cumpre (B2).', ex='1791983683760: stimulates fibroblast growth → released by platelets, attracts and multiplies fibroblasts.')),
 'negrito-excesso': ("Organizador com o critério inteiro em negrito em cada linha.",
   P(gate='nebli.qualidade_comentarios.excesso_negrito (linha ≥ 3 palavras e ≥ 80% em negrito), com teste', ind='Negrito só na palavra que separa a linha (C1).', ex='1792677737476: <b>Separate nucleic-acid molecules</b> → Genome split into <b>separate</b> molecules.')),
 'negrito-ruim': ("Negrito no universo genérico (dura-máter) em vez do fragmento que carrega a relação.",
   P(gate='nebli.qualidade_comentarios.excesso_negrito', ind='Negrito na palavra que carrega a relação (edições de Davi 1793784423639 e 1794245993191).', ex='1794495618774: <b>dura-máter</b> → <b>camadas periosteal e meníngea</b> … <u>se separam</u>.')),
 'negrito-davi': ("Davi corrigiu o negrito: saiu do contexto e foi para as palavras que carregam a relação, mesmo dentro da lacuna.",
   P(gate='nebli.qualidade_comentarios.excesso_negrito', ind='Edição de Davi vira Modelo (C1).', ex='1794245993191: <b>cerebelo</b>…<b>tronco</b> → {{c2::<b>medial</b>}}…{{c1::<b>bilateral</b>}}.')),
 'escrita-ponto-e-virgula': ("Duas informações coladas por ponto e vírgula, sem dizer de que vista se fala.",
   P(gate='nebli.lint_cards (ponto e vírgula na frente)', ind='Sem ponto e vírgula (B6); topografia com o ponto de vista na frente.', ex='1792696998605: limite caudal…; rostralmente… → Na vista anterior do tronco, a ponte é separada do bulbo e do mesencéfalo pelos sulcos.')),
 'escrita-longa': ("Critérios longos demais em cada linha do organizador.",
   P(gate='nebli.lint_cards', ind='Critério de 3–8 palavras por linha (C4).', ex='1794495625017: onde sangra a artéria meníngea média, num trauma do ptério → Artéria meníngea média.')),
 'verso-hifen': ("Verso escrito em tópicos com hífen e com figura que não mostrava a relação.",
   P(gate='nebli.qualidade_comentarios.verso_com_hifen (gate 7 do v20), com teste', ind='Linhas do verso sem hífen (C3).', ex='1790974689756: - Fixed to the posterior abdominal wall → They lost their mesentery…; ~1,4 mil versos autorais corrigidos.')),
}
BUSCA = {'io-comentario': 'todos os NEBLI Kenhub IO v1 e IO Enhanced do NEBLI (io_comentario.coletar)',
         'verso-hifen': 'Extra de notas tag:NEBLI::origem::Autoral com linha iniciada por hífen (1.416 achadas)',
         'imagem-repetida': 'figuras repetidas no deck da aula 06 (4c4240…jpg em 6 cards; im65-forca em 2)'}
r = json.load(open('RODADA.json'))
for it in r['itens']:
    nid = it['nid']; e = plano.EDIT.get(nid)
    if e is None:
        it['corrigido'] = 'pendente: ' + plano.SKIP_IMUNO
        it['causa'] = 'Não analisado nesta rodada: ' + plano.SKIP_IMUNO
        continue
    fam = e['familia']; c, pv = FAM[fam]
    viz = [x for x, y in plano.EDIT.items() if y['familia'] == fam and x != nid]
    it.update(familia=fam, causa=c, prevencao=pv, reescrito=bool(e.get('reescrito')),
              similares={'busca': BUSCA.get(fam, f'família {fam} nos decks desta rodada'), 'nids': viz[:20], 'corrigidos': viz[:20]})
    if e.get('reescrito'):
        it['modelo'] = {'tipo': e['modelo'][0], 'nid': e['modelo'][1]}
        it['tab'] = 'pendente: geração de Tabs em massa de outra sessão em curso (não rodar em paralelo)'
    pend = e.get('pendente_img')
    it['corrigido'] = True if not pend else f'pendente: {pend} (texto corrigido)'
json.dump(r, open('RODADA.json', 'w'), ensure_ascii=False, indent=1)
print(collections.Counter(str(x['corrigido'])[:40] for x in r['itens']))
