import json
itens=[]
def it(i,f,ref,arq,b,s,t,fora=''):
    x=dict(id=i,fonte=f,ref=ref,bloco=b,saber=s,tipo=t,fora=fora)
    if arq: x['arquivo']=arq
    itens.append(x)
HB2='outra aula: Hemoglobina II (13), moduladores alostéricos, transporte de CO2 e H+, HbF e HbS'
CLIN='não dado na aula: clínica (diagnóstico, sintomas ou tratamento) fica fora na UC01 (F-20261113-CLAUDE-04/09)'
# lâminas (folhetos de 4 por página; Hb I = páginas 1–5)
it('L1a','lamina','1','','B1','Roteiro da Hb I: estrutura da Hb e do heme, teoria da ligação proteína-ligante, Hb como transportador de O2, Hb como proteína alostérica','T4')
it('L1b','lamina','1','','B1','A hemoglobina adulta é um tetrâmero de duas cadeias α e duas β (α2β2), cada uma com um heme','T1')
it('L2a','lamina','2','','B1','Interações α1β1 e α2β2 mantêm os dímeros, e o contato entre os dímeros (α1β2) é o que muda com o O2','T2')
it('L2b','lamina','2','','B1','Mioglobina e cada subunidade da Hb têm a mesma dobra; heme é grupo prostético: proteína sem ele é apoproteína, com ele holoproteína','T1')
it('L2c','lamina','2','','B1','Heme = protoporfirina IX + Fe2+; com o ferro oxidado a Fe3+ (férrico) o heme não liga O2','T2')
it('L2d','lamina','2','','B1','Vizinhança do heme: His F8 (proximal) liga o Fe; His E7 (distal) fica do lado do O2; cada heme liga um O2, e a Hb liga 4','T2')
it('L3a','lamina','3','','B1','O CO se liga ao Fe do heme no mesmo sítio do O2, em linha reta, enquanto o O2 liga inclinado','T2')
it('L3b','lamina','3','','B2','Ligação proteína-ligante é um equilíbrio P + L ⇌ PL; Kd = [P][L]/[PL]','T2')
it('L3c','lamina','3','','B2','Fração de sítios ocupados θ = [L]/([L] + Kd): curva hiperbólica, e Kd é a [L] com metade dos sítios ocupados','T2')
it('L3d','lamina','3','','B2','A mioglobina seria um mau transportador: com alta afinidade fica quase saturada nos tecidos e libera pouco O2','T2')
it('L4a','lamina','4','','B3','O transportador ideal tem afinidade alta em pO2 alta (pulmão) e baixa em pO2 baixa (tecido); a afinidade depende da forma','T2')
it('L4b','lamina','4','','B3','A Hb existe em duas conformações: T (tensa, baixa afinidade) e R (relaxada, alta afinidade); alostérica = outras formas','T3')
it('L4c','lamina','4','','B3','A curva da Hb passa da curva do estado T para a do estado R: sigmoide entre duas hipérboles','T2')
it('L4d','lamina','4','','B3','O O2 induz a mudança de T para R: o O2 é modulador alostérico da Hb','T1')
it('L5a','lamina','5','','B3','Ao ligar O2, o Fe entra no plano do heme e puxa a His F8 e a hélice F, o que muda o contato entre as subunidades','T2')
it('L5b','lamina','5','','B3','Comportamento alostérico: cada O2 ligado facilita o seguinte (cooperatividade positiva)','T2')
it('L5c','lamina','5','','B3','Cooperatividade positiva: a Hb liga 4 O2, a afinidade aumenta a cada O2 ligado pela mudança de conformação; desoxi = T, oxi = R','T2')
# provas e banco
it('Q0329','prova','q-0329','banco','B1','As duas ligações livres do Fe2+ do heme ficam com o N da His proximal (F8) e com uma molécula de O2 (P1 2020/2021 Q20, gabarito B)','T2')
it('F15-1','prova','P1 2021 Q20 (mesma da 2020)','F15','B1','Gabarito B: uma molécula de O2 e um átomo da His proximal ocupam as duas posições livres do Fe','T2')
it('F14-1','prova','P1 2020 Q20','F14','B1','Mesma questão das ligações do Fe2+ do heme','T2')
it('F12-1','prova','P1 bioquímica 2021 (resolução)','F12','B3','Alosteria: ligante num sítio muda a afinidade de outro sítio, como o H+ que não liga no heme mas muda a afinidade por O2','T1')
it('Q0347','prova','q-0347','banco','B3','Hb tetramérica sigmoide transporta; Mb monomérica hiperbólica armazena O2 no músculo','T3')
it('F17-1','prova','compostas enunciados q2 (Mb e Hb)','F17','B3','Por que múltiplas cadeias: o tetrâmero permite cooperatividade e regulação, o monômero só alta afinidade','T3')
it('F18-1','prova','compostas respostas q2','F18','B3','A Mb não responde ao BPG porque é monomérica e não tem a cavidade entre subunidades','T2')
it('Q0080','prova','q-0080','banco','B1','Questão de canais iônicos etiquetada como Hb I','T1','outra aula: Fisiologia de membranas (canais iônicos), etiqueta errada no banco')
it('F7-1','prova','compilado 2023 Q4 (cooperatividade)','F7','B3','A cooperatividade vem da mudança de conformação a cada O2 ligado, que torna a última ligação muito mais afim que a primeira','T2')
it('F39-1','prova','compilado 2023 Q6 (foto)','F39','B3','O estado T é estabilizado por pontes salinas entre as cadeias e o Fe se move para o plano do heme ao ligar O2; CO2 não liga no Fe','T2')
it('F16-1','prova','P1 2024 Q14 (curvas em pH 7,2 e 7,6)','F16','B3','Deslocamento da curva com o pH',  'T2',HB2)
it('F6-1','exercicio','lista P1 Hb q1 (pO2 10 → 4 kPa)','F6','B3','Indo de 10 para 4 kPa a Hb libera boa parte do O2 e a Mb quase não libera','T2')
it('F6-2','exercicio','lista P1 Hb q2 (Mb e Hb a 2 kPa)','F6','B3','Juntas, a Mb recebe O2 da Hb porque tem afinidade maior em qualquer pO2: é o que ocorre no músculo','T2')
it('F6-3','exercicio','lista P1 Hb q3 (paradoxo do CO)','F6','B3','O CO ocupa hemes e ainda trava as outras subunidades em R: elas pegam O2 no pulmão e não o soltam no tecido','T2')
it('F6-4','exercicio','lista P1 Hb q4 (alosteria × cooperatividade)','F6','B3','Cooperatividade é um caso de alosteria: o próprio ligante (O2) muda a afinidade dos outros sítios','T3')
it('F49-1','prova','caderno P2 (Enzimas II, definição de alosteria)','F49','B3','Interação alostérica: a ligação num sítio afeta a ligação em outro sítio da mesma proteína','T1')
it('F5-1','exercicio','Exercícios IQUSP (Hb)','F5','B3','Exercícios IQUSP de Hb repetem a lista P1 (curvas de Mb e Hb, CO)','T2')
# resumos de veterano
it('F63-1','resumo','resumo da turma (heme na cavidade apolar)','F63','B1','O heme fica numa cavidade de resíduos apolares, que deixa o Fe2+ ligar O2 sem oxidar a Fe3+','T2')
it('F63-2','resumo','resumo da turma (Fe entra no plano)','F63','B3','Na desoxi-Hb o Fe está fora do plano e o anel é côncavo; com O2 o Fe entra no plano e o anel se achata','T2')
it('F63-3','resumo','resumo da turma (66% × 7%)','F63','B3','Entre pulmão e tecido a Hb entrega cerca de 66% do O2 que pode carregar; a Mb entregaria só uns 7%','T2')
it('F63-4','resumo','resumo da turma (dímeros giram)','F63','B3','Na passagem de T para R os dois dímeros αβ giram uns 15° um em relação ao outro; os dímeros em si quase não mudam','T1')
it('F11-1','resumo','Aoyama P1 (Hb)','F11','B1','Oxi-Hb vermelha (arterial) e desoxi-Hb azulada (venosa)','T1')
it('F64-1','resumo','Liao (His distal polariza o O2)','F64','B1','A His distal faz ponte de H com o O2 e favorece sua ligação','T2')
# livros
it('F70-1','livro','Lehninger 5.1 (por que heme)','F70','B1','Nenhuma cadeia lateral liga O2 de modo reversível e o Fe livre gera radicais, por isso o Fe vai preso no heme','T2')
it('F70-2','livro','Lehninger 5.1 (His distal e CO)','F70','B1','O CO liga 20.000× melhor que o O2 ao heme livre e só ~200× na globina, porque a His distal impede a ligação linear do CO','T2')
it('F70-3','livro','Lehninger 5.1 (Kd e afinidade)','F70','B2','Kd menor = afinidade maior; Ka = 1/Kd; para 90% dos sítios ocupados [L] precisa ser 9× o Kd','T2')
it('F70-4','livro','Lehninger 5.1 (P50)','F70','B2','Para O2 usa-se a pressão: θ = pO2/(pO2 + P50); P50 é a pO2 com metade dos sítios ocupados','T1')
it('F70-5','livro','Lehninger 5.1 (interfaces)','F70','B1','A interface α1β1 é forte e quase não muda; a α1β2 é onde os pares iônicos se rompem na passagem para R','T2')
it('F70-6','livro','Lehninger 5.1 (T tensa)','F70','B3','T é chamada tensa porque é estabilizada por mais pares iônicos, muitos na interface α1β2','T2')
it('F70-7','livro','Lehninger 5.1 (cadeia única não é sigmoide)','F70','B3','Proteína de um só sítio não dá curva sigmoide mesmo mudando de forma: a cooperatividade exige subunidades que se comunicam','T2')
it('F70-8','livro','Lehninger 5.1 (Hill)','F70','B3','Coeficiente de Hill: nH = 1 sem cooperatividade, > 1 positiva, < 1 negativa; na Hb nH ≈ 3, menor que os 4 sítios','T2')
it('F70-9','livro','Lehninger 5.1 (modelos)','F70','B3','Modelo concertado: toda a molécula é T ou R; modelo sequencial: cada subunidade muda e induz a vizinha','T3')
it('F70-10','livro','Lehninger 5.1 (homotrópica)','F70','B3','Homotrópica: o modulador é o próprio ligante (O2); heterotrópica: outra molécula','T3')
it('F71-1','livro','Marzzoco (4ª molécula)','F71','B3','A quarta molécula de O2 liga muito mais facilmente que a primeira','T1')
it('F71-2','livro','Marzzoco (Mb afinidade)','F71','B3','A Mb tem afinidade maior que a Hb em qualquer pO2, então o O2 passa do sangue para o músculo','T2')
# apostila NEBLI e extras
it('F1-1','apostila','apostila Etapa 2 (monômeros independentes)','F1','B3','Quatro monômeros que não interagem dão curva hiperbólica: sem comunicação não há cooperatividade','T2')
it('F1-2','apostila','apostila (mutante que não vai a R)','F1','B3','Hb presa em T teria curva hiperbólica de baixa afinidade e não saturaria no pulmão','T2')
it('F1-3','apostila','apostila (metemoglobina)','F1','B1','Fe3+ no heme é metemoglobina, que não transporta O2','T1')
it('F2-1','exercicio','extras autorais (CO desloca à esquerda)','F2','B3','O CO desloca a curva de O2 para a esquerda: aumenta a afinidade das subunidades que sobram','T2')
it('F2-2','exercicio','extras autorais (clínica do CO)','F2','B3','Intoxicação por CO: quadro e tratamento','T1',CLIN)
# arquivos varridos sem Hb (achados por 'heme' ou 'alostérica' em outra aula)
for fid,nm,mot in (('F8','resumo P2 (duplicata)','outra aula: enzimas alostéricas e heme dos citocromos (P2)'),('F45','resumo P2','outra aula: regulação alostérica de enzimas e succinil-CoA como precursor do heme'),
    ('F46','resumo P2 completo','outra aula: enzimas alostéricas e citocromos (P2)'),('F48','P2 bioquímica turma 95','outra aula: regulação alostérica da gliconeogênese'),
    ('F56','P2 fisiologia turma 99','outra aula: NO liga o heme da guanilil ciclase (Fisiologia)'),('F58','resumo P3','outra aula: citocromos e CO no complexo IV (cadeia respiratória)'),
    ('F61','caderno P3','outra aula: regulação alostérica da gliconeogênese'),('F13','caderno P1','outra aula: itens do caderno P1 de Hb já entram pelas provas F14/F15/F17')):
    it(fid+'-1','resumo' if 'resumo' in nm else 'prova',nm,fid,'B1','Trecho achado pela busca por termo da aula, de outro assunto','T1',mot)
blocos=[dict(id='B1',laminas=[1,3],papel='principio',titulo='Estrutura da Hb e do heme'),
 dict(id='B2',laminas=[3,3],papel='principio',titulo='Ligação proteína-ligante: Kd e θ'),
 dict(id='B3',laminas=[4,5],papel='principio',titulo='Transportador, T e R, alosteria e cooperatividade')]
sem={'6':'Hemoglobina II (aula 13): moduladores H+, BPG, CO2, NO','7':'Hemoglobina II (aula 13): BPG e efeito Bohr','8':'Hemoglobina II (aula 13): temperatura e transporte de O2, H+ e CO2','9':'Hemoglobina II (aula 13): variantes HbA, HbF e HbS','10':'links de recursos na web, sem conteúdo'}
d=dict(o_que_a_aula_ensina='Hemoglobina I: estrutura da Hb (α2β2, dímeros e interfaces), heme (protoporfirina IX + Fe2+, His proximal e distal, CO), teoria da ligação proteína-ligante (equilíbrio, Kd, θ hiperbólica), mioglobina como armazenadora e mau transportador, e a Hb como proteína alostérica: estados T e R, mudança de conformação pelo O2 e cooperatividade que dá a curva sigmoide.',
 onde_se_encaixa='Aplica estruturas e forças das Proteínas I e II à função; prepara a Hemoglobina II (moduladores, Bohr, BPG, HbF, HbS) e as enzimas alostéricas.',
 o_que_lembrar='Fe2+ liga O2 e Fe3+ não; His F8 liga o Fe e a E7 o O2; Kd = [L] a meia saturação, menor Kd mais afinidade; Mb hiperbólica armazena; Hb sigmoide transporta porque passa de T a R; o Fe entra no plano e puxa a hélice F; cooperatividade é alosteria homotrópica.',
 clinica_e_tema=False, motivo_clinica='', blocos=blocos, itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
