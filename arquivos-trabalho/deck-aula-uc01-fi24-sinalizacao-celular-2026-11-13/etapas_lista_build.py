import json
L={}
def l(ns,b,s,t,fora=''):
    for n in ns: L[n]=(b,s,t,fora)
l([2],'B1','Comunicação local (dentro do tecido: miócitos do coração, segmentos do intestino) × a distância (sistemas reguladores: nervoso por estimulação direta, endócrino por hormônios no sangue)','T3')
l([3,4],'B1','Mensageiros extracelulares: parácrina (vizinhas), neuronal (sinapse) e endócrina (hormônio pelo sangue, até células distantes)','T4')
l([5],'B1','Junções gap: passagem de íons e moléculas pequenas, bidirecional, fecham com Ca2+ elevado e mudança de pH; ex.: sinapses elétricas, coração, peristaltismo','T1')
l([6],'B1','Sinalização dependente de contato: integrinas ligam a matriz; sem sinal de integrina a célula vai para apoptose','T1')
l([7],'B2','Classes de receptores: de membrana (canais, acoplados a proteína G, com atividade enzimática) e intracelulares','T4')
l([8,9],'B2','O mensageiro muda a conformação do receptor e inicia a transdução: receptor-canal (rápido, muda a voltagem), via segundo mensageiro, ou atividade catalítica','T3')
l([11],'B3','Receptores-canal abertos por ligante: acetilcolina e glutamato AMPA geram PEPS; GABA gera PIPS','T4')
l([13,14],'B4','GPCR: o ligante faz a proteína G trocar GDP por GTP; a subunidade α-GTP se solta de βγ e ativa a enzima; a GTPase de α hidrolisa o GTP e desliga','T2')
l([15],'B4','Via do AMPc: Gs ativa adenilato ciclase, ATP vira AMPc, que ativa a proteína quinase A','T2')
l([16],'B4','A PKA entra no núcleo e fosforila CREB, que ativa a transcrição de genes','T2')
l([17],'B5','Via Gq: fosfolipase C cliva PIP2 em IP3 (libera Ca2+ do retículo) e DAG (com o Ca2+ ativa PKC); o Ca2+-calmodulina ativa CaMKII','T2')
l([18],'B5','CaMKII ativada por Ca2+-calmodulina se autofosforila e fica 70–80% ativa mesmo sem Ca2+','T2')
l([19],'B6e','POMC dá hormônios peptídicos: ACTH (hipófise, resposta ao estresse), α-MSH (crescimento neural, melanina) e endorfinas (analgesia)','T1')
l([20],'B6e','O ACTH age por Gs (aumenta AMPc) e a β-endorfina por Gi (inibe a adenilato ciclase)','T3')
l([21],'B6e','Síntese das catecolaminas: fenilalanina → tirosina → dopa → dopamina → noradrenalina → adrenalina','T2')
l([22],'B6e','Sistemas dopaminérgico (motivação e movimento), noradrenérgico (vigília, locus coeruleus) e adrenérgico (medula adrenal, estresse)','T4')
l([23],'B6e','Dopamina D1 → Gs (↑AMPc), D2 por outra via; noradrenalina β1 → Gs (AMPc), α1 → Gq (PLC, IP3/DAG)','T4')
l([24,25,26,27,28,29],'B7','Ca2+ citosólico sobe por canais de Ca2+ dependentes de voltagem, receptor NMDA e liberação do RE por IP3; Ca2+-ATPases o retiram; proteínas ligadoras (calsequestrina, calbindina, calreticulina, parvalbumina) o tamponam','T4')
l([31],'B8','Receptor tirosina quinase (ex.: EGF): o ligante dimeriza o receptor, que autofosforila tirosinas','T2')
l([32],'B8','Receptor de insulina: dímero cujas tirosinas fosforiladas recrutam proteínas que geram respostas','T2')
l([33],'B8','RTK ativa PI3-quinase → PIP3 → PDK/Akt, que fosforila Bad e promove sobrevivência celular','T2')
l([35],'B9','Mensageiro hidrossolúvel usa receptor de membrana e muda a atividade de proteínas; lipossolúvel atravessa a membrana, usa receptor intracelular e faz proteínas novas (transcrição)','T3')
l([36],'B9','Óxido nítrico: ACh, bradicinina ou estresse mecânico elevam Ca2+-calmodulina no endotélio, a NO sintase faz NO de arginina; no músculo liso NO ativa guanilil ciclase → GMPc → PKG → relaxamento','T2')
l([37],'B9','Receptores intracelulares (cortisol, estrogênio, vitamina D, hormônio tireoidiano, ácido retinoico) têm domínio de ligação ao hormônio e ao DNA e ativam a transcrição','T1')
l([38],'B9','Esteroides vêm do colesterol via pregnenolona (mitocôndria): progesterona, testosterona, estradiol, cortisol, aldosterona','T2')
l([39],'B9','Cortisol: 90–97% no plasma ligado a albumina e transcortina; liga receptor citoplasmático, dimeriza e se liga ao DNA (GRE); age em estresse e jejum, causa hiperglicemia','T2')
l([42],'B10','Especificidade: o mesmo mensageiro pode ativar receptores diferentes com respostas diferentes, e mensageiros diferentes podem dar a mesma resposta','T3')
l([43],'B10','Na diferenciação, genes são silenciados: cada tipo celular tem receptores e proteínas para responder seletivamente','T1')
l([45],'B10','Modulação: quinases fosforilam e fosfatases desfosforilam as proteínas da via','T3')
l([46,47,48,49],'B10','Multiplicidade de sinais: GPCR (AMPc-PKA; PLC-IP3/Ca2+-CaM quinase e DAG-PKC) e RTK (Grb2-Ras-cascata de MAP quinases; PI3K-PDK1-PKB) convergem em proteínas-alvo e reguladoras de genes','T4')
l([50,51,52],'B10','Conversas cruzadas: vias de GPCR (Gs, Gq), de citocina/fator de crescimento e de esteroide interagem (PKA, Ca2+, PKC modulam umas às outras)','T1')
l([54],'B11','Dessensibilização: receptor ativado é fosforilado, internalizado e reciclado ou degradado no lisossomo','T2')
l([55],'B11','Ubiquitinação: E1, E2 e E3 marcam a proteína-alvo com ubiquitina para o proteassomo 26S','T2')
sem={'1':'capa','10':'título de seção','12':'título de seção','30':'título de seção','34':'título de seção','40':'sumário','41':'título de seção','44':'título de seção','53':'título de seção'}
itens=[]
for n in range(1,56):
    if str(n) in sem: continue
    b,s,t,fora=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=fora))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
Q={'q-0007':('B4','Toxina da cólera ribosila Gαs e inibe sua GTPase: Gs fica ativa, adenilato ciclase ligada, AMPc alto e persistente','T7'),
'q-0015':('B5','Glutamato metabotrópico → Gq → PLC → IP3 libera Ca2+ do RE, mesmo sem Ca2+ extracelular','T2'),
'q-0018':('B4','Efeito reproduzido por AMPc permeável = via AMPc-PKA (não PKC, não GMPc, não IP3)','T2'),
'q-0021':('B4','GPCR: 7 hélices, sem atividade quinase, acoplado a proteína G heterotrimérica; Gs ativa adenilato ciclase','T1'),
'q-0022':('B10','Fosfodiesterases hidrolisam nucleotídeos cíclicos e interrompem sua ação; IP3 vem do PIP2, não do AMPc','T1'),
'q-0023':('B4','Toxina pertussis ribosila Gi; pela fisiologia (e pelas provas q-0116), Gi não inibe a adenilato ciclase e o AMPc sobe (a explicação do banco diz o contrário)','T7'),
'q-0024':('B5','IP3 do glutamato metabotrópico abre canais de Ca2+ do retículo endoplasmático','T2'),
'q-0041':('B4','Toxina que ribosila Gαs e bloqueia a GTPase mantém AMPc alto (cólera)','T7'),
'q-0055':('B5','GPCR acoplado a PLC: PIP2 → IP3 + DAG; IP3 libera Ca2+ do RE','T2'),
'q-0066':('B4','GPCR ligado ao agonista ativa adenilato ciclase e aumenta AMPc (não tem atividade quinase)','T1'),
'q-0079':('B4','Toxina que ribosila a proteína G altera a resposta hormonal mediada por AMPc','T7'),
'q-0097':('B4','Amplificação: um hormônio ativa várias proteínas G e cada adenilato ciclase faz muitas moléculas de AMPc','T1'),
'q-0098':('B5','Fosfolipase C produz IP3 e diacilglicerol','T2'),
'q-0114':('B4','GPCR ativa adenilato ciclase via proteína G e aumenta AMPc','T1'),
'q-0115':('B10','Fosfodiesterases interrompem a ação dos nucleotídeos cíclicos (alternativa correta)','T1'),
'q-0116':('B4','Toxina pertussis bloqueia Gi (questão das provas: aumento da PKA)','T7'),
'q-0117':('B5','Glutamato metabotrópico → PLC → IP3 → Ca2+ do RE','T2'),
'q-0213':('B4','Receptor acoplado a proteína G ativa a via do AMPc: Gs → adenilato ciclase → AMPc','T1'),
'q-0214':('B10','Fosfodiesterases regulam os segundos mensageiros','T1'),
'q-0215':('B4','Toxina pertussis impede a inibição da adenilato ciclase por Gi: AMPc e PKA aumentam','T7'),
'q-0224':('B3','O que define todo GPCR é interagir com proteína G (não necessariamente ativar adenilato ciclase)','T3'),
'q-0225':('B8','Hormônio que fosforila tirosinas na membrana usa receptor catalítico (tirosina quinase)','T1'),
'q-0226':('B5','Excitotoxicidade do glutamato: receptores NMDA elevam Ca2+ citoplasmático, tóxico em excesso; AMPA é ionotrópico','T1'),
'q-0229':('B4','Proteína G desliga quando α hidrolisa GTP em GDP e volta a βγ; GTP ligado é o estado ativo','T2'),
'q-0234':('B4','PKA fosforila proteínas-alvo em serina/treonina; não libera Ca2+ diretamente','T1'),
'q-0235':('B5','PKC é ativada por DAG junto com Ca2+','T1'),
'q-0236':('B5','IP3 libera Ca2+ do retículo','T1'),
'q-0243':('B6e','Serotonina age sobretudo por receptores metabotrópicos (5-HT3 é a exceção ionotrópica)','T1'),
'q-0244':('B6e','Receptores de dopamina D1 e D2 são metabotrópicos (D1 Gs, D2 Gi)','T1'),
'q-0245':('B6e','Adrenérgicos: β → Gs (↑AMPc), α1 → Gq (IP3/DAG), α2 → Gi','T4'),
'q-0252':('B3','Metabotrópicos são mais lentos que ionotrópicos, mas amplificam e duram mais','T3'),
'q-0337':('B10','V/F: sinais internos e externos; 4 tipos de comunicação; hormônios derivados de aminoácidos, peptídicos e de colesterol; peptídicos não só em GPCR; cAMP não é o único 2º mensageiro; receptores enzimáticos fosforilam; nucleares são fatores de transcrição','T1'),
'q-0378':('B2','Receptor sensorial é célula que transforma energia térmica, mecânica ou química em elétrica; receptor molecular não transporta o ligante','T3'),
'q-0406':('B8','Fosforilação de tirosinas sem mudar Ca2+, nucleotídeos cíclicos ou inositóis = receptor tirosina quinase','T1'),
'q-0407':('B1','Febre: pirógeno muda o set point no hipotálamo','T7'),
'q-0409':('B5','ACh no músculo liso intestinal: receptor de 7 hélices → proteína G → PLC → IP3 libera Ca2+ do retículo sarcoplasmático','T2'),
'q-0413':('B4','Toxina colérica eleva AMPc','T7'),
'q-0251':('B3','Receptores ionotrópicos são canais iônicos abertos pelo ligante (resposta em ms)','T1')}
for q,(b,s,t) in Q.items():
    fora='outra aula: 02 Compartimentos e homeostase (febre e set point, termorregulação)' if q=='q-0407' else ''
    it(q.upper().replace('-',''),'prova',q,'banco',b,s,t,fora)
it('F52-1','prova','P2 turma 97 Q29 (também P2 Cassola)','F52','B5','Neurotransmissor que eleva Ca2+, IP3 e DAG sem mudar rápido o potencial de membrana age por receptor metabotrópico (glutamato), não por canal','T1')
it('F53-1','prova','P2 turma 99 Q8','F53','B10','O efeito da PKA cessa por fosfodiesterases (degradam AMPc) e fosfatases (desfosforilam os alvos)','T1')
it('F53-2','prova','P2 turma 99 (GABA-B)','F53','B3','GABA-B é metabotrópico e abre canal de K+ (não de Cl−)','T1')
it('F51-1','prova','P2 gabarito','F51','B4','Receptor associado a proteína G inibitório: a proteína G abre canal de K+','T1')
it('F51-2','prova','P2 gabarito Q10','F51','B7','Ca2+ citosólico sobe pelo receptor NMDA, por canais de Ca2+ dependentes de voltagem e pela via IP3/DAG (não pela Ca2+-ATPase nem pelo AMPc)','T4')
it('F42-1','resumo','Resumo P2 veteranos p11–12','F42','B4','A subunidade βγ também ativa efetores (canais); proteínas RGS aceleram a hidrólise do GTP; PKA é regulada por subunidades regulatórias','T1')
it('F43-1','resumo','Resumo P2 manuscrito p39','F43','B4','Na visão, a transducina (Gt) ativa fosfodiesterase que degrada GMPc e fecha canais','T2',fora='não dado na aula: fototransdução não está nas lâminas')
it('F1-1','apostila','Apostila §1.2','F1','B2','Quatro famílias, quatro prazos: canal (ms), GPCR (s), RTK (min), intracelular (h a dias)','T4')
it('F1-2','apostila','Apostila §2.1','F1','B4','O receptor não fosforila a proteína G: só catalisa a troca GDP→GTP','T1')
it('F1-3','apostila','Apostila §2.4','F1','B7','Ca2+ basal ~100 nM, cerca de 10.000× menor que o extracelular; calmodulina é o sensor, CaMKII a enzima','T5')
it('F1-4','apostila','Apostila §3.3','F1','B11','Dessensibilização rápida: GRKs fosforilam o receptor ativo e a β-arrestina o desacopla; downregulation degrada o receptor','T2')
it('F1-5','apostila','Apostila §1.3','F1','B3','NMDA é detector de coincidência: abre com glutamato e despolarização (sai o Mg2+) e deixa entrar Ca2+','T1')
it('BL1','livro','Berne e Levy cap. 3 Conceitos-chave 1','F64','B10','Sinais químicos agem em receptores da membrana, do citoplasma e do núcleo e iniciam cascatas que tornam a resposta específica, amplificada, regulada e coordenada','T1')
it('BL2','livro','Berne e Levy cap. 3 Conceitos-chave 2','F64','B4','GPCRs regulam canais iônicos, a adenilil ciclase (AMPc-PKA), fosfodiesterases de AMPc e GMPc e fosfolipases; proteínas G monoméricas regulam expressão gênica, citoesqueleto e ciclo','T1')
it('BL3','livro','Berne e Levy cap. 3 Conceitos-chave 3','F64','B8','Quatro subtipos de receptores catalíticos: guanilil ciclase (ANP, NO), serina/treonina quinase (TGF-β), tirosina quinase (PDGF, insulina) e associados a tirosina quinase (interleucinas)','T4')
it('BL4','livro','Berne e Levy cap. 3 Conceitos-chave 4','F64','B9','Dois tipos de receptor nuclear: um fica no citoplasma sem ligante e vai ao núcleo quando ligado; outro mora sempre no núcleo; ambos regulam a transcrição','T3')
d=dict(o_que_a_aula_ensina='Sinalização celular: tipos de comunicação (gap, contato, parácrina, sináptica, endócrina), classes de receptores, receptores-canal, GPCR e proteína G, vias AMPc-PKA e Gq-PLC-IP3/DAG-PKC, Ca2+ e calmodulina, exemplos (POMC, catecolaminas e seus receptores), receptores tirosina quinase (insulina, PI3K/Akt), mensageiros lipossolúveis (NO, esteroides), especificidade, modulação, conversa cruzada, dessensibilização e término (fosfodiesterases, fosfatases, toxinas).',
 onde_se_encaixa='Fecha a Fisiologia de membranas da UC01, depois da Transmissão sináptica (23), cujos receptores ionotrópicos ela retoma.',
 o_que_lembrar='Gap × parácrina × endócrina; 4 famílias e seus prazos; ionotrópico × metabotrópico; ciclo GDP/GTP; Gs-AC-AMPc-PKA-CREB; Gi; Gq-PLC-IP3-Ca2+/DAG-PKC; CaMKII; cólera e pertussis; PDE e fosfatases; RTK dímero, autofosforilação, PI3K/Akt; NO-GMPc-PKG; esteroides e receptor nuclear; especificidade e dessensibilização.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[dict(id='B1',laminas=[2,6],papel='principio',titulo='Tipos de comunicação'),
  dict(id='B2',laminas=[7,9],papel='principio',titulo='Classes de receptores'),
  dict(id='B3',laminas=[11,11],papel='principio',titulo='Receptores-canal'),
  dict(id='B4',laminas=[13,16],papel='principio',titulo='GPCR e via do AMPc'),
  dict(id='B5',laminas=[17,18],papel='principio',titulo='Via Gq, IP3/DAG, CaMKII'),
  dict(id='B6e',laminas=[19,23],papel='exemplo',titulo='Exemplos: POMC e catecolaminas',ilustra='B4'),
  dict(id='B7',laminas=[24,29],papel='principio',titulo='Sinalização do cálcio'),
  dict(id='B8',laminas=[31,33],papel='principio',titulo='Receptores com atividade enzimática'),
  dict(id='B9',laminas=[35,39],papel='principio',titulo='Mensageiros lipossolúveis'),
  dict(id='B10',laminas=[42,52],papel='principio',titulo='Especificidade, modulação e conversas cruzadas'),
  dict(id='B11',laminas=[54,55],papel='principio',titulo='Interrupção da resposta')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
