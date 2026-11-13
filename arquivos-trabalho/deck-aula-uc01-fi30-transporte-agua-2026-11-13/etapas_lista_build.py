import json
L={}
def l(ns,b,s,t,fora=''):
    for n in ns: L[n]=(b,s,t,fora)
l([2],'B1','Absorver é o nutriente passar da luz do intestino para a corrente sanguínea (não só entrar na célula)','T1')
l([3,4],'B1','Absorvem-se moléculas pequenas (aminoácidos, oligopeptídeos, ácidos graxos, monoacilgliceróis, açúcares), eletrólitos, água e micronutrientes','T4')
l([5],'B1','A absorção precisa ser eficiente (garantida pelas propriedades estruturais) e seletiva (garantida pelos mecanismos de transporte)','T3')
l([6],'B1','Superfície de absorção de 200–500 m², cerca de 600× a de um cilindro liso, com capilares e linfáticos junto ao epitélio que drenam rápido os nutrientes','T5')
l([7],'B1','Barreiras: membrana luminal, membrana basolateral, endotélio capilar e endotélio linfático; dobras circulares, vilosidades e microvilosidades ampliam a superfície; complexo juncional une as células','T4')
l([8],'B2','Duas vias de absorção: transcelular (atravessa as membranas luminal e basolateral) e paracelular (entre as células, pelos complexos juncionais)','T3')
l([9],'B3','Difusão simples: substâncias lipossolúveis atravessam a matriz lipídica; força motriz é a diferença de concentração','T1')
l([10,11],'B3','Transporte mediado por proteínas: canais (íons e água) e carregadores; transporte acoplado em co-transporte (mesmo sentido) ou contra-transporte (trocadores)','T4')
l([12],'B3','Difusão facilitada: proteína, a favor do gradiente; para íons conta também o potencial de membrana (gradiente eletroquímico)','T1')
l([13],'B3','Transporte ativo primário: bombas ATPases gastam ATP para mover contra o gradiente','T1')
l([14],'B3','Transporte ativo secundário: transporte acoplado que usa o gradiente de Na+ feito pela bomba','T2')
l([15],'B4','Via paracelular: íons, água e moléculas pequenas passam pelos complexos juncionais entre a luz e o espaço extracelular','T1')
l([16],'B4','Na via paracelular conta também a diferença de potencial transepitelial: o íon segue para o lado de sinal oposto','T1')
l([18],'B1','Resumo: absorção de moléculas pequenas, grande superfície ligada a capilares e linfáticos, vias e mecanismos seletivos, transporte passivo ou ativo por gradientes de concentração ou campos elétricos','T1')
l([19],'B5','Ao longo do intestino: duodeno e jejuno são leaky (muita via paracelular, DDP baixa); íleo e cólon são tight (gasto de energia, gradientes e DDP transepitelial altos)','T3')
sem={'1':'capa','17':'título de seção'}
itens=[]
for n in range(1,20):
    if str(n) in sem: continue
    b,s,t,fora=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=fora))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
Q={'q-0009':('B7','Se a albumina vaza para o interstício, cai a pressão oncótica que retém água no vaso e surge edema intersticial','T2'),
'q-0032':('B6','Volume de distribuição = quantidade injetada ÷ concentração; soluto que fica no extracelular dá ~15 L de espaço extracelular','T5'),
'q-0138':('B6','Após recuperar o volume no estresse hipertônico, a célula fica com osmolaridade alta, em equilíbrio com o meio (o banco dá D, pressão hidrostática; a fisiologia de célula animal dá E)','T1'),
'q-0159':('B6','Célula em solução hipertônica (soluto que não entra) perde água e murcha','T1'),
'q-0180':('B5','Ducto coletor: aquaporinas permanentes na basolateral e, com ADH, inserção de vesículas com aquaporinas na membrana apical','T2'),
'q-0181':('B5','Epitélio secretor de NaCl isotônico: NKCC e bomba Na+/K+ na basolateral, canal de Cl- na apical, Na+ e água pela via paracelular','T6'),
'q-0135':('B6','Solução isosmótica pode ser hipotônica: a pressão osmótica efetiva depende do coeficiente de reflexão σ do soluto (σ < 1, soluto penetra, célula incha)','T1'),
'q-0136':('B6','Estresse hipertônico: a célula murcha e depois, transportando solutos para dentro, recupera aproximadamente o volume (RVI)','T2'),
'q-0137':('B6','Furosemida bloqueia o cotransporte Na+-K+-2Cl- e torna a recuperação de volume mais lenta, sem impedi-la','T1'),
'q-0177':('B6','Mesma questão da q-0136 (recuperação de volume após estresse hipertônico)','T2'),
'q-0178':('B6','Mesma questão da q-0137 (furosemida e NKCC na recuperação de volume)','T1')}
for q,(b,s,t) in Q.items(): it(q.upper().replace('-',''),'prova',q,'banco',b,s,t)
it('F51-1','prova','P2 gabarito (água no intestino)','F51','B5','Para o transporte de água no intestino é preciso gradiente osmótico entre os compartimentos e aquaporinas nas membranas apical e basolateral','T1')
it('F54-1','prova','P2 e P3 Fisiologia Q6 (aquaporinas)','F54','B5','Aquaporinas são canais (não carregadores) seletivos à água; a direção do fluxo é dada pelas diferenças de pressão osmótica e hidrostática','T3')
it('F55-1','resumo','Resumo P3 p4 (coeficiente de reflexão)','F55','B6','π = σRTC: σ = 1, membrana impermeável ao soluto, pressão osmótica máxima; σ = 0, soluto passa livre, sem pressão osmótica efetiva','T5')
it('F55-2','resumo','Resumo P3 p4 (regulação de volume)','F55','B6','Na RVI entram solutos (cotransportes Na+/K+/2Cl- e Na+/Cl-, trocador HCO3-/Cl-); na RVD saem K+ e Cl- (cotransporte K+/Cl- e canais de K+ e Cl-)','T3')
it('F55-3','resumo','Resumo P3 p5 (epitélios)','F55','B5','Epitélios secretores (glândulas salivares, ductos pancreáticos) × absortivos (mucosa do intestino, túbulos renais)','T3')
it('F10-1','prova','P1 caderno Q36 (osmorreceptores)','F10','B6','Células que sentem a tonicidade pela variação de volume precisam de canais iônicos sensíveis à tensão mecânica','T1')
it('F1-1','apostila','Apostila §3.2','F1','B5','A água nunca é bombeada: move-se só por osmose, seguindo o soluto absorvido','T1')
it('F1-2','apostila','Apostila §2.4','F1','B3','Enterócito: Na+/K+-ATPase basolateral, SGLT luminal (Na+ arrasta glicose contra o gradiente), GLUT basolateral (glicose sai a favor)','T2')
it('F1-3','apostila','Apostila §3.2 (quadro)','F1','B5','Reidratação oral com Na+ e glicose funciona porque o SGLT absorve soluto e a água segue','T7')
it('F1-4','apostila','Apostila §3.4','F1','B5','Aquaporina é canal: só acelera a osmose no sentido do gradiente, sem gastar energia; ADH controla quantas há no túbulo coletor','T1')
it('F1-5','apostila','Apostila §3.3','F1','B6','Tonicidade considera só solutos que não atravessam a membrana','T1')
it('BL1','livro','Berne e Levy cap. 1 Conceitos-chave 1','F63','B3','Transportadores de membrana: canais de água (aquaporinas), canais iônicos, carreadores de solutos e transportadores dependentes de ATP','T4')
it('BL2','livro','Berne e Levy cap. 1 Conceitos-chave 2','F63','B5','Canais e carreadores seguem o gradiente eletroquímico; transportadores de ATP criam gradientes que movem outros; a água pelas aquaporinas segue a diferença de pressão osmótica','T1')
it('BL3','livro','Berne e Levy cap. 1 Tonicidade','F63','B6','Sacarose 300 mM é isotônica ao eritrócito e ureia 300 mM é hipotônica (a ureia entra): só o osmol que não cruza a membrana é efetivo','T3')
it('BL4','livro','Berne e Levy cap. 1 Conceitos-chave 3','F63','B3','Ativo primário usa ATP direto; secundário usa o movimento passivo de outra molécula (simportador Na+-glicose, antiportador Na+-H+)','T3')
d=dict(o_que_a_aula_ensina='Transporte de água e epitelial: o que é absorver, superfície e barreiras do intestino, vias transcelular e paracelular, mecanismos (difusão simples e facilitada, ativo primário e secundário, acoplado), potencial transepitelial, leaky × tight, água segue o soluto, aquaporinas e ADH, tonicidade e coeficiente de reflexão, regulação do volume celular (RVI, RVD) e pressão oncótica no capilar.',
 onde_se_encaixa='Fecha a Fisiologia de membranas da UC01; retoma os transportes da Fisiologia 07 e os compartimentos da 02, aplicados ao epitélio.',
 o_que_lembrar='Luz → sangue; 200–500 m²; 4 barreiras; transcelular × paracelular; bomba basolateral + SGLT + GLUT; DDP transepitelial; leaky (duodeno, jejuno) × tight (íleo, cólon); água não é bombeada; aquaporina é canal, ADH insere; σ e tonicidade; RVI com NKCC (furosemida retarda); oncótica e edema.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[dict(id='B1',laminas=[2,7],papel='principio',titulo='O desafio de absorver'),
  dict(id='B2',laminas=[8,8],papel='principio',titulo='Duas vias'),
  dict(id='B3',laminas=[9,14],papel='principio',titulo='Via transcelular'),
  dict(id='B4',laminas=[15,16],papel='principio',titulo='Via paracelular'),
  dict(id='B5',laminas=[19,19],papel='principio',titulo='Água e epitélio'),
  dict(id='B6',laminas=[19,19],papel='principio',titulo='Tonicidade e volume celular'),
  dict(id='B7',laminas=[19,19],papel='principio',titulo='Pressão oncótica e edema')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
