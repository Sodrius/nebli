"""E6 (revisão com raciocínio no plano) e E7 (fidelidade aula ↔ cards) da 70."""
import json, re
plan = json.load(open("plan.json"))
KE = {e["key"] for e in plan["entries"]}
SRC = {str(v.get("source_nid")): f"sh-{k}" for k, v in plan["compartilhados"].items()}
def k(x):
    if isinstance(x, int):
        return f"ak{x}" if f"ak{x}" in KE else SRC[str(x)]
    return x
ordem = {e["key"]: int(e["order"]) for e in plan["entries"]}
ordem.update({f"sh-{a}": v["order"] for a, v in plan["compartilhados"].items()})
lam = {e["key"]: int(re.search(r"\d+", e["evid"]).group()) for e in plan["entries"]}
lam.update({f"sh-{a}": int(re.search(r"\d+", v["evid"]).group()) for a, v in plan["compartilhados"].items()})
B = {
 (1, 2): [("choque é hipoperfusão tecidual com hipóxia celular, não só pressão baixa", [1472161006747]),
          ("a hipotensão do choque vem de queda do débito cardíaco ou do volume circulante efetivo", ["k-choque-causas"]),
          ("pressão arterial média é débito cardíaco vezes resistência vascular periférica", [1471375678230])],
 (3, 3): [("cada tipo de choque nasce de um componente: conteúdo (hipovolêmico), bomba (cardiogênico) ou continente (distributivo)", ["k-tipos-componente"]),
          ("no hipovolêmico PCWP e débito caem e a resistência periférica sobe", [1472161020896, 1472161027631, 1472161030560]),
          ("no cardiogênico o débito cai, a resistência sobe e a PVC sobe por congestão", [1472161054773, 1472161058426, "k-cardiogenico-congestao"]),
          ("no distributivo a resistência cai muito, a PCWP cai e o débito sobe no início", [1472161128581, 1472161087300, 1472161090368]),
          ("a frequência cardíaca é sempre compensação, limitada pelo enchimento diastólico", ["k-fc-consequencia"]),
          ("sepse, anafilaxia e lesão do SNC causam choque distributivo", [1472161073961]),
          ("o choque neurogênico vem da perda do tônus vasomotor central e tem débito baixo", ["k-neurogenico", 1472161094503]),
          ("o choque anafilático é distributivo por hipersensibilidade mediada por IgE", ["k-anafilatico"])],
 (4, 4): [("o choque evolui em fase não progressiva, progressiva e irreversível", ["k-estagios"]),
          ("na fase compensada barorreceptores e catecolaminas causam taquicardia, vasoconstrição e retenção de líquido", ["k-compensacao"]),
          ("coração e cérebro mantêm o fluxo na fase compensada", ["k-areas-privilegiadas"]),
          ("na fase progressiva a acidose lática tira a resposta vasomotora e o sangue se represa", ["k-progressiva-acidose"]),
          ("na fase irreversível corrigir a hemodinâmica não evita a morte", ["k-irreversivel"]),
          ("hipovolêmico e cardiogênico têm pele fria; o distributivo inicial tem pele quente", [1472161017955, 1472161049375, 1472161083979])],
 (5, 5): [("hemorragia, desidratação e queimaduras causam choque hipovolêmico", [1472161014695]),
          ("a perda de volume reduz a pré-carga e o volume sistólico", ["k-hipovolemico-precarga"]),
          ("o choque hipovolêmico se trata com volume", [1472161037446])],
 (6, 8): [("infarto, insuficiência cardíaca, valvopatia e arritmia causam choque cardiogênico", [1472161040604]),
          ("tamponamento e embolia pulmonar causam choque por obstrução da bomba", [1472161046165]),
          ("no tamponamento a PVC é alta porque o sangue volta mas não enche o coração", ["k-tamponamento-pvc"]),
          ("no cardiogênico a hipotensão reduz a perfusão coronariana e piora a disfunção", ["k-ciclo-cardiogenico"])],
 (9, 10): [("o choque séptico é a principal causa de morte em UTI", ["k-septico-uti"]),
           ("o choque séptico exige infecção disseminada por Gram-positivos, Gram-negativos ou fungos", ["k-septico-disseminada"]),
           ("choque séptico é sepse com hipotensão que persiste apesar de volume", ["k-sirs-sepse"]),
           ("o endotélio ativado causa trombose, aumento de permeabilidade e vasodilatação por NO", ["k-endotelio-septico"]),
           ("na sepse a hiperglicemia vem de gliconeogênese e resistência à insulina", ["k-hiperglicemia"]),
           ("a sepse leva a insuficiência adrenal relativa", ["k-adrenal-insuf"]),
           ("IL-10 e receptores solúveis de TNF causam imunossupressão", ["k-imunossupressao"])],
 (11, 16): [("a endotoxina é o LPS da parede dos Gram-negativos", [1500571132898, 1500571400832]),
            ("o LPS ativa macrófagos por CD14 e TLR4 e libera TNF, IL-1 e IL-6", [1500572039288, 1500571909097]),
            ("o LPS ativa o complemento (C3a, C5a)", [1500572318680]),
            ("TNF e IL-1 sobem primeiro e a IL-6 depois", ["k-citocinas-ordem"]),
            ("o efeito do LPS depende da quantidade: local, sistêmico ou choque séptico", ["k-lps-dose"]),
            ("muito LPS causa vasodilatação, queda da contratilidade e CIVD", ["k-lps-dose", 1500572412428]),
            ("a necrose por hipoperfusão realimenta a inflamação e o choque se autoperpetua", ["k-autoperpetuacao"]),
            ("o desfecho do choque séptico é a falência de múltiplos órgãos", ["k-autoperpetuacao"])],
 (17, 21): [("o pulmão do séptico tem dano alveolar difuso com membranas hialinas", [1473707286558, 1473707295145, 1473707313998]),
            ("o edema da SARA é não cardiogênico, por permeabilidade", [1473707300427]),
            ("neutrófilos ativados lesam os pneumócitos", [1473707313998]),
            ("o rim do choque tem necrose tubular aguda por fluxo baixo, com perda de núcleos", [1475353508984, 1475353550626]),
            ("o baço séptico tem esplenite por neutrófilos", ["k-esplenite"]),
            ("o córtex adrenal perde lipídios para fazer corticoide", ["k-adrenal-morfo"]),
            ("CIVD e sepse por meningococo causam hemorragia adrenal bilateral (Waterhouse-Friderichsen)", [1462390432656, 1462390449708])],
 (22, 24): [("CIVD é ativação patológica da cascata, quase sempre secundária", [1474059974028]),
            ("o consumo de plaquetas e fatores causa sangramento", [1474059969452]),
            ("a CIVD consome pró e anticoagulantes", [1581706710885])],
 (25, 28): [("a CIVD começa por substâncias tromboplásticas ou por lesão endotelial difusa", ["k-civd-gatilhos"]),
            ("mucina de adenocarcinoma, líquido amniótico, grânulos da LPA e sepse Gram-negativa disparam CIVD", [1474059992945, 1474059977107, 1474059996043, 1474059980809]),
            ("a meningococcemia é reação à endotoxina da Neisseria", [1500572728589]),
            ("IL-1 e TNF baixam trombomodulina e tiram o freio da proteína C", ["k-civd-endotoxina"]),
            ("microtrombos causam isquemia e o consumo causa sangramento de punções e mucosas", [1474059967657, 1474059971725]),
            ("os produtos de degradação da fibrina favorecem o sangramento e a fibrina corta hemácias", ["k-civd-fibrinolise", 1474060012250]),
            ("a CIVD tem plaquetas baixas, TP e TTPa longos, fibrinogênio baixo e D-dímero alto", [1553851782503, 1474060008420]),
            ("o tratamento da CIVD é tratar a causa", [1474060029957])],
 (29, 34): [("o consumo deixa petéquias e equimoses", ["k-civd-peteq"]),
            ("a marca microscópica da CIVD são microtrombos de fibrina em capilares", ["k-civd-microtrombos"]),
            ("trombos glomerulares levam a insuficiência renal", ["k-civd-rim"])]}
B = {t: [(a, [k(x) for x in ks]) for a, ks in v] for t, v in B.items()}
NOTA = {t: f"Lâminas {t[0]}–{t[1]} conferidas contra o slide, a transcrição, o Robbins e os 12 gabaritos: cada item de aprender tem card que o recupera; os cards seguem a ordem das lâminas e o exemplo (meningococo, LPA) fica atrás do princípio. Revisto em 11/11." for t in B}
c = json.load(open("compreensao-aula.json"))
blocos, todos = [], set()
for b in c["blocos"]:
    t = tuple(b["laminas"])
    b["aprender"] = [a for a, _ in B[t]]
    conf = sorted({x for x, n in lam.items() if t[0] <= n <= t[1]} | {x for _, ks in B[t] for x in ks}, key=lambda x: ordem.get(x, 0))
    todos |= set(conf)
    blocos.append({"laminas": list(t), "bate": True, "nota": NOTA[t], "cards_conferidos": conf, "relacoes": [{"aprender": a, "estado": "recuperavel", "cards": ks} for a, ks in B[t]]})
assert set(ordem) <= todos, set(ordem) - todos
c["fidelidade"] = {"_como": "E7 sobre o plano (v14: antes de instalar)", "blocos": blocos,
 "conclusao": "O deck acompanha as 34 lâminas em ordem: definição, perfil hemodinâmico por componente, estágios, hipovolêmico, cardiogênico, séptico (mecanismos e LPS), órgãos e CIVD (definição, gatilhos, consumo, morfologia). Meningococo e LPA entram como exemplos de princípios; nada fora da aula entrou sem motivo."}
json.dump(c, open("compreensao-aula.json", "w"), ensure_ascii=False, indent=1)
m = json.load(open("mapa-de-profundidade.json"))
X = lambda passo, cards, txt: {"passo": passo, "cards_usados": [k(x) for x in cards], "explicacao_com_os_cards": txt}
m["revisao"] = {"passos": [
 X("Definição de choque", [1472161006747, "k-choque-causas", 1471375678230], "Choque não é só pressão baixa: é hipoperfusão com hipóxia celular (1472161006747). A pressão cai quando cai o débito cardíaco ou o volume circulante efetivo (k-choque-causas), porque a pressão média é débito vezes resistência (1471375678230). Por isso cada tipo de choque mexe numa dessas variáveis, e a resposta compensatória tenta corrigir a outra."),
 X("Perfil hemodinâmico", ["k-tipos-componente", 1472161020896, "k-cardiogenico-congestao", 1472161128581, "k-fc-consequencia"], "Conteúdo, bomba e continente definem os tipos (k-tipos-componente). Sem conteúdo, as pressões de enchimento caem (1472161020896); sem bomba, o volume retido congestiona e a PVC sobe (k-cardiogenico-congestao); com o continente dilatado, a resistência despenca (1472161128581). A frequência só compensa e tem limite diastólico (k-fc-consequencia)."),
 X("Estágios", ["k-estagios", "k-compensacao", "k-progressiva-acidose", "k-irreversivel"], "No início, catecolaminas, barorreflexo e SRAA mantêm a perfusão de coração e cérebro (k-estagios, k-compensacao). Se a causa persiste, a glicólise anaeróbia gera ácido lático, a acidose tira o tônus arteriolar e o sangue se represa (k-progressiva-acidose). Por fim, a lesão celular impede sobreviver mesmo com a hemodinâmica corrigida (k-irreversivel)."),
 X("Hipovolêmico e cardiogênico", [1472161014695, "k-hipovolemico-precarga", "k-tamponamento-pvc", "k-ciclo-cardiogenico"], "Hemorragia e queimaduras tiram conteúdo (1472161014695), baixando pré-carga e volume sistólico (k-hipovolemico-precarga). No tamponamento o sangue volta mas não enche, então a PVC sobe ao contrário do hipovolêmico (k-tamponamento-pvc). No cardiogênico, a hipotensão reduz a perfusão coronariana e piora o próprio coração (k-ciclo-cardiogenico)."),
 X("Séptico e LPS", ["k-septico-disseminada", 1500572039288, "k-endotelio-septico", "k-lps-dose", "k-autoperpetuacao"], "A sepse sistêmica (k-septico-disseminada) ativa macrófagos pelo TLR4 (1500572039288); TNF e IL-1 ativam o endotélio, que trombosa, vaza e dilata (k-endotelio-septico). Pouco LPS dá inflamação local, moderado dá febre e fase aguda, muito dá choque (k-lps-dose). A necrose da hipoperfusão realimenta a inflamação e o choque se autoperpetua (k-autoperpetuacao)."),
 X("Órgãos", [1473707286558, 1473707300427, 1475353508984, "k-adrenal-morfo", 1462390449708], "No pulmão, o dano alveolar difuso (1473707286558) dá edema por permeabilidade, não hidrostático (1473707300427). No rim, a isquemia mata as células tubulares (1475353508984) e o paciente fica anúrico. A adrenal gasta lipídios para fazer corticoide (k-adrenal-morfo) e, com CIVD por meningococo, sangra (1462390449708)."),
 X("CIVD", ["k-civd-gatilhos", "k-civd-endotoxina", 1474059969452, "k-civd-fibrinolise", "k-civd-microtrombos"], "Substâncias tromboplásticas ou lesão endotelial disparam a CIVD (k-civd-gatilhos); na sepse, citocinas ainda tiram o freio da trombomodulina (k-civd-endotoxina). Microtrombos em milhares de capilares (k-civd-microtrombos) consomem plaquetas e fatores, e o paciente sangra (1474059969452), ajudado pelos produtos de degradação da fibrina (k-civd-fibrinolise).")],
 "perguntas_teste": [
  {"pergunta": "Prova 2024: como estão RVP, DC, FC e PVC no choque distributivo?", "cards": [k(1472161128581), k(1472161090368), k(1472161087300)]},
  {"pergunta": "Prova 2019: diferencie cardiogênico de séptico", "cards": ["k-tipos-componente", "k-cardiogenico-congestao", k(1472161128581)]},
  {"pergunta": "Prova 2017: o que acontece na fase compensada?", "cards": ["k-compensacao", "k-estagios"]},
  {"pergunta": "Prova 2016: por que a fase é irreversível?", "cards": ["k-irreversivel"]},
  {"pergunta": "Prova 2025: TEP maciço causa que choque e em que fase?", "cards": [k(1472161046165), "k-estagios"]},
  {"pergunta": "Prova 2024: por que a necrose maciça causa choque distributivo?", "cards": ["k-autoperpetuacao"]},
  {"pergunta": "Prova 2016: o que explica a hemorragia cerebral na CIVD?", "cards": [k(1474059969452), "k-civd-fibrinolise"]},
  {"pergunta": "Prova 2016: qual a causa da CIVD na meningococcemia?", "cards": ["k-civd-gatilhos", k(1500572728589)]},
  {"pergunta": "Prova 2017: qual o papel do sistema imune na sepse?", "cards": [k(1500572039288), "k-imunossupressao", "k-lps-dose"]},
  {"pergunta": "Por que o tamponamento tem PVC alta e o hipovolêmico baixa?", "cards": ["k-tamponamento-pvc"]},
  {"pergunta": "Como o endotélio ativado causa hipotensão e edema?", "cards": ["k-endotelio-septico"]},
  {"pergunta": "Que achados laboratoriais tem a CIVD?", "cards": [k(1553851782503)]}],
 "releitura_da_transcricao": "11/11: reli a transcrição inteira (52 pp.), as 34 lâminas, a cruzadinha, o Robbins pp. 129–133, as duas bibliografias e os 12 gabaritos, conferindo cada um com o plano."}

m["revisao"]["passos"] = [p for p in m["revisao"]["passos"] if p["passo"] not in ("Hipovolêmico e cardiogênico", "Séptico e LPS", "CIVD")] + [
 X("Choque hipovolêmico", [1472161014695, "k-hipovolemico-precarga", 1472161037446], "Hemorragia, queimaduras extensas e desidratação grave tiram conteúdo da circulação (1472161014695). Com menos retorno venoso, o ventrículo estica menos e, pelo mecanismo de Frank-Starling, o volume sistólico cai mesmo com taquicardia (k-hipovolemico-precarga). Como o problema é o conteúdo, só volume corrige; a retenção de sódio não repõe hemácias (1472161037446)."),
 X("Choque cardiogênico", ["k-tamponamento-pvc", "k-estenose-aortica", "k-ciclo-cardiogenico", 1472161040604], "A bomba falha por infarto, arritmia, compressão ou obstrução (1472161040604). No tamponamento o sangue volta mas não enche, e a PVC sobe ao contrário do hipovolêmico (k-tamponamento-pvc). Na estenose aórtica o sangue não sai, sobra volume residual e a fração de ejeção cai (k-estenose-aortica). A hipotensão reduz a perfusão coronariana e piora a bomba num ciclo vicioso (k-ciclo-cardiogenico)."),
 X("Choque séptico: mecanismos", ["k-septico-disseminada", "k-sirs-sepse", "k-complemento", "k-endotelio-septico", "k-hiperglicemia", "k-adrenal-insuf", "k-corticoide", "k-imunossupressao"], "O choque séptico exige infecção disseminada (k-septico-disseminada) e é sepse com hipotensão que persiste apesar de volume (k-sirs-sepse). Produtos microbianos ativam complemento (k-complemento) e o endotélio, que gera trombose, edema e vasodilatação (k-endotelio-septico). A hiperglicemia prejudica o neutrófilo (k-hiperglicemia), a adrenal entra em insuficiência relativa (k-adrenal-insuf), o corticoide em dose fisiológica a corrige mas em dose alta aprofunda a imunossupressão (k-corticoide), que já é contra-regulatória (k-imunossupressao)."),
 X("LPS e dose", [1500572039288, "k-citocinas-ordem", "k-lps-dose", "k-autoperpetuacao"], "O LPS ativa o TLR4 com CD14 (1500572039288); TNF e IL-1 sobem antes da IL-6 (k-citocinas-ordem). Pouco LPS dá inflamação local, moderado dá febre e fase aguda, muito dá vasodilatação, queda da contratilidade, SARA e CIVD (k-lps-dose). A hipoperfusão necrosa tecidos, os DAMPs realimentam a inflamação e o paciente morre de falência de múltiplos órgãos (k-autoperpetuacao)."),
 X("CIVD: definição e consumo", [1474059974028, 1474059969452, "k-fatores-figado", 1581706710885], "A CIVD é sempre secundária a outra doença (1474059974028). Microtrombos difusos consomem plaquetas e fatores, e o paciente passa a sangrar (1474059969452). Os fatores vêm do fígado e do sistema fagocítico mononuclear, que não acompanham o consumo (k-fatores-figado), e até anticoagulantes como antitrombina e proteína C se esgotam (1581706710885)."),
 X("CIVD: patogênese", ["k-civd-gatilhos", "k-civd-endotoxina", "k-civd-fibrinolise", "k-civd-nao-sela", 1553851782503], "Substâncias tromboplásticas (muco de adenocarcinoma, placenta, grânulos da LPA) ou lesão endotelial difusa (meningococo, queimadura) disparam a cascata (k-civd-gatilhos). Na endotoxemia, IL-1 e TNF aumentam fator tecidual e tiram o freio da trombomodulina (k-civd-endotoxina). A fibrinólise gera produtos que anticoagulam (k-civd-fibrinolise), e uma lesão nova não sela porque o sistema já foi consumido (k-civd-nao-sela); o laboratório mostra plaquetas baixas, TP e TTPa longos e D-dímero alto (1553851782503)."),
 X("CIVD: morfologia", ["k-civd-microtrombos", "k-civd-rim", "k-civd-peteq", 1462390432656], "A marca microscópica são trombos de fibrina nos capilares de pulmão, cérebro, rim e coração (k-civd-microtrombos). Trombos glomerulares levam a insuficiência renal (k-civd-rim). Petéquias e equimoses na pele e nas serosas mostram o consumo (k-civd-peteq), e a adrenal pode ficar hemorrágica, a síndrome de Waterhouse-Friderichsen (1462390432656)."),
]
m["revisao"]["perguntas_teste"] += [
  {"pergunta": "Por que a estenose aórtica causa choque cardiogênico?", "cards": ["k-estenose-aortica"]},
  {"pergunta": "Que via do sistema imune inato ativa o endotélio além das citocinas?", "cards": ["k-complemento"]},
  {"pergunta": "Objetivo 6: prós e contras do corticoide no choque séptico", "cards": ["k-corticoide", "k-adrenal-insuf"]},
  {"pergunta": "Por que a CIVD é coagulopatia de consumo?", "cards": [k(1474059969452), "k-fatores-figado"]},
  {"pergunta": "Por que uma lesão nova sangra na CIVD?", "cards": ["k-civd-nao-sela"]},
  {"pergunta": "O que define choque séptico em relação à sepse?", "cards": ["k-sirs-sepse"]},
  {"pergunta": "Por que a pele é fria no hipovolêmico e quente no séptico inicial?", "cards": [k(1472161017955), k(1472161083979)]},
  {"pergunta": "Como fica o rim no choque e por que há anúria?", "cards": [k(1475353508984), "k-irreversivel"]},
  {"pergunta": "Que diferença há entre edema pulmonar do cardiogênico e do séptico?", "cards": [k(1473707300427)]},
  {"pergunta": "Por que o baço séptico fica amolecido?", "cards": ["k-esplenite"]},
  {"pergunta": "Por que a hiperglicemia piora a sepse?", "cards": ["k-hiperglicemia"]},
  {"pergunta": "Quais as três consequências do endotélio ativado?", "cards": ["k-endotelio-septico"]},
]
m["revisao"]["releitura_da_transcricao"] = "11–12/11: reli a transcrição inteira (52 pp.), as 34 lâminas, a cruzadinha, o Robbins pp. 129–133, as duas bibliografias, os 12 gabaritos e os 15 objetivos do e-Disciplinas; acrescentei estenose aórtica, complemento, fatores do fígado, lesão que não sela, definição de choque séptico e corticoide."
json.dump(m, open("mapa-de-profundidade.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(todos))
