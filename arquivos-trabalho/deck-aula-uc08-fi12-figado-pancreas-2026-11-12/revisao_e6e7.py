"""E6 (revisão com raciocínio no plano) e E7 (fidelidade aula ↔ cards) da UC08 FI12."""
import json, re
plan = json.load(open("plan.json"))
KE = {e["key"] for e in plan["entries"]}
SRC = {str(v.get("source_nid")): f"sh-{k}" for k, v in plan["compartilhados"].items() if v.get("source_nid")}
def k(x):
    if isinstance(x, int):
        return f"ak{x}" if f"ak{x}" in KE else SRC.get(str(x), f"sh-{x}")
    return x
ordem = {e["key"]: int(e["order"]) for e in plan["entries"]}
ordem.update({f"sh-{a}": v["order"] for a, v in plan["compartilhados"].items()})
lam = {e["key"]: int(re.search(r"\d+", e["evid"]).group()) for e in plan["entries"]}
lam.update({f"sh-{a}": int(re.search(r"\d+", v["evid"]).group()) for a, v in plan["compartilhados"].items()})
B = {
 (1,): [],
 (2,): [("a secretina vem das células S e a CCK das células I do duodeno", [1482021883479, 1482021827543]),
        ("o quimo no duodeno libera secretina e CCK, que chegam ao pâncreas e às vias biliares pela circulação", [1482021911657, 1482021864452, "sh-1790999836655"]),
        ("o suco pancreático e a bile alcalinizam o quimo e permitem digerir os macronutrientes", ["k-alcalinizar", 1482359635387, 1482115547887]),
        ("a secreção pancreática que importa à digestão é a da porção exócrina", [1482115296382, 1482115305907])],
 (3,): [("CCK e acetilcolina estimulam a célula acinar elevando o Ca2+ intracelular", [1482115337224, 1482021831523]),
        ("a célula acinar faz a secreção serosa de enzimas", [1482115296382, 1482115334134]),
        ("α-amilase e lipase saem ativas; as proteases saem como pró-enzimas (tripsinogênio, quimotripsinogênio, pró-elastase, pró-carboxipeptidase)", [1482115442644, 1482115500165, 1482115420919, 1482115541696, "k-colipase", "k-endo-exo"]),
        ("a célula acinar secreta também o inibidor de tripsina", ["k-inibidor-tripsina"]),
        ("a secretina estimula a célula ductal a secretar bicarbonato", [1482115326502, 1482115329490, 1482021886990]),
        ("a anidrase carbônica forma o bicarbonato e o H+ sai pelo lado do sangue", ["k-anidrase-ductal", "k-na-h-ductal"]),
        ("o bicarbonato sai pelo trocador Cl−/HCO3−, com o Cl− reciclado pelo canal CFTR", ["k-secretina-camp-cftr", 1482115311272, 1482115316095]),
        ("Na+ e água seguem o bicarbonato pela via paracelular", ["k-na-agua-paracelular"]),
        ("o suco pancreático é isotônico e alcalino, cerca de 1,5 L/dia", [1482115280312, 1482115290110, 1482115284201]),
        ("fases cefálica, gástrica e intestinal: 10%, 10% e 80% da secreção", ["k-fases-pancreas", 1482021861281])],
 (4,): [("as proteases ficam inativas como zimogênios dentro dos grânulos", [1482115500165, "sh-1792659601722", "k-h-atpase"]),
        ("o inibidor de tripsina bloqueia a tripsina ativada precocemente", ["k-inibidor-tripsina"]),
        ("a enteropeptidase do duodeno ativa o tripsinogênio em tripsina", [1482115492876, 1482115490061]),
        ("a tripsina ativa as demais proteases pancreáticas", [1482115504921, 1482115509710, 1482115513922, 1482115518484, 1482115525140]),
        ("ativação da tripsina dentro do pâncreas causa pancreatite", [1482971291518])],
 (5,): [],
 (6,): [("os ácidos biliares são feitos do colesterol pela CYP7A1 (7α-hidroxilase), o passo limitante", [1482115388869, 1472673075971]),
        ("os ácidos biliares primários são o cólico e o quenodesoxicólico", ["k-primarios"]),
        ("o fígado conjuga os ácidos biliares com taurina ou glicina", [1482115348463, 1482115351278]),
        ("a BSEP bombeia os sais biliares para o canalículo", ["k-entero-hepatica"]),
        ("bactérias do cólon convertem primários em secundários", ["k-secundarios"]),
        ("95% dos sais biliares são reabsorvidos no íleo pelo ASBT e voltam pela veia porta", [1472673086434, 1482115382071, "k-entero-hepatica"]),
        ("o hepatócito recapta os sais biliares do sangue portal pelo NTCP e OATP", ["k-entero-hepatica"]),
        ("secundários lipossolúveis são absorvidos por difusão simples, primários conjugados pelo ASBT", ["k-secundarios-difusao"]),
        ("no íleo, o FXR induz FGF19, que inibe a CYP7A1 no fígado", ["k-fxr-fgf19", 1482115391361]),
        ("a vesícula concentra a bile, que passa de isotônica a hipertônica", ["k-vesicula-concentra", 1482115362763, "k-volumes-bile"]),
        ("a CCK contrai a vesícula (colagogo) e a secretina aumenta o volume da bile (colerético)", ["k-colagogo-coleretico", 1482115365440, 1482021838448, 1482021846216, 1482021894404]),
        ("a bile é principalmente ácidos biliares, depois fosfolipídio e colesterol", [1482115342571, 1482115360476, 1482115357618, 1482115554891, 1482115562039, 1482115393714, 1482115395969])],
 (7,): [("bloquear a reabsorção de sais biliares aumenta a síntese hepática de ácidos biliares", ["k-sequestrante", 1472673105758]),
        ("a síntese aumentada consome colesterol e baixa a colesterolemia (sequestrantes de ácidos biliares)", ["k-sequestrante", 1472673129980]),
        ("resinas de ácido biliar ligam os ácidos biliares no lúmen e impedem a reabsorção", [1472673094113]),
        ("o hepatócito sem colesterol aumenta receptores de LDL e a HMG-CoA redutase", [1472673121602]),
        ("perder sais biliares diminui micelas e causa esteatorreia e má absorção de vitaminas lipossolúveis", [1472673168254, 1476583124449])],
}
B = {t: [(a, [k(x) for x in ks]) for a, ks in v] for t, v in B.items()}
NOTA = {(1,): "Capa da metade pancreática; sem conteúdo próprio, confere só que o deck abre pela resposta do duodeno (lâmina 2).",
        (2,): "Lâmina 2 conferida com o Aires p.930 e o Armando: estímulo do quimo, hormônios pela circulação e alcalinização; cards na ordem da figura.",
        (3,): "Lâmina 3 conferida com o Aires pp.926–933: ácino (Ca2+, enzimas ativas e pró-enzimas, inibidor), ducto (secretina, cAMP, CFTR, troca, paracelular), isotonia e fases.",
        (4,): "Exercício da lâmina 4 reconstruído só com os cards: zimogênios em grânulos, inibidor de tripsina, enteropeptidase no duodeno, cascata da tripsina e pancreatite.",
        (5,): "Capa da metade biliar; o deck passa da autodigestão para a síntese e a circulação dos ácidos biliares, como a fala da professora.",
        (6,): "Lâmina 6 conferida elemento a elemento com o Aires pp.935–943 e o Ninja Nerd: composição, CYP7A1, primários, conjugação, BSEP, vesícula, colagogo e colerético, íleo, FXR/FGF19.",
        (7,): "Exercício da lâmina 7 reconstruído: sem reabsorção cai o FGF19, a CYP7A1 trabalha mais, o colesterol é gasto, sobem os receptores de LDL e a colesterolemia cai."}
c = json.load(open("compreensao-aula.json"))
blocos, todos = [], set()
for b in c["blocos"]:
    t = (b["laminas"][0],)
    if B[t]:
        b["aprender"] = [a for a, _ in B[t]]
    conf = sorted({x for x, n in lam.items() if n == t[0]} | {x for _, ks in B[t] for x in ks}, key=lambda x: ordem.get(x, 0))
    todos |= set(conf)
    blocos.append({"laminas": [t[0], t[0]], "bate": True, "nota": NOTA[t], "cards_conferidos": conf,
                   "relacoes": [{"aprender": a, "estado": "recuperavel", "cards": ks} for a, ks in B[t]]})
assert set(ordem) <= todos, set(ordem) - todos
c["fidelidade"] = {"_como": "E7 sobre o plano (v14: antes de instalar)", "blocos": blocos,
 "conclusao": "O deck acompanha as 7 lâminas em ordem: resposta do duodeno, célula acinar e ductal com as fases, o exercício da autodigestão, a bile da síntese à circulação êntero-hepática com o freio FXR/FGF19 e o exercício do sequestrante. Cada item de aprender tem frente que o recupera; a clínica entra só onde a aula pergunta (pancreatite, sequestrante) ou o mecanismo explica (fibrose cística)."}
json.dump(c, open("compreensao-aula.json", "w"), ensure_ascii=False, indent=1)
m = json.load(open("mapa-de-profundidade.json"))
X = lambda passo, cards, txt: {"passo": passo, "cards_usados": [k(x) for x in cards], "explicacao_com_os_cards": txt}
m["revisao"] = {"passos": [
 X("Resposta do duodeno ao quimo", [1482021911657, 1482021864452, "k-alcalinizar", 1482115547887], "Quando o quimo ácido chega ao duodeno, o H+ libera secretina (1482021911657) e os produtos da digestão de gordura e proteína liberam CCK (1482021864452). Os dois hormônios vão pelo sangue ao pâncreas e às vias biliares. O bicarbonato pancreático e biliar neutraliza o ácido para que as enzimas funcionem (k-alcalinizar), porque a lipase é inativada por pH baixo (1482115547887)."),
 X("Célula acinar", [1482115296382, 1482115337224, 1482115442644, 1482115500165, "k-colipase", "k-endo-exo"], "As células acinares fazem o componente enzimático (1482115296382) sob CCK e acetilcolina, que agem por IP3/Ca2+ (1482115337224). Amilase e lipase saem ativas (1482115442644), enquanto as proteases saem como zimogênios (1482115500165). A lipase precisa da colipase para chegar à gordura coberta por sais biliares (k-colipase), e as proteases cortam dentro da cadeia ou na ponta (k-endo-exo)."),
 X("Célula ductal", [1482115326502, "k-secretina-camp-cftr", "k-anidrase-ductal", "k-na-agua-paracelular", 1474670595105], "A secretina estimula o componente aquoso (1482115326502): na célula ductal o cAMP abre o CFTR, o Cl− sai e volta trocado por bicarbonato (k-secretina-camp-cftr). O bicarbonato é feito pela anidrase carbônica, e o H+ vai para o sangue (k-anidrase-ductal). O lúmen negativo puxa Na+ e água entre as células (k-na-agua-paracelular). Sem CFTR, na fibrose cística, o suco fica espesso e há insuficiência pancreática (1474670595105)."),
 X("Fases da secreção pancreática", ["k-fases-pancreas", 1482021861281, 1482115280312, 1482115290110], "A secreção acontece em três fases: cefálica e gástrica com cerca de 10% cada e intestinal com 80%, porque é nela que o quimo libera secretina e CCK (k-fases-pancreas). A CCK potencializa o efeito da secretina sobre o bicarbonato (1482021861281). O suco é isotônico em qualquer fluxo (1482115280312), e com fluxo alto fica rico em bicarbonato (1482115290110)."),
 X("Proteção contra a autodigestão", [1482115500165, "k-inibidor-tripsina", 1482115492876, 1482115504921, 1482971291518], "O pâncreas não se digere porque as proteases saem inativas, guardadas em grânulos (1482115500165), com o inibidor de tripsina para bloquear uma tripsina ativada por engano (k-inibidor-tripsina). A ativação só começa no duodeno, quando a enteropeptidase converte o tripsinogênio (1482115492876), e a tripsina então ativa as demais (1482115504921). Quando o tripsinogênio é ativado dentro da glândula, surge a pancreatite (1482971291518)."),
 X("Síntese dos ácidos biliares", [1482115342571, 1482115388869, "k-primarios", 1482115348463, "k-secundarios"], "A bile é feita principalmente de ácidos biliares (1482115342571). A 7α-hidroxilase (CYP7A1) é o passo limitante da conversão do colesterol (1482115388869) nos primários cólico e quenodesoxicólico (k-primarios). O fígado os conjuga com glicina ou taurina (1482115348463), e no cólon as bactérias formam os secundários (k-secundarios)."),
 X("Vesícula e regulação do fluxo", ["k-vesicula-concentra", "k-colagogo-coleretico", 1482115365440, 1482021846216], "Entre as refeições a vesícula absorve água e íons e deixa a bile hipertônica (k-vesicula-concentra). Na refeição, a CCK contrai a vesícula (efeito colagogo) e a secretina aumenta o volume da bile (efeito colerético) (k-colagogo-coleretico). A CCK é o principal estímulo da ejeção da bile (1482115365440) e relaxa o esfíncter de Oddi para ela entrar no duodeno (1482021846216)."),
 X("Circulação êntero-hepática", [1482115554891, 1472673086434, 1482115382071, "k-entero-hepatica", "k-fxr-fgf19"], "No duodeno os sais biliares formam micelas que carregam os produtos da digestão de gordura (1482115554891). Cerca de 95% voltam ao fígado (1472673086434), absorvidos no íleo terminal (1482115382071). Cada trecho tem seu transportador: BSEP, ASBT, OST-α/β e NTCP (k-entero-hepatica). O ácido biliar que chega ao íleo ativa o FXR, e o FGF19 freia a síntese no fígado (k-fxr-fgf19)."),
 X("Sequestrante e colesterol", ["k-sequestrante", 1472673094113, 1472673105758, 1472673121602, 1472673168254], "As resinas ligam os ácidos biliares no lúmen e impedem a volta ao fígado (1472673094113). Sem FGF19 a CYP7A1 trabalha mais e gasta o colesterol do hepatócito (k-sequestrante, 1472673105758), que passa a expressar mais receptores de LDL (1472673121602), e a colesterolemia cai. Com menos sais biliares há menos micelas, e pode haver esteatorreia (1472673168254)."),
],
 "perguntas_teste": [
  {"pergunta": "Exercício lâmina 4: por que o pâncreas não se autodigere?", "cards": [k(1482115500165), "k-inibidor-tripsina", k(1482115492876)]},
  {"pergunta": "Exercício lâmina 7: efeito do bloqueio da reabsorção sobre a síntese de ácido biliar", "cards": ["k-sequestrante", "k-fxr-fgf19"]},
  {"pergunta": "Exercício lâmina 7: relação com a colesterolemia", "cards": ["k-sequestrante", k(1472673121602)]},
  {"pergunta": "O que libera secretina e o que ela faz no pâncreas?", "cards": [k(1482021911657), k(1482115326502)]},
  {"pergunta": "O que libera CCK e o que ela faz no ácino e na vesícula?", "cards": [k(1482021864452), k(1482115334134), k(1482021838448)]},
  {"pergunta": "Por que a lipase precisa de pH alcalino?", "cards": [k(1482115547887), "k-alcalinizar"]},
  {"pergunta": "Que segundo mensageiro a CCK usa na célula acinar?", "cards": [k(1482115337224)]},
  {"pergunta": "Que enzimas pancreáticas saem ativas e quais saem inativas?", "cards": [k(1482115442644), k(1482115500165)]},
  {"pergunta": "Para que serve a colipase?", "cards": ["k-colipase"]},
  {"pergunta": "Qual protease é exopeptidase?", "cards": ["k-endo-exo"]},
  {"pergunta": "Como o CFTR participa da secreção de bicarbonato?", "cards": ["k-secretina-camp-cftr"]},
  {"pergunta": "De onde vem o bicarbonato secretado pelo ducto?", "cards": ["k-anidrase-ductal"]},
  {"pergunta": "Como a água chega ao lúmen do ducto?", "cards": ["k-na-agua-paracelular"]},
  {"pergunta": "Por que a fibrose cística causa insuficiência pancreática?", "cards": [k(1474670595105), "k-secretina-camp-cftr"]},
  {"pergunta": "Como muda o suco pancreático com o fluxo?", "cards": [k(1482115290110), k(1482115284201)]},
  {"pergunta": "Qual fase da secreção pancreática é maior e por quê?", "cards": ["k-fases-pancreas"]},
  {"pergunta": "O que ativa o tripsinogênio e onde?", "cards": [k(1482115492876)]},
  {"pergunta": "Qual é o passo limitante da síntese dos ácidos biliares?", "cards": [k(1482115388869)]},
  {"pergunta": "Quais são os ácidos biliares primários e os secundários?", "cards": ["k-primarios", "k-secundarios"]},
  {"pergunta": "Por que conjugar os ácidos biliares?", "cards": [k(1482115351278)]},
  {"pergunta": "O que a vesícula faz com a bile?", "cards": ["k-vesicula-concentra"]},
  {"pergunta": "Qual a diferença entre efeito colagogo e colerético?", "cards": ["k-colagogo-coleretico"]},
  {"pergunta": "Que transportador leva o sal biliar do íleo para o enterócito?", "cards": ["k-entero-hepatica", k(1482115382071)]},
  {"pergunta": "Como o íleo freia a síntese hepática de ácido biliar?", "cards": ["k-fxr-fgf19"]}],
 "releitura_da_transcricao": "12/11: sem transcrição publicada; reli as 7 lâminas (texto e imagem), os dois exercícios, o Aires cap. 61 pp. 924–943 e os dois vídeos, conferindo cada elemento das figuras com o plano; acrescentei alcalinização, sequestrante, colipase, endo/exopeptidase e as resinas da lâmina 7."}
json.dump(m, open("mapa-de-profundidade.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(todos))
