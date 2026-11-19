# Monta lista.json (versão 2) da aula UC02 Bioquímica 01 Via das pentoses e radicais livres.
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
d = json.loads((R / "lista.json").read_text())

d["o_que_a_aula_ensina"] = (
    "Como a célula desvia parte da glicose-6-fosfato para a via das pentoses-fosfato, no citosol, para produzir as duas coisas que a "
    "glicólise não dá: NADPH (poder redutor para biossíntese e para a defesa antioxidante) e ribose-5-fosfato (nucleotídeos e coenzimas). "
    "A fase oxidativa, irreversível e regulada na G6PD pela razão NADPH/NADP+, gera 2 NADPH e CO2; a fase não oxidativa, reversível, "
    "rearranja esqueletos de carbono (transcetolase e transaldolase) e liga a via à glicólise, de modo que a célula combina as fases conforme "
    "precise de ribose, de NADPH ou de NADPH e ATP. A segunda metade ensina radicais livres: como o O2 vira superóxido, peróxido e hidroxila, "
    "as defesas (SOD, catalase, glutationa peroxidase) e por que a glutationa só protege se o NADPH a mantiver reduzida.")
d["onde_se_encaixa"] = (
    "Continua a glicólise e a cadeia respiratória da UC01 (G6P, NADH × NADPH, vazamento de elétrons) e prepara a síntese de ácidos graxos "
    "e colesterol (aula de lipídios da UC02), que consomem o NADPH daqui; a ribose-5-P alimenta nucleotídeos (Biologia Molecular).")
d["o_que_lembrar"] = (
    "G6PD é o passo que decide e é freado pelo NADPH; 2 NADPH + CO2 + ribulose-5-P na fase oxidativa; transcetolase (2C, TPP) e "
    "transaldolase (3C) na não oxidativa reversível; os quatro modos por demanda; NADPH → glutationa redutase → GSH → peroxidase; "
    "sem NADPH a hemácia não se defende.")
d["clinica_e_tema"] = False
d["blocos"] = [
    {"id": "B1", "papel": "principio", "titulo": "Destinos da G6P e o que a via entrega (NADPH, ribose-5-P, sem ATP)"},
    {"id": "B2", "papel": "principio", "titulo": "Fase oxidativa: G6PD, lactonase, 6-fosfogliconato desidrogenase"},
    {"id": "B3", "papel": "principio", "titulo": "Fase não oxidativa: transcetolase, transaldolase, reciclagem e conexão com a glicólise"},
    {"id": "B4", "papel": "principio", "titulo": "Modos da via conforme a demanda de NADPH, ribose-5-P e ATP"},
    {"id": "B5", "papel": "principio", "titulo": "Regulação: G6PD e partilha da G6P com a glicólise e a lipogênese"},
    {"id": "B6", "papel": "principio", "titulo": "Radicais livres, ERO e defesa pela glutationa mantida pelo NADPH"},
    {"id": "B7", "papel": "exemplo", "ilustra": "B6", "titulo": "Deficiência de G6PD: a hemácia sem NADPH"},
]

def it(id, fonte, ref, bloco, tipo, saber, porque="", arquivo=None, paginas=None, fora=""):
    x = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": fora, "porque": porque}
    if arquivo: x["arquivo"] = arquivo
    if paginas: x["paginas"] = paginas
    return x

L = []
# ── lâminas ─────────────────────────────────────────────────────────────
L += [
 it("L3", "lamina", "3", "B1", "T4", "A glicose-6-fosfato tem três destinos: glicogênio (reserva), glicólise (energia) e via das pentoses (ribose-5-P e NADPH)",
    "a G6P é o ponto de ramificação: o mesmo substrato segue para reserva, energia ou construção conforme o que a célula precisa"),
 it("L4", "lamina", "4", "B1", "T1", "A via das pentoses entrega ribose-5-P para DNA/RNA, interconverte açúcares de 7, 5 e 4 carbonos e reduz NADP+ a NADPH para biossíntese e defesa antioxidante",
    "a via existe para construir e proteger, não para gerar energia: seus produtos são poder redutor e esqueleto de açúcar"),
 it("L5", "lamina", "5", "B1", "T3", "A glicose entra na célula por GLUT (difusão facilitada) ou por SGLT (cotransporte com Na+, transporte ativo secundário)",
    "o SGLT usa o gradiente de Na+ para levar a glicose contra seu gradiente; o GLUT só deixa passar a favor dele"),
 it("L6", "lamina", "6", "B1", "T1", "A via das pentoses funciona com glicose disponível, no estado alimentado (insulina), sobretudo em fígado, adiposo, mamária e eritrócito",
    "com glicose sobrando e ATP alto, a célula pode desviar G6P para fazer NADPH e intermediários de síntese em vez de energia"),
 it("L7", "lamina", "7", "B1", "T3", "A via ocorre no citosol de todas as células e tem fase oxidativa (G6P → ribulose-5-P + 2 NADPH + CO2) e não oxidativa (→ F6P e G3P), que podem ter velocidades diferentes",
    "as duas fases são separáveis: uma produz NADPH, a outra só rearranja carbonos, por isso a célula liga uma sem a outra"),
 it("L8", "lamina", "8", "B1", "T2", "A via converte G6P (6C) em ribose-5-fosfato (5C) liberando 1 CO2 e 2 NADPH; os açúcares podem voltar como F6P e G3P",
    "o carbono que sai como CO2 é o preço da oxidação que reduz o NADP+"),
 it("L9", "lamina", "9", "B1", "T3", "NADPH difere do NADH só por um fosfato a mais no carbono 2' da ribose da adenosina",
    "esse fosfato é o rótulo que faz enzimas de biossíntese reconhecerem o NADPH e as de oxidação reconhecerem o NADH, separando os dois pools"),
 it("L10", "lamina", "10", "B1", "T4", "O NADPH doa elétrons em biossínteses redutoras: ácidos graxos (acetil-CoA → palmitato), colesterol e prolina",
    "construir cadeias reduzidas a partir de precursores oxidados exige elétrons, e o NADPH é a coenzima dessas reduções"),
 it("L11", "lamina", "11", "B6", "T1", "No eritrócito o NADPH regenera a glutationa reduzida, que mantém as proteínas e a membrana protegidas da oxidação",
    "o eritrócito não tem mitocôndria e depende da via das pentoses para o NADPH que recarrega a glutationa"),
 it("L12", "lamina", "12", "B1", "T2", "A ribose-5-P vira PRPP e daí nucleotídeos, que formam ácidos nucleicos e coenzimas trifosfatadas",
    "a ribose-5-P é o esqueleto de açúcar de todo nucleotídeo; ativada por ATP (PRPP), recebe a base"),
 it("L13", "lamina", "13", "B1", "T4", "Fase oxidativa dá NADPH (glutationa redutase, ácidos graxos, esteróis) e ribose-5-P (nucleotídeos); transcetolase e transaldolase devolvem pentoses a precursores",
    "o esquema mostra para onde vai cada produto, ligando a via à síntese e à defesa"),
 it("L15", "lamina", "15", "B3", "T2", "A via se conecta à glicólise pela G6P na entrada e pela F6P e G3P na saída da fase não oxidativa (TC e TA)",
    "os intermediários compartilhados permitem que carbono entre e saia da via conforme a demanda"),
 it("L16", "lamina", "16", "B3", "T2", "A F6P e o G3P formados podem seguir pela glicólise até piruvato ou voltar à via, e a glicólise pode fornecer G3P/F6P para fazer ribose",
    "as reações compartilhadas são reversíveis, então o fluxo pode correr nos dois sentidos"),
 it("L17", "lamina", "17", "B2", "T1", "Produtos da fase oxidativa: 2 NADPH, ribose-5-P e CO2 (6C → 5C + 1C); controlada pelas desidrogenases inibidas por NADPH, pela necessidade de ribose e pelo estresse oxidativo",
    "a fase oxidativa é a parte regulada porque é a que consome a G6P de forma irreversível"),
 it("L18", "lamina", "18", "B3", "T1", "Na fase não oxidativa isomerases, transcetolases e transaldolases interconvertem açúcares de 3 a 7 carbonos e todas as reações são reversíveis",
    "como são reversíveis, a direção depende só das concentrações (ação de massas), e a mesma fase recicla pentoses ou faz pentoses"),
 it("L20", "lamina", "20", "B4", "T1", "Quando a necessidade de NADPH e de ribose-5-P é igual, predomina a fase oxidativa: G6P → 2 NADPH + ribose-5-P",
    "a fase oxidativa já entrega os dois produtos na proporção 2:1, sem precisar de rearranjo"),
 it("L21", "lamina", "21", "B4", "T1", "Quando a célula precisa mais de ribose-5-P que de NADPH (células em divisão), só a fase não oxidativa age, fazendo ribose a partir de F6P e G3P da glicólise",
    "a fase não oxidativa é reversível e não gera NADPH, então produz ribose sem acumular NADPH que inibiria a G6PD"),
 it("L22", "lamina", "22", "B4", "T1", "Quando a necessidade de NADPH é maior (síntese de ácidos graxos), as duas fases agem: a ribose-5-P é reciclada a G6P e volta à fase oxidativa",
    "reciclando as pentoses a hexoses, a mesma glicose passa várias vezes pela G6PD e rende mais NADPH"),
 it("L23", "lamina", "23", "B4", "T1", "Quando a célula precisa de NADPH e ATP, as duas fases agem, mas o G3P segue a glicólise até piruvato gerando ATP",
    "desviar o G3P para a glicólise troca reciclagem por energia"),
 it("L24", "lamina", "24", "B5", "T1", "A G6PD é a etapa limitante: ativada por NADP+, fortemente inibida por NADPH (razão ~100:1 no citosol hepático, ambiente redutor) e também por acetil-CoA",
    "consumir NADPH gera NADP+, que reativa a G6PD; o produto freia a própria produção, ajustando a via ao consumo"),
 it("L26", "lamina", "26", "B6", "T1", "O NADPH protege contra espécies reativas de oxigênio porque mantém a glutationa (GSH) reduzida; mutações na G6PD tornam a célula sensível ao estresse oxidativo",
    "a GSH se oxida ao neutralizar peróxido e só volta à forma ativa recebendo elétrons do NADPH"),
 it("L27", "lamina", "27", "B6", "T1", "A glutationa reduzida mantém o ferro da hemoglobina como Fe2+, necessário para transportar O2",
    "oxidado a Fe3+ (meta-hemoglobina) o heme não liga O2; a GSH impede essa oxidação"),
 it("L28", "lamina", "28", "B3", "T4", "Destinos da fase não oxidativa: ribose-5-P para coenzimas (NAD+, FAD, CoA, ATP) e ácidos nucleicos; G6P, F6P e G3P reciclados na glicólise",
    "a fase não oxidativa é a ponte que leva o carbono para a síntese de nucleotídeos ou de volta ao metabolismo energético"),
 it("L29", "lamina", "29", "B1", "T1", "A via começa na G6P, produz NADPH e ribose-5-P, não produz ATP e seus produtos finais são reaproveitados pela glicólise",
    "a energia da oxidação fica guardada como poder redutor (NADPH), não como ATP"),
 it("L30", "lamina", "30", "B3", "T3", "Oxidar uma glicose inteira pela via das pentoses dá 6 CO2 + 12 NADPH; pela glicólise + Krebs + fosforilação oxidativa dá 6 CO2 + ~38 ATP via NADH",
    "o mesmo carbono pode virar ATP (NADH na cadeia) ou poder redutor (NADPH): o aceptor de elétrons decide o destino"),
 it("L31", "lamina", "31", "B1", "T3", "NADH serve à produção de ATP e NADPH à biossíntese redutora; NAD+/NADH ≈ 1000 (pool oxidado) e NADP+/NADPH ≈ 0,1 (pool reduzido)",
    "por o pool de NAD estar quase todo oxidado ele recebe elétrons do catabolismo; o de NADP, quase todo reduzido, doa elétrons à síntese"),
 it("L33", "lamina", "33", "B1", "T3", "A desoxirribose do DNA difere da ribose só pela falta da hidroxila no carbono 2'",
    "a via fornece ribose; a remoção do 2'-OH (ribonucleotídeo redutase, com NADPH) dá o açúcar do DNA"),
 it("L36", "lamina", "36", "B6", "T5", "A glutationa é o tripeptídeo γ-Glu-Cys-Gly; o grupo SH da cisteína é o que doa elétrons, e a ligação Glu-Cys é pela γ-carboxila",
    "o tiol da cisteína se oxida (2 GSH → GSSG, ponte dissulfeto) ao reduzir o peróxido"),
 it("L37", "lamina", "37", "B6", "T1", "Radical livre é toda espécie com um elétron desemparelhado no orbital externo; por isso tende a roubar elétron de outras moléculas",
    "o orbital incompleto é instável; ao completá-lo à custa de outra molécula, cria um novo radical em cadeia"),
 it("L38", "lamina", "38", "B6", "T1", "Radicais livres podem ser altamente reativos e gerar outras espécies reativas (oxidantes) em cadeia",
    "cada molécula atacada perde um elétron e vira radical, propagando a lesão"),
 it("L39", "lamina", "39", "B6", "T2", "Reduzido um elétron por vez, o O2 vira superóxido (O2•−), peróxido de hidrogênio (H2O2), radical hidroxila (•OH) e por fim água",
    "a redução completa a água exige 4 elétrons de uma vez (complexo IV); cada elétron entregue sozinho deixa uma espécie reativa intermediária"),
 it("L40", "lamina", "40", "B6", "T1", "Cerca de 0,2% do O2 reduzido na cadeia transportadora vira superóxido, e o H2O2 com Fe2+ gera radical hidroxila (reação de Fenton)",
    "elétrons que escapam da cadeia antes do complexo IV reduzem o O2 parcialmente; o ferro livre converte o peróxido no radical mais danoso"),
 it("L41", "lamina", "41", "B6", "T2", "Superóxido vira H2O2; a glutationa peroxidase reduz H2O2 a água oxidando 2 GSH a GSSG; a glutationa redutase usa NADPH para refazer GSH a partir da G6PD",
    "é uma cadeia de transferência de elétrons: G6P → NADPH → GSH → H2O2; se o NADPH falta, o peróxido acumula e vira hidroxila"),
 it("L42", "lamina", "42", "B7", "T7", "Na deficiência de G6PD, agentes que geram peróxido (primaquina, glicosídeos da fava) lisam hemácias porque elas não conseguem repor NADPH",
    "a hemácia só tem a via das pentoses como fonte de NADPH; com G6PD baixa, a GSH não é regenerada e a membrana é peroxidada"),
 it("L43", "lamina", "43", "B7", "T7", "A deficiência de G6PD é frequente em áreas de malária porque o Plasmodium falciparum não completa o ciclo em hemácias com pouca defesa antioxidante",
    "o parasita é mais sensível ao estresse oxidativo que o hospedeiro, então a mutação é selecionada onde há malária"),
 it("L44", "lamina", "44", "B6", "T1", "A glutationa reduzida age como agente redutor: desfaz pontes dissulfeto de proteínas oxidadas, voltando ela mesma a GSSG",
    "proteínas com SH oxidado perdem a função; a GSH devolve os SH e é depois regenerada pelo NADPH"),
 it("L45", "lamina", "45", "B2", "T2", "Fase oxidativa: G6PD (G6P → 6-fosfoglicono-δ-lactona + NADPH), lactonase (→ 6-fosfogliconato), 6-fosfogliconato desidrogenase (→ ribulose-5-P + NADPH + CO2), isomerase (→ ribose-5-P)",
    "as duas oxidações (1ª e 3ª reações) entregam um NADPH cada; a 3ª é também descarboxilação, por isso sai o CO2"),
 it("L46", "lamina", "46", "B6", "T1", "No fagócito a NADPH oxidase (NOX) usa NADPH para fazer superóxido no fagossomo e a mieloperoxidase faz ácido hipocloroso que mata o patógeno",
    "aqui o NADPH é gasto para produzir ERO de propósito; a mesma química que lesa a célula vira arma"),
 it("L47", "lamina", "47", "B2", "T5", "Equação da fase oxidativa: G6P + 2 NADP+ + H2O → ribose-5-P + CO2 + 2 NADPH + 2 H+",
    "duas desidrogenases reduzem dois NADP+ e uma descarboxilação remove um carbono"),
 it("L48", "lamina", "48", "B3", "T2", "Seis G6P oxidadas dão 6 pentoses + 6 CO2 + 12 NADPH; as 6 pentoses refazem 5 G6P, e o saldo é uma glicose oxidada a 6 CO2 com 12 NADPH",
    "reciclando 6 pentoses em 5 hexoses o ciclo repete, até todo carbono da glicose sair como CO2"),
 it("L49", "lamina", "49", "B3", "T3", "Transcetolase transfere 2 carbonos de uma cetose para uma aldose; transaldolase transfere 3 carbonos; isomerase e epimerase interconvertem pentoses",
    "trocando blocos de 2 e 3 carbonos entre açúcares, a fase rearranja C5 + C5 em C7 + C3 e C7 + C3 em C6 + C4"),
 it("L50", "lamina", "50", "B3", "T1", "A fase não oxidativa regenera a pentose fosfato em intermediários da glicólise (ou o inverso) por transaldolases e transcetolases",
    "é a fase que liga as pentoses ao resto do metabolismo do carbono"),
 it("L51", "lamina", "51", "B5", "T1", "O NADPH inibe a G6PD por competição com o NADP+",
    "NADPH e NADP+ disputam o mesmo sítio; quando a razão NADPH/NADP+ sobe, a enzima fica ocupada pelo produto"),
 it("L52", "lamina", "52", "B5", "T2", "Na lipogênese o citrato sai da mitocôndria, vira acetil-CoA e malonil-CoA no citosol, e a síntese do ácido graxo consome o NADPH da via das pentoses",
    "o consumo de NADPH na síntese de ácido graxo libera NADP+ que ativa a G6PD, acoplando as duas vias"),
 it("L53", "lamina", "53", "B5", "T1", "Destino da G6P: NADPH/NADP+ alta → glicólise; ATP/ADP baixa → glicólise; ATP/ADP alta → via das pentoses",
    "ATP alto inibe a PFK-1 e favorece a lipogênese, que gasta NADPH e libera a G6PD"),
]
# ── fontes não lâmina, página a página ─────────────────────────────────
M = [
 # Monitoria A (F30)
 it("M1", "monitoria", "Monitoria A p. 1", "B1", "T4", "Tecidos com via das pentoses ativa: síntese de ácidos graxos (fígado, adiposo, mamária lactante), de esteroides (adrenal, gônadas) e estresse oxidativo (eritrócito, córnea, cristalino)",
    "cada grupo de tecido consome um produto: lipogênese e esteroidogênese gastam NADPH em reduções; tecidos expostos a O2 gastam NADPH na glutationa", "F30", [1]),
 it("M2", "monitoria", "Monitoria A p. 2-3", "B2", "T1", "As duas oxidações da fase oxidativa são irreversíveis e é a fase que comete a G6P à via",
    "têm grande ΔG negativo; por isso a regulação fica nelas (G6PD) e a fase não oxidativa fica livre para correr nos dois sentidos", "F30", [2, 3]),
 it("M3", "monitoria", "Monitoria A p. 3", "B2", "T3", "A ribulose-5-P é isomerizada a ribose-5-P (fosfopentose isomerase) ou epimerizada a xilulose-5-P (epimerase), conforme a necessidade",
    "a ribose-5-P vai para nucleotídeos; a xilulose-5-P é a cetose doadora da transcetolase na reciclagem", "F30", [3]),
 it("M4", "monitoria", "Monitoria A p. 4-5", "B3", "T1", "A transcetolase requer tiamina pirofosfato (TPP) e faz X5P + R5P → S7P + G3P; a transaldolase faz S7P + G3P → F6P + E4P",
    "a TPP estabiliza o fragmento de 2 carbonos transferido, como na piruvato descarboxilase", "F30", [4, 5]),
 it("M5", "monitoria", "Monitoria A p. 5-6", "B3", "T2", "Seis pentoses (5C) viram cinco hexoses (6C), que reiniciam a fase oxidativa, permitindo produzir NADPH indefinidamente",
    "sem a reciclagem cada glicose daria só 2 NADPH e acumularia ribose", "F30", [5, 6]),
 it("M6", "monitoria", "Monitoria A p. 6", "B3", "T1", "O G3P da via pode virar DHAP (triose-fosfato isomerase) e com ele F1,6-bisfosfato (aldolase), ou seguir a glicólise a piruvato",
    "a via usa as enzimas da glicólise e da gliconeogênese para levar o carbono para onde a célula precisa", "F30", [6]),
 it("M7", "monitoria", "Monitoria A p. 6-7", "B5", "T1", "A G6P é repartida: se a célula precisa de ATP vai à glicólise; se precisa de NADPH, o NADP+ ativa a G6PD e ela entra na via",
    "a mesma G6P é disputada por PFK-1 (via ATP) e G6PD (via NADP+); a necessidade do momento decide", "F30", [6, 7]),
 it("M8", "monitoria", "Monitoria A p. 7", "B4", "T4", "Os quatro modos da via: só ribose (divisão), NADPH = ribose, NADPH > ribose (lipogênese) e NADPH + ATP",
    "cada combinação de fases resolve uma proporção diferente de demanda", "F30", [7]),
 it("M9", "monitoria", "Monitoria A p. 7-8", "B7", "T7", "Sem NADPH pela G6PD baixa, a GSH não é regenerada, o H2O2 acumula e causa peroxidação lipídica da membrana e hemólise",
    "a membrana do eritrócito peroxidada se rompe; a hemácia não tem outra fonte de NADPH", "F30", [7, 8]),
 it("M10", "monitoria", "Monitoria A p. 8-9", "B6", "T4", "ERO (superóxido, H2O2, hidroxila) vêm da cadeia respiratória, de peroxissomos e da NADPH oxidase; em excesso causam peroxidação lipídica, oxidação de proteínas, quebra de DNA e morte celular",
    "o dano é a perda de elétrons pelas biomoléculas: lipídios, proteínas e DNA oxidados perdem a função", "F30", [8, 9]),
 it("M11", "monitoria", "Monitoria A p. 9", "B6", "T2", "No burst oxidativo, NOX faz superóxido, a SOD o converte em H2O2 e a mieloperoxidase faz HOCl",
    "cada enzima transforma a ERO anterior numa mais microbicida dentro do fagossomo", "F30", [9]),
 it("M12", "monitoria", "Monitoria A p. 10", "B6", "T4", "O NADPH serve a biossíntese, defesa antioxidante (glutationa), NADPH oxidase e catalase",
    "é o mesmo doador de elétrons para construir, para desfazer oxidantes e para fazer oxidantes de defesa", "F30", [10]),
 it("M13", "monitoria", "Monitoria A p. 10", "B3", "T7", "Deficiência de tiamina e transcetolase com baixa afinidade por TPP (Wernicke-Korsakoff)",
    "", "F30", [10], fora="não dado na aula: clínica de tiamina não está no slide; o cofator TPP fica no card da transcetolase (M4)"),
 # Monitoria B (F31)
 it("M14", "monitoria", "Monitoria B p. 1", "B1", "T4", "Esquema geral da via: G6P → NADPH (glutationa redutase, biossíntese redutora) e ribose-5-P (nucleotídeos), com transcetolase/transaldolase reciclando",
    "repete a figura de Lehninger da lâmina 13", "F31", [1]),
 it("M15", "monitoria", "Monitoria B p. 2 e 4 (Q1)", "B5", "T1", "NADPH alto inibe a G6PD e por isso aumenta a G6P disponível para a glicólise",
    "a G6P que não entra na via fica para a glicólise; o produto freia a própria via", "F31", [2, 4]),
 it("M16", "monitoria", "Monitoria B p. 2 e 4 (Q2)", "B1", "T1", "A via não produz ATP, ocorre no citosol (intracelular) e tem fase não oxidativa; o oxaloacetato só gera NADPH indo antes a glicose",
    "a energia vai para o NADPH; oxaloacetato → glicose (gliconeogênese) → G6P → via", "F31", [2, 4]),
 it("M17", "monitoria", "Monitoria B p. 3 (Q3-Q4)", "B3", "T3", "Completar: transaldolase transfere 3 carbonos (S7P + G3P → E4P + F6P); transcetolase transfere 2",
    "as duas enzimas da fase não oxidativa se distinguem pelo tamanho do bloco transferido", "F31", [3]),
 it("M18", "monitoria", "Monitoria B p. 3 e 5 (Q5)", "B7", "T7", "Deficiência de G6PD: menos NADPH, hemácia vulnerável a radicais, anemia hemolítica; vantagem: resistência à malária em heterozigotas e hemizigotos",
    "o ambiente oxidante da hemácia deficiente é hostil ao Plasmodium", "F31", [3, 5]),
 it("M19", "monitoria", "Monitoria B p. 3 e 5 (Q6)", "B6", "T1", "Radicais livres surgem pelo escape de elétrons da cadeia transportadora; o NADPH reduz a glutationa oxidada para que volte a reduzir os radicais",
    "elétron que escapa reduz o O2 só parcialmente; a GSH regenerada pelo NADPH desfaz o produto", "F31", [3, 5]),
 # Monitoria C (F32)
 it("M20", "monitoria", "Monitoria C p. 1 e 3 (Q1)", "B1", "T1", "Na via das pentoses a energia da oxidação da glicose fica toda como NADPH (não NADH nem ATP); a via produz ribose-5-P e NADPH, não NADP+",
    "o aceptor é o NADP+, que sai reduzido; vias anabólicas consomem esse NADPH", "F32", [1, 3]),
 it("M21", "monitoria", "Monitoria C p. 1 e 3 (Q2)", "B5", "T1", "O destino da G6P depende de ATP/ADP e NADPH/NADP+: ATP alto inibe a PFK-1 e favorece a síntese de ácido graxo, que gasta NADPH e libera as desidrogenases da via",
    "a carga energética e o consumo de NADPH decidem juntos para onde a G6P vai", "F32", [1, 3]),
 it("M22", "monitoria", "Monitoria C p. 2 e 3 (Q3)", "B7", "T7", "A peroxidação dos fosfolipídios da membrana rompe a hemácia; a glutationa redutase precisa do NADPH para desfazer a ponte dissulfeto da GSSG",
    "GSSG → 2 GSH exige elétrons do NADPH; sem eles o peróxido não é removido", "F32", [2, 3]),
 it("M23", "monitoria", "Monitoria C p. 2 e 3 (Q4)", "B3", "T1", "Falso: dizer que a fase não oxidativa é irreversível; ela é reversível e permite canalizar açúcares entre a via e a glicólise nos dois sentidos",
    "as reações compartilham intermediários e têm ΔG próximo de zero", "F32", [2, 3]),
 it("M24", "monitoria", "Monitoria C p. 2 e 4 (Q5)", "B3", "T2", "Reciclagem: ribulose-5-P → ribose-5-P (isomerase) e xilulose-5-P (epimerase); transcetolase e transaldolase dão F6P e E4P; nova transcetolase com X5P dá F6P + G3P; 2 G3P → F6P",
    "é a sequência que faz 6 pentoses virarem 5 hexoses", "F32", [2, 4]),
 # Gabarito dos exercícios (F24)
 it("M25", "exercicio", "Gabarito exercícios p. 1 (Q1, Q5)", "B3", "T3", "Transaldolase transfere grupo aldol (3C), transcetolase grupo cetol (2C); compostos comuns à glicólise: G6P, F6P e G3P",
    "o nome da enzima diz o bloco: cetol 2C, aldol 3C", "F24", [1]),
 it("M26", "exercicio", "Gabarito exercícios p. 1 (Q2-Q4)", "B1", "T1", "O aceptor dos elétrons é o NADP+ (sai NADPH), a via não produz ATP e ocorre no citosol",
    "a via é oxidativa mas guarda a energia em poder redutor", "F24", [1]),
 it("M27", "exercicio", "Gabarito exercícios p. 1-2 (Q6)", "B1", "T4", "Fase oxidativa ativa em tecidos de síntese de lipídios, de síntese de nucleotídeos (medula óssea, epiderme, tumores) e de estresse oxidativo (hemácia)",
    "o tecido usa o produto de que precisa", "F24", [1, 2]),
 it("M28", "exercicio", "Gabarito exercícios p. 2 (Q7-Q8)", "B5", "T3", "A G6PD é regulada alostericamente pelo NADPH; a fase não oxidativa é regulada por ação de massas",
    "só a fase irreversível precisa de enzima regulada; a reversível segue as concentrações", "F24", [2]),
 it("M29", "exercicio", "Gabarito exercícios p. 2 (Q9)", "B4", "T1", "Com a G6PD inibida (asbesto) ainda se faz ribose-5-P pela fase não oxidativa a partir de F6P e G3P da glicólise; sem nicotinamida (NAD+) não, porque a glicólise para",
    "a fase não oxidativa não depende da G6PD; a glicólise depende de NAD+ na gliceraldeído-3-P desidrogenase", "F24", [2]),
 it("M30", "exercicio", "Gabarito exercícios p. 2-3 (Q10-Q12)", "B6", "T1", "O NADPH restaura a glutationa, que recebe elétrons dos radicais; radicais nascem de reações erradas na cadeia em que o elétron vai para outro composto que não a água",
    "sem GSH os radicais atacam proteínas, lipídios, açúcares e ácidos nucleicos", "F24", [2, 3]),
 # Apostila não autoral (F3)
 it("M31", "apostila", "Apostila p. 3", "B2", "T2", "Mapa da fase oxidativa com estruturas: G6P → 6-fosfoglicono-δ-lactona → 6-fosfogliconato → D-ribulose-5-P → D-ribose-5-P, com Mg2+ nas desidrogenases",
    "a lactona é um éster intramolecular que a lactonase abre; a descarboxilação tira o C1", "F3", [3]),
 it("M32", "apostila", "Apostila p. 4-5", "B1", "T4", "Os 12 exercícios de pentoses da apostila (transaldolase/transcetolase, aceptor, produtos, compartimento, comuns à glicólise, tecidos, regulação, fases, asbesto, NADPH e radicais, vantagem da deficiência, radicais na cadeia)",
    "cada pergunta tem item próprio pelo gabarito da monitoria (M25-M30)", "F3", [4, 5]),
 # Resumo de veterano P2 (F6)
 it("M33", "resumo", "Resumo P2 p. 27", "B1", "T1", "A ribose-5-P serve a tecidos de renovação rápida (medula, pele, mucosa intestinal); nos outros o produto principal é o NADPH, usado contra radicais em eritrócitos e células oculares",
    "o produto principal muda com o tecido", "F6", [27]),
 it("M34", "resumo", "Resumo P2 p. 27", "B5", "T1", "Sem NADP+ a via fica inoperante; a conversão de NADPH em NADP+ nas reduções biossintéticas estimula alostericamente a G6PD",
    "sem aceptor de elétrons a primeira reação não ocorre", "F6", [27]),
 it("M35", "resumo", "Resumo P2 p. 28", "B3", "T2", "Na fase não oxidativa, a transcetolase passa C1-C2 da xilulose-5-P à ribose-5-P (→ sedoeptulose-7-P + G3P) e a transaldolase leva 3C da S7P ao G3P (→ F6P + E4P)",
    "a ordem das trocas é a que reconstrói hexoses", "F6", [28]),
 it("M36", "resumo", "Resumo P2 p. 28", "B7", "T7", "A deficiência de G6PD é ligada ao X (homens mais afetados) e dá resistência à malária a heterozigotas e hemizigotos",
    "o gene da G6PD está no cromossomo X", "F6", [28]),
 # Provas (F8, F9)
 it("M37", "prova", "P2 bioquímica 2023 p. 2", "B5", "T1", "Gabarito 'somente I': o aumento de NADPH aumenta a G6P disponível para a glicólise porque inibe a G6PD",
    "o NADPH ocupa o sítio do NADP+ na G6PD, então a G6P que não entra na via fica para a glicólise", "F8", [2]),
 it("M38", "prova", "P2 bioquímica 2023 p. 5", "B4", "T4", "Fases por situação: jejum prolongado nenhuma; NADPH = ribose oxidativa; ATP para lipídio as duas; muito NADPH as duas; nucleotídeo para DNA não oxidativa",
    "no jejum a glicose vai para o cérebro e não há lipogênese; nas outras, cada demanda liga a combinação de fases que a satisfaz", "F8", [5]),
 it("M39", "prova", "P2 composta p. 6", "B7", "T7", "A deficiência de G6PD causa anemia pelo desbalanço redox (falta de NADPH) que mata hemácias, não por bloqueio da glicólise ou do heme",
    "G6P (substrato) não é G6PD (enzima); a falha é na via das pentoses", "F9", [6]),
 it("M40", "prova", "P2 composta p. 7", "B5", "T1", "NADPH formado mais rápido que consumido aumenta a G6P para a glicólise porque inibe a G6PD (alternativa I)",
    "as outras alternativas (G6Pase, hexoquinase, TAG) não têm relação com o NADPH", "F9", [7]),
 # Liao (F20)
 it("M41", "exercicio", "Liao p. 3-5", "B2", "T2", "Fase oxidativa numerada: I G6PD, II lactonase, III 6-fosfogliconato desidrogenase (CO2), IV fosfopentose isomerase; G6P + 2 NADP+ + H2O → R5P + CO2 + 2 NADPH",
    "duas desidrogenases, dois NADPH", "F20", [3, 4, 5]),
 it("M42", "exercicio", "Liao p. 6-7", "B3", "T1", "Com epimerases, isomerases, transcetolase (2C, TPP) e transaldolase (3C) a fase não oxidativa sintetiza qualquer açúcar; 6 R5P regeneram 5 G6P",
    "trocando blocos de 2 e 3 carbonos, o esqueleto pode ser montado do tamanho necessário", "F20", [6, 7]),
 it("M43", "exercicio", "Liao p. 8", "B5", "T1", "A via é regulada no passo de compromisso (G6PD) por NADPH; a fase não oxidativa por ação de massas; F6P, G3P e G6P ligam a via à glicólise",
    "o primeiro passo irreversível é o que se controla", "F20", [8]),
 it("M44", "exercicio", "Liao p. 9", "B6", "T4", "Remoção de radicais: superóxido dismutase (O2•− → H2O2), glutationa peroxidase (H2O2 → H2O com 2 GSH → GSSG), glutationa redutase (GSSG → GSH com NADPH); fontes: NADPH oxidase, citocromo P450, Fenton",
    "cada enzima passa os elétrons um degrau adiante, até a água", "F20", [9]),
 # Lehninger 14.5 (F33)
 it("M45", "livro", "Lehninger 14.5 p. 575 (PDF 605)", "B1", "T4", "Células em divisão rápida (medula, pele, mucosa intestinal, tumores) usam a ribose-5-P; fígado, adiposo, mamária lactante, adrenais e gônadas usam o NADPH; eritrócito, córnea e cristalino usam o NADPH contra radicais",
    "a via é a mesma; o produto aproveitado depende do tecido", "F33", [605]),
 it("M46", "livro", "Lehninger Quadro 14-4 p. 576 (PDF 606)", "B7", "T7", "Na deficiência de G6PD a maioria é assintomática; só oxidante (fava/divicina, primaquina, sulfa) faz lise; o parasita da malária morre num estresse oxidativo tolerável ao hospedeiro",
    "a doença é a soma do defeito genético com um oxidante externo", "F33", [606]),
 it("M47", "livro", "Lehninger Quadro 14-4 p. 576 (PDF 606)", "B6", "T1", "O H2O2 também é degradado a H2O e O2 pela catalase",
    "catalase e glutationa peroxidase são as duas saídas do peróxido", "F33", [606]),
 it("M48", "livro", "Lehninger 14.5 p. 577-578 (PDF 607-608)", "B3", "T2", "Transcetolase passa C1-C2 da xilulose-5-P à ribose-5-P (sedoeptulose-7-P + G3P); transaldolase (como a aldolase) passa 3C da S7P ao G3P (F6P + eritrose-4-P); transcetolase de novo: E4P + X5P → F6P + G3P",
    "a sequência fecha 6 pentoses em 5 hexoses", "F33", [607, 608]),
 it("M49", "livro", "Lehninger 14.5 p. 577 (PDF 607)", "B3", "T1", "A transcetolase usa TPP para estabilizar o carbânion de 2 carbonos; a transaldolase usa uma Lys em base de Schiff",
    "duas químicas diferentes para estabilizar o fragmento transferido", "F33", [607]),
 it("M50", "livro", "Lehninger 14.5 p. 579 (PDF 609)", "B2", "T1", "A 1ª e a 3ª reações da fase oxidativa têm grande ΔG negativo e são irreversíveis; as não oxidativas são reversíveis e também convertem hexoses em pentoses",
    "a irreversibilidade fixa a direção da fase oxidativa e o ponto de controle", "F33", [609]),
 it("M51", "livro", "Lehninger 14.5 p. 580 (PDF 610)", "B5", "T1", "Sem NADP+ a G6PD não age; quando a célula gasta NADPH em reduções, o NADP+ sobe e estimula alostericamente a G6PD, desviando G6P para a via",
    "a disponibilidade do aceptor é o sinal de demanda", "F33", [610]),
 # Banco
 it("Q0266", "prova", "q-0266", "B7", "T7", "Deficiência de G6PD vira anemia por desbalanço redox: sem redução de NADP+ a GSH não é refeita e a hemácia morre (D)",
    "G6PD não é enzima da glicólise; sem NADPH a glutationa não neutraliza ERO"),
 it("Q0267", "prova", "q-0267", "B5", "T1", "NADPH alto: efeito ligado ao fluxo da G6P (inibição da G6PD) e à lipogênese, que usa NADPH como redutor",
    "o NADPH é o cofator da síntese de ácido graxo; quando sobra, a G6PD é freada"),
 it("Q0268", "prova", "q-0268", "B4", "T4", "Fases por situação: jejum nenhuma; NADPH = ribose oxidativa; ATP para lipídio as duas; muito NADPH as duas; nucleotídeo não oxidativa",
    "cada demanda liga a combinação de fases que a satisfaz"),
 it("Q0291", "prova", "q-0291", "B4", "T1", "Só ribose-5-P: pelo ramo não oxidativo a partir de F6P + G3P da glicólise, no citosol, sem fazer NADPH; nenhum ATP é sintetizado (só 1 gasto na hexoquinase)",
    "o ramo não oxidativo é reversível e não gera NADPH desnecessário"),
 it("M52", "monitoria", "Monitoria B p. 2 (Q2d)", "B1", "T1", "Oxaloacetato gera NADPH na via das pentoses só depois de virar glicose",
    "", "F31", [2], fora="outra aula: gliconeogênese (UC01 Bioquímica 16); a ideia já está em M16"),
]
d["itens"] = L + M
d["laminas_sem_conteudo"] = {
 "1": "capa", "2": "capa do bloco de radicais (figura ilustrativa)", "14": "título 'Analisando a via' com o mapa geral repetido das lâminas 13 e 15",
 "19": "repete a lâmina 10", "25": "repete a lâmina 2", "32": "repete a lâmina 12", "34": "repete a lâmina 15", "35": "repete a lâmina 16",
 "54": "repete a lâmina 24", "55": "link para animação externa", "56": "links de vídeos do e-aulas"}
sem = {}
sem["F17"] = {str(p): f"mesmo PDF do slide pessoal (F2): repete a lâmina {p}" for p in range(1, 57)}
sem["F1"] = {str(p): "material NEBLI antigo (Etapas 1 a 3): confirma, não origina (MEMORY §3)" for p in range(1, 31)}
d["paginas_sem_conteudo"] = sem
d["trechos"] = {"F3": "3-5", "F6": "27-28", "F8": "2,5", "F9": "6-7", "F20": "3-9", "F24": "1-3", "F30": "1-10", "F31": "1-5", "F32": "1-4", "F33": "605-610"}
# páginas do trecho sem item próprio
sem["F8"] = {}
sem["F20"] = {"4": "título 'A via das pentoses fosfato' com figura do fluxo; conteúdo em M41"}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(d["itens"]), "itens")
