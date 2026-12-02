import json,re
from pathlib import Path
from nebli.lint_cards import CLOZE,plain
P=Path(__file__).parent
items=json.loads((P/'varredura-triagem.json').read_text());assert len(items)==300
props={p['nid']:p for p in json.loads((P/'destaques/propostas.json').read_text())}
C='comentarios-2026-12-01b-'
# Defeitos científicos confirmados ou defeitos semânticos diretamente visíveis.
specific={
1795185233520:('defeito','A frente afirma “only up to age6”; retinoblastoma também ocorre raramente em crianças maiores e adultos. Trocar limite absoluto por distribuição etária, preservando a relação com a retina em desenvolvimento.','https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/retinoblastoma'),
1793784427737:('defeito','A resposta “No” à1ª gravidez é absoluta: exposição anterior a sangue Rh+ ou hemorragia fetomaterna precoce permite doença já nessa gestação. A condição “mãe ainda não sensibilizada” está ausente.','https://www.merckmanuals.com/professional/pediatrics/perinatal-hematologic-disorders/perinatal-anemia'),
1794314502449:('defeito','O verso usa10:1 bactérias/células humanas como fato atual; Sender2016 reestimou números da mesma ordem. O mecanismo de resistência à colonização pode permanecer.','https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002533'),
1792347678617:('defeito','O único negrito é “Além”, palavra de transição que não discrimina a alça. A pista “aprendizado/límbica” permanece sem destaque e não situa o conjunto dos núcleos da base.',''),
1792332207900:('defeito','Com a lacuna tapada, “aloja a artéria basilar” entrega literalmente a resposta “basilar”. Sublinhado/negrito não corrige a repetição lexical.',''),
1792350100385:('defeito','Ramos “pontinos” → “ponte” deixa a raiz da resposta visível. Requer mudar a relação cobrada, não apenas o destaque.',''),
1792339403865:('defeito','O enunciado dá “nervo hipoglosso” e cobra “canal do hipoglosso”: termo já escrito entrega a resposta.',''),
1795185232353:('bom','O “always on” está condicionado à fusão oncogênica; não afirma ativação permanente do ABL normal. A pista de atividade tirosina-cinase permanece marcada.',''),
1795185232603:('bom','O “does NOT have a ligand” refere-se especificamente ao HER2 e o próprio verso explica heterodimerização com EGFR; não é o absoluto genérico disparado pelo filtro.',''),
1793875232526:('bom','S.aureus é a resposta científica abreviada, não dica com inicial; a dica é somente “organism”. “May occur” já qualifica atraso de cicatrização.',''),
1795205208801:('bom','“Only convinces together” qualifica a força da inferência epidemiológica; não proíbe exceções biológicas. O verso ressalva a comparação entre pessoas.',''),
1795688934511:('bom','A frase descreve o trajeto pré-ganglionar dos esplâncnicos maior/menor até gânglios pré-vertebrais; “only after crossing” situa a sinapse no modelo anatômico ensinado.',''),
1795119234530:('bom','O absoluto detectado descreve hábito mineralógico asbestiforme no verso; os empregos são apresentados como exposição mais comum. Não há dica de inicial nem resposta visível.',''),
1794500228456:('bom','“Only about50mL” é capacidade aproximada da vesícula, não exclusividade de produção; o verso distingue armazenamento e fluxo diário.',''),
1795223747542:('defeito','O verso contém metatexto literal “from the IDO slide, not this figure”. Deve ensinar a relação biológica, e a figura precisa ser confrontada antes de confirmar associação mastócito/PD-1.',''),
1793875232776:('defeito','O verso fala “The slide labels KGF” e da correção do rótulo da lâmina, em vez de só explicar o mecanismo. Organizador também tem pistas inteiras em negrito e seis relações por índice.',''),
1794500228832:('defeito','O verso traz “the slide calls it hypertonic”, comentário sobre fonte dentro do card. Deve apresentar diretamente a absorção isotônica e a concentração dos solutos retidos.',''),
1793784424142:('defeito','As duas respostas “minutes/hours” estão sem negrito; “slide74” ocorre só no nome da mídia e é falso positivo de metatexto. A distinção imediata/tardia permanece contextualizada.',''),
1793784426565:('defeito','“serum” está sem negrito; “slide7” é nome de mídia, falso positivo de metatexto. O verso “any normal tissue reveals them” precisa qualificação pelo antígeno tecidual.',''),
}
uncertain={
1794844457976:'“Receptor signals only while growth factor is bound” generaliza todos os receptores proto-oncogênicos; conferir classe e duração de sinalização antes de manter exclusividade.',
1794844458574:'Ausência deY527 no v-Src explica perda de regulação, mas “never off” precisa delimitar esse mecanismo, sem sugerir resistência a qualquer inibição.',
1791716418424:'“Lysosomal enzymes and acid never reach it” e “IFNγ restores...killing” são absolutos no verso; conferir persistência micobacteriana antes de trocar por garantia de esterilização.',
1794844460498:'Todos os vírus tumorais e todos os tumores tratados como exigindo décadas; conferir exceções e ajustar escopo por vírus, especialmente contexto de imunossupressão.',
1794323899219:'“Only imprinted cells leave blood there” transforma uma via de homing em exclusividade absoluta; conferir demais vias e receptores.',
1794844461001:'“Those who do take decades” é limite universal para câncer viral; conferir tempos de latência por vírus e imunossupressão.',
1795185233205:'Receptor normal “only while ligand bound” é genérico; requer limitar ao modelo de receptor/controle apresentado, considerando heterodimerização e sinal pós-ligante.',
1794844461573:'O verso infere precedência tumoral da integração clonal; distinguir integração antes da expansão clonal de prova de causalidade/início da neoplasia.',
1793986746192:'“All platelet disorders” torna o tempo de sangramento um teste universal; confirmar sensibilidade e exceções antes de manter.',
1795119236554:'“Ingestion is the only route” exclui outras exposições a aflatoxina; conferir evidência ocupacional/inhalatória e limitar ao mecanismo alimentar da aula.',
1795119235579:'A frente afirma causalidade entre constipação e câncer e o verso minimiza mecanismos biológicos; precisa conferir evidência e separar hipótese da aula de fato estabelecido.',
1794844460748:'“HIV raises risk of any tumour about threefold” universaliza uma estimativa agregada; conferir tumores específicos antes de manter “any”.',
1794323271743:'Natalizumabe é apresentado como bloqueio específico deTh17 autorreativo; mecanismo oficial é bloqueio deα4-integrinas em leucócitos, não especificidade de linhagem. Requer revisão do alvo. Fonte FDA761322s000lbl.pdf.',
1791630909341:'Verso do tubo germinativo atribui o teste a esporos e generaliza brotamentos de germinação; conferir protocolo com leveduras e distinguir C.albicans de C.dubliniensis.',
1794325347486:'Etapas do desenvolvimento da mucosa trazem “first defensins” apenas na amamentação e transmissão de células produtoras deIgA; conferir fontes específicas antes de aprovar a cronologia.',
1794773789982:'O verso afirma que pIgR liga qualquer polímero com cadeiaJ e que plasmócitos “switch to making” IgM; conferir especificidade do receptor e evitar sugerir troca reversa de classe.',
}
external_b={1792659593053,1792659594076,1792659594325}
decisions={};pending={}
for it in items:
    nid=it['nid'];flags=it['flags'];t=it['Text'];f=it['Extra'];crit=[];state='bom';ev=''
    if nid in specific:
        state,ev,url=specific[nid];crit=[C+('05' if url else '02')]
    elif nid in uncertain:
        state='incerto';ev=uncertain[nid];url='';crit=[C+'05']
    elif 'IO: inspeção visual necessária' in flags:
        state='incerto';ev='IO '+it['nome']+': rótulo/texto coletados, mas base e máscaras de pergunta/resposta não foram abertos nesta varredura. Ponta, região e legibilidade não estão aprovadas.';url='';crit=[C+'03']
    elif 'resposta sem b' in flags and nid not in external_b:
        state='defeito';url='';crit=[C+'04'];answers=', '.join(plain(m.group(2)) for m in CLOZE.finditer(t))
        ev='Resposta efetiva sem negrito dentro do cloze: '+answers[:200]+'.'
        if nid in props:ev+=' Proposta de correção já em destaques/propostas.json; ainda não aplicada.'
        else:ev+=' Não há correção desta nota nas189 propostas; ajuste de HTML ainda pendente.'
    else:
        url='';visible=CLOZE.sub('[...]',t)
        clues=[plain(s) for s in re.findall(r'<(?:b|u|i)\b[^>]*>(.*?)</(?:b|u|i)>',visible,re.S)]
        if nid in external_b:ev='O negrito externo engloba o cloze; a resposta já é exibida em negrito. “Resposta semb” é falso positivo de posição da tag.'
        elif flags:ev='Pista textual destacada: '+(' / '.join(clues)[:180] or plain(visible)[:180])+'. Ausência de<u> isolada não prova pista ausente: o negrito/itálico já levanta o critério. Sem reescrita automática só para trocar tags.'
        else:ev='Sem alerta no filtro textual de inicial, metatexto, negrito da resposta ou absoluto. Trecho: '+plain(t)[:160]+'. Conferência mecânica, sem auditoria factual integral.'
        crit=[C+'04',C+'02']
    # Preserve factual uncertainty above simple formatting; never mark applied.
    record={'decisao':state,'evidencia':ev,'criterios':crit,'imagem':'nao_inspecionada' if '<img' in (t+f) or not t else 'nao_se_aplica','aplicado':False}
    if url:record['fonte']=url
    if nid in props:record['vinculo_proposta']='destaques/propostas.json#'+str(nid)
    decisions[str(nid)]=record
    if state!='bom' and not (state=='defeito' and nid in props and nid not in specific):
        pending[str(nid)]={'nid':nid,'motivo':ev,'criterios':crit,'estado':'pendente','aplicado':False}
        if url:pending[str(nid)]['fonte']=url
(P/'varredura-decisoes.json').write_text(json.dumps(decisions,ensure_ascii=False,indent=1))
(P/'varredura-pendentes-propostas.json').write_text(json.dumps(pending,ensure_ascii=False,indent=1))
from collections import Counter
print(Counter(x['decisao'] for x in decisions.values()),'pendencias',len(pending),'vinculadas',sum('vinculo_proposta' in x for x in decisions.values()))
