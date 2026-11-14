import json
itens=[]
def it(i,f,ref,arq,b,s,t,fora=''):
    x=dict(id=i,fonte=f,ref=ref,bloco=b,saber=s,tipo=t,fora=fora)
    if arq: x['arquivo']=arq
    itens.append(x)
CLIN='não dado na aula: aplicação clínica (diagnóstico) fica fora na UC01 (F-20261113-CLAUDE-04/09)'
# lâminas (folhetos de 4 por página)
it('L1a','lamina','1','','B1','Purificar é separar uma proteína de milhares misturadas na célula ou no sangue; começa-se por um material onde ela é abundante (Hb no eritrócito)','T1')
it('L1b','lamina','1','','B1','As propriedades individuais exploradas são tamanho, carga, solubilidade e afinidade por ligante: cada técnica transforma uma delas em separação','T4')
it('L1c','lamina','1','','B1','Solubilidade diferencial: pouco sal aumenta a solubilidade (salting in); muito sal tira a água de hidratação e a proteína precipita (salting out), cada uma numa concentração diferente','T2')
it('L1d','lamina','1','','B1','A precipitação por sulfato de amônio é frequentemente a primeira etapa da purificação','T1')
it('L2a','lamina','2','','B2','Cromatografia em coluna: a fase móvel com as proteínas atravessa a matriz (fase estacionária), e a matriz decide o critério: tamanho, carga ou afinidade','T4')
it('L2b','lamina','2','','B2','Filtração em gel (peneira molecular): as grandes não entram nos poros e saem primeiro; as pequenas entram nos poros e saem depois','T2')
it('L2c','lamina','2','','B2','Troca iônica: a resina carregada retém a proteína de carga oposta no pH usado; a retida sai com sal crescente','T2')
it('L2d','lamina','2','','B2','Afinidade: um ligante específico preso à resina retém só a proteína-alvo, que sai com o ligante livre em solução','T2')
it('L3a','lamina','3','','B3','Eletroforese: no campo elétrico a proteína migra para o polo de carga oposta, e a diferença de carga é a base da separação; no soro separa albumina e globulinas α1, α2, β e γ','T2')
it('L3b','lamina','3','','B3','Focalização isoelétrica: num gradiente de pH cada proteína migra até o ponto em que pH = pI, fica sem carga e para','T2')
it('L3c','lamina','3','','B3','Em gel de poliacrilamida a eletroforese também separa por tamanho: o gel funciona como peneira e as menores migram mais longe','T2')
it('L3d','lamina','3','','B3','O SDS iguala a carga: liga-se ao longo da cadeia, desnatura e dá carga negativa proporcional ao tamanho, então a migração depende só da massa','T2')
it('L4','lamina','4','','B3','Eletroforese bidimensional: primeiro focalização isoelétrica numa fita (pI), depois SDS-PAGE perpendicular (massa); cada proteína vira um ponto','T2')
# provas
it('Q0350','prova','q-0350','banco','B3','O SDS não quebra dissulfeto e o redutor (DTT) quebra: 180 sem DTT que vira 90 com DTT são duas cadeias de 90 ligadas por S-S; a filtração em gel dá a massa nativa (400 = 160 + 90 + 90 + 60)','T2')
it('F12-1','prova','caderno P1 item 114 (400 kDa)','F12','B3','Mesma questão dos 400 kDa: SDS com e sem DTT e massa nativa pela exclusão','T2')
it('F17-1','prova','compostas respostas (400 kDa e questão 2)','F17','B3','Resolução: a banda que muda com DTT revela cadeias unidas por dissulfeto; resina negativa retém quem tem pI acima do pH','T2')
it('F13-1','prova','P1 2020 Q13 (fosfatase mutante)','F13','B3','Trocar Asp por Asn muda a carga e o pI sem mudar massa nem atividade: só a focalização isoelétrica separa a mutante (gabarito c)','T2')
it('F13-2','prova','P1 2020 Q14 (permeação em gel)','F13','B2','Na permeação em gel só o tamanho decide: urease, catalase, hemoglobina, lactoglobulina; pI e pH do tampão são distratores','T1')
it('F13-3','prova','P1 2020 Q15 (coluna aniônica, KCl)','F13','B2','Coluna aniônica (resina positiva) retém as negativas; com KCl crescente sai por último a mais negativa, de menor pI: pI de A > B > C > D','T2')
it('F14-1','prova','P1 2021 Q13 a Q15 (mesmas, com resolução)','F14','B2','A resolução de aluno da Q15 marca D e inverte a resina: coluna aniônica é positiva e liga ânions','T2')
it('F16-1','prova','compostas Q2 (gel 2D de 4 proteínas)','F16','B2','pH abaixo do pI deixa a proteína positiva: resina negativa em pH 6 retém C (pI 7) e D (pI 9) e deixa sair A e B (pI 4); na filtração em gel a de 300 kDa sai primeiro','T2')
it('F6-1','prova','compilado 2023 Q1 (troca iônica simulada)','F6','B2','Na troca iônica a proteína que sai com menos sal é a ligada mais fraco, a menos carregada no sinal oposto ao da resina','T2')
it('F35-1','prova','foto da resposta de aluno à 2023 Q1','F35','B2','Resposta de aluno: em coluna aniônica a de pI menor (mais negativa) sai depois','T2')
it('F6-2','prova','compilado 2023 Q2 (IEF separa por quê)','F6','B3','A focalização isoelétrica separa pelo pI, que vem do balanço entre aminoácidos ácidos e básicos','T1')
it('F6-3','prova','compilado 2023 Q8b (variantes de Hb em IEF)','F6','B3','Uma variante só muda o pI se a troca altera carga: Glu por Val, Val por Glu e Lys por Asn mudam; troca de neutro por neutro não','T2')
it('F21-1','prova','foto de prova 8b (OCR)','F21','B3','Mesma 8b: variantes de Hb com pI diferente no gel de focalização isoelétrica','T2')
it('F15-1','prova','P1 2024 Q9 (eletroforese da alanina pH 9,8)','F15','B3','pH acima do pI deixa a molécula negativa e ela migra para o polo positivo; abaixo do pI, positiva, migra para o negativo','T2')
it('F15-2','prova','P1 2024 Q16 (interação afetada pelo SDS)','F15','B3','O SDS rompe interações hidrofóbicas e não a ligação peptídica','T1','outra aula: 09 Proteínas II, desnaturação por detergente já tem card instalado')
it('F15-3','prova','P1 2024 Q19B (Hb Cowtown pH 6)','F15','B3','His trocada por Leu só muda a carga em pH perto do pKa da His','T2','outra aula: Hemoglobina 12/13 (variantes de Hb e pKa da His da 08)')
it('F5-1','exercicio','lista P1 1d (tripeptídeo pH 7)','F5','B3','Peptídeo de pI 10,2 em pH 7 está positivo e migra para o polo negativo','T2')
it('F5-2','exercicio','lista P1 3 (variantes de Hb pH 8,6)','F5','B3','Em pH 8,6 a Hb é negativa: trocar Glu por Lys (HbC) deixa a variante menos negativa e mais lenta para o polo positivo','T2')
it('F64-1','exercicio','Exercícios I q2 (albumina, Hb, histona)','F64','B3','Albumina pI 4,9 é negativa em pH 7,4 e a histona pI 10,8 é positiva','T1','outra aula: 08 Proteínas I e Aminoácidos (carga pela relação pH e pI)')
it('F4-1','exercicio','IQUSP lab multimídia (ProtLab)','F4','B2','Começa-se pelos métodos econômicos e confere-se a pureza com PAGE; DEAE e Q são resinas positivas, CM e S negativas','T1')
it('AL-1','exercicio','Alberts Problems 8-31','','B3','Pequenas saem depois na filtração em gel e correm mais longe no SDS-PAGE: tamanho ordena nos dois, em sentidos opostos','T3')
it('AL-2','exercicio','Alberts Problems 8-32 e 8-42','','B3','No SDS-PAGE o polo positivo fica embaixo, e o log da massa varia em reta com a distância migrada','T1')
# resumos de veterano
it('F10-1','resumo','Aoyama P1 (Purificação)','F10','B1','A purificação começa homogeneizando o tecido em meio isotônico e separando o extrato por centrifugação','T1')
it('F10-2','resumo','Aoyama P1 (solubilidade)','F10','B1','No pI a solubilidade é mínima, porque sem carga as moléculas não se repelem','T1')
it('F10-3','resumo','Aoyama P1 (salting out)','F10','B1','Sal em excesso deixa a água de solvatação insuficiente e as proteínas se agregam, cada uma no seu limite','T2')
it('F10-4','resumo','Aoyama P1 (filtração em gel)','F10','B2','A filtração em gel também serve para tirar o sal da preparação','T1')
it('F63-1','resumo','Liao (troca iônica e afinidade)','F63','B2','Na troca iônica a proteína retida sai com sal (compete pela resina) ou mudando o pH (muda a carga dela)','T2')
# livro de referência e Marzzoco
it('F69-1','livro','Lehninger 3.3 (diálise)','F69','B1','A diálise retém a proteína na membrana semipermeável e troca o sal e os solutos pequenos, por exemplo para tirar o sulfato de amônio','T2')
it('F69-2','livro','Lehninger 3.3 (ordem das etapas)','F69','B1','Etapas baratas e de grande capacidade (salting out) vêm primeiro; colunas caras e de alta resolução depois, quando a amostra já é pequena','T2')
it('F69-3','livro','Lehninger 3.3 (atividade específica)','F69','B3','Atividade específica = unidades da enzima por mg de proteína total: sobe a cada etapa e fica constante quando a enzima está pura, enquanto a atividade total cai','T2')
it('F69-4','livro','Lehninger 3.3 (eletroforese analítica)','F69','B3','A eletroforese não serve para purificar: é analítica, mostra a pureza e estima massa e pI','T1')
it('F69-5','livro','Lehninger 3.3 (troca catiônica, problema 3-1)','F69','B2','Resina de troca catiônica é negativa: retarda a proteína positiva, e a negativa sai antes','T2')
it('F69-6','livro','Lehninger 3.3 (SDS separa subunidades)','F69','B3','No SDS-PAGE cada subunidade aparece como uma banda própria','T1')
it('F69-7','livro','Lehninger 3.3 (HPLC)','F69','B2','A HPLC empurra a fase móvel com alta pressão: menos tempo na coluna, menos difusão e mais resolução','T1')
it('F69-8','livro','Lehninger 3.3 (2D)','F69','B3','O gel 2D separa proteínas de mesma massa com pI diferente, e de mesmo pI com massa diferente','T1')
it('F70-1','livro','Marzzoco cap. 2 (sulfato de amônio)','F70','B1','O sulfato de amônio é muito solúvel e estabiliza a forma nativa: precipita a proteína sem desnaturar','T1')
it('F70-2','livro','Marzzoco cap. 2 (solventes orgânicos)','F70','B1','Etanol e acetona também precipitam proteínas, a 0 °C para não desnaturar','T1')
it('F70-3','livro','Marzzoco cap. 2 (ligantes de afinidade)','F70','B2','Na afinidade o ligante preso pode ser substrato, produto ou inibidor competitivo da enzima, ou o antígeno de um anticorpo','T1')
# apostila NEBLI antiga
it('F2-1','apostila','apostila Etapa 1 (gel filtração × SDS-PAGE)','F2','B3','Filtração em gel dá a massa nativa e o SDS-PAGE a massa de cada cadeia: 240 kDa nativa com banda de 60 kDa é um tetrâmero','T3')
it('F2-2','apostila','apostila Etapa 1 (rendimento)','F2','B3','Rendimento é a porcentagem da atividade inicial que sobrou; cai a cada etapa enquanto a pureza sobe','T1')
it('F2-3','apostila','apostila Etapa 1 (His-tag)','F2','B2','His-tag de seis histidinas liga níquel imobilizado e sai com imidazol','T1','não dado na aula: His-tag não aparece nas lâminas nem nas provas da aula')
it('F2-4','apostila','apostila Etapa 1 (aplicações clínicas)','F2','B3','Western blot, pico monoclonal e hemoglobinopatias por IEF',  'T1',CLIN)
blocos=[dict(id='B1',laminas=[1,1],papel='principio',titulo='O problema, propriedades e solubilidade'),
 dict(id='B2',laminas=[2,2],papel='principio',titulo='Cromatografia: tamanho, carga, afinidade'),
 dict(id='B3',laminas=[3,4],papel='principio',titulo='Eletroforese: carga, pI, tamanho e 2D')]
d=dict(o_que_a_aula_ensina='Purificação de proteínas: o problema (milhares de proteínas misturadas, começar por material rico na proteína), as propriedades exploradas (tamanho, carga, solubilidade, afinidade), a precipitação por sulfato de amônio (salting in e out), a cromatografia em coluna por tamanho (filtração em gel), carga (troca iônica) e afinidade, e a eletroforese por carga, por pI (focalização isoelétrica), por tamanho (SDS-PAGE) e bidimensional.',
 onde_se_encaixa='Usa o pI e a carga dos aminoácidos (08) e a desnaturação e os dissulfetos (09); prepara a Hemoglobina (variantes separadas por carga) e a enzimologia (atividade específica).',
 o_que_lembrar='Cada técnica transforma uma propriedade em separação; sal em excesso precipita; na filtração em gel a grande sai primeiro; resina retém carga oposta e sal solta; afinidade solta com ligante livre; pH acima do pI deixa negativa; IEF para no pI; SDS iguala a carga e só a massa conta, redutor quebra S-S; 2D = pI e massa.',
 clinica_e_tema=False, motivo_clinica='', blocos=blocos, itens=itens, laminas_sem_conteudo={})
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
