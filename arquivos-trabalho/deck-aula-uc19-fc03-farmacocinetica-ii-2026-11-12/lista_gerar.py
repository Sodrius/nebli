"""Gera lista.json da UC19 03 Farmacocinética II (v20): Tipos de medicamentos (L1-61) + Administração por via oral (L62-107).
Regra F-20261112-CLAUDE-08: no deck só o que faz sentido com o que a aula deu; tudo o que a aula deu tem card."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent

BLOCOS = [
 ("B-tipos", 9, 20, "principio", "Tipos de medicamento no Brasil: referência (inovador, patente, marca), similar (mesma dose, forma pode mudar, marca), genérico (mesma dose e forma, nome do princípio ativo)", None),
 ("B-equiv", 21, 24, "principio", "Equivalência farmacêutica in vitro (teor, características físicas, dissolução); quando a dissolução prediz a biodisponibilidade e quando a permeabilidade manda", None),
 ("B-bioeq", 25, 41, "principio", "Bioequivalência: biodisponibilidade comparada em humanos, estudo aberto, cruzado, 2 fases, aleatorizado; ASC (extensão) e Cmax (pico); IC 90% das razões entre 0,80 e 1,25", None),
 ("B-custo", 42, 42, "principio", "Por que genéricos: mesma eficácia comprovada por bioequivalência a custo muito menor", None),
 ("B-subst", 47, 61, "exemplo", "Substituição por genérico na prática: lamotrigina (EQUIGEN), antiepilépticos, opinião dos pacientes, efeito nocebo, 12 anos de dados do FDA", "B-bioeq"),
 ("B-curvas", 63, 66, "principio", "Curva de concentração após dose oral: sobe (absorção), pico, cai; formas diferentes por fármaco; ASC", None),
 ("B-F", 67, 70, "principio", "Biodisponibilidade: absoluta F = ASC VO/ASC EV (corrigida pela dose), relativa = ASC teste/ASC referência", None),
 ("B-primeira", 71, 77, "principio", "Perdas antes da circulação sistêmica: luz intestinal, parede intestinal e fígado (F = FL·FP·FF); via que drena fora do sistema porta escapa da primeira passagem", None),
 ("B-alimento", 78, 91, "principio", "Alimento muda a absorção: velocidade (Cmax, tmax) × extensão (ASC); quelação; aumento ou redução da biodisponibilidade; toranja", None),
 ("B-nano", 92, 100, "principio", "Dissolução depende da área de superfície: nanopartícula dissolve e absorve mais rápido e mais quando a absorção é limitada pela dissolução", None),
 ("B-perm", 101, 104, "principio", "Permeabilidade: peso molecular, lipofilicidade, carga e espessura da membrana; pH do meio, pKa e forma não ionizada; área de absorção", None),
 ("B-alimento2", 105, 105, "exemplo", "Alimento aumentando a biodisponibilidade de fármacos lipofílicos (isotretinoína, acitretina)", "B-alimento"),
 ("B-entero", 106, 107, "principio", "Ciclo êntero-hepático: fármaco/metabólito vai à bile, volta ao intestino e é reabsorvido (segundo pico do micofenolato)", None),
]
SEM = {
 "1": "capa e contato do professor (Tipos de medicamentos)",
 "2": "contexto econômico: gasto com medicamentos nos EUA (números de mercado, sem conceito farmacológico)",
 "3": "contexto econômico: gasto em saúde nos EUA",
 "4": "contexto econômico: economia com genéricos nos EUA (o conceito 'genérico reduz custo' está em L42)",
 "5": "contexto econômico: preço do Ozempic por país",
 "6": "contexto econômico: custo de produção × preço do Ozempic",
 "7": "contexto econômico: custo de produção × preço do sofosbuvir",
 "8": "contexto econômico: custo de produção do Ozempic",
 "10": "desenvolvimento de medicamento e fases clínicas 0-IV: conteúdo da aula 05 (Desenvolvimento de medicamentos e ensaios clínicos), aqui só citado",
 "15": "cartum do genérico (sem conteúdo)",
 "30": "recorte de jornal (1993): Unicamp paga voluntários de estudos (história do laboratório do professor)",
 "31": "recorte de jornal: assembleia apura o caso (história)",
 "32": "recorte de jornal: idem L31",
 "33": "recorte de jornal: sindicância do CRM (história)",
 "34": "recorte de jornal: médicos defendem pagamento a voluntários (história)",
 "43": "contexto econômico: vendas de genéricos no Brasil em 2025",
 "44": "contexto econômico: economia com genéricos no Brasil",
 "45": "regulação de mercado: desconto das marcas de atenolol após o genérico (números)",
 "46": "regulação de mercado: desconto das marcas de enalapril após o genérico (números)",
 "62": "capa e contato do professor (Vias de administração)",
 "75": "imagem de transição (pescoço e veias) do caso do infarto, lida junto de L72-77",
 "76": "esquema venoso de transição, lido junto de L72-77",
}
S = {}
def put(a, b, saber, tipo):
    for n in range(a, b + 1): S[n] = (saber, tipo)
put(9, 9, "No Brasil há três tipos de medicamento: referência, similar e genérico", "T4")
put(11, 11, "Elementos de um medicamento: princípio ativo (fluoxetina), forma farmacêutica (cápsula), apresentação e classe terapêutica (Prozac)", "T5")
put(12, 12, "Referência: do laboratório inovador, com monopólio por tempo determinado (patente), vendido com marca (Prozac)", "T5")
put(13, 14, "Similar: mesmo fármaco na mesma dose, mas não necessariamente na mesma forma farmacêutica; tem marca (Psiquial); equivalência avaliada", "T3")
put(16, 17, "Genérico: mesmo fármaco, mesma dose e mesma forma farmacêutica do referência, sem marca, vendido pelo nome do princípio ativo", "T3")
put(18, 18, "Fluoxetina: Prozac referência, Psiquial similar, fluoxetina genérico", "T4")
put(19, 20, "Durante a patente (Helleva, lodenafila) não existem similar nem genérico", "T1")
put(21, 21, "Genérico tem a mesma eficácia porque passou por equivalência farmacêutica e/ou bioequivalência", "T1")
put(22, 22, "Equivalência farmacêutica = testes in vitro: teor de princípio ativo, características físicas e perfil de dissolução", "T4")
put(23, 23, "Quando a biodisponibilidade é controlada pela dissolução (glibenclamida), diferença de dissolução in vitro aparece in vivo", "T3")
put(24, 24, "Quando a permeabilidade limita a absorção (ranitidina), diferença de dissolução in vitro não muda a biodisponibilidade", "T3")
put(25, 25, "Bioequivalência = testes em humanos que comparam a biodisponibilidade de 2 ou mais formulações", "T5")
put(26, 26, "Premissa: bioequivalentes têm a mesma eficácia terapêutica e por isso são intercambiáveis", "T1")
put(27, 27, "Na bioequivalência o mesmo voluntário toma a referência numa ocasião e o teste em outra (cada um é seu controle)", "T1")
put(28, 28, "Bioequivalência se determina por concentração no fluido biológico, excreção urinária ou efeito farmacológico agudo", "T4")
put(29, 29, "Em 99,9% dos casos mede-se a concentração plasmática em voluntários sadios, estudo aberto, cruzado de 2 fases e aleatorizado", "T5")
put(35, 35, "Parâmetros da bioequivalência: ASC = extensão da absorção; Cmax = pico (velocidade) da absorção", "T3")
put(36, 36, "Na curva oral a ASC (0-12 h) é a exposição total ao fármaco", "T6")
put(37, 37, "Na curva oral, Cmax é a maior concentração e tmax o tempo em que ela ocorre", "T6")
put(38, 38, "A estatística usa as razões teste/referência de ASC e Cmax log-transformadas", "T5")
put(39, 39, "O IC 90% da razão teste/referência deve ficar entre 0,80 e 1,25 (80-125%)", "T5")
put(40, 41, "Sertralina Tolrest × Zoloft: curvas sobrepostas, IC 90% de ASC 89,3-100,3 e Cmax 91,7-108,8 dentro de 80-125%: bioequivalentes", "T6")
put(42, 42, "Genéricos existem para reduzir custos, mantendo a eficácia", "T1")
put(47, 50, "EQUIGEN: troca entre genéricos de lamotrigina bioequivalentes (IC 90% dentro de 80-125%) sem mudança de crises ou efeitos adversos", "T1")
put(51, 53, "Revisões não mostram perda de controle de crises com genéricos de antiepilépticos; a desconfiança vem de pacientes e médicos", "T1")
put(54, 56, "Pacientes desconfiam de genérico barato e da mudança de forma do comprimido (fatores de ceticismo)", "T5")
put(57, 57, "Efeito nocebo na troca por genérico é mais provável se o preço baixo é o argumento, a informação é errada ou a aparência muda", "T1")
put(58, 59, "FDA, 12 anos e 2070 estudos: genérico e inovador diferem em média 4,35% no Cmax e 3,56% na ASC", "T5")
put(60, 61, "Queixas após a troca por genérico podem ser efeito nocebo (sintomas por expectativa negativa, sem diferença farmacológica)", "T1")
put(63, 65, "Após dose oral a concentração sobe (absorção), atinge o pico e cai (eliminação); o formato varia por fármaco (amoxicilina, venlafaxina, anlodipino)", "T6")
put(66, 66, "A área sob a curva (ASC) mede a quantidade de fármaco que chegou à circulação", "T6")
put(67, 67, "Biodisponibilidade absoluta F = ASC VO/ASC EV na mesma dose", "T1")
put(68, 68, "Com doses diferentes, F = (ASC VO × dose EV)/(ASC EV × dose VO): corrige a ASC pela dose", "T1")
put(69, 69, "Biodisponibilidade relativa Frel = ASC VO teste/ASC VO referência", "T1")
put(70, 70, "Biodisponibilidade = fração do fármaco inalterado que atinge a circulação sistêmica; absoluta compara com EV, relativa compara duas outras", "T5")
put(71, 71, "O fármaco oral pode se perder nas fezes, ser metabolizado na parede intestinal e no fígado (veia porta) antes do local de medida", "T2")
put(72, 74, "Caso do infarto: o nitrato posto sob a língua é absorvido para veias que drenam à cava superior, sem passar pelo fígado (escapa da primeira passagem)", "T1")
put(77, 77, "Biodisponibilidade total F = FL × FP × FF (luz intestinal, parede intestinal, fígado)", "T1")
put(78, 80, "Refeição reduz o Cmax e atrasa o tmax do paracetamol sem mudar a ASC: muda a velocidade, não a extensão", "T6")
put(81, 83, "Café da manhã gorduroso (inglês) aumenta o Cmax da nifedipina de liberação imediata, sem mudar tmax nem ASC: o alimento pode acelerar ou frear a absorção", "T6")
put(84, 84, "Refeição gordurosa aumenta muito a absorção do posaconazol (suspensão)", "T6")
put(85, 85, "Tetraciclina perde biodisponibilidade com alimento, laticínios e ferro por quelação (risco de falha terapêutica)", "T1")
put(86, 86, "Alimento reduz a biodisponibilidade de captopril e perindopril; enalapril e lisinopril não mudam", "T3")
put(87, 87, "Refeição aumenta a biodisponibilidade da lovastatina em 50%", "T5")
put(88, 88, "Pravastatina perde biodisponibilidade com alimento, mas o efeito hipolipemiante não muda (interação sem importância clínica)", "T1")
put(89, 89, "Suco de toronja (grapefruit) aumenta muito a biodisponibilidade de lovastatina, sinvastatina e atorvastatina", "T1")
put(90, 90, "Quelação: até um pouco de leite no café reduz a biodisponibilidade da tetraciclina", "T1")
put(91, 91, "Irbesartana tem a mesma curva em jejum e alimentado: nem todo fármaco sofre efeito do alimento", "T6")
put(92, 93, "Dissolução depende da área de superfície: nanopartícula tem área enorme e dissolve mais rápido que a micronizada", "T1")
put(94, 94, "Nanoformulação de fenofibrato elimina o efeito do alimento (alimentado = jejum)", "T6")
put(95, 95, "Nanomeloxicam é absorvido mais rápido: efeito analgésico mais precoce", "T6")
put(96, 96, "Megestrol nanocristal tem melhor farmacocinética que o micronizado, mesmo em jejum", "T6")
put(97, 97, "Quanto menor a partícula (5 µm → 100 nm), maior a concentração plasmática", "T6")
put(98, 98, "Nanopartícula aumenta a velocidade de absorção do cetoprofeno", "T6")
put(99, 100, "Nanopartícula aumenta a biodisponibilidade oral de compostos pouco solúveis", "T6")
put(101, 102, "Permeabilidade depende do peso molecular, lipofilicidade, carga e espessura da membrana", "T4")
put(103, 103, "Estômago tem pH 1-2 em jejum e área de absorção de ~0,11 m²; duodeno, jejuno e íleo têm pH ~6-8 e ~60 m² cada", "T5")
put(104, 104, "Ácido salicílico (pKa 3) é absorvido mais rápido no intestino (pH 6) que no estômago (pH 3), embora no pH 3 metade esteja não ionizada: a área do intestino vence a ionização", "T6")
put(105, 105, "Refeição aumenta a biodisponibilidade de isotretinoína e acitretina", "T5")
put(106, 106, "Micofenolato mofetil: curvas do referência (CellCept) e do genérico sobrepostas, pico precoce e pequena elevação tardia (recirculação êntero-hepática)", "T6")
put(107, 107, "Ciclo êntero-hepático: fármaco e metabólito vão à bile, voltam ao intestino e são reabsorvidos pela veia porta, prolongando a permanência", "T2")

def bloco_de(n):
    for b, a, z, *_ in BLOCOS:
        if a <= n <= z: return b
    return ""

C = {
 "tipos": ("Referência, similar e genérico: o que é igual e o que muda (forma, marca, patente)", "T3", "B-tipos"),
 "patente": ("Durante a patente do referência não há similar nem genérico", "T1", "B-tipos"),
 "equiv": ("Equivalência farmacêutica (in vitro) não substitui a bioequivalência; dissolução prediz a biodisponibilidade só quando a limita", "T3", "B-equiv"),
 "bioeq": ("Bioequivalência: estudo cruzado em voluntários sadios, ASC e Cmax, IC 90% em 80-125%; bioequivalente é intercambiável", "T5", "B-bioeq"),
 "params": ("Cmax = pico, tmax = tempo do pico (velocidade); ASC = exposição total (extensão)", "T3", "B-bioeq"),
 "F": ("Biodisponibilidade absoluta = ASC VO/ASC EV corrigida pela dose; EV = 100%", "T1", "B-F"),
 "Frel": ("Biodisponibilidade relativa = ASC teste/ASC referência", "T1", "B-F"),
 "primeira": ("Primeira passagem: perdas na luz, na parede intestinal e no fígado antes da circulação sistêmica; F = FL·FP·FF", "T1", "B-primeira"),
 "alimento": ("Alimento muda velocidade (Cmax, tmax) ou extensão (ASC) da absorção, para mais ou para menos", "T1", "B-alimento"),
 "quelacao": ("Tetraciclina + leite/ferro: quelação reduz a biodisponibilidade", "T1", "B-alimento"),
 "toranja": ("Toronja aumenta a biodisponibilidade das estatinas (sinvastatina)", "T1", "B-alimento"),
 "nano": ("Partícula menor = maior área = dissolução mais rápida = mais absorção quando a dissolução limita", "T1", "B-nano"),
 "perm": ("Baixo peso molecular, lipofilicidade e ausência de carga aumentam a permeabilidade", "T1", "B-perm"),
 "ph": ("Ácido fraco fica não ionizado (absorvível) em pH abaixo do pKa; base fraca, em pH acima", "T1", "B-perm"),
 "entero": ("Ciclo êntero-hepático prolonga a permanência do fármaco ou metabólito", "T2", "B-entero"),
 "nocebo": ("Nocebo: efeito adverso por expectativa negativa, sem ação farmacológica (explica queixas após a troca por genérico)", "T1", "B-subst"),
 "fatores": ("Fatores da biodisponibilidade oral: solubilidade, formulação, instabilidade química, primeira passagem, P-gp", "T4", "B-primeira"),
 "liberacao": ("Liberação estendida muda a absorção, não a meia-vida", "T1", "B-curvas"),
 "subl": ("Via que não drena para a veia porta (sublingual) escapa da primeira passagem", "T1", "B-primeira"),
 "pgp": ("P-gp no enterócito bombeia o fármaco de volta à luz e reduz a absorção", "T1", "B-perm"),
}
REGRAS = [
 (r"nocebo|placebo", "nocebo"),
 (r"genéric|similar|referência|patente|Cialis|ANVISA", "tipos"),
 (r"equivalência farmac|dissolução", "equiv"),
 (r"bioequival|intercambi", "bioeq"),
 (r"Cmax|Tmax|pico", "params"),
 (r"relativa", "Frel"),
 (r"absoluta|biodisponibilidade.*(endoven|EV)|ASC oral|elixir", "F"),
 (r"FL|FP|FF|luz intestinal|parede intestinal", "primeira"),
 (r"tetraciclina|quela", "quelacao"),
 (r"grapefruit|toranja|toronja", "toranja"),
 (r"alimenta|refeição|alimento|captopril|paracetamol", "alimento"),
 (r"nano|micro|partícula|liofiliz", "nano"),
 (r"pKa|pH|ioniza|Henderson|captura iônica", "ph"),
 (r"êntero|entero", "entero"),
 (r"P-?gP|P-?gp|glicoproteína P", "pgp"),
 (r"lipofil|lipossol|peso molecular|membrana|permea|difusão|transporte|pinocitose", "perm"),
 (r"primeira passagem", "primeira"),
 (r"biodisponib", "fatores"),
]
OUTRAS_VIAS = "outra aula: 05 (outras vias de administração: SC, IM, IV, pulmonar, retal, intradural, sublingual como via)"
FORA = {
 "Objetivo-FC s1v": "outra aula: 01 (quiralidade, estereoisômeros)",
 "Objetivo-FC s2iv": OUTRAS_VIAS, "Objetivo-FC s2vi": OUTRAS_VIAS, "Objetivo-FC s2vii": OUTRAS_VIAS,
 "Objetivo-FC s2v": "outra aula: 05 (preparações de depósito, adesivo transdérmico); liberação modificada oral já na 02 (SODAS)",
 "Objetivo-FC s2ix": "não dado na aula: absorção por idade e doença não está nas lâminas (idade e clearance ficam na 02)",
 "Objetivo-FC s6ii": "não dado na aula: cinética de ordem zero/Michaelis-Menten e saturação",
 "Banco p65q16": "não dado na aula: cinética de saturação da fenitoína",
 "Banco p5q3": OUTRAS_VIAS, "Banco p24q5": OUTRAS_VIAS, "Banco p30q5": OUTRAS_VIAS, "Banco p32q2": OUTRAS_VIAS,
 "Banco p57q29": OUTRAS_VIAS, "Banco p60q4": OUTRAS_VIAS, "Banco p71q30": OUTRAS_VIAS,
 "Banco p3q1": OUTRAS_VIAS, "Banco p55q22": OUTRAS_VIAS, "Banco p91q5": OUTRAS_VIAS,
 "Banco p21q5": "outra aula: 05 (curvas oral × subcutânea × bôlus por via)",
 "Banco p40q3b3": "outra aula: 05 (curvas por via de administração)",
 "Banco p81q10": "outra aula: 05 (vias de bôlus e absorção)",
 "Banco p76q41": "outra aula: 02 (modelo de quatro compartimentos, já com card na 02)",
 "Banco p34q2": "outra aula: 02 (interação por indução/inibição enzimática, já com card na 02)",
}
OVR = {
 "Orientadoras-FC1 q10": "liberacao", "Orientadoras-TiposOral q2": "quelacao", "Orientadoras-TiposOral q5": "params",
 "Orientadoras-TiposOral q6": "patente", "Orientadoras-TiposOral q7": "equiv", "Orientadoras-TiposOral q8": "toranja",
 "Orientadoras-TiposOral q9": "F", "Orientadoras-TiposOral q11": "bioeq", "Orientadoras-TiposOral q12": "entero",
 "Orientadoras-TiposOral q13": "primeira", "Orientadoras-TiposOral q14": "nano", "Orientadoras-TiposOral q15": "ph",
 "Orientadoras-TiposOral q17": "equiv", "Orientadoras-TiposOral q18": "alimento", "Orientadoras-TiposOral q19": "params",
 "Orientadoras-TiposOral q20": "bioeq", "Orientadoras-TiposOral q16": "Frel", "Orientadoras-TiposOral q10": "bioeq",
 "Objetivo-FC s1i": "ph", "Objetivo-FC s1ii": "perm", "Objetivo-FC s1iii": "perm", "Objetivo-FC s1iv": "ph",
 "Objetivo-FC s2iii": "ph", "Objetivo-FC s2viii": "primeira",
 "Banco p1q1": "primeira", "Banco p39q1b2": "primeira", "Banco p3q2": "pgp", "Banco p3q3": "pgp", "Banco p38q9": "pgp",
 "Banco p3q4": "F", "Banco p39q3b3": "F", "Banco p5q2": "alimento", "Banco p5q5": "primeira", "Banco p7q1": "perm",
 "Banco p21q4": "F", "Banco p38q6": "F", "Banco p38q8": "perm", "Banco p39q2": "fatores", "Banco p84q2": "fatores",
 "Banco p42q4": "ph", "Banco p46q9": "fatores", "Banco p51q16": "fatores", "Banco p67q23": "fatores",
 "Banco p51q17": "F", "Banco p56q25": "F", "Banco p63q12": "F", "Banco p64q15": "F", "Banco p78q46": "Frel",
 "Banco p53q19": "perm", "Banco p53q20": "perm", "Banco p56q26": "perm", "Banco p77q44": "perm", "Banco p62q10": "perm",
 "Banco p74q36": "perm", "Banco p60q5": "perm", "Banco p71q31": "perm", "Banco p72q33": "perm", "Banco p73q35": "ph",
 "Banco p64q13": "ph", "Banco p68q25": "ph", "Banco p31q3": "ph", "Banco p31q4": "fatores", "Banco p74q37": "fatores",
 "Banco p32q3": "primeira", "Banco p35q3": "primeira", "Banco p35q5": "alimento", "Banco p54q22": "bioeq", "Banco p55q24": "bioeq",
 "Banco p29q3": "bioeq", "Banco p41q2": "tipos", "Banco p65q17": "subl", "Banco p86q2": "subl", "Banco p88q2": "F", "Banco p33q5": "tipos",
 "Banco p14q5": "primeira", "Banco p40q5b2": "primeira", "Banco p47q11": "primeira", "Banco p20q3": "primeira",
 "Banco p28q5": "equiv", "Banco p64q14": "nano", "Banco p76q42": "perm",
}
KEY = {}
itens = [{"id": f"L{n}", "fonte": "lamina", "ref": str(n), "arquivo": "F6" if n <= 61 else "F1", "bloco": bloco_de(n), "saber": S[n][0], "tipo": S[n][1], "fora": ""} for n in sorted(S)]
txt = (R / "fontes/provas-uc19.txt").read_text()
arq = {"Orientadoras-FC1": "F20", "Orientadoras-TiposOral": "F5", "Objetivo-FC": "F13", "Banco": "F9"}
sem_regra = []
for b in re.split(r"\n(?=── \[)", txt):
    m = re.match(r"── \[([^\]]+)\] (\S+)", b)
    if not m: continue
    src, qid = m.groups(); ref = f"{src} {qid}"
    q = b.split("\n", 1)[1].split("GABARITO:")[0]
    it = {"id": f"P-{src}-{qid}", "fonte": "prova", "ref": ref, "arquivo": arq[src], "bloco": "", "saber": "", "tipo": "", "fora": ""}
    if ref in FORA:
        it.update(fora=FORA[ref], saber="Fora desta aula: " + FORA[ref])
    else:
        k = OVR.get(ref) or next((k for p, k in REGRAS if re.search(p, q)), None)
        if not k: sem_regra.append(ref); k = "fatores"
        s, t, bl = C[k]; it.update(saber=s, tipo=t, bloco=bl); KEY[ref] = k
    itens.append(it)
EX = [("AP3", "ph"), ("AP4", "fatores"), ("AP6", None), ("AP7", "pgp")]
for e, k in EX:
    it = {"id": f"EX-{e}", "fonte": "exercicio", "ref": f"apostila guia, exercício {e[2:]}", "arquivo": "F7", "bloco": "", "saber": "", "tipo": "", "fora": ""}
    if k: s, t, bl = C[k]; it.update(saber=s, tipo=t, bloco=bl)
    else: it.update(fora=OUTRAS_VIAS, saber="Fora desta aula: " + OUTRAS_VIAS)
    itens.append(it)
AP = [("AP-tipos", "Medicamento tem princípio ativo, forma farmacêutica, apresentação e classe; referência/similar/genérico pela forma, marca e patente", "T4", "B-tipos"),
      ("AP-bioeq", "Bioequivalência mede extensão (ASC) e pico (Cmax) da absorção; bioequivalentes são intercambiáveis", "T3", "B-bioeq"),
      ("AP-F", "Biodisponibilidade EV = 100%; via oral perde por absorção incompleta e primeira passagem (100 mg VO, 70 mg chegam: F = 70%)", "T1", "B-F"),
      ("AP-fatores", "Além da primeira passagem: solubilidade, instabilidade química (insulina destruída no TGI) e formulação (tamanho da partícula)", "T4", "B-primeira"),
      ("AP-absorcao", "A maioria dos fármacos se absorve por difusão passiva; transportadores só para os parecidos com metabólitos naturais", "T1", "B-perm"),
      ("AP-pgp", "A P-gp bombeia fármacos para fora das células e, muito expressa no intestino, retarda a absorção", "T1", "B-perm"),
      ("AP-revest", "Fármaco instável em ácido (omeprazol) vem com revestimento gastrorresistente", "T1", "B-primeira")]
for i, s, t, bl in AP:
    itens.append({"id": i, "fonte": "apostila", "ref": "apostila guia de farmacocinética, aulas 1-2", "arquivo": "F7", "bloco": bl, "saber": s, "tipo": t, "fora": ""})
LV = [("LV-prodrug", "Pró-fármaco esconde o grupo hidrofílico para ser absorvido (enalapril → enalaprilato na parede intestinal e no fígado)", "T1", "B-primeira"),
      ("LV-renitec", "Renitec comprimido traz o pró-fármaco enalapril, que se absorve; o injetável traz o enalaprilato ativo, que não precisa ser absorvido", "T3", "B-primeira"),
      ("LV-ka", "Após dose oral a concentração primeiro sobe (constante de absorção ka) e depois cai (ke)", "T6", "B-curvas")]
for i, s, t, bl in LV:
    itens.append({"id": i, "fonte": "livro", "ref": "De Nucci, Farmacocinética Básica, cap. 1", "arquivo": "F19", "bloco": bl, "saber": s, "tipo": t, "fora": ""})
d = {"o_que_a_aula_ensina": ("O que acontece com o fármaco tomado por boca até chegar à circulação, e como se prova que dois produtos com o mesmo fármaco "
                             "fazem o mesmo: tipos de medicamento (referência, similar, genérico), equivalência farmacêutica e bioequivalência (ASC, Cmax, IC 90% 80-125%), "
                             "biodisponibilidade absoluta e relativa, perdas de primeira passagem (F = FL·FP·FF), efeito do alimento, tamanho de partícula, "
                             "permeabilidade e pH, ciclo êntero-hepático."),
     "onde_se_encaixa": "Segunda aula de farmacocinética do De Nucci (UC19 P1): depois do bôlus EV e do clearance (aula 02), antes das outras vias e do desenvolvimento de medicamentos (aula 05).",
     "o_que_lembrar": ("Genérico = mesma dose e forma, sem marca, bioequivalente; bioequivalência = IC 90% de ASC e Cmax em 80-125%, cruzado; "
                       "F = ASC VO/ASC EV (×dose), Frel = ASC teste/ASC ref; F = FL·FP·FF; alimento muda Cmax/tmax ou ASC; menor partícula dissolve mais; "
                       "ácido fraco absorve onde fica não ionizado; êntero-hepático dá segundo pico."),
     "clinica_e_tema": False, "motivo_clinica": "",
     "blocos": [{"id": b, "laminas": [a, z], "papel": p, "titulo": t, **({"ilustra": il} if il else {})} for b, a, z, p, t, il in BLOCOS],
     "itens": itens, "laminas_sem_conteudo": SEM}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
falta = [n for n in range(1, 108) if n not in S and str(n) not in SEM]
print(len(itens), "itens;", sum(1 for i in itens if i["fora"]), "fora; sem regra:", sem_regra, "lâminas sem item:", falta)
if "--ver" in sys.argv:
    for b in re.split(r"\n(?=── \[)", txt):
        m = re.match(r"── \[([^\]]+)\] (\S+)", b)
        if not m: continue
        ref = " ".join(m.groups()); q = re.sub(r"\s+", " ", b.split("\n", 1)[1].split("GABARITO:")[0])[:120]
        print(f"{KEY.get(ref, 'FORA'):9} {ref:30} {q}")
