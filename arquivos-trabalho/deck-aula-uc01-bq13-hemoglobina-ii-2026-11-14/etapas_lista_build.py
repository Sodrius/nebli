import json
itens=[]
def it(i,f,ref,arq,b,s,t,fora=''):
    x=dict(id=i,fonte=f,ref=ref,bloco=b,saber=s,tipo=t,fora=fora)
    if arq: x['arquivo']=arq
    itens.append(x)
HB1='outra aula: Hemoglobina I (12), estrutura, heme, Kd, T e R e cooperatividade já têm card'
CLIN='não dado na aula: clínica (quadro, diagnóstico ou tratamento) fica fora na UC01 (F-20261113-CLAUDE-04/09)'
# lâminas (Hb II = páginas 6 a 9, folhetos de 4)
it('L6a','lamina','6','','B1','Além do O2, H+, BPG, CO2 e NO modulam a afinidade da Hb por O2: são moduladores alostéricos (heterotrópicos)','T4')
it('L6b','lamina','6','','B1','Efeito Bohr: quanto mais H+, menor a afinidade da Hb por O2 (curva para a direita); H+ e O2 não competem pelo mesmo sítio','T2')
it('L6c','lamina','6','','B1','H+ se liga à Hb e induz a forma T: as interações iônicas formadas estabilizam T','T2')
it('L6d','lamina','6','','B2','O BPG é produzido na hemácia como subproduto da glicólise e funciona como indicador do grau de oxigenação do sangue','T1')
it('L7a','lamina','7','','B2','O BPG se liga à forma T (na cavidade entre as β) e a estabiliza; em R o sítio do BPG se fecha','T2')
it('L7b','lamina','7','','B2','O BPG ajusta a afinidade da Hb: sem BPG a Hb liga O2 muito forte; mais BPG desloca a curva para a direita','T2')
it('L7c','lamina','7','','B2','Na hipóxia (altitude) o BPG sobe, a afinidade cai e a entrega de O2 aos tecidos é mantida','T2')
it('L7d','lamina','7','','B3','O CO2 liga os grupos amino terminais da globina como carbamato (nova carga negativa), estabiliza T; ~13% do CO2 do sangue vai ligado à Hb','T2')
it('L8a','lamina','8','','B3','Temperatura mais alta reduz a afinidade da Hb por O2 (curva para a direita)','T1')
it('L8b','lamina','8','','B3','No pulmão (pO2 alta, pH alto, CO2 baixo) a Hb pega O2 e solta H+; no tecido (pO2 baixa, pH baixo, CO2 alto) solta O2 e pega H+; ~30% dos H+ do metabolismo vão para a Hb','T3')
it('L8c','lamina','8','','B1','Bohr e tampão: a His146 da β tem pKa ~8 em T e ~6,5 em R, então T tem mais afinidade por H+; H+ reduz a afinidade por O2 e O2 reduz a afinidade por H+','T2')
it('L8d','lamina','8','','B3','Transporte de CO2: no tecido a anidrase carbônica forma HCO3- e H+ na hemácia, o HCO3- sai trocado por Cl-; no pulmão o caminho se inverte','T2')
it('L9a','lamina','9','','B4','HbA (adulto) = α2β2; HbF (fetal) = α2γ2','T1')
it('L9b','lamina','9','','B4','HbS: o Glu da posição 6 da cadeia β é trocado por Val','T1')
it('L9c','lamina','9','','B4','A desoxi-HbS forma agregados não funcionais: as moléculas se alinham em filamentos e fibras','T2')
# provas e banco
it('Q0040','prova','q-0040','banco','B1','A oxi-Hb é ácido mais forte (base mais fraca) que a desoxi-Hb: ao ligar O2 a Hb solta H+ (P1 2021 Q16, alternativa A pelo comentário e pelo Marzzoco)','T2')
it('F15-1','prova','P1 2021 Q16 (oxi × desoxi como base)','F15','B1','Mesma questão: a desoxi-Hb, em T, tem mais afinidade por H+','T2')
it('Q0343','prova','q-0343','banco','B4','HbF tem afinidade maior porque a γ tem Ser no lugar da His143 da β e liga menos o BPG','T2')
it('F17-1','prova','compostas enunciados q1 (HbF × HbA e BPG)','F17','B4','Com BPG a HbF tem afinidade maior que a HbA materna; sem BPG a curva da HbA vai para a esquerda e fica quase hiperbólica','T2')
it('F18-1','prova','compostas respostas q1 (sítio do BPG)','F18','B2','O BPG liga a cavidade entre as β no estado T, revestida de cargas positivas (His e Lys) que atraem suas cargas negativas','T2')
it('F16-1','prova','P1 2024 Q14 (curvas em pH 7,2 e 7,6)','F16','B1','Curva à esquerda da de pH 7,4 = pH 7,6 (mais O2 ligado); curva à direita = pH 7,2 (gabarito: afirmações 2 e 4)','T2')
it('F14-1','prova','P1 2020 (curvas de pH e transporte de CO2)','F14','B3','A maior parte do CO2 é transportada como HCO3- no plasma','T1')
it('F15-2','prova','P1 2021 (transporte de CO2)','F15','B3','CO2 no sangue: a maior parte como bicarbonato, uma fração como carbamino-Hb e pouco dissolvido; H2CO3 não é forma de transporte','T3')
it('F16-2','prova','P1 2024 Q19 (Hb Cowtown)','F16','B1','Trocar a His146 da β (Cowtown) tira o par iônico que estabiliza T: afinidade maior e efeito Bohr menor','T2')
it('F39-1','prova','compilado 2023 Q5 (altitude, HbA × HbF)','F39','B4','A HbA após um dia em altitude (mais BPG, que ela liga bem) é a de menor afinidade','T2')
it('F23-1','prova','compilado 2023 Q7 (alcalose)','F23','B1','Alcalose por hiperventilação: pH alto aumenta a afinidade e diminui o P50 (curva à esquerda)','T2')
it('F7-1','prova','compilado 2023 Q8 (variantes)','F7','B4','Variantes de Hb: troca na superfície sem mudar carga ou tamanho quase não afeta; Pro quebra hélice; tirar His que liga BPG aumenta a afinidade','T2')
it('F12-1','prova','P1 bioquímica 2021 (H+ fora do heme)','F12','B1','O H+ liga a Hb em outro local que não o heme e mesmo assim muda a afinidade por O2','T1')
it('F6-1','exercicio','lista P1 Hb q5 (pH 7,2 × 7,6)','F6','B1','A pO2 fixa, baixar o pH de 7,4 para 7,2 faz a Hb soltar O2 (Bohr)','T2')
it('F5-1','exercicio','Exercícios IQUSP (Hb II)','F5','B2','Exercícios IQUSP de BPG e Bohr repetem a lista P1','T2')
it('F65-1','exercicio','Exercícios de Bioquímica I','F65','B1','Mesmas questões da lista P1 de Hb','T2','outra aula: idêntico ao Gabarito da lista (F6), já levado à lista')
# resumos
it('F63-1','resumo','resumo da turma (BPG sobe na hipóxia)','F63','B2','O BPG aumenta na hipóxia e em altitude e diminui a afinidade, intensificando a liberação de O2 nos tecidos','T2')
it('F63-2','resumo','resumo da turma (sangue estocado)','F63','B2','Sangue estocado perde BPG e fica com afinidade alta demais: libera menos O2','T2')
it('F63-3','resumo','resumo da turma (Hb tampão)','F63','B3','Ao captar H+ no tecido a Hb tampona o sangue','T1')
it('F11-1','resumo','Aoyama P1 (Bohr, HbF)','F11','B4','HbF: γ tem Ser neutra no lugar da His positiva da β, liga menos BPG e tem mais afinidade; a oxi-Hb materna passa O2 para a desoxi-Hb fetal','T2')
it('F64-1','resumo','Liao (moduladores)','F64','B1','Liao: H+, CO2 e BPG estabilizam T e deslocam a curva para a direita','T1')
# livros
it('F70-1','livro','Lehninger 5.1 (His HC3)','F70','B1','O principal no efeito Bohr é a His HC3 (146) da β: protonada forma par iônico com Asp94 que estabiliza T; seu pKa cai a 6 em R','T2')
it('F70-2','livro','Lehninger 5.1 (carbamino gera H+)','F70','B3','A ligação do CO2 como carbamato libera H+, contribuindo para o efeito Bohr','T2')
it('F70-3','livro','Lehninger 5.1 (um BPG por tetrâmero)','F70','B2','Só uma molécula de BPG se liga a cada tetrâmero, ao contrário de quatro O2','T1')
it('F70-4','livro','Lehninger 5.1 (altitude 40%)','F70','B2','Em altitude a entrega cai e, horas depois, o BPG sobe e devolve a entrega a ~40% do máximo','T2')
it('F70-5','livro','Lehninger 5.1 (HbS adesivo)','F70','B4','A Val6 cria um ponto hidrofóbico adesivo na superfície da β; a desoxi-HbS se associa em fibras e a HbS tem duas cargas negativas a menos','T2')
it('F70-6','livro','Lehninger 5.1 (CO2 como bicarbonato)','F70','B3','A anidrase carbônica, abundante na hemácia, hidrata o CO2 a bicarbonato e H+; a Hb leva ~40% do H+ e 15-20% do CO2','T2')
it('F70-7','livro','Lehninger 5.1 (traço falciforme)','F70','B4','Doença em homozigotos; heterozigotos (traço) e malária','T1',CLIN)
it('F71-1','livro','Marzzoco (pH no exercício)','F71','B1','No músculo em exercício o pH cai, a afinidade da Hb cai e a oferta de O2 aumenta','T2')
it('F71-2','livro','Marzzoco (variantes)','F71','B4','Troca conservativa ou na superfície causa pouco efeito; Pro numa hélice, polar no interior ou perda de par iônico alteram a função','T2')
# apostila e extras
it('F1-1','apostila','apostila (BPG estabiliza T)','F1','B2','O BPG não liga o heme: estabiliza a forma T por pontes iônicas com a cavidade entre as β','T2')
it('F1-2','apostila','apostila (HbS em R)','F1','B4','Na oxi-HbS falta o bolsão hidrofóbico receptor, por isso só a desoxi-HbS polimeriza','T2')
it('F2-1','exercicio','extras (CO2 total)','F2','B3','Quantas vias de transporte de CO2 e em que proporção','T3')
it('F2-2','exercicio','extras (clínica)','F2','B4','Hidroxiureia, malária, crises','T1',CLIN)
# demais arquivos lidos (achados por termo em outra aula)
for fid,nm,mot in (('F8','resumo P2 (duplicata)','outra aula: enzimas alostéricas e citocromos (P2)'),('F45','resumo P2','outra aula: regulação de enzimas e precursor do heme'),
    ('F46','resumo P2 completo','outra aula: enzimas e citocromos (P2)'),('F48','P2 bioquímica turma 95','outra aula: regulação alostérica da gliconeogênese'),
    ('F56','P2 fisiologia turma 99','outra aula: NO no heme da guanilil ciclase (Fisiologia)'),('F58','resumo P3','outra aula: citocromos e CO no complexo IV'),
    ('F61','caderno P3','outra aula: regulação da gliconeogênese'),('F13','caderno P1','outra aula: itens do caderno P1 de Hb já entram pelas provas F14/F15/F16/F17'),
    ('F49','caderno P2','outra aula: definição de alosteria (Enzimas II), já usada na Hb I')):
    it(fid+'-1','resumo' if 'resumo' in nm else 'prova',nm,fid,'B1','Trecho achado pela busca por termo da aula, de outro assunto','T1',mot)
blocos=[dict(id='B1',laminas=[6,8],papel='principio',titulo='Moduladores heterotrópicos e efeito Bohr'),
 dict(id='B2',laminas=[6,7],papel='principio',titulo='BPG'),
 dict(id='B3',laminas=[7,8],papel='principio',titulo='CO2, temperatura e transporte de O2, H+ e CO2'),
 dict(id='B4',laminas=[9,9],papel='exemplo',ilustra='B1',titulo='Variantes: HbF e HbS')]
sem={str(n):'Hemoglobina I (aula 12): estrutura, heme, Kd, T e R, cooperatividade' for n in range(1,6)}
sem['10']='links de recursos na web, sem conteúdo'
d=dict(o_que_a_aula_ensina='Hemoglobina II: moduladores alostéricos heterotrópicos da Hb (H+ no efeito Bohr pela His146 da β, BPG na cavidade entre as β do estado T, CO2 como carbamato, temperatura), o transporte integrado de O2, H+ e CO2 entre pulmão e tecido (anidrase carbônica, bicarbonato, tampão), e as variantes HbF (α2γ2, liga menos BPG) e HbS (Glu6Val, polimeriza desoxigenada) como mecanismo.',
 onde_se_encaixa='Continua a Hemoglobina I (T, R e cooperatividade); usa pKa e tampões (04 e 06); liga com glicólise (BPG) e com a Fisiologia respiratória (UC de sistemas).',
 o_que_lembrar='Tudo que estabiliza T baixa a afinidade e joga a curva para a direita: H+, CO2, BPG e calor; H+ e O2 não competem pelo sítio, a His146 muda de pKa entre T e R; BPG uma por tetrâmero na cavidade das β; HbF liga menos BPG; HbS Val6 adesivo só na desoxi.',
 clinica_e_tema=False, motivo_clinica='', blocos=blocos, itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
