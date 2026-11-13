import json
L={}
def l(ns,b,s,t,fora=''):
    for n in ns: L[n]=(b,s,t,fora)
BQ='outra aula: estrutura primária a quaternária é da Bioquímica 08 Proteínas I (pista A); associada quando instalada'
l([4,7],'B1','Tradução: a sequência do mRNA serve de molde para a cadeia polipeptídica; ribossomos livres e ligados ao RE','T1',fora='outra aula: tradução é da Biologia Molecular 36; ribossomo livre × ligado ao RE está na 16 (associada)')
l([5],'B1','Modificações pós-traducionais: mudanças de carga ou estrutura depois da tradução (dobramento, modificações covalentes, associação a subunidades), que começam no RE e continuam no Golgi','T2')
l([6],'B1','Exemplos de modificação pós-traducional: fosforilação em cascatas, N- e O-glicanos, âncora GPI, poliubiquitinação para degradação, código de histonas','T4')
l([8,9,10],'B1','Estrutura primária, secundária, terciária e quaternária das proteínas','T2',fora=BQ)
l([11],'B1','O arranjo estrutural define a função da proteína (o enovelamento junta grupos distantes no sítio de ligação)','T1')
l([12,13],'B2','Sequência-sinal pode estar no N-terminal, no C-terminal ou no meio da proteína','T5')
l([14,15],'B2','Tradução no RE: SRP, translocador, proteínas solúveis e transmembrana; as modificações começam no RE','T2',fora='outra aula: tradução associada ao RE e topologia são da 16 Compartimentos II (associadas)')
l([16,22,24],'B3','Modificações no RE: enovelamento, pontes dissulfeto e glicosilação (função e marca da proteína)','T4')
l([17],'B3','O dobramento pode ser cotraducional, começando enquanto a cadeia ainda sai do ribossomo','T1')
l([18,19],'B3','Chaperonas moleculares (famílias Hsp60 e Hsp70) ligam áreas hidrofóbicas expostas durante a tradução e hidrolisam ATP a cada ciclo de ligação e liberação','T1')
l([20,21],'B3','Ação sequencial: Hsp70 durante a tradução e o complexo tipo Hsp60, um barril que enovela a proteína depois da tradução com gasto de ATP','T2')
l([23],'B3','PDI (proteína dissulfeto-isomerase), no RE oxidante, rearranja pontes dissulfeto até a forma mais estável','T1')
l([25],'B4','Algumas proteínas de membrana recebem âncora GPI (glicosilfosfatidilinositol) no RE e vão à membrana plasmática em vesículas','T2')
l([26],'B4','A maioria das proteínas feitas no RE é glicosilada: é a principal função biossintética do RE','T5')
l([27,28],'B4','Glicosilação N-ligada: oligossacarídeo precursor pré-formado (N-acetilglicosamina, manose, glicose) transferido em bloco pela oligossacaril-transferase ligada ao translocador','T2')
l([29,30],'B4','Os açúcares marcam o estado de enovelamento: a calnexina segura a proteína com uma glicose, a glicosil-transferase devolve a glicose se ainda não enovelou, e a proteína enovelada sai do RE','T2')
l([31,32],'B5','Proteína mal enovelada volta ao citosol e é degradada (ubiquitina-proteassomo; também proteólise lisossomal)','T2')
l([33,34],'B5','Acúmulo de proteínas mal enoveladas causa estresse do RE e ativa a UPR, que aumenta chaperonas e reduz a entrada de proteínas no RE','T1')
l([35],'B6','Três vias de transporte intracelular (repetição)','T4',fora='outra aula: três vias são da 14 Compartimentos I (associada)')
l([36],'B6','Proteínas bem enoveladas saem do RE para o Golgi em vesículas','T2')
l([37],'B6','Residentes do RE que escapam ao Golgi voltam por COPI pelo sinal KDEL (solúveis) ou KKXX (transmembrana), reconhecido por receptor','T1')
l([38,39],'B7','Golgi: cis fosforila oligossacarídeos de proteínas lisossômicas; medial remove manose e adiciona GlcNAc; trans adiciona galactose e NANA e sulfata; glicosidases e glicosil-transferases geram oligossacarídeos complexos; seleção na rede trans para lisossomo, membrana ou vesícula secretora','T4')
l([40,41],'B7','Glicosilação O-ligada ocorre no Golgi, nos OH de serinas e treoninas (mucinas, proteoglicanos)','T3')
l([42,43],'B7','Para que glicosilar: açúcares expostos dão endereçamento e reconhecimento celular e protegem a superfície contra danos','T1')
l([44],'B8','Clivagem no Golgi gera variações: a mesma pró-opiomelanocortina dá ACTH na hipófise anterior e MSH no lobo intermediário','T1')
l([45],'B8','Pré-pró-insulina (110 aa) perde o peptídeo-sinal no RE (pró-insulina, com chaperonas e PDI fazendo as pontes) e o peptídeo C no Golgi (insulina, 51 aa)','T2')
l([47,48],'B9','Depois das modificações, as proteínas saem do Golgi empacotadas em vesículas identificadas por capas proteicas','T2')
l([49,50],'B9','Secreção constitutiva (contínua, todas as células, proteínas solúveis e lipídeos) × regulada (grânulos liberados por sinal, células especializadas: hormônios, neurotransmissores, enzimas digestivas)','T3')
l([51,52],'B9e','Exemplo: insulina em vesículas de secreção regulada da célula beta, liberada por exocitose','T5')
l([53],'B9e','Exemplo: célula caliciforme secreta mucina (glicoproteína) por via regulada','T5')
l([54],'B9','Glândula exócrina mantém o ducto e secreta para uma superfície; endócrina perde o ducto e secreta para o sangue','T3')
l([55],'B9','Modos de secreção exócrina: holócrina (a célula se desintegra), merócrina (exocitose, célula intacta) e apócrina (perde parte do ápice)','T4')
sem={'1':'capa','2':'objetivos','3':'roteiro das três aulas','46':'objetivos repetidos','56':'resumo final','57':'bibliografia'}
itens=[]
for n in range(1,58):
    if str(n) in sem: continue
    b,s,t,fora=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=fora))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
it('Q0339','prova','q-0339','banco','B2','mRNA de receptor de membrana: processado no núcleo, exportado e traduzido no RE','T2',fora='outra aula: card mrna-receptor da 16 Compartimentos II (associado)')
it('Q0308','prova','q-0308','banco','B8','Produção de hormônio humano em bactéria exige cDNA; glicoproteína precisa de levedura','T1',fora='outra aula: DNA recombinante (UC02 Biologia Molecular)')
it('F13-1','prova','P1 2024 Biocel Q4 (V/F, p33–35), afirmativas de modificação','F13','B3','Proteína recém-sintetizada costuma precisar de processamento; Golgi glicosila e sulfata; chaperonas dão ambiente hidrofóbico e gastam ATP; o estado de glicosilação no RE indica o enovelamento; proteína de secreção regulada não é traduzida em vesícula','T1')
it('F13-2','prova','P1 2024 Biocel Q7 (p41)','F13','B3','Gabarito I e IV: enovelamento ocorre no RE e na mitocôndria e a secreção regulada é descontínua, por estímulo; o enovelamento não é espontâneo sem ajuda e mal enovelada não é secretada','T1')
it('F13-3','prova','P1 2024 Biocel Q8 (p42)','F13','B7','Glicosilação no Golgi acrescenta carboidratos que mudam estrutura, função, estabilidade e reconhecimento (não só remove, não é só marca de retorno ao RE)','T1')
it('F13-4','prova','P1 2024 Q18 (p13), agregação e chaperonas','F13','B3','Chaperonas evitam a agregação, mas não servem de molde para a forma final','T1')
it('F13-5','prova','P1 2024 Q18, demais afirmativas','F13','B3','Fibras amiloides, anemia falciforme, desnaturação e ligações na agregação','T1',fora='outra aula: agregação e amiloide são da Bioquímica 09 Proteínas II')
it('F12-1','prova','P1 2021 respostas 2h (p36)','F12','B3','A proteína precisa enovelar para funcionar e muitas só funcionam após processamento, como a glicosilação','T1')
it('F24-1','prova','P2 turma 113 (foto WA0054)','F24','B4','O estado de glicosilação no RE indica se a proteína enovelou; proteína de secreção regulada não é traduzida em vesícula','T1')
it('F39-1','prova','P2 turma 113 Q7 (foto WA0069)','F39','B3','Mesma Q7 da P1 2024 (enovelamento e secreção regulada)','T1')
it('F42-1','resumo','Resumo veteranos P2 p48','F42','B3','Pontes dissulfeto estabilizam; glicosilação identifica e protege; o citosol redutor e a posição das enzimas no lúmen impedem glicosilar no citosol; controle de qualidade por chaperonas antes da saída do RE','T1')
it('F42-2','resumo','Resumo veteranos P2 p48–49','F42','B7','Golgi: cis recebe, modificações por cisterna, fosforilação de oligossacarídeos; secreção regulada aguarda sinal','T2')
it('F1-1','apostila','Apostila Etapa 1 §1.2','F1','B3','Hsp70 segura durante a tradução, impedindo agregação; Hsp60 enclausura depois; ambas gastam ATP','T3')
it('F1-2','apostila','Apostila Etapa 1 §1.3','F1','B3','O RE é oxidante e o citosol redutor, por isso as pontes S–S se formam no RE; proteínas secretadas acumulam pontes','T1')
it('F1-3','apostila','Apostila Etapa 1 §1.4','F1','B4','N-glicosilação: bloco de 14 açúcares montado no dolicol e transferido em bloco à asparagina','T2')
it('F1-4','apostila','Apostila Etapa 1 §1.5','F1','B5','Calnexina segura a proteína monoglicosilada; sem sucesso, ERAD retrotransloca ao citosol e o proteassomo degrada; UPR reduz tradução e aumenta chaperonas','T2')
it('F1-5','apostila','Apostila Etapa 1 §2.1','F1','B7','Manose-6-fosfato na cis marca enzimas lisossômicas; sulfatação e ácido siálico na trans','T1')
it('F1-6','apostila','Apostila Etapa 1 §2.2','F1','B7','N-ligada começa no RE em bloco; O-ligada só no Golgi, um açúcar por vez em Ser/Thr; sulfatação dá carga negativa','T3')
it('F1-7','apostila','Apostila Etapa 1 §2.3','F1','B8','Clivagem proteolítica é irreversível: insulina (peptídeo-sinal no RE, peptídeo C no Golgi), POMC dá ACTH ou MSH, zimogênios ativados no intestino','T2')
it('F1-8','apostila','Apostila Etapa 1 §3.1','F1','B6','KDEL (solúveis) e KKXX (transmembrana) trazem os residentes do RE de volta em vesículas COPI','T1')
it('F1-9','apostila','Apostila Etapa 1 §3.2','F1','B9','Secreção regulada libera grânulos em pulso quando o Ca2+ sobe; constitutiva mantém o fluxo e repõe a membrana','T3')
it('F1-10','apostila','Apostila Etapa 1 (peptídeo C como marcador, pancreatite, doença das células I)','F1','B8','Peptídeo C como marcador clínico, pancreatite por ativação precoce de zimogênios e doença das células I','T7',fora='não dado na aula: doenças e marcadores clínicos não estão nas lâminas')
it('F64-1','exercicio','Roteiro Q6–Q7','F64','B3','O que são chaperonas (exemplo e mecanismo) e como o enovelamento interfere na função','T1')
it('LV1','livro','Alberts Fund. cap. 15 Conceitos essenciais (p. 549)','F63','B5','A saída do RE é um controle de qualidade: proteína mal enovelada fica retida e é degradada; o acúmulo expande a capacidade do RE','T1')
it('LV2','livro','Alberts Fund. cap. 15 Conceitos essenciais','F63','B3','No lúmen do RE as proteínas dobram, se associam a parceiras, formam pontes dissulfeto e recebem oligossacarídeos','T4')
it('LV3','livro','Alberts Fund. cap. 15 Conceitos essenciais','F63','B7','O Golgi modifica os oligossacarídeos, distribui as proteínas e as despacha da rede trans para membrana, lisossomo ou vesícula secretora','T2')
it('LV4','livro','Alberts Fund. cap. 15 Conceitos essenciais','F63','B9','Exocitose constitutiva em todas as células (entrega lipídeos e proteínas à membrana e secreta); regulada só em células secretoras, sob sinal','T3')
d=dict(
 o_que_a_aula_ensina='O que acontece com a proteína depois de traduzida no RE e no Golgi e como isso prepara a secreção: enovelamento com chaperonas (Hsp70, Hsp60), pontes dissulfeto pela PDI, glicosilação N-ligada em bloco que marca o enovelamento (calnexina), destino das mal enoveladas (proteassomo, UPR), retorno dos residentes do RE (KDEL), modificações por cisterna do Golgi, glicosilação O-ligada, clivagem proteolítica (pré-pró-insulina), secreção constitutiva e regulada e tipos de glândula.',
 onde_se_encaixa='Terceira aula de compartimentos: completa a via secretória da 16 (RE, Golgi, vesículas) com as modificações e a secreção; usa a estrutura de proteínas da Bioquímica 08 e prepara histologia de glândulas (UC02).',
 o_que_lembrar='Hsp70 × Hsp60; PDI no RE oxidante; N-glicosilação em bloco na asparagina e o ciclo da calnexina; ERAD e UPR; KDEL e COPI; cis/medial/trans; O-glicosilação em Ser/Thr no Golgi; para que glicosilar; pré-pró-insulina → pró-insulina → insulina + peptídeo C; constitutiva × regulada; exócrina × endócrina; holócrina, merócrina, apócrina.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[
  dict(id='B1',laminas=[4,11],papel='principio',titulo='Modificações pós-traducionais e estrutura'),
  dict(id='B2',laminas=[12,15],papel='principio',titulo='Sequências-sinal e tradução no RE (repetição)'),
  dict(id='B3',laminas=[16,24],papel='principio',titulo='Enovelamento, chaperonas e pontes dissulfeto'),
  dict(id='B4',laminas=[25,30],papel='principio',titulo='Glicosilação no RE e controle de qualidade'),
  dict(id='B5',laminas=[31,34],papel='principio',titulo='Proteínas mal enoveladas: degradação e UPR'),
  dict(id='B6',laminas=[35,37],papel='principio',titulo='RE → Golgi e retorno ao RE'),
  dict(id='B7',laminas=[38,43],papel='principio',titulo='Modificações no Golgi e glicosilação O-ligada'),
  dict(id='B8',laminas=[44,45],papel='principio',titulo='Clivagem proteolítica'),
  dict(id='B9',laminas=[47,55],papel='principio',titulo='Secreção proteica e glândulas'),
  dict(id='B9e',laminas=[51,53],papel='exemplo',titulo='Exemplos: insulina e mucina',ilustra='B9')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
