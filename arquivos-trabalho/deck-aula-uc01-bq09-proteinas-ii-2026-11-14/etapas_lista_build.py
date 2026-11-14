import json
L={}
def l(ns,b,s,t,fora=''):
    for n in ns: L[n]=(b,s,t,fora)
TRAT='tratamento e diagnóstico ficam fora (F-20261113-CLAUDE-04/09): da lâmina entra só o mecanismo de agregação'
l([1],'B1','Roteiro: proteínas de membrana, fibrosas, desnaturação e agregação, dobramento e chaperonas, patologias por agregação','T4')
l([2],'B1','Proteínas de membrana atravessam a bicamada como α-hélice isolada, feixe de hélices ou barril β','T4')
l([3],'B1','Glicoforina: proteína integral do eritrócito com um só segmento transmembrana em α-hélice, que não forma poro','T1')
l([4],'B1','Na aquaporina os aminoácidos apolares ficam voltados para os lipídeos e os polares revestem o canal de água','T2')
l([5],'B2','Queratina: proteína fibrosa em coiled coil, duas α-hélices enroladas numa super-hélice','T1')
l([6],'B2','Colágeno: sequência Gly-Pro-4Hyp repetida; três cadeias se enrolam como uma trança; essa hélice é diferente da α-hélice','T2')
l([7],'B2','Na tripla hélice a glicina fica no centro, e a hidroxiprolina deriva da prolina','T1')
l([8],'B2','Escorbuto: a prolil-hidroxilase (2-oxoglutarato, O2, Fe2+) transforma prolina em hidroxiprolina e depende de vitamina C; síntese do colágeno do RE à fibrila','T2')
l([9],'B3','Desnaturação: alteração da estrutura terciária, com mudança de propriedades e perda de função; causada por pH, temperatura, força iônica e detergente','T4')
l([10],'B3','A agregação torna a desnaturação irreversível (clara de ovo cozida)','T1')
l([11,12],'B3','Desnaturação por pH: em meio ácido os COO- são protonados, as interações iônicas se desfazem e a cadeia se abre','T2')
l([13],'B4','O enovelamento pode ser espontâneo: a informação está na sequência primária','T1')
l([14],'B4','Paradoxo de Levinthal: uma busca ao acaso entre ~5 × 10^47 conformações levaria mais que a idade do universo','T1')
l([16],'B4','O dobramento segue um caminho não aleatório: colapso hidrofóbico rápido no molten globule, depois rearranjo lento','T2')
l([17],'B4','Problemas no dobramento (agregados, dissulfetos e isômeros incorretos) são contornados por chaperonas','T4')
l([18],'B4','Chaperonas reconhecem proteínas desenoveladas ou parcialmente enoveladas, ligam-se a elas e evitam a agregação','T1')
l([19],'B4','Duas famílias: Hsp70 liga a cadeia nascente com ATP; GroEL/GroES (chaperonina) forma uma câmara onde a proteína termina de dobrar','T3')
l([20],'B5','Diversas patologias têm origem em alterações na estrutura de proteínas','T1')
l([21],'B5','Anemia falciforme: HbS = Glu6Val na cadeia β; a Val apolar faz as Hb desoxigenadas se agregarem em fibras','T2','')
l([22,23],'B5','Doenças priônicas (vaca louca, scrapie, Creutzfeldt-Jakob, kuru) são causadas pela proteína PrP','T1')
l([24],'B5','A alteração da estrutura da PrP (α-hélice para folha β) cria a forma patológica','T2')
l([25],'B5','A forma patológica se replica convertendo a PrP normal ao entrar em contato com ela','T2')
l([26],'B5','O tempo de incubação das doenças priônicas reflete o tempo para formar as fibras','T1')
l([28,29],'B5','Fibras amiloides: cadeias em conformação não nativa se associam por interações como as das folhas β, num agregado organizado','T2')
l([30],'B5','No Alzheimer o peptídeo β-amiloide adquire conformação β depois de ser clivado da sua proteína precursora','T2')
l([31],'B5','Terapêutica do Alzheimer: dois alvos, produção do peptídeo Aβ e agregação','T5','outra aula: '+TRAT)
l([32],'B5','Várias doenças neurodegenerativas têm agregados proteicos como causa','T1')
l([33],'B5','No Parkinson a proteína que agrega é a α-sinucleína','T1')
l([34],'B5','As placas amiloides vêm de um fragmento da APP, cortada por proteases (secretases)','T2')
sem={'15':'vídeo do YouTube (simulação de dobramento), sem texto','27':'lâmina em branco'}
itens=[]
for n in range(1,35):
    if str(n) in sem: continue
    b,s,t,fora=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=fora))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
it('F13-1','prova','P1 2020 Q10 (desnaturante)','F13','B3','Romper só os dissulfetos (ácido iodoacético) em geral não desnatura; SDS, calor e ureia desnaturam (gabarito C)','T1')
it('F13-2','prova','P1 2020 Q12 (colágeno)','F13','B2','A afirmativa certa sobre o colágeno é a da estrutura primária repetitiva Gly-X-Y (gabarito C)','T1')
it('F13-3','prova','P1 2020 Q11 / 2024 (KAELTLR)','F13','B1','Segmento com polares e apolares alternados forma folha β anfipática capaz de formar poro (gabarito C)','T2','outra aula: estrutura secundária anfipática é da 08 (card fita-anfipatica)')
it('F15-1','prova','P1 2024 Q13 (Gly do colágeno)','F15','B2','Trocar a Gly do colágeno quase sempre causa defeito porque só a cadeia lateral da glicina cabe no centro da tripla hélice','T1')
it('F15-2','prova','P1 2024 Q11 (HbS)','F15','B5','A HbS agrega no estado desoxigenado porque a Val6 de uma Hb encaixa num bolso hidrofóbico de outra','T2')
it('F15-3','prova','P1 2024 Q18 (agregação, V/F)','F15','B5','Agregados de príon e Alzheimer envolvem fitas β formando fibras amiloides','T1')
it('F14-1','prova','P1 2021 (enovelamento)','F14','B4','Estruturas secundárias dependem pouco do pH; chaperonas ajudam mas não determinam a forma','T1')
it('F14-2','prova','P1 2021 e 2024 Q10 (Alzheimer)','F14','B5','No Alzheimer o β-amiloide forma placas extracelulares e a tau forma emaranhados dentro do neurônio','T3')
it('F5-1','exercicio','lista P1 (espuma)','F5','B3','Agitar uma proteína globular em água forma espuma e a desnatura: a interface com o ar expõe os resíduos hidrofóbicos antes internos','T2')
it('F5-2','exercicio','lista P1 (prever a estrutura)','F5','B4','A partir da sequência primária as estruturas secundárias se preveem bem e a terciária só com dificuldade','T1')
it('F10-1','resumo','resumo P1 (desnaturação)','F10','B3','Na desnaturação só caem as ligações não covalentes; as peptídicas ficam e a cadeia se distende','T1')
it('F10-2','resumo','resumo P1 (renaturação)','F10','B4','A renaturação in vitro é mais lenta que o dobramento celular, porque na célula chaperonas impedem e revertem interações erradas','T1')
it('F10-3','resumo','resumo P1 (globular × fibrosa)','F10','B2','Globulares são solúveis e esféricas; fibrosas são insolúveis, alongadas e feitas de módulos repetidos','T3')
it('F71-1','livro','Marzzoco: queratina e dissulfetos','F71','B2','A α-queratina é reforçada por dissulfetos entre cadeias, mais numerosos nas estruturas duras (unha, chifre)','T1')
it('F71-2','livro','Marzzoco: desnaturação por pH e calor','F71','B3','pH extremo dá à proteína grande carga de um só sinal e a repulsão a abre; o calor agita a cadeia e rompe as interações fracas','T2')
it('F64-1','livro','Liao: queratina anfipática','F64','B2','Cada hélice da queratina tem uma face hidrofóbica, e as duas hélices se enrolam encostando essas faces','T2')
it('F75-1','livro','Lehninger 4.2 (colágeno)','F75','B2','A hélice do colágeno é esquerda, com 3 resíduos por volta, e as três cadeias se supertorcem para a direita','T1')
it('F75-2','livro','Lehninger 4.2 (fibrilas)','F75','B2','Moléculas de tropocolágeno se alinham escalonadas em fibrilas, unidas por ligações covalentes entre Lys e hidroxilisina','T2')
it('F75-3','livro','Lehninger 4.4 (Anfinsen)','F75','B4','Anfinsen: a ribonuclease desnaturada com ureia e redutor volta a dobrar sozinha ao tirá-los, com os dissulfetos certos: a sequência basta','T2')
it('F75-4','livro','Lehninger 4.2 (fibroína)','F75','B2','A fibroína da seda é feita de folhas β ricas em Gly e Ala, empacotadas sem dissulfetos: flexível mas não elástica','T1')
it('F75-5','livro','Lehninger 4.4 (desnaturação cooperativa)','F75','B3','O desdobramento pelo calor é cooperativo: começar a abrir desestabiliza o resto, por isso a transição é abrupta','T1')
it('F74-1','exercicio','Alberts 6-75 (chaperonas)','F74','B4','Chaperonas reconhecem trechos hidrofóbicos expostos, sinal de enovelamento incompleto','T1')
it('F74-2','exercicio','Alberts 3-13 (príon)','F74','B5','Uma doença priônica só passa a outro organismo se ele recebe a forma em fibra amiloide, que se autopropaga','T1')
it('F1-1','apostila','apostila Etapa 1 (desnaturação)','F1','B3','Ferver um ovo desfaz a terciária da albumina sem quebrar nenhuma ligação peptídica (apostila NEBLI antiga, confirma)','T1')
it('F62-1','apostila','caso clínico (Alzheimer)','F62','B5','Critérios clínicos, biomarcadores e tratamento do Alzheimer','T5','outra aula: diagnóstico e tratamento são clínica (F-20261113-CLAUDE-04/09)')
it('F6-1','prova','compilado 2023 q.8 (variantes de Hb)','F6','B5','Variantes de hemoglobina e sua estabilidade','T1','outra aula: Hemoglobina (12/13)')
it('F17-1','prova','respostas das compostas (SDS)','F17','B3','O SDS desnatura ligando a cauda hidrofóbica às regiões apolares da proteína','T1','outra aula: SDS-PAGE é da Purificação 11')
it('F4-1','exercicio','lista IQUSP (espuma e desnaturação)','F4','B3','Proteínas medicamentosas em solução desnaturam ao formar espuma, pela exposição dos hidrofóbicos ao ar (mesma questão da lista P1)','T1')
it('F63-1','lamina','lâminas antigas (desnaturação por pH)','F63','B3','Em pH extremo os grupos ionizáveis ficam todos com carga de um só sinal e se repelem','T1')
d=dict(o_que_a_aula_ensina='Proteínas II: proteínas de membrana (hélice, feixe, barril β; glicoforina; aquaporina), fibrosas (queratina coiled coil; colágeno Gly-Pro-Hyp, tripla hélice, prolil-hidroxilase e vitamina C), desnaturação (pH, calor, força iônica, detergente) e agregação, dobramento (espontâneo, Levinthal, molten globule) e chaperonas (Hsp70, GroEL), e o mecanismo das doenças por agregação (HbS, príon, amiloide, α-sinucleína).',
 onde_se_encaixa='Continua a Proteínas I (forças e níveis) e prepara Hemoglobina (HbS) e Purificação (SDS); liga com chaperonas e controle de qualidade da Biologia Celular 18.',
 o_que_lembrar='Hélice/barril na membrana com face apolar para fora; queratina coiled coil; colágeno Gly a cada 3, Hyp precisa de vitamina C; desnaturar = perder a terciária sem quebrar peptídica; agregação = irreversível; a sequência basta (Anfinsen); Levinthal e molten globule; chaperonas evitam agregação; HbS Glu6Val; príon α→β que converte a normal; amiloide = folhas β empilhadas.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[dict(id='B1',laminas=[2,4],papel='principio',titulo='Proteínas de membrana'),
  dict(id='B2',laminas=[5,8],papel='principio',titulo='Proteínas fibrosas'),
  dict(id='B3',laminas=[9,12],papel='principio',titulo='Desnaturação e agregação'),
  dict(id='B4',laminas=[13,19],papel='principio',titulo='Dobramento e chaperonas'),
  dict(id='B5',laminas=[20,34],papel='exemplo',ilustra='B4',titulo='Doenças por agregação')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
