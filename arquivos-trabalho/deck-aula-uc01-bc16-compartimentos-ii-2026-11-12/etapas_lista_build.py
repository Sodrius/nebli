import json
L={}
def l(ns,b,s,t):
    for n in ns: L[n]=(b,s,t)
l([3],'B1','Três vias de transporte de proteínas: barreira seletiva (poros), transmembrana (translocadores) e vesicular; esta aula segue a transmembrana até o RE e depois a vesicular','T4')
l([4],'B1','Endereçamento: proteínas nascem no citosol; com sinal para o RE entram na via secretória (RE → Golgi → membrana plasmática, lisossomo, vesícula de secreção); outras vão a núcleo, mitocôndria e peroxissomo; sem sinal ficam no citosol','T2')
l([5],'B1','Sequência-sinal: aminoácidos necessários e suficientes para levar a proteína à organela (sinal do RE N-terminal e hidrofóbico)','T1')
l([7],'B2','RE: rede contínua de cisternas e túbulos, contínua com o envelope nuclear; RE liso faz lipídeos, estoca Ca2+ e atua no metabolismo de carboidratos; RE rugoso tem ribossomos e sintetiza proteínas de membrana e de exportação','T3')
l([8],'B2','Na microscopia eletrônica, o RE rugoso aparece coberto de ribossomos','T6')
l([9,10],'B3','Importação cotraducional: o mesmo conjunto de subunidades ribossomais forma polirribossomos livres ou ligados ao RE; o que decide é a sequência-sinal para o RE na proteína nascente','T1')
l([11,12,13],'B3','SRP liga a sequência-sinal e o ribossomo e pausa a tradução; o receptor de SRP na membrana do RE entrega o ribossomo ao translocador; a SRP sai e a tradução continua com a cadeia entrando no RE','T2')
l([14],'B3','Proteína solúvel: a sequência-sinal abre o translocador, a cadeia atravessa, a peptidase-sinal corta o sinal e a proteína madura fica no lúmen','T2')
l([15],'B3','Proteína transmembrana de uma passagem: sequência de início de transferência abre o canal e a sequência de parada de transferência fica na bicamada','T2')
l([16],'B3','Proteína de múltiplas passagens: sinais internos de início e de parada alternados atravessam a membrana várias vezes','T2')
l([17],'B3','Modificações no RE: glicosilação, pontes dissulfeto e enovelamento','T4')
l([20],'B4','Golgi fica em geral perto do núcleo; vesículas do RE passam pelo cluster vesicular tubular antes do Golgi','T6')
l([21],'B4','Golgi: cisternas com face cis e trans; recebe proteínas e lipídeos do RE, modifica e distribui para membrana plasmática, lisossomos e vesículas secretoras','T2')
l([22,24],'B4','No Golgi, as proteínas são modificadas cisterna a cisterna (cis, medial, trans) e saem da rede trans por secreção constitutiva ou regulada','T3')
l([25],'B5','Vesículas fazem o transporte entre organelas de membrana e a endocitose e exocitose','T1')
l([26,27],'B5','Formação de vesícula: receptor de carga e adaptina recolhem a carga, a capa de clatrina se monta e curva a membrana, a vesícula brota e perde a capa','T2')
l([28],'B5','Endocitose mediada por receptor: ligante preso ao receptor concentra-se em fossa revestida, entra em vesícula de clatrina, passa ao endossomo e o receptor volta à membrana (LDL, vitamina B12, ferro, colesterol)','T2')
l([30],'B6','Material chega ao lisossomo por endocitose (endossomo tardio), fagocitose (fagossomo) e autofagia (autofagossomo)','T4')
l([31],'B6','Lisossomos: compartimentos de membrana com enzimas hidrolíticas para a digestão intracelular; liberam nutrientes para reciclagem','T1')
sem={'1':'capa','2':'objetivos da aula','6':'figura de compartimentalização destacando o RE (repete a aula 14)','18':'repete o quadro das três vias (L3)','19':'figura de compartimentalização destacando o Golgi','23':'figura de compartimentalização destacando as vesículas','29':'figura de compartimentalização destacando o lisossomo','32':'resumo final (repete os tópicos)','33':'bibliografia'}
itens=[]
for n in range(1,34):
    if str(n) in sem: continue
    b,s,t=L[n]
    fora='outra aula: modificações no RE são o tema de 18 Compartimentos III (a lâmina diz "na próxima aula")' if n==17 else ''
    itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=fora))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
it('Q0095','prova','q-0095','banco','B5','Na endocitose mediada por receptor, a clatrina se polimeriza no lado citosólico formando a capa que curva a membrana e fecha a vesícula (não liga o ligante, não é receptor nem fornece GTP)','T1')
it('F13-1','prova','P1 2024 Biocel Q3 (p32) e caderno P1','F13','B3','mRNA de proteína receptora de membrana: processado no núcleo, exportado ao citosol e traduzido na membrana do RE','T2')
it('F12-1','prova','P1 2021 Biocel Q1 (respostas p34)','F12','B3','Só a proteína segue para a membrana plasmática, não o ribossomo; proteína transmembrana é traduzida no RE rugoso, não por ribossomo livre','T1')
it('F12-2','prova','P1 2021 Q2 e P1 2024 Q4 (V/F), afirmativas de vesículas','F12','B5','SNAREs dão especificidade (v-SNARE na vesícula, t-SNARE no alvo); vesículas levam proteínas no lúmen e na membrana; COPII vai do RE ao Golgi, COPI volta do Golgi ao RE e clatrina sai do Golgi e da membrana plasmática; proteínas de secreção não são traduzidas em vesículas','T4')
it('F12-3','prova','P1 2021 Q2 e P1 2024 Q4, demais afirmativas','F12','B4','Glicosilação e sulfatação no Golgi, proteína recém-sintetizada sem processamento, enovelamento no RE e chaperonas, ribossomo procarioto','T1',fora='outra aula: modificações e enovelamento (18 Compartimentos III) e ribossomo procarioto (Biologia Molecular 36)')
it('F24-1','prova','P2 turma 113 (foto WA0054)','F24','B4','A membrana do RE não é contínua com a do Golgi: a comunicação é por vesículas','T1')
it('F38-1','prova','P2 turma 113 V/F (foto WA0068)','F38','B3','Sinal para o RE acrescentado depois da tradução não leva a proteína ao RE, porque a importação é cotraducional','T1')
it('F39-1','prova','P2 turma 113 Q7 (foto WA0069)','F39','B4','Enovelamento e secreção regulada; cílios','T1',fora='outra aula: enovelamento e secreção (18 Compartimentos III); cílios (10 Técnicas e citoesqueleto)')
it('F10-1','prova','Caderno P1 Q30 (= q-0096)','F10','B2','O RE é reservatório de Ca2+ intracelular, liberado por receptores de IP3 (canais ativados por ligante)','T1')
it('F42-1','resumo','Resumo veteranos P2 p45','F42','B3','Proteína que entrou no RE não volta ao citosol: segue em vesículas para outras organelas (exceto mitocôndria e cloroplasto)','T1')
it('F42-2','resumo','Resumo veteranos P2 p46','F42','B3','A síntese para ao ligar a SRP e só retoma quando a SRP encontra seu receptor no RE','T2')
it('F42-3','resumo','Resumo veteranos P2 p46','F42','B3','Sequência de parada de transferência fica na bicamada em α-hélice; a de início pode ser clivada ou ficar','T2')
it('F42-4','resumo','Resumo veteranos P2 p47','F42','B5','Via secretória (RE → Golgi → membrana ou endossomo → lisossomo) × via endocítica (membrana → endossomo → lisossomo)','T3')
it('F42-5','resumo','Resumo veteranos P2 p47','F42','B5','Vesícula revestida perde a capa antes de fundir; a adaptina reconhece os sinais da carga sob a clatrina','T2')
it('F42-6','resumo','Resumo veteranos P2 p48','F42','B5','Rab e proteínas de aprisionamento reconhecem o alvo; v-SNARE e t-SNARE se pareiam e fundem as membranas','T2')
it('F42-7','resumo','Resumo veteranos P2 p48–49','F42','B4','Vesículas do RE entram pela face cis e saem pela trans; ir à membrana não exige sinal (via padrão); secreção regulada aguarda sinal, constitutiva é contínua','T3')
it('F42-8','resumo','Resumo veteranos P2 p49','F42','B6','Fagocitose (partículas grandes, células especializadas como macrófagos, pseudópodes) × pinocitose (líquido, todas as células)','T3')
it('F42-9','resumo','Resumo veteranos P2 p48','F42','B3','Pontes dissulfeto, glicosilação e controle de qualidade no RE e modificações no Golgi','T1',fora='outra aula: modificações (18 Compartimentos III)')
it('F1-1','apostila','Apostila Etapa 1 §1.3 (p5–7)','F1','B3','O RE importa durante a tradução (cotraducional), com a cadeia ainda esticada; mitocôndria e peroxissomo importam depois (pós-traducional)','T3')
it('F1-2','apostila','Apostila Etapa 1 §1.3 (p6)','F1','B3','SRP é RNA + proteínas; o peptídeo-sinal do RE é hidrofóbico (15–30 aminoácidos) e N-terminal; o translocador é um canal aquoso; a peptidase-sinal corta o sinal','T2')
it('F1-3','apostila','Apostila Etapa 1 §2.1 (p7–8)','F1','B2','RE liso: lipídeos, Ca2+ (retículo sarcoplasmático no músculo) e detoxificação no hepatócito; a proporção RER/REL segue a função (plasmócito × hepatócito)','T1')
it('F1-4','apostila','Apostila Etapa 1 §2.2 (p10)','F1','B3','A topologia definida na membrana do RE é a mesma que a proteína terá na membrana plasmática','T1')
it('F1-5','apostila','Apostila Etapa 1 §3.1 (p12–13)','F1','B4','Golgi: 4–6 cisternas; cis recebe do RE, trans despacha; cada cisterna tem suas enzimas','T2')
it('F1-6','apostila','Apostila Etapa 1 §3.2 (p14–15)','F1','B5','COPII: RE → Golgi; COPI: Golgi → RE, recupera residentes do RE (KDEL); clatrina: trans-Golgi e endocitose na membrana plasmática','T4')
it('F1-7','apostila','Apostila Etapa 1 §3.3 (p15–16)','F1','B5','O pH ácido do endossomo solta o ligante do receptor; o receptor volta à membrana e o ligante segue ao lisossomo','T2')
it('F1-8','apostila','Apostila Etapa 1 §3.4 (p16)','F1','B6','Lisossomo tem pH 4,5–5 mantido por bomba de H+; as hidrolases ácidas ficam inativas no citosol neutro, o que protege a célula','T1')
it('F1-9','apostila','Apostila Etapa 1 §3.3–3.4 (hipercolesterolemia familiar, manose-6-fosfato, doença das células I)','F1','B6','Endereçamento lisossomal por manose-6-fosfato e doenças de armazenamento; hipercolesterolemia familiar','T7',fora='outra aula: endereçamento por manose-6-fosfato (18 Compartimentos III); doenças não dadas nas lâminas')
it('F64-1','exercicio','Roteiro Q4–Q5','F64','B3','Tradução associada à membrana do RE; transporte por vesículas com origem e destino','T2')
it('LV1','livro','Alberts Fund. cap. 15 Conceitos essenciais (p. 548–549)','F63','B5','A montagem da capa conduz o brotamento e recolhe receptores com a carga; a vesícula perde a capa para ancorar (Rab, SNAREs) e fundir','T2')
it('LV2','livro','Alberts Fund. cap. 15 Conceitos essenciais','F63','B4','Exocitose constitutiva ocorre em todas as células e entrega lipídeos e proteínas à membrana; a regulada só em células secretoras, sob sinal','T3')
it('LV3','livro','Alberts Fund. cap. 15 Conceitos essenciais','F63','B6','Material endocitado vai ao endossomo e ao lisossomo; a maior parte da membrana da vesícula é reciclada para a superfície','T1')
d=dict(
 o_que_a_aula_ensina='Como uma proteína com sinal para o RE é traduzida direto para dentro dele (SRP, receptor, translocador, peptidase-sinal), como se definem proteína solúvel e transmembrana de uma ou mais passagens, o que fazem RE liso e rugoso, o Golgi (cis e trans, modificação e distribuição) e como as vesículas com capa transportam carga entre organelas, na exocitose e na endocitose mediada por receptor, até o lisossomo.',
 onde_se_encaixa='Segunda das três aulas de compartimentos: continua a sequência-sinal da aula 14 pela via transmembrana até o RE e abre o transporte vesicular, cujas modificações e endereçamento fino ficam para Compartimentos III; liga-se ao transporte vesicular da Membrana plasmática (03).',
 o_que_lembrar='SRP e importação cotraducional; peptidase-sinal e proteína solúvel; início e parada de transferência; RE liso × rugoso; Golgi cis × trans; secreção constitutiva × regulada; vesícula revestida (clatrina, COPII, COPI) com adaptina, Rab e SNARE; endocitose mediada por receptor (LDL); rotas até o lisossomo.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[
  dict(id='B1',laminas=[3,5],papel='principio',titulo='Endereçamento de proteínas'),
  dict(id='B2',laminas=[7,8],papel='principio',titulo='Retículo endoplasmático liso e rugoso'),
  dict(id='B3',laminas=[9,17],papel='principio',titulo='Importação cotraducional para o RE e topologia'),
  dict(id='B4',laminas=[20,24],papel='principio',titulo='Complexo de Golgi e saída para secreção'),
  dict(id='B5',laminas=[25,28],papel='principio',titulo='Vesículas: formação e endocitose mediada por receptor'),
  dict(id='B6',laminas=[30,31],papel='principio',titulo='Lisossomos')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
