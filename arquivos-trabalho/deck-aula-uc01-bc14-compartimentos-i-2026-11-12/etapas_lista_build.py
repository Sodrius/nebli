import json
L={}
def l(ns,b,s,t):
    for n in ns: L[n]=(b,s,t)
l([3,35],'B1','Organelas envoltas por membrana da célula animal e o que cada uma faz: núcleo, RE, Golgi, endossomo, lisossomo, peroxissomo, mitocôndria','T4')
l([8,9],'B1','Origem dos compartimentos: núcleo de membrana dupla por invaginação da membrana plasmática; RE de membrana simples; mitocôndria de membrana dupla por endossimbiose de bactéria aeróbia','T3')
l([10,11],'B1','Compartimentalização: membranas criam compartimentos com concentrações diferentes, o que dá maior eficiência às reações e permite funções diferentes em cada um','T1')
l([12,13],'B1','Compartimentalização e especialização: o núcleo protege o genoma, separa transcrição (núcleo) de tradução (citosol) e cria níveis adicionais de regulação gênica','T1')
l([15],'B2','Três vias de transporte intracelular de proteínas: por barreira seletiva (poros nucleares), transmembrana (translocadores de mitocôndria, RE e peroxissomo) e vesicular','T4')
l([16],'B2','Princípio de Blobel (Nobel 1999): proteínas têm sinais intrínsecos que governam sua localização subcelular','T5')
l([17],'B2','Sequências-sinal: trechos de aminoácidos necessários e suficientes para direcionar uma proteína a uma organela (núcleo, mitocôndria, peroxissomo, RE, retorno ao RE)','T1')
l([20],'B3','Núcleo: cromatina (DNA + proteínas), envelope nuclear e estruturas sub-nucleares','T6')
l([21,22],'B3','Estruturas sub-nucleares (nucléolo, corpos de Cajal, grânulos intercromatina, GEMS): dinâmicas, sem membrana, ligadas ao processamento de RNA','T4')
l([23],'B3','Nucléolo: síntese e processamento de RNA ribossomal; células em alta atividade podem ter mais nucléolos','T1')
l([24],'B3','Envelope nuclear: duas membranas; a externa é contínua com o RE e a interna apoia a lâmina nuclear; poros fazem o transporte','T5')
l([25],'B3','Laminas nucleares são filamentos intermediários associados à membrana interna; fosforiladas na mitose, desmontam, e desfosforiladas, remontam o envelope','T2')
l([26,27],'B3','Poro nuclear: complexo de nucleoporinas; moléculas maiores que ~20 kDa entram ou saem por transporte ativo, dependente das nucleoporinas','T1')
l([30],'B3','Cromatina = DNA + histonas + proteínas não histonas; heterocromatina (condensada, escura) × eucromatina (descondensada); nucléolo','T3')
l([31],'B3','Cromossomo: na mitose a cromatina se condensa; na interfase fica descondensada','T3')
l([33],'B4','Mitocôndria: membrana externa com porinas (permeável até ~5 kDa), espaço intermembranar, membrana interna com cristas, complexos e gradiente de H+, matriz','T6')
l([34],'B4','Mitocôndria: duas bicamadas; número e forma variam com o tipo celular; número de cristas acompanha a atividade; tem DNA próprio','T1')
l([36],'B4','Mitocôndrias se distribuem ao longo dos microtúbulos','T5')
l([37],'B4','Túbulos do RE envolvem a mitocôndria e marcam o local da fissão','T1')
l([38],'B4','Mitocôndrias são dinâmicas: se fundem (mitofusinas 1 e 2) e se dividem (fissão) rapidamente, misturando seus genomas','T1')
l([40,41,42],'B5','Importação mitocondrial: sequência-sinal N-terminal reconhecida por receptor de importação; a proteína atravessa os translocadores das membranas externa e interna num sítio de contato e a sequência é clivada na matriz','T2')
l([44],'B6','Peroxissomo: membrana simples, sem DNA; gera e degrada H2O2 (catalase, urato-oxidase); faz β-oxidação de ácidos graxos; abundante em fígado e rim; cristal de catalase','T1')
l([45],'B6','Peroxissomo sintetiza plasmalogênio, principal fosfolipídeo da mielina: deficiências peroxissomais causam doença neurológica','T1')
l([46],'B6','Formação do peroxissomo: vesículas do RE (proteínas de membrana) e de mitocôndrias formam o pré-peroxissomo, que amadurece, cresce e se divide','T2')
l([47],'B6','Peroxinas (PEX, 22 genes) montam o peroxissomo; PEX19 recebe as proteínas de membrana, com PEX3 e PEX16 na membrana','T5')
l([48,49],'B6','Sinal para peroxissomo: PTS1 (C-terminal) e PTS2; proteínas de matriz entram por receptores que reciclam, proteínas de membrana por PEX19','T3')
l([50],'B6e','Doenças peroxissomais: Zellweger (PEX1, PEX6…) e RCDP1 (PEX7, falta de plasmalogênio)','T7')
sem={'1':'capa','2':'objetivos da aula','4':'roteiro das três aulas de compartimentos (aula I)','5':'roteiro da aula II','6':'roteiro da aula III','7':'título da seção Membranas','14':'objetivos repetidos','18':'repete o quadro das três vias (L15)','19':'objetivos repetidos','28':'repete a definição de sequência-sinal (L17)','29':'repete a figura do núcleo (L20)','32':'objetivos repetidos','39':'repete o quadro das três vias (L15)','43':'repete a compartimentalização (L10)','51':'resumo final da aula (repete os tópicos)','52':'bibliografia'}
itens=[]
for n in range(1,53):
    if str(n) in sem: continue
    b,s,t=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=''))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
it('Q0096','prova','q-0096','banco','B1','Ca2+ sai do RE por receptores de IP3, canais ativados por ligante','T1',fora='outra aula: retículo endoplasmático como reservatório de Ca2+ (16 Compartimentos II) e IP3 (24 Sinalização celular)')
it('F14-1','prova','P1 2024 Biocel Q4 (p33) afirmativa 1','F14','B1','Falso: o RE tem membrana simples (não dupla)','T3')
it('F14-2','prova','P1 2024 Biocel Q4 afirmativa 3','F14','B6','Verdadeiro: peroxissomos têm membrana simples e fazem reações oxidativas','T1')
it('F14-3','prova','P1 2024 Biocel Q4 afirmativa 4','F14','B5','Falso: mitocôndrias não são autossuficientes; apesar do DNA próprio, importam a maioria das proteínas do citosol','T1')
it('F14-4','prova','P1 2024 Biocel Q4 afirmativas 6 e 12','F14','B2','Verdadeiro: sinais peptídicos direcionam proteínas nascentes; há três formas de transporte (poros, translocadores, vesículas)','T4')
it('F14-5','prova','P1 2024 Biocel Q4 demais afirmativas (p33–35)','F14','B2','Tradução para secreção, SNAREs, COPI/COPII/clatrina, Golgi, enovelamento no RE, antibióticos e ribossomo','T1',fora='outra aula: tráfego vesicular e modificações (16 e 18 Compartimentos II e III) e ribossomo procarioto (Biologia Molecular 36)')
it('F14-6','prova','P1 2024 Biocel Q6 (p40)','F14','B5','Proteínas nucleares têm NLS, são feitas inteiras no citosol e entram já enoveladas; proteínas mitocondriais também são feitas inteiras no citosol, têm sequência-sinal e passam desenoveladas por TOM e TIM com ajuda de chaperonas','T3')
it('F14-7','prova','P1 2024 Biocel Q7 (p41)','F14','B5','Enovelamento no RE e na mitocôndria, chaperonas e secreção regulada','T1',fora='outra aula: enovelamento e secreção (18 Compartimentos III); o enovelamento na matriz mitocondrial está em F1-6')
it('F25-1','prova','P2 turma 113, Q de compartimentos (foto WA0054)','F25','B3','O envelope nuclear não é camada de proteína: são duas membranas; a mitocôndria tem duas bicamadas com transportadoras; o RE não é contínuo com o Golgi','T3')
it('F25-2','prova','P2 turma 113, Q seguinte (foto WA0054)','F25','B3','Mitocôndrias não são autossuficientes; o nucléolo cresce em células com alta síntese proteica','T1')
it('F39-1','prova','P2 turma 113, V/F (foto WA0068)','F39','B2','Sequência-sinal é de aminoácidos, não de nucleotídeos; o nucléolo existe na interfase e some na divisão; a importação mitocondrial depende do translocador da membrana externa; peroxissomos em quase todas as células, abundantes em fígado e rim','T1')
it('F39-2','prova','P2 turma 113, V/F (foto WA0068): sinal ao RE após a tradução','F39','B2','Sinal para o RE acrescentado depois da tradução não leva a proteína ao RE','T1',fora='outra aula: endereçamento cotraducional ao RE (16 Compartimentos II)')
it('F40-1','prova','P2 turma 113, Q7 e cílios (foto WA0069)','F40','B5','Enovelamento no RE e na mitocôndria e secreção regulada (= P1 2024 Q7); cílios e flagelos','T1',fora='outra aula: enovelamento e secreção (18 Compartimentos III); cílios (10 Técnicas e citoesqueleto, onde já têm card)')
it('F7-1','prova','P3 Biocel (duplicata 1, p1)','F7','B3','Heterocromatina condensada impede acesso das polimerases; eucromatina descondensada permite a transcrição; nucléolo faz RNA','T3')
it('F43-1','resumo','Resumo veteranos P2 p42','F43','B1','Organelas e funções: citosol, núcleo, RE rugoso e liso, Golgi, endossomos, lisossomos, peroxissomos, mitocôndrias','T4')
it('F43-2','resumo','Resumo veteranos P2 p43','F43','B1','Sistema de endomembranas por invaginação; mitocôndria por endossimbiose (genoma tipo bacteriano, síntese proteica própria, fora do tráfego de vesículas)','T1')
it('F43-3','resumo','Resumo veteranos P2 p43','F43','B2','Proteína sem sinal fica no citosol; núcleo, mitocôndria, RE e peroxissomo recebem do citosol, enquanto Golgi, lisossomo e endossomo recebem do RE','T3')
it('F43-4','resumo','Resumo veteranos P2 p44','F43','B2','Sequências-sinal diferentes podem levar ao mesmo destino e muitas vezes são removidas após a entrega','T1')
it('F43-5','resumo','Resumo veteranos P2 p44','F43','B3','NLS rica em lisina e arginina (positiva); receptores de importação nuclear ligam a NLS e as fibrilas do poro; o transporte gasta GTP','T2')
it('F43-6','resumo','Resumo veteranos P2 p44','F43','B3','Tráfego pelo poro é bidirecional: entram proteínas, saem mRNA e subunidades ribossomais; moléculas pequenas passam passivamente','T1')
it('F43-7','resumo','Resumo veteranos P2 p45','F43','B5','A maioria das proteínas mitocondriais vem do citosol, entra desenovelada nos sítios de contato, perde a sequência-sinal e volta a se enovelar com chaperoninas','T2')
it('F43-8','resumo','Resumo veteranos P2 p45–46','F43','B2','Entrada no RE: SRP, receptor, translocação cotraducional, início e parada de transferência','T2',fora='outra aula: tradução associada ao RE (16 Compartimentos II)')
it('F1-1','apostila','Apostila Etapa 1 §1.1 (p3)','F1','B1','Compartimento mantém condições químicas incompatíveis ao mesmo tempo (hidrólise ácida no lisossomo × síntese no citosol neutro)','T1')
it('F1-2','apostila','Apostila Etapa 1 §2.2 (p9)','F1','B3','Ran-GTP abundante no núcleo solta a carga da importina; o mesmo poro importa (importinas) e exporta (exportinas)','T2')
it('F1-3','apostila','Apostila Etapa 1 §1.3 (p7)','F1','B2','Sinais mitocondriais e do RE são N-terminais e clivados; NLS e PTS não são removidos e podem ser reutilizados','T3')
it('F1-4','apostila','Apostila Etapa 1 §3.2 (p13)','F1','B4','Fusão por mitofusinas (externa) e OPA1 (interna); fissão por Drp1 em anel, no ponto marcado pelo RE','T2')
it('F1-5','apostila','Apostila Etapa 1 §3.1 (p12–13)','F1','B4','O DNA mitocondrial codifica só 13 proteínas; as outras ~1.500 vêm do núcleo e são importadas','T5')
it('F1-6','apostila','Apostila Etapa 1 §3.3 (p14–15)','F1','B5','Importação mitocondrial: o gradiente puxa o sinal positivo para a matriz e a Hsp70 da matriz traciona gastando ATP; a peptidase da matriz cliva o sinal e a Hsp60 enovela','T2')
it('F1-7','apostila','Apostila Etapa 1 §3.4 (p16)','F1','B6','Peroxissomo encurta ácidos graxos de cadeia muito longa e passa o produto para a mitocôndria','T1')
it('F1-8','apostila','Apostila Etapa 1 §3.4 (p16)','F1','B6','PTS1 (SKL C-terminal) é lido por PEX5 e PTS2 (N-terminal) por PEX7; o peroxissomo importa proteína já enovelada','T3')
it('F1-9','apostila','Apostila Etapa 1 §2.3 (p10)','F1','B3','Heterocromatina é silenciada por marcas nas histonas e fica na periferia, junto à lâmina; eucromatina é ativa e central','T3')
it('F1-10','apostila','Apostila Etapa 1 §3.4 (p17)','F1','B6e','Zellweger: peroxissomos vazios, acúmulo de ácidos graxos de cadeia muito longa, falta de plasmalogênio, encefalopatia neonatal','T7')
it('F3-1','exercicio','Roteiro Q1–Q2','F3','B3','O que é cromatina; nucléolo aumenta em célula que sintetiza muitas proteínas, porque precisa de mais ribossomos','T1')
it('F3-2','exercicio','Roteiro Q3','F3','B5','Importação de proteínas para a mitocôndria e seus fatores (sequência-sinal, receptores, TOM/TIM, chaperonas, energia)','T2')
it('F3-3','exercicio','Roteiro Q4–Q7','F3','B2','Tradução no RE, transporte vesicular, chaperonas e enovelamento','T2',fora='outra aula: 16 e 18 Compartimentos II e III')
it('LV1','livro','Alberts Fund. cap. 15 Conceitos essenciais (p. 549)','F64','B2','Proteínas que funcionam no citosol não têm sinal e ficam onde são feitas','T1')
it('LV2','livro','Alberts Fund. cap. 15 Conceitos essenciais','F64','B3','Proteínas nucleares entram pelo poro sem ser desenoveladas; as mitocondriais precisam ser desenoveladas','T3')
it('LV3','livro','Alberts Fund. cap. 15 Questão 15-14','F64','B2','NLS não é clivado e é reutilizado para reimportar proteínas nucleares depois da mitose; o sinal do RE é clivado pela peptidase-sinal','T3')
d=dict(
 o_que_a_aula_ensina='Por que a célula eucarionte tem compartimentos (reações incompatíveis, eficiência, proteção e regulação do genoma), como as proteínas chegam ao destino (três vias de transporte e sequências-sinal) e três organelas: o núcleo (envelope, lâmina, poros, cromatina, nucléolo), a mitocôndria (estrutura, dinâmica de fusão e fissão, importação pós-traducional) e o peroxissomo (função, formação, peroxinas e sinais PTS).',
 onde_se_encaixa='Primeira das três aulas de compartimentos da UC01, depois da membrana e do citoesqueleto; prepara Compartimentos II (RE, Golgi, transporte vesicular) e III (modificações e endereçamento), Núcleo interfásico e a bioenergética mitocondrial da Bioquímica.',
 o_que_lembrar='Por que compartimentalizar; as três vias e qual organela usa qual; sequência-sinal de aminoácidos, necessária e suficiente; envelope nuclear de duas membranas, lâmina e poro com transporte ativo; nucléolo e cromatina; membranas e cristas da mitocôndria, fusão e fissão, importação desenovelada por TOM/TIM; peroxissomo com catalase, β-oxidação e plasmalogênio, PEX e PTS.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[
  dict(id='B1',laminas=[3,13],papel='principio',titulo='Compartimentalização e evolução dos compartimentos'),
  dict(id='B2',laminas=[15,17],papel='principio',titulo='Transporte intracelular de proteínas e sequências-sinal'),
  dict(id='B3',laminas=[20,31],papel='principio',titulo='Núcleo: envelope, lâmina, poros, cromatina e nucléolo'),
  dict(id='B4',laminas=[33,38],papel='principio',titulo='Mitocôndrias: estrutura e dinâmica'),
  dict(id='B5',laminas=[40,42],papel='principio',titulo='Importação de proteínas para a mitocôndria'),
  dict(id='B6',laminas=[44,49],papel='principio',titulo='Peroxissomos: função, formação e importação'),
  dict(id='B6e',laminas=[50,50],papel='exemplo',titulo='Exemplo: doenças peroxissomais',ilustra='B6')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
