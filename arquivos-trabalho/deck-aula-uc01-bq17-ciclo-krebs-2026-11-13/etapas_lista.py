# Gera lista.json (passo 3 do v20) — escrito à mão a partir das fontes lidas nesta conversa (13/11).
import json, pathlib
R = pathlib.Path(__file__).parent
d = json.loads((R/'lista.json').read_text())
d['o_que_a_aula_ensina'] = (
 "O piruvato da glicólise entra na matriz (transportador de monocarboxilato) e o complexo piruvato desidrogenase (E1 com TPP, E2 com lipoato, E3 com FAD; "
 "cinco coenzimas, quatro de vitaminas B1, B2, B3, B5) o descarboxila e oxida a acetil-CoA, de forma irreversível. O ciclo de Krebs oxida o acetil a 2 CO2 em oito reações "
 "(citrato sintase, aconitase, isocitrato desidrogenase, α-cetoglutarato desidrogenase, succinil-CoA sintetase, succinato desidrogenase, fumarase, malato desidrogenase), "
 "guardando a energia em 3 NADH, 1 FADH2 e 1 GTP por volta e regenerando o oxaloacetato. O ciclo depende da cadeia para reoxidar NAD+ e FAD; é anfibólico (intermediários "
 "saem para biossíntese e voltam por reações anapleróticas, a principal a piruvato carboxilase ativada por acetil-CoA); é regulado na PDH, na citrato sintase, na isocitrato "
 "desidrogenase e na α-cetoglutarato desidrogenase por ATP/ADP, NADH/NAD+, acetil-CoA, succinil-CoA e Ca2+.")
d['onde_se_encaixa'] = ("Abre a P3 de Bioquímica da UC01: recebe o piruvato da glicólise (28) e entrega NADH e FADH2 à cadeia respiratória (18); "
 "o oxaloacetato e a piruvato carboxilase ligam o ciclo à gliconeogênese (16); a acetil-CoA é o ponto de convergência de carboidratos, lipídios e aminoácidos.")
d['o_que_lembrar'] = ("As três enzimas e cinco coenzimas da PDH; as oito reações em ordem com enzima, substrato, produto e onde saem NADH, CO2, GTP e FADH2; "
 "saldo por acetil-CoA e por glicose; por que acetil-CoA não vira glicose; via anfibólica e anaplerose pela piruvato carboxilase; inibidores clássicos (malonato, fluorcitrato); "
 "regulação da PDH (alostérica e por fosforilação) e dos pontos do ciclo.")
d['clinica_e_tema'] = False; d['motivo_clinica'] = ''
d['blocos'] = [
 {"id":"B1","laminas":[2,7],"papel":"principio","nome":"Visão geral: estágios da respiração, saldo de uma volta, piruvato entra na mitocôndria"},
 {"id":"B2","laminas":[8,17],"papel":"principio","nome":"Complexo piruvato desidrogenase: 3 enzimas, 5 coenzimas, braço lipoil"},
 {"id":"B3","laminas":[18,33],"papel":"principio","nome":"As oito reações do ciclo"},
 {"id":"B4","laminas":[34,35],"papel":"principio","nome":"Saldo de ATP por glicose"},
 {"id":"B5","laminas":[36,41],"papel":"principio","nome":"Via anfibólica e reações anapleróticas (piruvato carboxilase)"},
 {"id":"B6","laminas":[42,44],"papel":"principio","nome":"Regulação da PDH e do ciclo"}]
d['laminas_sem_conteudo'] = {
 "1":"capa (foto de roda d'água, Fundamentals of Biochemistry cap. 16), sem fato próprio",
 "3":"citação de Hans Krebs e Nobel de 1953: abertura histórica, sem processo",
 "16":"repete a lâmina 8 (reação do complexo piruvato desidrogenase), já com item",
 "44":"repete a figura da lâmina 39 (funções anfibólicas do ciclo), já com item"}
L = {
 2:("B1","T2","Respiração celular em três estágios: produção de acetil-CoA (glicose, ácidos graxos, aminoácidos) → oxidação da acetil-CoA a CO2 no ciclo de Krebs com redução de NAD+ e FAD → reoxidação das coenzimas na cadeia com síntese de ATP"),
 4:("B1","T5","O ciclo (Krebs, 1937) são 8 reações que oxidam o acetil da acetil-CoA a 2 CO2, guardando a energia em NADH e FADH2; o nome vem do citrato, produto da primeira reação; uma volta rende 2 CO2, 3 NADH, 1 FADH2 e 1 GTP"),
 5:("B1","T6","Figura do ciclo: as 8 enzimas em ordem e em que reações saem NADH (3), CO2 (2), GTP (1) e FADH2 (1)"),
 6:("B1","T1","A glicólise no citosol dá 2 piruvatos; o piruvato entra na matriz mitocondrial pelo transportador de monocarboxilato (a membrana interna é impermeável)"),
 7:("B1","T5","Todas as enzimas do ciclo de Krebs estão na mitocôndria: na matriz, exceto a succinato desidrogenase, da membrana interna"),
 8:("B2","T1","Complexo piruvato desidrogenase: descarboxilação oxidativa piruvato + CoA + NAD+ → acetil-CoA + CO2 + NADH (ΔG°' −33,4 kJ/mol, irreversível); o acetil entra no ciclo como tioéster de alta energia"),
 9:("B2","T5","O complexo piruvato desidrogenase é uma partícula multienzimática gigante (visível ao microscópio eletrônico, maior que um ribossomo), com dezenas de cópias de E1, E2 e E3"),
 10:("B2","T5","A coenzima A carrega grupos acila pelo tiol (–SH) terminal, formando ligação tioéster; contém ácido pantotênico (vitamina B5)"),
 11:("B2","T4","Três enzimas do complexo: E1 piruvato desidrogenase (TPP), E2 di-hidrolipoil transacetilase (ácido lipoico), E3 di-hidrolipoil desidrogenase (FAD)"),
 12:("B2","T4","Cinco coenzimas: TPP (de tiamina, B1), CoA (de ácido pantotênico, B5), NAD+ (de nicotinamida, B3), FAD (de riboflavina, B2) e ácido lipoico"),
 13:("B2","T5","Tiamina pirofosfato (TPP) é a forma de coenzima da tiamina; o anel tiazólico é o que ataca o carbono carbonílico do α-cetoácido"),
 14:("B2","T1","A tiamina (vitamina B1) é precursora do TPP: sem ela param as descarboxilações oxidativas da PDH e da α-cetoglutarato desidrogenase (beribéri e Korsakoff ficam fora: clínica)"),
 15:("B2","T1","O ácido lipoico, ligado em amida a uma lisina da E2, forma um braço longo e flexível que leva o acetil entre os sítios de E1, E2 e E3 (formas oxidada S–S, reduzida SH e acetilada)"),
 17:("B2","T2","Etapas no complexo: E1 descarboxila o piruvato (hidroxietil-TPP) e passa o grupo oxidado ao lipoato (acetil-lipoil); E2 transfere o acetil à CoA; E3 reoxida o lipoato com FAD, e o FADH2 reduz NAD+ a NADH"),
 18:("B3","T4","Tipo de cada reação: condensação (citrato sintase), desidratação e hidratação (aconitase), descarboxilação oxidativa (isocitrato e α-cetoglutarato desidrogenases), fosforilação no nível do substrato (succinil-CoA sintetase), desidrogenação (succinato e malato desidrogenases), hidratação (fumarase)"),
 19:("B3","T1","Citrato sintase condensa acetil-CoA (2 C) e oxaloacetato (4 C) em citrato (6 C); a hidrólise do tioéster dá ΔG°' −32,2 kJ/mol e torna a reação irreversível"),
 20:("B3","T1","Aconitase isomeriza citrato em isocitrato via cis-aconitato (desidratação e hidratação), levando a OH a um carbono secundário oxidável; ΔG°' +13,3 kJ/mol, puxada pelo consumo do isocitrato"),
 21:("B3","T1","Fluoracetato (rodenticida) é convertido em fluorcitrato, que inibe a aconitase e para o ciclo e a respiração celular (doses e sintomatologia ficam fora: clínica)"),
 22:("B3","T1","Isocitrato desidrogenase: primeira oxidação do ciclo, isocitrato + NAD+ → α-cetoglutarato + CO2 + NADH (ΔG°' −20,9 kJ/mol)"),
 23:("B3","T2","Na isocitrato desidrogenase o isocitrato é oxidado a oxalosuccinato (intermediário preso à enzima, com Mn2+), que é descarboxilado a α-cetoglutarato"),
 24:("B3","T5","NAD+ recebe um hidreto (2 e− e 1 H+) no anel de nicotinamida e vira NADH; NADP+ difere só por um fosfato na ribose da adenosina"),
 25:("B3","T3","α-cetoglutarato desidrogenase: segunda oxidação, α-cetoglutarato + CoA + NAD+ → succinil-CoA + CO2 + NADH (ΔG°' −33,5 kJ/mol), complexo de reação química igual à da piruvato desidrogenase"),
 26:("B3","T1","Succinil-CoA sintetase usa o tioéster de alta energia do succinil-CoA para fazer GTP a partir de GDP + Pi (fosforilação no nível do substrato); a nucleosídeo difosfato quinase passa o fosfato: GTP + ADP → GDP + ATP"),
 27:("B3","T2","Mecanismo da succinil-CoA sintetase: Pi desloca a CoA (succinil-fosfato), o fosfato passa a uma histidina da enzima (fosfo-His, liberando succinato) e depois ao GDP, formando GTP"),
 28:("B3","T1","Succinato desidrogenase oxida succinato a fumarato (dupla trans) reduzindo FAD a FADH2; ΔG°' ≈ 0; usa FAD porque a oxidação de um C–C não libera energia para reduzir NAD+"),
 29:("B3","T5","O FAD aceita 2 elétrons na forma de 2 átomos de hidrogênio (FADH2), passando pela semiquinona"),
 30:("B3","T1","Malonato, análogo estrutural do succinato (um CH2 a menos), é inibidor competitivo da succinato desidrogenase"),
 31:("B3","T1","Fumarase hidrata o fumarato a L-malato (adição de água estereoespecífica), ΔG°' −3,8 kJ/mol"),
 32:("B3","T1","Malato desidrogenase oxida L-malato a oxaloacetato com NAD+ → NADH; ΔG°' +29,7 kJ/mol, e mesmo assim ocorre porque a citrato sintase (exergônica) consome o oxaloacetato e o mantém baixo"),
 33:("B3","T6","Resumo das saídas: NADH na isocitrato, α-cetoglutarato e malato desidrogenases; CO2 nas duas descarboxilações; FADH2 na succinato desidrogenase; GTP (ATP) na succinil-CoA sintetase"),
 34:("B4","T5","Saldo clássico por glicose: glicólise 2 NADH (6 ATP) + 2 ATP; 2 piruvatos → 2 NADH (6 ATP); ciclo 6 NADH (18), 2 FADH2 (4), 2 GTP (2) = 38 ATP"),
 35:("B4","T5","Com 2,5 ATP por NADH e 1,5 por FADH2 o rendimento é 30–32 ATP por glicose; por acetil-CoA, 10 ATP"),
 36:("B5","T1","A acetil-CoA não dá síntese líquida de glicose: por volta entram 2 C e saem 2 CO2, sem ganho de oxaloacetato; só o oxaloacetato (via PEP) leva carbono à glicose"),
 37:("B5","T1","O ciclo é anfibólico: catabólico (oxida acetil-CoA) e anabólico (intermediários como α-cetoglutarato e succinil-CoA saem para biossíntese de aminoácidos, nucleotídeos e heme)"),
 38:("B5","T4","Saídas biossintéticas: citrato → ácidos graxos e esteróis; α-cetoglutarato → glutamato (Gln, Pro, Arg, purinas); succinil-CoA → porfirinas/heme; oxaloacetato → aspartato (Asn, pirimidinas) e PEP → glicose; entradas por piruvato carboxilase, PEP carboxicinase e enzima málica"),
 39:("B5","T4","Funções anfibólicas: aminoácidos entram como α-cetoglutarato, oxaloacetato, fumarato (Asp, Phe, Tyr) e succinil-CoA (Ile, Met, Val e ácidos graxos ímpares); saem glicose, ácidos graxos, colesterol e porfirinas"),
 40:("B5","T4","Reações anapleróticas (Tabela 16-2): piruvato carboxilase (fígado, rim), PEP carboxicinase (coração, músculo), PEP carboxilase (plantas, bactérias) e enzima málica; a piruvato carboxilase é ativada quando a glicólise intensa eleva a acetil-CoA"),
 41:("B5","T1","Piruvato carboxilase (fígado e rim): piruvato + HCO3− + ATP → oxaloacetato + ADP + Pi; virtualmente inativa sem acetil-CoA, seu efetor alostérico positivo"),
 42:("B6","T4","Pontos de regulação: PDH (− ATP, acetil-CoA, NADH, ácidos graxos; + AMP, CoA, NAD+, Ca2+); citrato sintase (− NADH, succinil-CoA, citrato, ATP; + ADP); isocitrato desidrogenase (− ATP; + Ca2+, ADP); α-cetoglutarato desidrogenase (− succinil-CoA, NADH; + Ca2+)"),
 43:("B6","T1","NADH é o inibidor comum dos pontos de controle (PDH, citrato sintase, isocitrato e α-cetoglutarato desidrogenases), e o Ca2+ ativa a PDH, a isocitrato e a α-cetoglutarato desidrogenase"),
}
itens = []
for n in sorted(L):
    b, t, s = L[n]; itens.append({"id":f"L{n}","fonte":"lamina","ref":str(n),"bloco":b,"saber":s,"tipo":t,"fora":""})
Q = [
 ("q-0157","B3","T2","Trecho 2-cetoglutarato → succinil-CoA → succinato → fumarato → malato → oxaloacetato: enzimas (α-cetoglutarato desidrogenase, succinil-CoA sintetase, succinato desidrogenase com FAD, fumarase, malato desidrogenase) e produtos (NADH + CO2, GTP, FADH2, NADH)",""),
 ("q-0169","B1","T5","Uma acetil-CoA oxidada no ciclo rende 3 NADH, 1 FADH2 e 1 GTP [gabarito D]; a succinato desidrogenase usa FAD, não NAD+",""),
 ("q-0211","B3","T1","Ciclo da ureia ligado ao Krebs pelo fumarato do argininossuccinato [gabarito C]","outra aula: ciclo da ureia é da aula de metabolismo de aminoácidos/ureia; o Krebs só entra como destino do fumarato"),
 ("q-0288","B3","T4","Trecho α-cetoglutarato → oxaloacetato: A succinil-CoA, B succinato, C fumarato, D malato; enzima 1 é complexo multienzimático como a PDH (TPP, lipoato, CoA, FAD, NAD+); 2 sintetase (fosforilação no substrato, GTP), 3 oxidorredutase de membrana com FAD, 4 hidratase (liase), 5 oxidorredutase com NAD+; 2 NADH + 1 FADH2 + 1 GTP ≈ 7,5 ATP; com DNP só o GTP",""),
 ("q-0312","B6","T1","V/F de Krebs: (ii) F, a acetil-CoA não atravessa a membrana interna (sai como citrato); (iv) F, ATP/ADP e NADH/NAD+ altos FREIAM o ciclo; (vi) V, citrato inibe a PFK-1; (vii) V, a acetil-CoA é oxidada no ciclo (i, iii, v são da aula 18)",""),
 ("q-0320","B1","T1","No ciclo a acetil-CoA sofre oxidação e o NAD+ e o FAD sofrem redução [gabarito C]; 4 oxirreduções por volta",""),
 ("q-0325","B4","T1","Saldo de glicose com oligomicina = 2 ATP [gabarito E]","outra aula: 18 Cadeia respiratória (inibidor da ATP sintase; o deck da 18 cobre o saldo com oligomicina)"),
 ("q-0387","B4","T1","Saldo de glicose com dinitrofenol = 4 ATP [gabarito D]","outra aula: 18 Cadeia respiratória (desacoplador; o deck da 18 cobre o saldo com DNP)"),
 ("q-0388","B6","T1","Mesmo V/F da q-0312: II F (acetil-CoA não sai da mitocôndria livre), IV F (relação alta freia o ciclo), VI V (citrato inibe PFK-1), VII V (acetil-CoA oxidada no ciclo); I, III, V da aula 18",""),
 ("q-0400","B4","T6","Oximetria com rotenona, malonato, DNP e oligomicina","outra aula: 18 Cadeia respiratória (inibidores da cadeia e oximetria; o malonato do complexo II já tem card na 17)"),
]
for ref,b,t,s,f in Q:
    itens.append({"id":ref.upper().replace('-',''),"fonte":"prova","ref":ref,"arquivo":"banco","bloco":b,"saber":s,"tipo":t,"fora":f})
X = [
 # lista do Fred (F4) com o gabarito dos Exercícios V (F69)
 ("F4-1","exercicio","F4","p. 34 Introdução","B3","T1","O monofluoracetato é pró-tóxico: vira fluoracetil-CoA, que a citrato sintase condensa com oxaloacetato em fluorcitrato, o inibidor da aconitase; os dois laudos não se contradizem",""),
 ("F4-2","exercicio","F4","objetivo 2","B1","T1","Com as enzimas do ciclo: só acetil-CoA ou só oxaloacetato, nada reage; acetil-CoA + oxaloacetato, a acetil-CoA é toda oxidada e o oxaloacetato volta 100%; acetil-CoA + succinato, o succinato vira oxaloacetato e a acetil-CoA é oxidada",""),
 ("F4-3","exercicio","F4","objetivo 3a","B6","T1","Acetil-CoA com 14C só dá 14CO2 em aerobiose porque o ciclo depende da cadeia (O2) para reoxidar NADH e FADH2",""),
 ("F4-4","exercicio","F4","objetivo 3b","B6","T1","Em anaerobiose o azul de metileno recebe os elétrons do NADH no lugar do O2 (e fica incolor), regenera NAD+ e o ciclo volta a liberar CO2",""),
 ("F4-5","exercicio","F4","objetivo 4","B5","T1","Sem α-cetoglutarato desidrogenase, o fumarato vem do piruvato pelo caminho inverso: piruvato → oxaloacetato → malato → fumarato",""),
 ("F4-6","exercicio","F4","objetivo 5","B5","T1","Para iniciar o ciclo é preciso repor oxaloacetato (de piruvato pela piruvato carboxilase, ou de aspartato/malato); para mantê-lo, basta acetil-CoA contínua, porque o oxaloacetato é regenerado",""),
 ("F4-7","exercicio","F4","objetivo 6","B6","T5","As reações irreversíveis da citrato sintase e da α-cetoglutarato desidrogenase determinam o sentido do ciclo",""),
 ("F4-8","exercicio","F4","objetivo 7","B6","T3","Efetuadores alostéricos da isocitrato desidrogenase: ADP positivo; NADH (e ATP) negativo",""),
 ("F4-9","exercicio","F4","objetivo 8","B6","T1","Com ATP/ADP alto ou NAD+/NADH baixo a isocitrato desidrogenase é inibida e o citrato (em equilíbrio com o isocitrato) se acumula",""),
 ("F4-10","exercicio","F4","objetivo 9 e Q6","B5","T1","A piruvato carboxilase controla a reposição do oxaloacetato: acetil-CoA alta a ativa, sobe o oxaloacetato e a citrato sintase acelera; no fígado favorece também a gliconeogênese",""),
 ("F4-11","exercicio","F4","Q5","B1","T5","Equação do ciclo: acetil-CoA + 3 NAD+ + FAD + GDP + Pi + 2 H2O → 2 CO2 + CoA-SH + 3 NADH + 3 H+ + FADH2 + GTP",""),
 ("F4-12","exercicio","F4","Q7","B6","T1","ATP/ADP alto inibe citrato sintase, isocitrato e α-cetoglutarato desidrogenases e o ciclo desacelera; NAD+/NADH baixo falta substrato às desidrogenases e o ciclo para",""),
 ("F4-13","exercicio","F4","Q8","B6","T1","A isocitrato desidrogenase é a principal enzima reguladora: sua atividade define o fluxo do ciclo e se o citrato é oxidado ou acumula",""),
 ("F4-14","exercicio","F4","Q11","B6","T1","Dieta rica em carboidratos/proteínas: acetil-CoA, ATP e NADH altos inibem a isocitrato desidrogenase, o citrato acumula, sai para o citosol, inibe a PFK-1 e vira acetil-CoA citosólica para síntese de ácidos graxos",""),
 ("F69-1","exercicio","F69","p. 7 (gabarito objetivo 6)","B6","T5","A isocitrato desidrogenase é o principal ponto de controle e a primeira reação do ciclo que libera CO2",""),
 # resumos de veteranos
 ("F45-1","resumo","F45","p. 19","B1","T1","A acetil-CoA é o ponto de convergência de carboidratos, ácidos graxos (pela β-oxidação, sem passar por piruvato) e aminoácidos; é o primeiro composto a entrar no ciclo",""),
 ("F45-2","resumo","F45","p. 19","B1","T1","O objetivo do ciclo é produzir coenzimas reduzidas para a cadeia; para isso a acetil-CoA é totalmente oxidada a CO2: via final comum de carboidratos, ácidos graxos e aminoácidos",""),
 ("F45-3","resumo","F45","p. 20","B2","T1","Na matriz, a descarboxilação oxidativa do piruvato libera CO2 e liga o acetil ao tiol da CoA (tioéster de alta energia); é irreversível e une a glicólise ao ciclo",""),
 ("F45-4","resumo","F45","p. 20","B2","T4","Vitaminas necessárias para fazer acetil-CoA do piruvato: B1 (TPP), B2 (FAD), B3 (NAD+) e B5 (CoA)",""),
 ("F45-5","resumo","F45","p. 20","B6","T1","No jejum, acetil-CoA e NADH da β-oxidação inibem a PDH: o piruvato é poupado para a gliconeogênese",""),
 ("F45-6","resumo","F45","p. 20–21","B2","T7","Deficiência da piruvato desidrogenase: acidose lática por acúmulo de piruvato e alanina; dieta rica em gordura","clínica: deficiência enzimática fica fora em Bioquímica (F-20261113-CLAUDE-09)"),
 ("F45-7","resumo","F45","p. 21","B6","T4","Reações irreversíveis são pontos de regulação: citrato sintase (− ATP, NADH; + ADP), isocitrato desidrogenase (− ATP, NADH; + Ca2+, ADP), α-cetoglutarato desidrogenase (− ATP, NADH, succinil-CoA; + Ca2+)",""),
 ("F45-8","resumo","F45","p. 21","B4","T5","Balanço: 1 acetil-CoA = 3 NADH, 1 FADH2 e 1 GTP; 1 glicose = 2 piruvatos = 2 acetil-CoA → 6 NADH, 2 FADH2 e 2 GTP no ciclo",""),
 ("F45-9","resumo","F45","p. 22","B3","T5","A succinato desidrogenase é a enzima do ciclo associada à membrana mitocondrial interna",""),
 ("F45-10","resumo","F45","p. 22","B3","T1","No fim de cada volta o oxaloacetato é regenerado e pode receber outra acetil-CoA",""),
 ("F45-11","resumo","F45","p. 22","B5","T4","Intermediários que integram outras vias: oxaloacetato → aspartato; α-cetoglutarato → glutamato; succinil-CoA → heme",""),
 ("F7-1","resumo","F7","p. 20 (duplicata)","B6","T1","Regulação da PDH por modificação covalente: a forma fosforilada é a INATIVA e a desfosforilada a ativa (o resumo escreve o contrário; vale o Marzzoco 20.4)",""),
 ("F44-1","resumo","F44","p. 33","B3","T3","NAD+ e FAD derivam de nicotinamida e riboflavina; NAD+ recebe 1 H+ e 2 elétrons (hidreto) e FAD recebe 2 H+ e 2 elétrons",""),
 ("F44-2","resumo","F44","p. 35 e 40","B6","T1","O complexo PDH tem quinase e fosfatase próprias: fosforilado pela quinase fica inativo, desfosforilado pela fosfatase volta a agir; insulina leva à desfosforilação; acetil-CoA, NADH e ATP em excesso levam à fosforilação",""),
 ("F44-3","resumo","F44","p. 40","B6","T1","O ciclo só reduz coenzimas, não as reoxida: sua velocidade depende do NAD+ que a cadeia devolve, e o NADH é modulador alostérico das enzimas do ciclo",""),
 ("F44-4","resumo","F44","p. 40","B6","T1","A atividade da citrato sintase depende do oxaloacetato, seu substrato de concentração baixa",""),
 ("F44-5","resumo","F44","p. 36","B5","T1","A retirada de intermediários para biossíntese é compensada por reações anapleróticas (de preenchimento), como oxaloacetato a partir de piruvato",""),
 ("F57-1","resumo","F57","p. 8","B4","T5","Por glicose a fosforilação no nível do substrato dá só 4 moléculas energéticas (2 ATP na glicólise e 2 GTP no ciclo): a maior parte da energia vai para as coenzimas",""),
 ("F57-2","resumo","F57","p. 9","B3","T5","A succinato desidrogenase é a única enzima do ciclo na membrana (e não na matriz) e integra o complexo II, segunda entrada de elétrons na cadeia",""),
 # provas
 ("F13-1","prova","F13","P1 2020 p. 18","B3","T5","V/F 'Durante o ciclo de Krebs não se sintetiza GTP' é FALSO: a succinil-CoA sintetase faz GTP",""),
 ("F13-2","prova","F13","P1 2020 p. 18","B6","T1","V/F 'ATP alto inibe a α-cetoglutarato desidrogenase e acumula succinil-CoA' é FALSO: inibir a enzima acumula seu substrato (α-cetoglutarato), não o produto",""),
 ("F13-3","prova","F13","P1 2020 p. 18","B2","T1","V/F 'falta de tiamina diminui a glicólise no fígado' é FALSO: o TPP é cofator da PDH e da α-cetoglutarato desidrogenase, não de enzimas glicolíticas",""),
 ("F13-4","prova","F13","P1 2020 p. 19","B6","T1","V/F 'aumento de citrato inibe enzima de passo irreversível da glicólise' é VERDADEIRO: citrato inibe a PFK-1",""),
 ("F13-5","prova","F13","P1 2020 p. 21–22","B6","T1","Hepatócitos com glucagon e ácidos graxos: acetil-CoA alta ativa a piruvato carboxilase (oxaloacetato da alanina); a PDH é inibida por ATP, NADH e acetil-CoA e pela quinase do complexo; ATP/ADP e NADH/NAD+ sobem",""),
 ("F46-1","prova","F46","P2 turma 93 q2","B5","T1","Piruvato carboxilase: piruvato + HCO3− + ATP → oxaloacetato; efetor positivo acetil-CoA (vantagem: acetil-CoA abundante sinaliza falta de oxaloacetato para oxidá-la); outro mecanismo é a modificação covalente, como a PDH inativada por fosforilação",""),
 ("F46-2","prova","F46","P2 turma 93 q3","B5","T1","Não se sintetiza glicose a partir de ácido graxo: a acetil-CoA não volta a piruvato (PDH irreversível) e no ciclo os 2 C entram e saem como CO2",""),
 ("F48-1","prova","F48","P2 caderno q124/q129","B5","T1","Mesma questão da piruvato carboxilase (reação, efetor acetil-CoA, vantagem e regulação covalente da PDH)",""),
 ("F60-1","prova","F60","P3 caderno q2 e q30","B5","T1","Glicose marcada vem de oxaloacetato, piruvato e glicerol, mas não de acetil-CoA nem ácido graxo par: o ciclo não dá ganho líquido de oxaloacetato",""),
 ("F60-2","prova","F60","P3 caderno q5, q6, q25, q31, q42","B3","T1","Questões do ciclo no caderno P3 (iguais às do banco q-0169, q-0320, q-0157, q-0288, q-0312): saldo, oxirredução, trecho α-cetoglutarato → oxaloacetato e V/F",""),
 # apostila NEBLI, Liao, Exercícios III
 ("F1-1","apostila","F1","1.1–1.2","B2","T1","A PDH é a porta, não parte do ciclo: irreversível; a citrato sintase só reconhece acetil-CoA; o TPP estabiliza o carbânion da descarboxilação e o braço lipoil carrega o intermediário sem soltá-lo",""),
 ("F1-2","apostila","F1","1.3","B2","T7","Beribéri e Wernicke por falta de vitamina B1","clínica: doença carencial fica fora em Bioquímica (F-20261113-CLAUDE-09); fica só o TPP como cofator"),
 ("F1-3","apostila","F1","3.3","B5","T1","Jejum prolongado: oxaloacetato desviado para a gliconeogênese, acetil-CoA vai a corpos cetônicos","não dado na aula: jejum e cetogênese são da gliconeogênese (16) e do metabolismo de lipídios; a lâmina só traz a piruvato carboxilase"),
 ("F64-1","livro","F64","Liao p. 157","B3","T4","Classe de cada reação do ciclo (condensação, isomerização, duas descarboxilações oxidativas, fosforilação no nível do substrato, desidrogenação com FAD, hidratação, desidrogenação com NAD+) e reação global",""),
 ("F67-1","exercicio","F67","Exercícios III q5 e mapa q2","B1","T1","A acetil-CoA é o primeiro composto comum à degradação de carboidratos, proteínas e lipídios, e os carbonos dos macronutrientes saem como CO2 no ciclo",""),
 # livro de referência: Marzzoco
 ("F71-1","livro","F71","9.2 (p. 137–138)","B2","T5","O ácido lipoico é um ácido graxo de 8 C com dois –SH que formam dissulfeto reversível, ligado à lisina da E2; a E3 é uma flavoproteína que passa os elétrons ao NAD+",""),
 ("F71-2","livro","F71","10.1 (p. 140)","B3","T1","A aconitase tem centro ferro-enxofre essencial; a isoforma citosólica sem o centro liga RNA e regula proteínas do ferro","não dado na aula: a moonlighting da aconitase só está no livro; a lâmina dá a isomerização"),
 ("F71-3","livro","F71","10.1 (p. 140)","B3","T3","O complexo α-cetoglutarato desidrogenase é igual ao da PDH em estrutura e mecanismo: descarboxilação oxidativa de um α-cetoácido com TPP, lipoato, FAD e NAD+, formando tioéster com a CoA",""),
 ("F71-4","livro","F71","10.1 (p. 140)","B3","T1","Isoenzimas da succinil-CoA sintetase fazem GTP ou ATP conforme o tecido; o GTP passa o fosfato ao ADP pela nucleosídeo difosfato quinase",""),
 ("F71-5","livro","F71","10.1 (p. 142)","B3","T1","O FAD é grupo prostético covalente da succinato desidrogenase: o FADH2 não é liberado, seus elétrons reduzem a coenzima Q (succinato + CoQ → fumarato + CoQH2)",""),
 ("F71-6","livro","F71","10.1 (p. 142)","B3","T1","Como o oxaloacetato é regenerado, o ciclo oxida acetil-CoA sem gastar oxaloacetato; ácidos graxos, que só dão acetil-CoA, viram CO2 e não glicose",""),
 ("F71-7","livro","F71","10.1 (p. 142)","B3","T1","O equilíbrio da aconitase favorece o citrato (10:1), mas a α-cetoglutarato desidrogenase irreversível mantém α-cetoglutarato e isocitrato baixos: o citrato não acumula enquanto o isocitrato é oxidado",""),
 ("F71-8","livro","F71","10.1 (p. 142)","B6","T3","O ciclo, como a PDH, só funciona em aerobiose (precisa da cadeia para reoxidar coenzimas), ao contrário da glicólise; produz só 1 GTP mas origina grande parte do ATP pelas coenzimas",""),
 ("F71-9","livro","F71","10.2 (p. 143)","B5","T1","O oxaloacetato tem papel catalítico: a velocidade de oxidação de acetil-CoA depende da sua concentração, e a acetil-CoA ajusta isso ativando a piruvato carboxilase",""),
 ("F71-10","livro","F71","10.3 (p. 143)","B5","T1","Ciclo do glioxilato (isocitrato liase e malato sintase) permite glicose a partir de acetil-CoA em plantas e bactérias","não dado na aula: o glioxilato só está no livro; a aula dá só que animais não fazem glicose de acetil-CoA"),
 ("F71-11","livro","F71","20.4 (p. 316–317)","B6","T1","A piruvato desidrogenase quinase (ativada por acetil-CoA e NADH, inibida por piruvato) fosforila e inativa o complexo; a fosfatase o reativa; a insulina induz a fosfatase e reprime a quinase",""),
 ("F71-12","livro","F71","20.5 (p. 317)","B6","T1","A baixa concentração de oxaloacetato é o fator limitante da citrato sintase; a acetil-CoA a contorna ativando a piruvato carboxilase",""),
 ("F71-13","livro","F71","20.5 (p. 318)","B6","T3","Controles secundários: succinil-CoA inibe competitivamente a citrato sintase e o oxaloacetato inibe a succinato desidrogenase; no ciclo não há regulação covalente (diferente da PDH)",""),
 ("F71-14","livro","F71","20.5 (p. 318)","B6","T1","O citrato acumulado com a isocitrato desidrogenase inibida sai para o citosol, inibe a PFK-1 (ajusta a glicólise ao ciclo) e dá acetil-CoA citosólica para síntese de ácidos graxos",""),
]
for idd,fonte,arq,ref,b,t,s,f in X:
    itens.append({"id":idd,"fonte":fonte,"ref":ref,"arquivo":arq,"bloco":b,"saber":s,"tipo":t,"fora":f})
d['itens'] = itens
(R/'lista.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(itens))
