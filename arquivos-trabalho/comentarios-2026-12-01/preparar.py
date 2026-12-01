import json,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki
from nebli import varredura_lateral as v
P=Path(__file__).resolve().parent
r=json.loads((P/'RODADA.json').read_text())
apr={
'MEMORY.md':['A nota em tela e todos seus irmãos ficam fora de cada lote; sync depende de o Anki estar ocioso, mesmo no fechamento.','Uma remarcação depois de CORRIGIDO exige voltar à dimensão original e comprovar mudança nela antes de encerrar.'],
'flashcards/projeto/MODELOS-AUTORAL.md':['O elogio ao vai e volta valida a operação de recuperação; não dispensa conferir separadamente a verdade anatômica de cada par.','A regra vigente põe resposta em negrito dentro do cloze e a pista em sublinhado, apesar de exemplos históricos dizerem o contrário.'],
'flashcards/projeto/GUIA-4-AULA.md':['A fonte define o conjunto que o organizador promete; relações distribuídas em notas não substituem a visão geral pedida.','Associadas contam na conferência do recorte vivo; só criar uma nota após verificar que a relação ainda não é recuperada.'],
'flashcards/projeto/EXECUCAO-DECK-AULA.md':['Uma prevenção funcional precisa reprovar o erro concreto e ter teste; um registro preenchido não atesta qualidade do julgamento.','A conferência depois de instalar deve comparar os campos efetivos e as relações prometidas, preservando imagens nas reescritas.']}
(P/'exemplares-lidos.json').write_text(json.dumps({'leitura_aprendizados':apr},ensure_ascii=False,indent=2))
# Critérios da rodada; diagnóstico final de cada família será consolidado após rever as propostas.
crit={
'imagem':('Figura ausente ou que não mostra o alvo específico do cloze, repetida sem ganho ou ilegível a 390 pixels.','imagem'),
'destaques':('Resposta sem destaque no cloze ou pista visual genérica, excessiva, sem discriminar a relação cobrada.','negrito_sublinhado'),
'verso':('Verso repete a frente sem explicar a causa da resposta, a consequência ou o contraste que o comentário pede.','verso'),
'escrita':('Frente com alvo lateral, oração ambígua ou duas relações independentes, sem pista suficiente para resposta única.','lacuna'),
'elogio':('Alteração posterior de card elogiado que apaga o atributo concreto ou a estrutura de recuperação aprovada por Davi.','preservacao')}
for i in r['itens']:
 t=' '.join(i['tipos'])
 fam='imagem' if 'imagem' in t else 'destaques' if 'destaques' in t else 'verso' if 'comentario' in t and not i['fala'] else 'escrita'
 if i['fala'] in ('TOPPPPPPP','AGORA FICOU TOP'): fam='elogio'
 i['familia']=fam
 i['criterio_lateral']=dict(zip(('texto','dimensao'),crit[fam]))
(P/'RODADA.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
# Inventário via AnkiConnect: nenhuma abertura SQLite da coleção viva.
A=Anki(); cs=A('findCards',query='deck:NEBLI*'); caminhos={}
for j in range(0,len(cs),1000):
 chunk=cs[j:j+1000]; ds=A('getDecks',cards=chunk); ns=A('cardsToNotes',cards=chunk)
 # cardsToNotes deduplica; mapear com notesInfo que também fornece os irmãos, sem ler SQLite.
 for n in A('notesInfo',notes=ns):
  for nome,cids in ds.items():
   if set(n['cards']).intersection(cids):
    caminhos.setdefault(n['noteId'],re.sub(r' \([0-9|]+\)','',nome).split('::')); break
reg=v.carregar(); novos=v.registrar_criterios(reg,P,r); ids=[i['nid'] for i in r['itens']]
fila=v.ordenar(reg,caminhos,[caminhos[n] for n in ids if n in caminhos],excluir=ids)
reg['fila']={'gerada_em':v._agora(),'rodada':P.name,'alvos':ids,'ordem':[x['nid'] for x in fila]}; v.salvar(reg)
d={'criterios':reg['criterios'],'criterios_novos':[c['id'] for c in novos],'obrigatorios':[x['nid'] for x in fila[:300]],'lote':fila[:300],'restante':len(fila)-300,'fonte':'AnkiConnect getDecks/notesInfo; sem SQLite vivo'}
(P/'varredura-fila.json').write_text(json.dumps(d,ensure_ascii=False,indent=1))
ns=[]
for j in range(0,300,100): ns+=A('notesInfo',notes=d['obrigatorios'][j:j+100])
(P/'varredura-notas.json').write_text(json.dumps(ns,ensure_ascii=False,indent=1))
print(len(cs),'cards no inventário;',len(ns),'notas laterais coletadas')
