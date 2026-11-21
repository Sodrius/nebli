# Lista (versão 2) da UC19 07 Extra — principais fármacos: mecanismos de ação (20/11/2026).
# Sem lâminas próprias: cada fármaco entra porque a UC19 o cita (resumo e orientadoras de farmacodinâmica, slides de
# farmacocinética, De Nucci cap. 1, história dos fármacos, apostila, banco de questões) e é agrupado pelo alvo.
import json, pathlib
H = pathlib.Path(__file__).parent
BLOCOS = [
 {"id": "B1", "titulo": "Receptores: agonistas plenos, parciais, inversos e tendenciosos; antagonistas", "laminas": "", "papel": "principio"},
 {"id": "B2", "titulo": "Canais iônicos: bloqueadores de Na⁺ e de Ca²⁺", "laminas": "", "papel": "principio"},
 {"id": "B3", "titulo": "Enzimas: inibição reversível e irreversível; pró-fármacos; indução e inibição do CYP", "laminas": "", "papel": "principio"},
 {"id": "B4", "titulo": "Transportadores e bombas", "laminas": "", "papel": "principio"},
 {"id": "B5", "titulo": "Síntese de componentes: antimicrobianos, antineoplásicos e imunossupressor", "laminas": "", "papel": "principio"},
 {"id": "B6", "titulo": "Mecanismos físico-químicos e plasmáticos: osmótico, neutralização, quelação, antitrombina", "laminas": "", "papel": "principio"},
]
def I(id, fonte, ref, bloco, tipo, saber, porque="", fora="", arquivo=None, paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": fora, "porque": porque}
    if arquivo: d["arquivo"] = arquivo
    if paginas: d["paginas"] = paginas
    return d
R = "resumo"
L = [
 # B1 Receptores
 I("D01", "lamina", "50", "B1", "T1", "Morfina é agonista pleno do receptor μ-opioide; buprenorfina é agonista parcial (efeito submáximo, mais margem de segurança) e, em dependente de morfina, age como antagonista e precipita abstinência.",
   "O agonista parcial ocupa o receptor sem ativá-lo ao máximo, então desloca o pleno e a resposta cai."),
 I("D02", "lamina", "52", "B1", "T1", "Oliceridina é agonista tendencioso do μ-opioide: ativa a via da proteína G e recruta pouca β-arrestina, aumentando a margem de segurança.",
   "A β-arrestina medeia parte dos efeitos adversos; ligante que estabiliza só a conformação da via G separa analgesia de efeito adverso."),
 I("D03", "lamina", "46", "B1", "T1", "Loratadina e anti-histamínicos H1 são agonistas inversos: estabilizam o estado inativo do receptor H1, que tem atividade constitutiva, e reduzem a sinalização abaixo do basal.",
   "Num receptor que sinaliza sem ligante, só o agonista inverso baixa a atividade abaixo do repouso."),
 I("D04", "lamina", "56", "B1", "T3", "Propranolol é antagonista competitivo não seletivo dos receptores β (desenvolvido por James Black); isoproterenol é agonista β seletivo.",
   "Antagonista competitivo desloca a curva do agonista à direita sem mudar o efeito máximo."),
 I("D05", "lamina", "54", "B1", "T1", "Atropina é antagonista competitivo (reversível) dos receptores muscarínicos; anti-histamínicos também são antagonistas reversíveis.",
   "Por ser reversível, concentração alta de agonista supera o bloqueio."),
 I("D06", "prova", "Banco UC19 p. 28 q5", "B1", "T1", "Ranitidina é antagonista do receptor H2 da célula parietal: reduz a secreção ácida basal e eleva o pH gástrico.",
   "Sem o estímulo da histamina, a célula parietal ativa menos a bomba de prótons.", arquivo="F13", paginas=[28]),
 I("D07", "lamina", "67", "B1", "T1", "Benzodiazepínicos são moduladores alostéricos positivos do receptor GABA-A (sítio próprio, aumentam a frequência de abertura do canal de Cl⁻); fenobarbital também age no GABA-A.",
   "Modulador alostérico não abre o canal sozinho: amplifica o efeito do GABA presente."),
 I("D08", R, "História dos fármacos p. 8", "B1", "T1", "Curare (tubocurarina) é antagonista competitivo do receptor nicotínico da placa motora; serviu de modelo para antagonistas seletivos.",
   "Sem a acetilcolina no receptor nicotínico, a fibra muscular não despolariza: paralisia flácida.", arquivo="F17", paginas=[8]),
 I("D09", "apostila", "Clearance II p. 29", "B1", "T5", "Losartana bloqueia o receptor AT1 da angiotensina II; propranolol e enalapril são os outros anti-hipertensivos citados.", arquivo="F26", paginas=[29]),
 # B2 Canais
 I("D10", "lamina", "67", "B2", "T1", "Lidocaína e fenitoína bloqueiam canais de Na⁺ dependentes de voltagem, reduzindo a propagação do potencial de ação.",
   "Sem a corrente de Na⁺, a despolarização não atinge o limiar e o impulso não se propaga."),
 I("D11", "apostila", "Clearance II p. 20", "B2", "T5", "Verapamil bloqueia canais de Ca²⁺ tipo L (e inibe CYP3A4 e glicoproteína P).", arquivo="F26", paginas=[20]),
 # B3 Enzimas
 I("D12", "lamina", "54", "B3", "T3", "Antagonismo/inibição irreversível: aspirina acetila a COX, omeprazol inativa a bomba de prótons e os iMAO inativam a monoamina oxidase; o efeito dura até a síntese de nova enzima.",
   "Sem dissociação, aumentar o substrato não desfaz o bloqueio e o efeito sobrevive à saída do fármaco do plasma."),
 I("D13", "prova", "Banco UC19 p. 26", "B3", "T3", "Ibuprofeno inibe a COX de forma reversível, ao contrário da aspirina; paracetamol tem índice terapêutico alto.",
   "Reversível: o efeito acompanha a concentração do fármaco.", arquivo="F13", paginas=[26]),
 I("D14", "lamina", "59", "B3", "T1", "Varfarina inibe a vitamina K epóxido redutase (VKORC1) e reduz os fatores dependentes de vitamina K; fenobarbital e rifampicina induzem o CYP2C9 e reduzem seu efeito.",
   "O indutor aumenta a síntese da enzima que inativa a varfarina: menos fármaco ativo, menos anticoagulação."),
 I("D15", "lamina", "30", "B3", "T2", "Nitroglicerina libera NO, que ativa a guanilato ciclase e eleva GMPc (vasodilatação); sildenafil inibe a fosfodiesterase 5 e prolonga o GMPc.",
   "Os dois aumentam GMPc por lados opostos da via: um produz mais, o outro degrada menos."),
 I("D16", "apostila", "Clearance II p. 29", "B3", "T1", "Enalapril é pró-fármaco esterificado convertido em enalaprilato, inibidor da enzima conversora de angiotensina (ECA); captopril é ativo.",
   "O éster aumenta a absorção oral; o fígado libera a forma ativa.", arquivo="F26", paginas=[29]),
 I("D17", "apostila", "Clearance II p. 17", "B3", "T1", "Clopidogrel é pró-fármaco ativado pelo CYP2C19 que bloqueia irreversivelmente o receptor plaquetário P2Y12; omeprazol, inibidor do CYP2C19, reduz seu efeito.",
   "Sem a ativação hepática não há metabólito ativo para bloquear a plaqueta.", arquivo="F26", paginas=[17]),
 I("D18", "apostila", "Clearance II p. 20", "B3", "T1", "Cetoconazol inibe o CYP3A4 (e a síntese de ergosterol do fungo); com terfenadina causa QT longo e torsades.",
   "Sem o CYP3A4, a terfenadina não é metabolizada e acumula até bloquear canais de K⁺ cardíacos.", arquivo="F26", paginas=[20]),
 I("D19", "prova", "Banco UC19 p. 48 q12", "B3", "T1", "Rifampicina induz o CYP (e inibe a RNA polimerase bacteriana); com varfarina aumenta seu metabolismo e reduz o efeito.",
   "Indução aumenta a síntese da enzima em dias, acelerando a depuração do substrato.", arquivo="F13", paginas=[48]),
 I("D20", "prova", "Banco UC19 p. 49-50", "B3", "T5", "Teofilina (e cafeína) inibem fosfodiesterases e bloqueiam receptores de adenosina; teofilina tem índice terapêutico estreito.", arquivo="F13", paginas=[49]),
 # B4 Transportadores
 I("D21", "lamina", "60", "B4", "T1", "Digoxina inibe a Na⁺/K⁺-ATPase do miócito, eleva o Na⁺ e, pelo trocador Na⁺/Ca²⁺, o Ca²⁺ intracelular; índice terapêutico estreito, como varfarina e lítio.",
   "Menos gradiente de Na⁺ tira menos Ca²⁺ da célula, e mais Ca²⁺ aumenta a contração."),
 I("D22", "apostila", "Apostila p. 12", "B4", "T1", "Fluoxetina inibe o transportador de serotonina (SERT); é o exemplo de princípio ativo de genérico na apostila.",
   "Sem recaptação, a serotonina fica mais tempo na fenda.", arquivo="F12", paginas=[12]),
 I("D23", "resumo", "História dos fármacos p. 10", "B4", "T1", "Cocaína bloqueia a recaptação de noradrenalina e dopamina (NET e DAT); furosemida bloqueia o cotransportador Na⁺/K⁺/2Cl⁻ da alça de Henle.",
   "Bloquear o transportador mantém a molécula do lado onde ela age (fenda ou lúmen).", arquivo="F17", paginas=[10]),
 I("D24", "apostila", "Apostila p. 19 q7", "B4", "T1", "Loperamida é opioide substrato da glicoproteína P, que a bombeia para fora do SNC; um inibidor da P-gp deixa-a entrar e deprimir o SNC.",
   "A P-gp da barreira hematoencefálica é o que mantém a loperamida só no intestino.", arquivo="F12", paginas=[19]),
 # B5 Síntese
 I("D25", "resumo", "História dos fármacos p. 5-6", "B5", "T1", "Penicilina (e amoxicilina) inibe as transpeptidases (PBPs) da parede bacteriana; β-lactamase a inativa e clavulanato inibe a β-lactamase.",
   "Sem ligação cruzada do peptidoglicano, a bactéria em crescimento sofre lise osmótica.", arquivo="F17", paginas=[5]),
 I("D26", "prova", "Banco UC19 p. 27 e p. 79", "B5", "T3", "Vancomicina liga D-Ala-D-Ala e impede a síntese da parede; tetraciclina liga a subunidade 30S e é quelada por cátions divalentes (leite, antiácidos).",
   "Alvos exclusivos da bactéria dão a seletividade; a quelação reduz a absorção oral.", arquivo="F13", paginas=[27]),
 I("D27", "lamina", "27", "B5", "T3", "Cisplatina forma ligações cruzadas no DNA (nefrotoxicidade); doxorrubicina causa cardiotoxicidade; metotrexato inibe a di-hidrofolato redutase.",
   "Alvos de células que se dividem lesam também tecidos normais: o efeito adverso vem do mesmo mecanismo."),
 I("D28", R, "De Nucci cap. 1 p. 8", "B5", "T5", "Ciclosporina inibe a calcineurina (imunossupressor) e é substrato de glicoproteína P e CYP3A4.", arquivo="F22", paginas=[8]),
 I("D31", "lamina", "36", "B3", "T1", "Zanamivir, primeiro inibidor da neuraminidase do vírus da gripe, foi desenhado por química racional a partir da estrutura do alvo.",
   "Sem a neuraminidase, o vírus não se solta da célula infectada e não se espalha."),
 I("D32", "lamina", "57", "B6", "T1", "Antagonismo químico: dimercaprol quela metais e infliximabe (anticorpo monoclonal quimérico) liga e neutraliza o TNF-α antes do receptor.",
   "O antagonista químico se liga ao próprio agonista ou tóxico, não ao receptor."),
 I("D33", "lamina", "60", "B4", "T3", "Índice terapêutico baixo: digoxina, varfarina e lítio; alto: paracetamol e ácido acetilsalicílico.",
   "Com IT baixo, pequena variação de concentração já passa da faixa terapêutica para a tóxica."),
 I("D34", "lamina", "65", "B6", "T1", "Resinas para hipercalemia: poliestireno sulfonato de sódio troca Na⁺ por K⁺ no cólon; patiromer troca Ca²⁺ por K⁺; o K⁺ ligado sai nas fezes.",
   "Agem por troca iônica no lúmen, sem alvo celular: retiram K⁺ do corpo pelo intestino."),
 I("D35", "lamina", "66", "B4", "T3", "Transportadores: tricíclicos e cocaína inibem o transportador de noradrenalina; anfetamina e metildopa são falsos substratos; probenecida inibe o carregador de ácidos fracos do túbulo renal.",
   "Inibidor bloqueia o transporte; falso substrato é transportado no lugar da molécula natural."),
 I("D36", "lamina", "67", "B2", "T4", "Canais: anestésicos locais e tetrodotoxina bloqueiam Na⁺ de voltagem; amilorida bloqueia o Na⁺ do túbulo renal; gabapentina e di-hidropiridinas agem nos canais de Ca²⁺; sulfonilureias fecham o canal de K⁺ sensível a ATP.",
   "Cada canal controla um potencial ou uma secreção; bloquear ou fechar muda a excitabilidade ou libera insulina."),
 I("D37", "lamina", "59", "B3", "T1", "Antagonismo farmacocinético: fenitoína, carbamazepina e fenobarbital induzem o CYP e reduzem a varfarina; o vasoconstritor no anestésico local reduz a absorção e prolonga o efeito local.",
   "Muda a concentração do outro fármaco no local de ação, sem disputar o receptor."),
 # B6 Físico-químicos
 I("D29", "lamina", "32", "B6", "T4", "Mecanismos sem receptor: manitol retém água no túbulo por osmose; antiácido neutraliza o ácido gástrico; dimercaprol quela metais.",
   "Agem pela propriedade química ou física da molécula, não por ligação a uma proteína-alvo."),
 I("D30", "apostila", "Apostila p. 11", "B6", "T1", "Heparina ativa a antitrombina, que inativa trombina e fator Xa; é dada por via parenteral porque é destruída no trato GI.",
   "A heparina acelera uma inibição natural: só funciona com a antitrombina presente.", arquivo="F12", paginas=[11]),
]
L += [
 I("R1", "livro", "Rang cap. 24, heparina", "B6", "T1", "Rang: a heparina liga a antitrombina III por uma sequência pentassacarídica, muda sua conformação e aumenta a afinidade por serina-proteases; a trombina é mais sensível que o fator Xa; ação imediata, monitorada pelo TTPA.",
   "A antitrombina já é o inibidor natural; a heparina só acelera a ligação dela às proteases."),
 I("R2", "livro", "Rang cap. 24, varfarina (Fig. 24.5)", "B3", "T1", "Rang: a varfarina inibe a vitamina K epóxido redutase (VKORC1), sem vitamina K reduzida não há γ-carboxilação dos fatores II, VII, IX e X; efeito máximo só após ~2 dias, metabolismo pelo CYP2C9, monitorada pelo INR.",
   "Os fatores já carboxilados continuam circulando até serem consumidos, por isso o efeito demora dias."),
 I("R3", "livro", "Rang cap. 24, aspirina", "B3", "T1", "Rang: a aspirina acetila irreversivelmente uma serina do sítio ativo da COX-1 plaquetária; a plaqueta não sintetiza proteína, então o TXA2 só volta com plaquetas novas, em 7 a 10 dias.",
   "Inibição covalente numa célula sem núcleo dura a vida da célula."),
 I("R4", "livro", "Rang cap. 3, fosfodiesterases", "B3", "T1", "Rang: as PDEs hidrolisam AMPc e GMPc; metilxantinas (teofilina, cafeína) inibem várias PDEs; a sildenafila é seletiva para a PDE5 (GMPc) e reforça os efeitos vasodilatadores do NO.",
   "Inibir a enzima que degrada o segundo mensageiro prolonga o sinal que já existe."),
]
Q = "F19"
QS = [(13, [11], "B2", "Bloqueio de canal de Na⁺: alvo direto é canal iônico."), (15, [11], "B3", "Nitroglicerina → NO → guanilato ciclase → GMPc."),
      (16, [11], "B3", "Sildenafil inibe PDE5 e prolonga o GMPc."), (17, [11], "B6", "Manitol retém água no túbulo por osmose."),
      (18, [11], "B6", "Antiácido neutraliza o ácido gástrico."), (19, [11], "B6", "Quelante forma complexo com o metal e facilita sua eliminação."),
      (20, [11], "B5", "Doxorrubicina cardiotóxica, cisplatina nefrotóxica."), (35, [34], "B5", "Clavulanato inibe a β-lactamase e protege a amoxicilina."),
      (36, [34], "B1", "Propranolol é antagonista competitivo β."), (37, [34], "B1", "Buprenorfina, agonista parcial, pode agir como antagonista diante do pleno."),
      (39, [34], "B3", "Fenobarbital induz enzimas e reduz o efeito da varfarina.")]
for n, pg, b, s in QS:
    L.append(I(f"Q-fd{n}", "prova", f"[Orientadoras-FD] q{n}", b, "T1", "Orientadora FD %d: %s" % (n, s), "O card do mecanismo responde a questão pela relação alvo → efeito."))
d = {"versao": 2, "revisao_feedback": 1,
 "o_que_a_aula_ensina": "O mecanismo de ação dos fármacos que a UC19 usa como exemplo, agrupados por alvo (receptor, canal, enzima, transportador, síntese, físico-químico): o que cada um faz no alvo e a consequência que as aulas exploram (agonismo parcial, inibição irreversível, pró-fármaco, indução/inibição do CYP, índice terapêutico estreito).",
 "onde_se_encaixa": "Extra da UC19 (PLANO-FARMACO): reúne num só destino os mecanismos específicos citados nas aulas 01-06; os cards dessas aulas que já cobram o mecanismo entram aqui por associação.",
 "o_que_lembrar": "Agonista pleno × parcial × inverso × tendencioso com um fármaco de cada; antagonista competitivo × irreversível (aspirina, omeprazol, iMAO); NO/GMPc e PDE5; pró-fármacos (enalapril, clopidogrel); indutores e inibidores do CYP; alvo dos antimicrobianos; mecanismos sem receptor.",
 "clinica_e_tema": True, "motivo_clinica": "o extra é de fármacos: nome, alvo e consequência são o assunto; indicação só quando explica o mecanismo",
 "blocos": BLOCOS, "itens": L, "laminas_sem_conteudo": {str(n): "slide da aula 01 sem fármaco do extra (conceitos de alvo, curva dose-resposta, agonismo ou história); os fármacos estão nos itens por alvo" for n in range(1, 70) if n not in [19, 27, 28, 29, 30, 32, 33, 36, 46, 50, 51, 52, 54, 56, 57, 59, 60, 65, 66, 67, 68, 69]} | {"68": "tabela de anestésicos locais em OCR ilegível: bloqueio de Na⁺ no item D10", "19": "clavulanato inibe a β-lactamase: conteúdo no item D25 e na orientadora 35", "28": "efeitos adversos de cisplatina e doxorrubicina: conteúdo no item D27", "29": "história da nitroglicerina: conteúdo no item D15", "33": "antiácido neutraliza: conteúdo no item D29", "51": "agonista tendencioso: conteúdo no item D02", "69": "lidocaína bloqueia canais de Na⁺: conteúdo no item D10"}, "paginas_sem_conteudo": {"F26": {str(n): "lâmina de clearance (aula 03), sem mecanismo de fármaco citado" for n in range(1, 47) if n not in (17, 20, 29)}},
 "trechos": {"F17": "5, 8, 10", "F26": "17, 20, 29", "F13": "26, 27, 28, 48, 49", "F12": "11, 12, 19", "F22": "8"},
}
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(L), "itens")
