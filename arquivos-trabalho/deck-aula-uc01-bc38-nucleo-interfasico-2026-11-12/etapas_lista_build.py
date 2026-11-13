import json
L={}
def l(ns,b,s,t,fora=''):
    for n in ns: L[n]=(b,s,t,fora)
l([2],'B1','Vantagens do núcleo: protege o genoma, separa transcrição de tradução (regulação adicional, nos dois sentidos) e permitiu genes complexos com íntrons, processados antes da tradução','T1')
l([3,4],'B2','Núcleo ao microscópio: envelope de duas bicamadas com poros, membrana externa contínua com o RE rugoso, lâmina nuclear, cromatina e nucléolo no nucleoplasma','T6')
l([5],'B2','O envelope (dupla membrana, lâmina, poros) cria um ambiente bioquímico distinto do citoplasma; o interior (cromatina, nucléolo, outras estruturas) se organiza em agrupamentos funcionais','T4')
l([6],'B2','A dupla membrana nuclear é barreira funcional, contínua com o RE, e a externa funciona como o RE','T5')
l([7,8,10],'B3','Lâmina nuclear: malha de laminas A, B1, B2 e C (filamentos intermediários de 60–80 kDa) que sustenta o envelope, liga-se a proteínas da membrana interna e se projeta para o interior','T1')
l([9],'B3','Laminas se prendem à membrana interna por proteínas como o receptor de lamina B e a emerina, e ancoram a cromatina','T5')
l([11],'B3','Na prófase as laminas são fosforiladas e o envelope se fragmenta; na telófase são desfosforiladas e o envelope se refaz em volta dos cromossomos','T2')
l([12],'B3e','Laminopatias: mutações de laminas causam distrofia muscular de Emery-Dreifuss e doença de Charcot-Marie-Tooth','T7')
l([13],'B4','Poros nucleares: únicas estruturas de tráfego entre citoplasma e nucleoplasma; complexo de ~120 nm, ~125 MDa, 60–100 proteínas; até ~20 kDa passa por difusão, acima disso por transporte ativo','T5')
l([14,15,16,17,18],'B4','Complexo do poro com simetria óctupla, anel com fibrilas citosólicas e cesto nuclear, canal central de ~9 nm (difusão) a ~40 nm (transporte)','T6')
l([19],'B5','Importação depende do sinal de localização nuclear: uma troca de aminoácido no NLS do antígeno T deixa a proteína no citoplasma; fatores de transcrição e reguladores do ciclo são importados','T1')
l([20,23],'B5','Ciclo de importação: importina leva a carga com NLS pelo poro; no núcleo Ran-GTP solta a carga; a importina volta com Ran-GTP, hidrolisado a Ran-GDP no citoplasma','T2')
l([21],'B5','Exportação: carga com sinal de exportação nuclear (NES) sai com exportina e Ran-GTP; no citoplasma o GTP é hidrolisado e a carga é liberada','T2')
l([22],'B5','Partículas de ouro mostram a carga atravessando o centro do poro nuclear','T6')
l([24],'B6','Cerca de 2 m de DNA (6 bilhões de bases) cabem num núcleo de ~10 µm e precisam continuar acessíveis à replicação e transcrição sem embaraçar','T5')
l([25],'B6','Cromatina = DNA + proteínas, condensada de forma dinâmica conforme o ciclo e o tipo celular: eucromatina × heterocromatina; heterocromatina constitutiva × facultativa','T3')
l([26],'B6','Cromossomo mitótico condensado × núcleo interfásico lisado, com a cromatina espalhada','T6')
l([27],'B6','Histonas: duas de cada H2A, H2B, H3 e H4 formam o octâmero, mais a H1; todas com carga positiva líquida','T5')
l([28,29,31],'B6','Nucleossomo (octâmero + DNA), DNA de ligação e proteínas não histonas; fibra de 10 nm (colar de contas) e fibra de 30 nm','T2')
l([30],'B6','Níveis de compactação até o cromossomo mitótico, fator de cerca de 10.000×','T2')
l([32],'B7','Territórios cromossômicos: cada cromossomo ocupa uma região própria do núcleo interfásico; domínios funcionais','T1')
l([33],'B7','Genes mudam de vizinhança nuclear quando a célula muda: perto da heterocromatina e do envelope ficam silenciados, em regiões ativas são expressos','T1')
l([34,35],'B7','Diferenciações cromossômicas vistas ao microscópio: bandas e interbandas (regiões mais e menos condensadas)','T6')
l([36,37,38,39,40],'B7','Modificações pós-traducionais e variantes de histonas: no centrômero, uma variante de H3 forma o nucleossomo onde se monta o cinetocoro, cercado de heterocromatina pericêntrica','T1')
l([41],'B8','Nucléolo: sítio de transcrição e processamento do rRNA, sem membrana, tamanho conforme a atividade, formado por proteínas e regiões cromossômicas com genes de rRNA','T1')
l([42],'B8','Genes de rRNA em tandem com espaçadores; o pré-rRNA 45S é processado em 18S, 5,8S e 28S','T2')
l([43],'B8','Regiões do nucléolo: centro fibrilar, componente fibrilar denso e componente granular; regiões organizadoras do nucléolo nos cromossomos','T4')
l([44],'B8','Proteínas ribossomais importadas se juntam aos rRNAs no nucléolo (com o 5S feito fora) e saem como subunidades 40S e 60S pelo poro','T2')
l([45,46],'B9','Outras estruturas sub-nucleares: corpos de Cajal (processamento de RNAs), GEMs (snRNPs), PML, speckles (fatores de splicing) e corpúsculos nucleares','T4')
sem={'1':'capa (envelope nuclear com poros em criofratura, repetido na lâmina 15)','47':'bibliografia'}
itens=[]
for n in range(1,48):
    if str(n) in sem: continue
    b,s,t,fora=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=fora))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
it('F56-1','prova','P3 Biocel Q1 (p1) = banco q-0293','F56','B6','Na micrografia: heterocromatina condensada (sem acesso das polimerases), nucléolo (síntese de rRNA) e eucromatina descondensada (transcrita)','T6')
it('F56-2','prova','P3 Biocel Q (p6)','F56','B6','Nucleossomo é a unidade da cromatina: histonas positivas + ~146 pb de DNA; cromatina não é toda heterocromatina; a quantidade de heterocromatina varia entre tipos celulares; histonas formam octâmero (não heptâmero) e são positivas','T1')
it('F56-3','prova','P3 Biocel demais questões (ciclo, Ki67, HPV)','F56','B6','Ciclo celular, citometria, Ki67 e HPV','T1',fora='outra aula: 40 Divisão celular e 41 Morte celular')
it('F55-1','resumo','Resumo veteranos P3 p24','F55','B1','Em procariontes transcrição e tradução são simultâneas; no eucarionte, separadas, o que permite o splicing antes da tradução','T3')
it('F55-2','resumo','Resumo veteranos P3 p24','F55','B3','Laminas se polimerizam a partir de dímeros e se prendem à membrana interna por prenilação e proteínas da membrana interna','T1')
it('F55-3','resumo','Resumo veteranos P3 p25','F55','B5','Importação em 5 etapas (NLS, importina, poro, Ran-GTP solta a carga, importina volta) e exportação com NES e exportina','T2')
it('F55-4','resumo','Resumo veteranos P3 p26','F55','B6','Heterocromatina constitutiva (nunca transcrita, ex.: satélites do centrômero) × facultativa (silenciada em um tipo celular, ativa em outros)','T3')
it('F55-5','resumo','Resumo veteranos P3 p26','F55','B8','Nucléolos se associam às regiões organizadoras; tamanho proporcional à atividade; fragmentam após a divisão e se fundem depois','T1')
it('F55-6','resumo','Resumo veteranos P3 p26–27','F55','B3','Na mitose a Cdk1 (Cdc2) fosforila laminas e poros; o envelope vira vesículas e se refaz em volta dos cromossomos','T2')
it('F55-7','resumo','Resumo veteranos P3 p27','F55','B6','Nucleossomo: 8 histonas com 147 pares de bases; H1 compacta em fibra de 30 nm','T5')
it('F1-1','apostila','Apostila Etapa 1 §2.1','F1','B4','O canal do poro é preenchido por nucleoporinas FG, que formam um filtro hidrofóbico','T1')
it('F1-2','apostila','Apostila Etapa 1 §2.3','F1','B5','Cada poro passa de 10 a 1000 macromoléculas por segundo nos dois sentidos; ribossomos saem como subunidades e mRNAs como mRNPs; DNA e histonas montadas não saem','T1')
it('F1-3','apostila','Apostila Etapa 1 §1.3','F1','B3e','Laminopatias incluem progéria e distrofias por falha estrutural do envelope','T7',fora='não dado na aula: a progéria não está nas lâminas; Emery-Dreifuss e Charcot-Marie-Tooth estão em L12')
it('LV1','livro','Alberts Fund. cap. 5 Conceitos essenciais','F63','B6','Histonas compactam o DNA em nucleossomos; com H1 formam a fibra de 30 nm, dobrada ainda mais','T2')
it('LV2','livro','Alberts Fund. cap. 5 Conceitos essenciais','F63','B7','A cromatina é dinâmica: complexos de remodelamento e modificações de histonas descompactam regiões para expressão, replicação e reparo','T1')
it('LV3','livro','Alberts Fund. cap. 15 e cap. 5','F63','B4','Proteínas nucleares entram enoveladas pelo poro com NLS; o envelope desmonta e remonta a cada mitose','T1')
d=dict(
 o_que_a_aula_ensina='O núcleo interfásico: por que ter núcleo, o envelope de duas membranas com lâmina nuclear (laminas, fosforilação na mitose, laminopatias) e poros (estrutura, difusão × transporte, importação com NLS/importina/Ran e exportação com NES/exportina), a organização interna da cromatina (eu × heterocromatina, constitutiva × facultativa, histonas, nucleossomo, fibras, compactação, territórios, vizinhanças, variante de H3 no centrômero) e o nucléolo (rRNA 45S, regiões, montagem de subunidades) com as outras estruturas sub-nucleares.',
 onde_se_encaixa='Aprofunda o núcleo apresentado em Compartimentos I (14), em diálogo com Ácidos nucleicos (Biologia Molecular 20, nucleossomo) e antes de Divisão celular (40).',
 o_que_lembrar='Vantagens do núcleo; laminas e fosforilação; laminopatias como exemplo; poro: 20 kDa, NLS × NES, importina × exportina, gradiente de Ran; eu × heterocromatina e constitutiva × facultativa; octâmero + H1; compactação 10.000×; territórios e vizinhanças; CENP-A no centrômero; nucléolo: 45S → 18S, 5,8S, 28S, três regiões, subunidades 40S/60S; Cajal, speckles.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[dict(id='B1',laminas=[2,2],papel='principio',titulo='Por que ter núcleo'),
  dict(id='B2',laminas=[3,6],papel='principio',titulo='Envelope nuclear'),
  dict(id='B3',laminas=[7,11],papel='principio',titulo='Lâmina nuclear'),
  dict(id='B3e',laminas=[12,12],papel='exemplo',titulo='Exemplo: laminopatias',ilustra='B3'),
  dict(id='B4',laminas=[13,18],papel='principio',titulo='Complexo do poro nuclear'),
  dict(id='B5',laminas=[19,23],papel='principio',titulo='Transporte nuclear'),
  dict(id='B6',laminas=[24,31],papel='principio',titulo='Cromatina e compactação'),
  dict(id='B7',laminas=[32,40],papel='principio',titulo='Organização funcional da cromatina'),
  dict(id='B8',laminas=[41,44],papel='principio',titulo='Nucléolo'),
  dict(id='B9',laminas=[45,46],papel='principio',titulo='Outras estruturas sub-nucleares')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
