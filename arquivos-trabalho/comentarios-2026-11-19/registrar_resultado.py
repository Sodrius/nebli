"""Reconcilia a rodada com o Anki vivo e grava evidência por nota."""
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import re

from restaurar_io import A, PASTA, campos, dump, ler, notas
from nebli.rodada_comentarios import pendencias
from nebli.revisao_feedback import texto

p1 = ler('lote-1/propostas-comentarios.json')
p2 = ler('lote-2/propostas-comentarios.json')
p3 = ler('propostas-comentarios.json')
propostas = p1 | p2 | p3
bloqueados = {}
for name in ('lote-1/decisoes-editoriais.json','lote-2/decisoes-editoriais.json','decisoes-editoriais.json'):
    bloqueados.update(ler(name)['bloqueados'])

IND_IO = ('Verificar a existência exata da figura e das máscaras dos dois lados, incluindo maiúsculas')
IND_IMAGEM = ('Toda figura, de autoria ou acervo adaptado, deve ocupar espaço útil e mostrar o alvo')
IND_TEXTO = ('A frente usa uma afirmação ou pergunta natural com contexto e ação que discriminem a resposta')
IND_VERSO = ('O Extra responde por que ou como o fato ocorre, com cadeia causal curta')
IND_ELOGIO = ('Registrar o estado explicitamente elogiado como exemplar, com trecho literal e dimensão')
IND_CONTEUDO = ('Deduzir a resposta pelo conteúdo que o card ensina')
IND_ASSETS = ('Em IO, verificar a existência exata da figura e das máscaras dos dois lados')
IND_ORG = ('O organizador compara pelo mesmo critério concreto em cada linha e cobra o termo essencial')

def texto_indicacao(it, p):
    tipos = '|'.join(it['tipos'])
    if it['nid'] in (1792338878331,1792351068777,1792572870733):
        return IND_ASSETS,'io_render.referencias_ausentes','Referência Q8 sem arquivo → nome exato e seta do alvo recuperada.'
    if p and p['estado']=='visto':
        return IND_ELOGIO,None,'Elogio à edição → versão aprovada e dimensão registradas.'
    if p and (p['estado'].startswith('depende') or p['cobertura']):
        return IND_ORG,None,'Conceito citado → cada relação ligada a uma frente viva.'
    if 'imagem' in tipos or 'MascaraP' in (p or {}).get('campos',{}) or 'Imagem' in (p or {}).get('campos',{}):
        return IND_IMAGEM,None,'Figura genérica ou pequena → painel focalizado e conferido a 390 px.'
    if p and p.get('reescrito') or 'escrita' in tipos or ('negrito' in it['fala'].lower()):
        return IND_TEXTO,'revisao_feedback.conferir','Pista genérica ou destaque disperso → critério recuperável visível.'
    return IND_VERSO,None,'Verso genérico → relação ou mecanismo específico com a fonte.'

def motivo_pendente(it, p, rec, aberto):
    nid = str(it['nid'])
    tipos = aberto.get('tipos', it['tipos'])
    if 'bandeira-vermelha' in tipos:
        return 'Bandeira vermelha anterior à rodada. Histórico e backups consultados desde 17/11 não têm a cor precedente.'
    if any(k in it.get('aula','') for k in ('uc03-imunologia-72-','uc07-anatomia-06-meninges-')):
        return 'Aula com outro executor no ESTADO-ATUAL. Reparo técnico de arquivos foi verificado em separado quando pertinente.'
    if (m := rec['pendentes'].get(nid)) and 'Só parte' not in m:
        return m
    if nid in bloqueados:
        return bloqueados[nid]
    if it['nid'] in (1794491888167,1794491888419,1794491889492,1794491894709,1792330252735):
        return 'A fala abrange o deck inteiro. A varredura por CID e ajustes pontuais foram feitos, mas a revisão editorial da aula e a pesquisa de cobertura ainda não foram integralmente demonstradas.'
    if any('multiplos' in t for t in tipos):
        return 'Comando R segue ativo. A marcação inclui dimensões que exigem conferência adicional além das alterações comprovadas.'
    if any('imagem' in t for t in tipos):
        imgs = [m[0] for k,v in it['antes_campos'].items() if k in ('Text','Extra','Image','Imagem','Remarks') for m in re.finditer(r'<img\b[^>]*>',v,re.I)]
        return ('O pedido de figura permanece. A imagem da abertura foi localizada, mas a substituição ainda precisa de evidência visual do alvo a 390 px.'
                if imgs else 'A nota ainda precisa de figura real que mostre exatamente o mecanismo ou a relação cobrada.')
    if p and p.get('estado')=='parcial':
        return p['motivo']+' Ainda falta resolver integralmente o pedido.'
    return 'Nesta versão, a correção de texto ou do Extra ainda não tem aprovação editorial e comparação final com a nota viva.'

def registrar(sync):
    rodada = ler('RODADA.json')
    aplic = ler('aplicacao-comentarios.json')
    scan = ler('varredura-similares.json')
    atuais = pendencias(A)
    vivos = notas(i['nid'] for i in rodada['itens'])
    gosteis = {e['nota']:e for e in ler('gosteis-comentarios.json')}
    run_date = '19/11/2026'
    anti, positivos, anking, exemplares = {}, {}, [], []
    fichas = []
    plano_io = ler("io-plano.json")["notas"]
    filhos = ler("lote-1/novos-comentarios.json")

    for it in rodada['itens']:
        nid, key = it['nid'], str(it['nid'])
        p = propostas.get(key)
        receipt = aplic['aplicados'].get(key)
        o = atuais.get(nid)
        live = vivos.get(nid)
        depois = campos(live) if live else {}
        echo = it['antes_campos']
        antes = texto(echo.get('Text',echo.get('Nome PT',echo.get('Header',''))))
        indicacao, gate, exemplo = texto_indicacao(it,p)
        cids = scan['escopos'].get(key,[])
        inspecionados = sorted({scan['cards'][str(cid)]['nid'] for cid in cids})
        io_plano = plano_io.get(key)
        io_aplicado = io_plano is not None and all(depois.get(k)==v for k,v in io_plano['depois'].items())
        motivo = p['motivo'] if p and receipt else ('As duas máscaras voltaram da recuperação de mídia.' if io_aplicado else '')
        estado = ('visto' if p and receipt and p['estado']=='visto' else
                  'ja_atendido_conferido' if p and receipt and p['estado']=='ja_atendido' else
                  'aplicado_conferido' if receipt and not o else 'pendente')
        motivo_aberto = motivo_pendente(it,p,aplic,o or {}) if o else ''
        dat = gosteis.get(nid)
        validacao = ('aprovado' if (dat and dat['confere_vivo']) or 'melhorei' in it['fala'].lower()
                    else 'reprovado' if it['fala'] and not re.search(r'\b(bom card|gostei)\b',it['fala'].lower()) else 'sem_validacao')
        if validacao=='aprovado' and dat and dat['confere_vivo']:
            comprovante = f"X ativo no CID {dat['card']} em {dat['em']}, hash da versão de abertura."
        else:
            comprovante = it['fala'] if validacao!='sem_validacao' else ''
        evidencias = {t: (motivo_aberto if o and t in o['tipos'] else motivo or 'Conferência dos campos e marcações no Anki.')
                  for t in it['tipos']}
        frentes = [{'nid':id,'relacao':p.get('motivo')} for id in p['cobertura']] if p and receipt else []
        for new in filhos:
            if new['parent']==nid and new['key'] in aplic['novos']:
                frentes.append({'nid':aplic['novos'][new['key']], 'relacao':new['alvo'],'frente':texto(new['Text'])})
        it['memoria'] = {
            'estado':estado if not o else 'pendente',
            'como_melhorou':motivo,
            'evidencia':evidencias,
            'validacao_davi':validacao,
            'validacao_davi_evidencia':comprovante,
            'frentes_cobertura':frentes,
            'comandos_ativos':[t for t in (live or {}).get('tags',[]) if t.startswith('NEBLI::comando::')],
            'bandeira_vermelha_ativa':bool(o and 'bandeira-vermelha' in o['tipos']),
        }
        it['depois_campos']=depois
        it['familia'] = 'oclusão / mídia' if gate=='io_render.referencias_ausentes' else 'pedido da nota'
        it['similares']={'busca':'Inventário por CID em todo deck atual, irmãos e tag de aula, com varredura global das mídias dos IOs.',
             'nids':inspecionados, 'corrigidos':sorted(set(inspecionados)&set(map(int,plano_io)))
                            if gate=='io_render.referencias_ausentes' else [],
             'criterio':scan['criterio']}
        # A causa do caso continua aberta quando a análise foi só mecânica.
        it['causa']=motivo if len(motivo)>=40 else ''
        it['prevencao']={'gate':gate or '', 'indicacao':indicacao,'exemplo':exemplo,
                         'nao_mecanizavel':'A validade da explicação, do alvo anatômico ou da aprovação exige julgar a própria nota e sua fonte.' if not gate else ''}
        it['corrigido']=True if not o and receipt else 'pendente: '+(motivo_aberto or 'dependente de evidência de resolução')
        it['reescrito']=bool(receipt and p and p['reescrito'])
        it['modelo']=p['modelo'] if it['reescrito'] else {}
        it['tab']='pendente: geração pausada por Davi (F-20261119-CLAUDE-01)' if it['reescrito'] else ''
        if receipt and p:
            it['revisao_feedback']=p['revisao_feedback']
            it['comandos_evidencias']=p['comandos']
            if p['estado']=='visto':
                positivos[nid] = p['motivo']
            else:
                anti[nid] = p['motivo'] + (f' {motivo_aberto}' if motivo_aberto else '')
            if live and any(t.casefold()=='nebli::origem::anking'.casefold() for t in live['tags']):
                diff = {k: {'antes':echo.get(k,''), 'depois':depois[k]} for k in p['campos'] if depois[k]!=echo.get(k,'')}
                if diff:
                    anking.append({'nid':nid,'modelo':live['modelName'],'fonte':p['fonte'] or 'AnKing vivo, cópia NEBLI e contexto da aula',
                                   'motivo':p['motivo'],'campos':diff})
        if it['fala'] and antes and (it['nid'] in (1794495625017,1794499366660,1794499367757,1792338878331)):
            exemplares.append({'nid':nid,'frente':antes,'verso':texto(echo.get('Extra','')),'feedback': 'bom card' if nid==1794495625017 else it['fala'],
                'dimensao':'imagem' if nid==1792338878331 else 'escrita',
                'proveniencia':f'19/11, RODADA.json, antes_campos de {nid}',
                'rotulo':'defeito' if nid==1792338878331 else 'bom','particao':'reservado'})
        fichas.append({'nid':nid,'aula':it['aula'],'estado':it['memoria']['estado'],'tipos_restantes':o['tipos'] if o else [],
                       'pendencia':motivo_aberto,'motivo':motivo})
    rodada['sync']=sync
    rodada['fechamento_conferido_em']=datetime.now().isoformat()
    dump('RODADA.json',rodada)
    dump('pendencias-reais.json', [f for f in fichas if f['tipos_restantes']])
    dump('RELATORIO-ANKING-CORRECOES.json',anking)
    dump('revisor-mestre-feedback.json',exemplares)
    dump('casos-documentacao.json',{'notas':anti,'exemplares':positivos})
    dump('resumo-conferido.json',{
          'abertas_na_rodada':len(rodada['itens']),'restantes':len(atuais),
          'baixadas':sum(not f['tipos_restantes'] for f in fichas),'notas_conferidas':len(aplic['aplicados']),
          'alteradas':sum(f['estado']=='aplicado_conferido' for f in fichas),
          'novas':aplic['novos'],'associadas':sum(map(len,aplic['associados'].values())),
          'anking':len(anking),'tipos_pendentes':Counter(t for i in atuais.values() for t in i['tipos']),
          'nids_fora_da_abertura_atual':sorted(set(atuais)-set(vivos)),
          'sync':sync})

if __name__=='__main__':
    import sys
    registrar('--sync-confirmado' in sys.argv)
