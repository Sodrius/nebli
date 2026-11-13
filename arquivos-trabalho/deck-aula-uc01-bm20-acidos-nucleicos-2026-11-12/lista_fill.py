import json, sys
R = sys.argv[1]; p = f"{R}/lista.json"; d = json.load(open(p))
d["o_que_a_aula_ensina"] = ("Como a estrutura química dos ácidos nucleicos explica o que eles fazem: bases (purinas A/G de dois anéis, pirimidinas C/U/T de um anel) "
 "ligadas pela ligação glicosídica ao C1' da pentose (ribose com 2'-OH no RNA, desoxirribose no DNA) formam nucleosídeos; com fosfato no C5', nucleotídeos "
 "(nomenclatura AMP/dAMP; NTPs carregam energia). Ligações fosfodiéster 3'-5' formam a cadeia com polaridade, lida 5'→3'. O DNA é dupla hélice antiparalela "
 "(B-DNA destra, 0,34 nm por base, 3,4 nm por volta, 2 nm de diâmetro), bases dentro pareadas por pontes de H (A=T duas, G≡C três), esqueleto açúcar-fosfato fora, "
 "sulcos maior e menor onde proteínas leem as bases. Calor/pH desnaturam (efeito hipercrômico a 260 nm; Tm sobe com G+C) e o resfriamento renatura. "
 "RNAs (mRNA, tRNA, rRNA e ncRNAs) com estruturas e funções próprias; mRNA policistrônico em procariotos. No núcleo, o DNA se empacota com histonas básicas "
 "em nucleossomos e fibras de 30 nm. O 2'-OH torna o RNA mais hidrolisável, e o DNA, estável para guardar informação.")
d["onde_se_encaixa"] = "Primeira aula de Biologia Molecular da UC01 (P3): a química que replicação (21), transcrição (22), tradução (23) e regulação (24) usam; retoma nucleotídeos de bioquímica."
d["o_que_lembrar"] = "Purina × pirimidina; ribose × desoxirribose (2'-OH); nucleosídeo × nucleotídeo; fosfodiéster e 5'→3'; dupla hélice antiparalela, pares A=T/G≡C, Chargaff; B-DNA; sulcos; Tm, hipercromicidade, renaturação; tipos de RNA e tRNA; nucleossomo e histonas; por que o RNA é menos estável."
d["clinica_e_tema"] = False; d["motivo_clinica"] = ""
d["blocos"] = [
 {"id":"B1","laminas":[4,6],"papel":"principio","nome":"Fluxo da informação e o gene"},
 {"id":"B2","laminas":[7,12],"papel":"principio","nome":"Bases e pentoses"},
 {"id":"B3","laminas":[13,20],"papel":"principio","nome":"Nucleosídeos e nucleotídeos"},
 {"id":"B4","laminas":[21,24],"papel":"principio","nome":"Polinucleotídeos e polaridade"},
 {"id":"B5","laminas":[25,31],"papel":"principio","nome":"Dupla hélice do DNA"},
 {"id":"B6","laminas":[32,41],"papel":"principio","nome":"Classes e estrutura dos RNAs"},
 {"id":"B7","laminas":[43,49],"papel":"principio","nome":"Cromatina e empacotamento"},
 {"id":"B8","laminas":[50,53],"papel":"principio","nome":"Propriedades e funções dos nucleotídeos"},
 {"id":"B9","laminas":[54,58],"papel":"principio","nome":"Sulcos, desnaturação e renaturação"},
 {"id":"B10","laminas":[59,59],"papel":"principio","nome":"DNA × RNA: estabilidade"}]
d["laminas_sem_conteudo"] = {"1":"capa de copyright do livro","2":"repete a capa","3":"capa com o título da aula","42":"intervalo (CAFÉ)"}
L = {
4:("B1","A informação do DNA é transcrita em RNA, e a sequência do RNA é traduzida na sequência de aminoácidos da proteína","T2"),
5:("B1","Dogma central: replicação copia o DNA para as células-filhas; transcrição gera RNA; tradução gera proteína (gene = trecho de DNA)","T2"),
6:("B1","Um gene tem promotor (onde a enzima se liga), códons para a proteína e códon de parada","T5"),
7:("B2","Pirimidinas: citosina (DNA e RNA), uracila (só RNA), timina (só DNA); purinas: adenina e guanina (DNA e RNA)","T4"),
8:("B2","Pirimidina tem um anel; purina tem dois anéis (anel de seis fundido a um de cinco)","T3"),
9:("B2","Pirimidinas = C, U, T (\"CUT\"); timina = uracila com metila","T4"),
10:("B2","Purinas = A e G (\"GA\"); adenina tem amino, guanina tem carbonila e amino","T4"),
11:("B2","A pentose do RNA é a D-ribose; a do DNA é a 2-desoxi-D-ribose: a diferença é 2'-OH × 2'-H","T3"),
12:("B2","Ribose e desoxirribose ciclizam como furanose de cinco átomos; o carbono 2' é o que muda","T6"),
13:("B3","Nucleosídeo = base + pentose, pela ligação β-N-glicosídica entre o C1' e o N1 da pirimidina ou o N9 da purina","T1"),
14:("B3","Ligação glicosídica: N1 nas pirimidinas, N9 nas purinas (figura)","T6"),
15:("B3","Nucleosídeos: citidina, uridina, adenosina, guanosina","T5"),
16:("B3","Nucleotídeo = nucleosídeo + fosfato (éster no C5')","T1"),
17:("B3","ATP = adenina + ribose + três fosfatos; as ligações entre fosfatos são anidrido","T6"),
18:("B3","Nomenclatura: base adenina → nucleosídeo adenosina → nucleotídeo AMP/dAMP; timidina só dTMP, uridina só UMP; \"d\" = desoxirribose","T4"),
19:("B3","ATP se forma por fosforilações sucessivas: AMP → ADP → ATP","T2"),
20:("B3","NTPs transferem um fosfato (mono-fosfato, sai NDP) ou um pirofosfato (sai NMP) a metabólitos","T3"),
21:("B4","Nucleotídeos se ligam por ligações fosfodiéster (3'-OH de um com 5'-fosfato do outro); a sequência se lê 5'→3', como N→C nas proteínas","T1"),
22:("B4","Na síntese, o 3'-OH da cadeia ataca o fosfato α do NTP que chega e sai pirofosfato: a cadeia cresce no 3'","T2"),
23:("B4","RNA e DNA têm o mesmo esqueleto açúcar-fosfato com polaridade 5'→3'; o RNA tem 2'-OH e U","T3"),
24:("B4","Representações da sequência: sempre 5'→3'; a fita complementar é antiparalela; no RNA troca T por U","T6"),
25:("B5","DNA: um tipo, uma finalidade; RNA: rRNA (estrutura e função do ribossomo), mRNA (mensagem), tRNA (carrega aminoácidos)","T4"),
26:("B5","A dupla hélice é estabilizada por pontes de H entre bases (pares); raio X de Rosalind Franklin, modelo de Watson e Crick","T5"),
27:("B5","Dupla hélice antiparalela, 2 nm de diâmetro; pares A–T e G–C; genoma de E. coli ~4 milhões de pb, humano ~3 bilhões","T5"),
28:("B5","Fitas antiparalelas: a extremidade 5' de uma fica diante da 3' da outra","T6"),
29:("B5","A–T forma duas pontes de H; G–C forma três","T3"),
30:("B5","Esqueleto pentose-fosfato fora, bases dentro; regiões ricas em G:C são mais estáveis","T1"),
31:("B5","B-DNA: hélice destra, 0,34 nm entre bases e 3,4 nm por volta (10 pb)","T5"),
32:("B6","mRNA codifica proteína; ncRNAs: tRNA, rRNA, snoRNA (maturação de rRNA/tRNA), snRNA (processamento do mRNA), pequenos RNAs/siRNA (tradução e estabilidade)","T4"),
33:("B6","Procariotos: um mRNA tem a informação de várias proteínas (policistrônico); eucariotos: um mRNA, uma proteína","T3"),
34:("B6","Em eucariotos o pré-mRNA tem éxons e íntrons, recebe cap e poli-A e é processado (splicing) antes da tradução","T2"),
35:("B6","tRNA: 73–94 nucleotídeos, muitas bases modificadas/metiladas; pelo menos um tRNA por aminoácido; pontes de H internas criam braços","T5"),
36:("B6","tRNA em folha de trevo: braço aceptor (CCA 3'), alça D, alça TΨC, alça do anticódon","T6"),
37:("B6","O aminoácido se liga ao 3'-OH da adenosina terminal (CCA) do tRNA","T1"),
38:("B6","tRNA de alanina: anticódon pareia com o códon do mRNA; bases modificadas (inosina, pseudouridina, di-hidrouridina)","T6"),
39:("B6","Ribossomo: duas subunidades, ~2/3 RNA e 1/3 proteína; rRNA codificado no DNA","T5"),
40:("B6","Ribossomo procariótico 70S (30S + 50S); eucariótico 80S (40S + 60S)","T3"),
41:("B6","O rRNA tem estrutura secundária complexa por pareamento interno","T1"),
43:("B7","Bactérias não têm núcleo: o DNA fica disperso no citoplasma (nucleoide)","T3"),
44:("B7","~1,2 m de DNA em 46 cromossomos cabem num núcleo de ~5 µm: empacotamento de ~100 mil vezes","T5"),
45:("B7","Cromatina = DNA + proteínas; funções: empacotar, fortalecer para a divisão, proteger de danos, controlar expressão e duplicação","T4"),
46:("B7","Histonas são proteínas básicas que estabilizam o DNA","T1"),
47:("B7","Nucleossomo: octâmero de histonas com DNA enrolado em volta","T6"),
48:("B7","Colar de pérolas (fator 6) → solenoide/fibra de 30 nm (fator 40); a carga positiva das histonas neutraliza a negativa do DNA","T2"),
49:("B7","Níveis: dupla hélice (2 nm) → colar (11 nm) → fibra de 30 nm → alças → cromossomo condensado","T2"),
50:("B8","O anel de purina é montado a partir de aminoácidos (glicina, aspartato, glutamina), CO2 e formato","T4"),
51:("B8","Purinas e pirimidinas têm carga dependente de pH e forte absorção de UV","T1"),
52:("B8","Os nucleotídeos absorvem UV perto de 260 nm, e o espectro muda com o pH","T6"),
53:("B8","Funções: NTPs carregam energia (ATP central); nucleotídeos cíclicos sinalizam; GTP/proteínas, CTP/lipídeos, UTP/carboidratos","T4"),
54:("B9","Sulco maior largo cabe uma α-hélice; fatores de transcrição leem as pontes de H das bases no sulco maior sem abrir a hélice","T1"),
55:("B9","Aquecido (>80 °C) o DNA desnatura: absorção a 260 nm sobe 30–40% (efeito hipercrômico), porque bases empilhadas absorvem menos","T1"),
56:("B9","Quanto mais G+C, maior a temperatura de fusão (Tm)","T6"),
57:("B9","Curvas de fusão: DNAs com mais G+C desnaturam em temperatura mais alta","T6"),
58:("B9","Baixando a temperatura o DNA renatura: nucleação lenta e depois fechamento rápido (zíper)","T2"),
59:("B10","O 2'-OH vicinal do RNA facilita a hidrólise; o DNA, sem 2'-OH, é mais estável: material genético estável, RNA usado e descartado","T1"),
}
Q = {"Q0293":("B7","hetero × eucromatina e nucléolo na micrografia","T6","outra aula: Biologia Celular · Núcleo interfásico (eucromatina, heterocromatina e nucléolo não estão nas lâminas desta aula)"),
     "Q0302":("B7","Nucleossomo: octâmero (2× H2A, H2B, H3, H4) com ~147 pb; histonas positivas (Lys/Arg) neutralizam o fosfato; H1 no DNA de ligação","T5",""),
     "Q0304":("B4","molde × codificadora, RNA pol × DNA pol, sigma, ativação de TF","T1","outra aula: 22 Transcrição"),
     "Q0402":("B10","DNA × RNA: desoxirribose × ribose (2'-OH), T × U, dupla × simples fita, DNA estável × RNA lábil","T3","")}
new = []
for it in d["itens"]:
    if it["fonte"]=="lamina":
        n=int(it["ref"])
        if n in L: it["bloco"],it["saber"],it["tipo"]=L[n]
        new.append(it)
    elif it["id"] in Q:
        b,s,t,f=Q[it["id"]]; it.update(bloco=b,saber=s,tipo=t,fora=f); new.append(it)
X = [
 ("X1","exercicio","Exercícios 1 · q1","F4","B10","Como distinguir U de T (metila no C5) e ribose de desoxirribose (2'-OH)","T3",""),
 ("X2","exercicio","Exercícios 1 · q2","F4","B4","A ligação covalente entre nucleotídeos é a fosfodiéster","T5",""),
 ("X3","exercicio","Exercícios 1 · q3","F4","B5","Fita complementar antiparalela; em DNA fita dupla %A=%T e %G=%C; entre fitas, pontes de H (e empilhamento de bases)","T1",""),
 ("X4","exercicio","Exercícios 1 · q4","F4","B5","Se A≠T e G≠C (regra de Chargaff violada), o ácido nucleico é fita simples","T1",""),
 ("X5","exercicio","Exercícios 1 · q5","F4","B9","Calor ou pH extremo rompem pontes de H (pH muda a protonação das bases); o DNA aquecido renatura se resfriado lentamente","T1",""),
 ("X6","exercicio","Exercícios 1 · q6","F4","B9","DNA desnaturado tem absorbância a 260 nm mais alta; segmento que desnatura por último é rico em G+C; mais G+C eleva a Tm","T6",""),
 ("X7","exercicio","Exercícios 1 · q7","F4","B5","Tamanho do genoma haploide: E. coli ~4×10^6 pb; humano ~3×10^9 pb","T5",""),
 ("X8","exercicio","Exercícios 1 · q8","F4","B7","O DNA de um cromossomo eucariótico é uma molécula única, linear, não ramificada, que pode passar de 100 Mb","T5",""),
 ("X9","exercicio","Exercícios 1 · q9","F4","B6","Gene bacteriano contínuo e muitas vezes em óperon policistrônico; gene eucariótico com íntrons e éxons e um produto por mRNA","T3",""),
 ("X10","exercicio","Exercícios 1 · q10","F4","B7","1,8 m de DNA num núcleo de 6 µm: compactação por nucleossomos, fibra de 30 nm e alças","T2",""),
 ("X11","exercicio","Exercícios 1 · q11","F4","B7","Histonas: pequenas, ricas em lisina e arginina (positivas), muito conservadas; octâmero H2A/H2B/H3/H4","T5",""),
 ("X12","exercicio","Exercícios 1 · q12","F4","B6","Tipos de RNA por estrutura, tamanho, abundância e função: rRNA o mais abundante, tRNA pequeno com folha de trevo, mRNA variado e pouco abundante","T4",""),
 ("X13","exercicio","Exercícios 1 · q13","F4","B4","mRNA a partir de uma fita molde","T1","outra aula: 22 Transcrição"),
 ("X14","exercicio","Exercícios 1 · tabela físico-química","F4","B10","Álcali brando hidrolisa o RNA (2'-OH) mas só desnatura o DNA dupla fita; fita simples absorve mais UV que a dupla","T3",""),
 ("R1","resumo","resumo P3 p14","F56","B3","Ligação glicosídica (açúcar-base), fosfoéster (açúcar-fosfato), fosfoanidrido (fosfato-fosfato); fosfodiéster liga nucleotídeos","T4",""),
 ("R2","resumo","resumo P3 p14","F56","B5","Regra de Chargaff: no DNA dupla fita %A=%T e %G=%C","T5",""),
 ("R3","resumo","resumo P3 p15","F56","B5","Estabilizam a dupla hélice: pontes de H, empilhamento das bases (van der Waals e hidrofóbico) e cátions neutralizando a repulsão dos fosfatos","T1",""),
 ("R4","resumo","resumo P3 p15","F56","B9","Nos sulcos as bases ficam expostas: proteínas as distinguem sem abrir a hélice; o sulco maior dá mais acesso","T1",""),
 ("R5","resumo","resumo P3 p16","F56","B9","Tm = temperatura em que metade do DNA está desnaturado; sobe com G+C e com a concentração de sal","T5",""),
 ("R6","resumo","resumo P3 p16","F56","B6","RNA é fita simples mas dobra em grampos por pareamento interno (A–U, G–C)","T1",""),
 ("R7","resumo","resumo P2 p49 / P3 p27","F6","B7","H1 (histona de ligação) prende o DNA de ligação e compacta nucleossomos na fibra de 30 nm","T1",""),
 ("R8","resumo","resumo P2 p48","F44","B7","Heterocromatina condensada inativa × eucromatina descondensada ativa","T3","outra aula: Biologia Celular · Núcleo interfásico (não está nas lâminas desta aula)"),
 ("R9","prova","P3 biocel / caderno P3: q-0302","F7","B7","Mesma questão q-0302 do banco (nucleossomo)","T5",""),
 ("R10","prova","duplicata da P3 biocel","F8","B7","Mesma questão q-0302","T5",""),
 ("R11","prova","P3 biocel","F57","B7","Mesma questão q-0302","T5",""),
 ("R12","prova","caderno P3 · 24","F59","B7","Mesma questão q-0302 (classificada em Estrutura dos ácidos nucleicos)","T5",""),
 ("R13","resumo","resumo P1 p34","F9","B9","Tm de lipídeos (cadeia e insaturação)","T1","outra aula: Bioquímica · Lipídeos"),
 ("R14","resumo","resumos/provas P2: fosfodiesterase","F43","B8","Fosfodiesterase degrada AMPc/GMPc","T1","outra aula: Fisiologia · Sinalização celular"),
 ("BL1","livro","Alberts cap. 4 p175–176","F62","B5","Cada par purina–pirimidina tem a mesma largura e mantém os esqueletos a distância constante; hélice destra com uma volta a cada 10 pb","T1",""),
 ("BL2","livro","Alberts cap. 4 p187–188","F62","B7","Nucleossomo: núcleo de 8 histonas com 147 pb; DNA de ligação de até ~80 pb; repetição a cada ~200 pb; reduz o DNA a ~1/3 do comprimento","T5",""),
 ("AP1","apostila","Etapas 1 a 3 (NEBLI antigo)","F1","B5","Material antigo confirma lâminas (pares, fosfodiéster, Tm); não origina card","T5",""),
]
for i,f,ref,arq,b,s,t,fo in X:
    new.append({"id":i,"fonte":f,"ref":ref,"arquivo":arq,"bloco":b,"saber":s,"tipo":t,"fora":fo})
d["itens"]=new
json.dump(d,open(p,"w"),ensure_ascii=False,indent=1)
print(len(new), sum(1 for i in new if not i["fora"]))
