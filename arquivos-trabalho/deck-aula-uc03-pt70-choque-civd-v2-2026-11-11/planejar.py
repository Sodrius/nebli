"""E3 da 70 Choque e CIVD: uma tabela de itens gera inventario.py, mapa-de-profundidade.json, motivacoes.json,
escopo.json e matriz-fontes.json. Chaves k-* são conceitos; a E4 decide AnKing (ak/sh) ou autoral."""
import json
import pathlib

H = pathlib.Path(__file__).parent
PASSOS = [
 ("Definição de choque", "2", [
  ("p1-1", "distinguir", "Choque é hipotensão sistêmica com hipoperfusão tecidual e hipóxia celular; pressão baixa sozinha não é choque.", "lâmina 2; transcrição p.4; Robbins p.129", ["shock"], "k-choque-def"),
  ("p1-2", "explicar", "A hipotensão vem de queda do débito cardíaco ou do volume circulante efetivo.", "lâmina 2; Robbins p.129", ["cardiac output"], "k-choque-causas"),
  ("p1-3", "decorar", "Pressão arterial = débito cardíaco × resistência vascular periférica; débito = volume sistólico × frequência.", "transcrição p.4; vídeo Armando", ["MAP"], "k-pam"),
 ]),
 ("Perfil hemodinâmico: conteúdo, bomba, continente", "3", [
  ("p2-1", "organizar", "Tipos por componente: hipovolêmico (conteúdo), cardiogênico (bomba), distributivo (continente).", "lâmina 3; transcrição p.4", ["distributive"], "k-tipos-componente"),
  ("p2-2", "organizar", "Hipovolêmico: PVC e débito baixos, RVP alta, FC alta.", "lâmina 3; transcrição p.6; cruzadas 1", ["hypovolemic"], "k-perfil-hipovolemico"),
  ("p2-3", "organizar", "Cardiogênico: débito baixo, PVC e pressão capilar pulmonar altas, RVP alta.", "lâmina 3; transcrição p.6; cruzadas 22, 25", ["cardiogenic"], "k-perfil-cardiogenico"),
  ("p2-4", "organizar", "Distributivo (séptico): RVP muito baixa (causa), débito alto, FC alta, PVC normal ou baixa.", "lâmina 3; prova 2024 P4 2.6; prova 2016 P2 4.6; cruzadas 24", ["distributive"], "k-perfil-septico"),
  ("p2-5", "explicar", "A frequência cardíaca é sempre consequência compensatória; a taquicardia é limitada pelo enchimento diastólico.", "transcrição p.4", ["diastole"], "k-fc-consequencia"),
  ("p2-6", "e-se", "No cardiogênico o SRAA retém sódio e água que voltam a um coração que não bombeia: congestão e edema.", "transcrição p.4; apostila Aula 13", ["edema"], "k-cardiogenico-congestao"),
  ("p2-7", "decorar", "Séptico, anafilático e neurogênico (medular) são distributivos.", "lâmina 3; transcrição p.6; prova 2018 P4 2.3; cruzadas 5, 11", ["distributive"], "k-distributivos"),
  ("p2-8", "explicar", "Choque neurogênico: perda do tônus vasomotor central, sem mediador inflamatório.", "transcrição p.6; Robbins p.129; cruzadas 5", ["spinal"], "k-neurogenico"),
  ("p2-9", "explicar", "Choque anafilático: vasodilatação e permeabilidade por hipersensibilidade tipo I (IgE).", "transcrição p.4; Robbins p.129; cruzadas 11", ["anaphylactic"], "k-anafilatico"),
 ]),
 ("Estágios do choque", "4", [
  ("p3-1", "organizar", "Estágios: não progressivo (compensado), progressivo, irreversível; o rápido e grave mata antes.", "lâmina 4; Robbins p.132; provas 2017 P4 3.1, 2016 P2 4.3, 2025 P4 1.6; cruzadas 9", ["irreversible"], "k-estagios"),
  ("p3-2", "explicar", "Na fase compensada barorreceptores, catecolaminas e simpático causam taquicardia, vasoconstrição e retenção de líquido.", "lâmina 4; prova 2017 P4 3.1; cruzadas 6, 7, 10, 21", ["catecholamines"], "k-compensacao"),
  ("p3-3", "explicar", "Coração e cérebro mantêm o fluxo (áreas privilegiadas) porque são menos sensíveis ao simpático.", "lâmina 4; Robbins p.132", ["coronary"], "k-areas-privilegiadas"),
  ("p3-4", "explicar", "Na fase progressiva a hipóxia leva a glicólise anaeróbia e acidose lática; o pH baixo tira a resposta vasomotora e o sangue se represa.", "lâmina 4; Robbins p.132; cruzadas 3, 18, 20", ["lactic acidosis"], "k-progressiva-acidose"),
  ("p3-5", "explicar", "Na fase irreversível a lesão celular impede sobreviver mesmo corrigindo a hemodinâmica; necrose tubular com anúria.", "Robbins p.132; prova 2016 P2 4.3; cruzadas 9", ["irreversible"], "k-irreversivel"),
  ("p3-6", "distinguir", "Pele fria e pálida no hipovolêmico/cardiogênico; quente e com rubor no séptico inicial.", "Robbins p.132–133", ["warm"], "k-pele"),
 ]),
 ("Choque hipovolêmico", "5", [
  ("p4-1", "e-se", "Causas: sangramento, queimaduras extensas, desidratação aguda grave.", "lâmina 5; cruzadas 1", ["burns"], "k-hipovolemico-causas"),
  ("p4-2", "explicar", "Perda de volume reduz retorno venoso, pré-carga e volume sistólico; só se corrige com volume.", "transcrição p.8", ["preload"], "k-hipovolemico-precarga"),
 ]),
 ("Choque cardiogênico", "6-8", [
  ("p5-1", "organizar", "Causas: infarto, arritmias, compressão extrínseca (tamponamento), obstrução da via de saída.", "lâmina 6; Robbins tabela 4-3", ["cardiogenic"], "k-cardiogenico-causas"),
  ("p5-2", "distinguir", "Tamponamento: PVC alta porque o sangue volta mas não enche; hipovolêmico: PVC baixa por falta de sangue.", "transcrição p.10", ["tamponade"], "k-tamponamento-pvc"),
  ("p5-3", "explicar", "Ciclo vicioso: disfunção → hipotensão → menor perfusão coronariana → isquemia → mais disfunção.", "lâminas 7–8; transcrição p.12", ["coronary perfusion"], "k-ciclo-cardiogenico"),
  ("p5-4", "e-se", "TEP maciço causa choque obstrutivo/cardiogênico; descompensado com hipotensão, lactato e falência de órgãos.", "prova 2025 P4 1.6; Robbins tabela 4-3", ["pulmonary embolism"], "k-tep-choque"),
  ("p5-5", "explicar", "Obstrução da via de saída (estenose aórtica): volume residual alto, fração de ejeção baixa, dilatação do ventrículo.", "lâmina 6; transcrição p.10", ["aortic stenosis"], "k-estenose-aortica"),
 ]),
 ("Choque séptico: frequência e mecanismos", "9-10", [
  ("p6-1", "decorar", "Choque séptico é a principal causa de morte em UTI, mortalidade alta.", "lâmina 9; Robbins p.129", ["septic"], "k-septico-uti"),
  ("p6-2", "explicar", "Exige infecção disseminada (Gram+, Gram–, fungos); infecção localizada é compensada.", "lâmina 10; transcrição p.14; Robbins p.130", ["gram-positive"], "k-septico-disseminada"),
  ("p6-3", "explicar", "Endotélio ativado: trombose, aumento de permeabilidade e vasodilatação por NO.", "lâmina 10; Robbins p.130–131; cruzadas 28", ["nitric oxide"], "k-endotelio-septico"),
  ("p6-4", "explicar", "Hiperglicemia por gliconeogênese e resistência à insulina, que reduz a função do neutrófilo.", "lâmina 10; Robbins p.131", ["hyperglycemia"], "k-hiperglicemia"),
  ("p6-5", "e-se", "Insuficiência adrenal relativa depois do surto inicial de corticoide.", "lâmina 10; Robbins p.131", ["adrenal"], "k-adrenal-insuf"),
  ("p6-6", "explicar", "Imunossupressão contra-regulatória (IL-10, sTNFR, apoptose de linfócitos).", "lâmina 10; apostila Aula 13; cruzadas 29; prova 2017 P4 3.2", ["IL-10"], "k-imunossupressao"),
  ("p6-7", "decorar", "Sepse = SIRS por infecção; choque séptico = hipotensão que persiste apesar de volume.", "Bibliografia I tabela 1", ["hypotension"], "k-sirs-sepse"),
  ("p6-9", "distinguir", "Corticoide no choque séptico: dose fisiológica corrige a insuficiência adrenal relativa e o tônus vascular; dose alta aprofunda a imunossupressão.", "objetivo e-Disciplinas 6; lâmina 10; Robbins p.131", ["corticosteroids"], "k-corticoide"),
  ("p6-8", "explicar", "Produtos microbianos ativam o complemento; C3a e C5a ajudam a ativar o endotélio.", "lâmina 10; prova 2017 P4 3.2", ["complement"], "k-complemento"),
 ]),
 ("Integração imunológica: LPS e dose", "11-16", [
  ("p7-1", "explicar", "LPS dos Gram-negativos ativa a imunidade inata pelo TLR4 (com CD14) e libera IL-1 e TNF.", "lâmina 11; Bibliografia II; prova 2017 P4 3.2", ["tnf"], "k-lps-tlr4"),
  ("p7-2", "decorar", "TNF e IL-1 sobem primeiro e a IL-6 depois.", "lâmina 12 (curva)", ["IL-6"], "k-citocinas-ordem"),
  ("p7-3", "distinguir", "LPS: pouco = inflamação local; moderado = febre, neutrofilia, fase aguda, hipercoagulabilidade; muito = choque séptico.", "lâminas 14–15; apostila Aula 13", ["fever"], "k-lps-dose"),
  ("p7-4", "organizar", "LPS em grande quantidade: vasodilatação sistêmica, queda da contratilidade, SARA, CIVD.", "lâmina 14; prova 2016 P2 4.6", ["contractility"], "k-lps-dose"),
  ("p7-5", "explicar", "A hipoperfusão gera necrose, DAMPs e mais inflamação: o choque séptico se autoperpetua.", "lâmina 16; transcrição p.16–18; prova 2024 P4 2.5", ["DAMPs"], "k-autoperpetuacao"),
  ("p7-6", "explicar", "Falência de múltiplos órgãos é o desfecho do choque séptico.", "lâminas 13, 16; cruzadas 2", ["organ"], "k-autoperpetuacao"),
 ]),
 ("Órgãos e morfologia do choque", "17-21", [
  ("p8-1", "explicar", "Pulmão do séptico: edema exsudativo, membranas hialinas, dano alveolar difuso (SARA).", "lâminas 17–19; transcrição p.20–22; Robbins p.132; cruzadas 8", ["diffuse alveolar damage"], "k-pulmao-dad"),
  ("p8-2", "distinguir", "Edema pulmonar hidrostático no cardiogênico × por permeabilidade no séptico.", "transcrição p.20; prova 2024 P4 2.6", ["edema"], "k-edema-tipos"),
  ("p8-3", "explicar", "Rim: necrose tubular aguda (células sem núcleo), sem reabsorção → oligúria/anúria.", "lâminas 17, 20; transcrição p.24; Robbins p.132; cruzadas 15", ["acute tubular necrosis"], "k-nta"),
  ("p8-4", "explicar", "Baço séptico: esplenite por excesso de neutrófilos, baço amolecido.", "lâmina 17; transcrição p.20", ["spleen"], "k-esplenite"),
  ("p8-5", "explicar", "Adrenal: depleção de lipídios corticais (síntese de esteroides); CIVD pode causar hemorragia (Waterhouse-Friderichsen).", "lâminas 17, 21; transcrição p.20, 26; Robbins p.131–132", ["Waterhouse-Friderichsen"], "k-adrenal-morfo"),
  ("p8-6", "decorar", "O pulmão é raramente lesado no hipovolêmico puro (resistente à hipóxia).", "Robbins p.132", ["lung"], "k-pulmao-hipovolemico"),
 ]),
 ("CIVD: definição e coagulação", "22-24", [
  ("p9-1", "distinguir", "CIVD é distúrbio trombo-hemorrágico sempre secundário: microtrombos difusos e depois hemorragia.", "lâmina 22; transcrição p.28; cruzadas 17", ["DIC"], "k-civd-def"),
  ("p9-2", "explicar", "CIVD é coagulopatia de consumo de plaquetas e fatores.", "lâmina 22; transcrição p.38; cruzadas 23", ["consumption"], "k-consumo"),
  ("p9-3", "decorar", "Trombina converte fibrinogênio em fibrina; plasmina degrada fibrina; proteínas C e S anticoagulam.", "lâmina 24", ["depletion"], "k-coag-revisao"),
  ("p9-4", "explicar", "Fatores são produzidos no fígado e no sistema fagocítico mononuclear; a produção não acompanha o consumo.", "lâmina 24", ["liver"], "k-fatores-figado"),
 ]),
 ("CIVD: patogênese", "25-28", [
  ("p10-1", "organizar", "Gatilhos: fatores tromboplásticos (muco de adenocarcinoma, placenta, leucemia, endotoxina) e lesão endotelial difusa (lúpus, queimadura, meningococo).", "lâmina 25; transcrição p.34–36; prova 2016 P2 4.4; cruzadas 13, 19", ["tissue factor"], "k-civd-gatilhos"),
  ("p10-2", "explicar", "Na endotoxemia monócitos e endotélio expressam fator tecidual; IL-1/TNF baixam trombomodulina e proteína C.", "lâmina 27; transcrição p.40; Bibliografia II", ["thrombomodulin"], "k-civd-endotoxina"),
  ("p10-3", "e-se", "Consumo supera a reposição: plaquetopenia, fatores baixos, hemorragia com lesão endotelial mantida.", "lâmina 28; transcrição p.38; prova 2016 P2 4.5", ["bleeding"], "k-civd-hemorragia"),
  ("p10-4", "organizar", "Eventos trombóticos (isquemia) e hemorrágicos (petéquias, equimoses).", "lâmina 28; cruzadas 12", ["microthrombi"], "k-civd-eventos"),
  ("p10-5", "explicar", "Fibrinólise gera PDF/D-dímero que anticoagulam e favorecem o sangramento.", "lâmina 26; Bibliografia II; cruzadas 27", ["D-dimer"], "k-civd-fibrinolise"),
  ("p10-6", "explicar", "Fibrina nos capilares fragmenta hemácias: anemia hemolítica microangiopática (esquizócitos).", "lâmina 26; Bibliografia II", ["schistocytes"], "k-civd-maha"),
  ("p10-7", "decorar", "Laboratório: plaquetas baixas, TP/TTPa longos, fibrinogênio baixo, D-dímero alto.", "Bibliografia II", ["PT"], "k-civd-lab"),
  ("p10-8", "explicar", "Tratar a causa de base (antibiótico) e repor se sangrar.", "transcrição p.44; Bibliografia II", ["underlying"], "k-civd-tto"),
  ("p10-9", "e-se", "Com plaquetas e fatores consumidos, uma lesão vascular nova não é selada: hemorragia.", "lâmina 28; prova 2016 P2 4.5", ["consumed"], "k-civd-nao-sela"),
 ]),
 ("CIVD: morfologia", "29-33", [
  ("p11-1", "explicar", "Microtrombos de fibrina em capilares de pulmão, cérebro, rim e coração.", "lâminas 31–33; transcrição p.48–50; Robbins p.132", ["microthrombi"], "k-civd-microtrombos"),
  ("p11-2", "e-se", "Trombos glomerulares levam a insuficiência renal.", "lâmina 33; transcrição p.52", ["glomerular"], "k-civd-rim"),
  ("p11-3", "decorar", "Petéquias em serosas e pele e púrpura refletem o consumo.", "lâminas 29–30; transcrição p.46", ["purpura"], "k-civd-peteq"),
 ]),
]
itens = [it for _, _, its in PASSOS for it in its]
NOVOS = {"p5-5", "p6-8", "p9-4", "p10-9", "p6-9"}
base = "do choque e da CIVD, base de clínica médica, UTI e das próximas UCs de cardiologia e infectologia"
comp = json.load(open(H / "compreensao-aula.json"))
mapa = {"objetivos_da_aula": comp["o_que_a_aula_ensina"],
        "cronograma": {"aulas_vizinhas": ["69 Hemostasia, trombose, embolia e infarto", "64 Hipersensibilidade", "62 Inflamação"],
                       "conferido": "pasta da turma (Aula 16) e cronograma UC03 P4: depois da hemostasia; a CIVD foi adiada da 69 para cá."},
        "passos": [{"passo": t, "laminas": l, "itens": [{"id": i, "tipo": tp, "o_que": o, "fonte": f, "termos": te, "cards": [k]} for i, tp, o, f, te, k in its]} for t, l, its in PASSOS],
        "fora": [{"o_que": "Conduta de UTI (vasopressores, metas de PAM, bundles da sepse)", "porque": "clínica", "motivo": "a aula é patologia geral; o vídeo do Armando só calibra"}],
        "extras_fora_da_aula": [], "revisao": ""}
json.dump(mapa, open(H / "mapa-de-profundidade.json", "w"), ensure_ascii=False, indent=1)
mot = {"_como": "F-20261023-CLAUDE-04: cada conceito que Davi precisa reconstruir; congelado na E3",
       "motivacoes": [{"id": f"m{n}", "item_mapa": i, "reconstruir": o, "por_que_dura": f"Passo '{t}' {base}; {f}.", "depois_de": "", "atendida_por": [k]}
                      for n, (t, (i, tp, o, f, te, k)) in enumerate(sorted(((t, it) for t, _, its in PASSOS for it in its), key=lambda x: x[1][0] in NOVOS), 1)]}
json.dump(mot, open(H / "motivacoes.json", "w"), ensure_ascii=False, indent=1)
TIT = {2: "Definições", 3: "Tabela hemodinâmica por tipo", 4: "Estágios", 5: "Choque hipovolêmico", 6: "Choque cardiogênico: causas", 7: "Disfunção miocárdica (figura)",
       8: "Ciclo vicioso do cardiogênico (figura)", 9: "Choque séptico: frequência", 10: "Choque séptico: mecanismos", 11: "LPS e TLR4", 12: "Curva LPS, TNF, IL-1, IL-6 (figura)",
       13: "Robbins fig. 4-20 (figura)", 14: "LPS moderado × grande", 15: "Quantidades de LPS (figura)", 16: "Amplificação isquêmica (figura)", 17: "Alterações em órgãos",
       18: "Alvéolo normal × inflamado (figura)", 19: "Pulmão de choque (figura)", 20: "Rim: necrose tubular (figura)", 21: "Adrenal hemorrágica (figura)", 22: "CIVD: definição",
       23: "CIVD (figura)", 24: "Coagulação", 25: "Patogênese: gatilhos", 26: "Patogênese (fluxograma)", 27: "Endotoxina e fator tecidual", 28: "Eventos trombóticos e hemorrágicos",
       29: "Púrpura na pele (figura)", 30: "Petéquias no coração (figura)", 31: "Trombo em capilar pulmonar (figura)", 32: "Trombos no cérebro (figura)", 33: "Trombos glomerulares e miocárdicos (figura)"}
POR = {}
for t, l, its in PASSOS:
    a, _, z = l.partition("-"); a, z = int(a), int(z or a)
    for n, it in enumerate(its):
        POR.setdefault(a + min(n * (z - a + 1) // max(len(its), 1), z - a), []).append(it)
for s in range(2, 34):
    if s not in POR:
        POR[s] = [next(its for t, l, its in PASSOS if int(l.split("-")[0]) <= s <= int(l.split("-")[-1]))[0]]
slides = [(1, "capa", "Capa", [])] + [(s, "conteudo", TIT[s], [(f"s{s}-{n}", it[2][:90], it[5]) for n, it in enumerate(POR[s])]) for s in range(2, 34)] + [(34, "capa", "Lâmina final sem conteúdo", [])]
inv = ['"""Inventário da 70 Choque e CIVD (UC03 P4, Patologia), gerado por planejar.py (E3)."""', 'PREFIXO = "pt70"', 'AULA = "70 Choque e CIVD (UC03 P4)"', 'EXC = "EXC: "', "SLIDES = ["]
inv += [f" {x!r}," for x in slides] + ["]", "JUSTIFICATIVAS = {}",
        f"CAPITULO = [('Robbins cap. 4 pp. 129–133', {[(i[0], i[2][:80], i[5]) for i in itens if 'Robbins' in i[3]]!r})]",
        f"EXERCICIOS = [('Provas UC03 (pat-14)', {[(i[0], i[2][:80], i[5]) for i in itens if 'prova' in i[3]]!r}), ('Palavras-cruzadas da aula', {[(i[0], i[2][:80], i[5]) for i in itens if 'cruzadas' in i[3] and 'prova' not in i[3]]!r})]"]
(H / "inventario.py").write_text("\n".join(inv) + "\n")
json.dump({"ciclo": "básico", "justificativa": "Aula de patologia geral: o que é choque, por que cada tipo tem seu perfil, como evolui, a patogenia do séptico e a CIVD como complicação. Clínica só para ancorar o princípio.",
           "clinica_lateral": [], "clinica_e_tema": False, "motivo_tema": "", "ordem_da_fala": [[1, 34]], "historia": comp["o_que_a_aula_ensina"],
           "cards_de_conexao": [], "uso_das_fontes": {}, "provas": []}, open(H / "escopo.json", "w"), ensure_ascii=False, indent=1)
L = [{"fonte": "lamina", "ref": s, "item": f"Lâmina {s}: {TIT[s]}", "cards": sorted({it[5] for it in POR[s]})} for s in range(2, 34)]
REMAP = {17: ["k-esplenite", "k-adrenal-morfo", "k-pulmao-dad", "k-nta"], 6: ["k-cardiogenico-causas", "k-tamponamento-pvc", "k-estenose-aortica"], 8: ["k-ciclo-cardiogenico"], 10: ["k-septico-disseminada", "k-endotelio-septico", "k-hiperglicemia", "k-complemento"],
         14: ["k-lps-dose"], 18: ["k-pulmao-dad"], 19: ["k-pulmao-dad"], 20: ["k-nta"], 21: ["k-adrenal-morfo"], 24: ["k-coag-revisao", "k-fatores-figado"], 28: ["k-civd-hemorragia", "k-civd-eventos", "k-civd-nao-sela"],
         29: ["k-civd-peteq"], 30: ["k-civd-peteq"], 31: ["k-civd-microtrombos"], 32: ["k-civd-microtrombos"], 33: ["k-civd-rim", "k-civd-microtrombos"]}
for _l in L:
    if _l["ref"] in REMAP: _l["cards"] = sorted(set(_l["cards"]) | set(REMAP[_l["ref"]])) if _l["ref"] in (6, 10, 24, 28) else REMAP[_l["ref"]]
CR = {"1 hipovolêmico (queimaduras)": ["k-hipovolemico-causas"], "3 acidose": ["k-progressiva-acidose"], "6 taquicardia": ["k-compensacao"], "8 dano alveolar": ["k-pulmao-dad"],
      "2 falência de órgãos": ["k-autoperpetuacao"], "4 célula (monócito/macrófago)": ["k-lps-tlr4"], "5 neurogênico": ["k-neurogenico"], "7 vasoconstrição": ["k-compensacao"],
      "9 irreversível": ["k-irreversivel"], "10 renina/aldosterona": ["k-compensacao"], "11 anafilático": ["k-anafilatico"], "12 trombose": ["k-civd-eventos"], "13 meningococcemia": ["k-civd-gatilhos"],
      "14 hipotensão": ["k-perfil-cardiogenico"], "15 necrose tubular": ["k-nta"], "16 capilar": ["k-civd-microtrombos"], "17 secundária": ["k-civd-def"], "18 hipóxia (progressiva)": ["k-progressiva-acidose"],
      "19 fator tecidual": ["k-civd-gatilhos"], "20 choque (hipóxia)": ["k-choque-def"], "21 simpático": ["k-compensacao"], "22 débito reduzido": ["k-perfil-cardiogenico"], "23 depleção": ["k-consumo"],
      "24 débito aumentado": ["k-perfil-septico"], "25 cardiogênico": ["k-perfil-cardiogenico"], "26 excessiva": ["k-lps-dose"], "27 fibrinólise": ["k-civd-fibrinolise"], "28 vasodilatação": ["k-endotelio-septico"], "29 imunossupressão": ["k-imunossupressao"]}
L += [{"fonte": "apostila", "ref": f"palavras-cruzadas {r}", "item": "Palavras-cruzadas da aula (gabarito), " + r, "cards": c} for r, c in CR.items()]
PV = {"2025 P4 1.6": ("TEP maciço: choque obstrutivo/cardiogênico, fase descompensada", ["k-tep-choque", "k-estagios"]), "2024 P4 2.5": ("Necrose maciça por quimioterapia → DAMPs → choque distributivo", ["k-autoperpetuacao", "k-distributivos"]),
      "2024 P4 2.6": ("Distributivo: RVP baixa, DC alto, FC alta, PVC baixa; edema por permeabilidade", ["k-perfil-septico", "k-edema-tipos"]), "2023 P2 1.9": ("AINE e febre (eco)", None),
      "2019 P4 2.16": ("Cardiogênico × séptico em fisiopatologia", ["k-tipos-componente", "k-perfil-cardiogenico", "k-perfil-septico"]), "2018 P4 2.3": ("Distributivo × hipovolêmico/cardiogênico", ["k-distributivos", "k-tipos-componente"]),
      "2017 P4 3.1": ("Fase compensada: FC, SRAA, retenção", ["k-compensacao", "k-estagios"]), "2017 P4 3.2": ("Papel do sistema imune e da regulação na sepse", ["k-lps-tlr4", "k-imunossupressao"]),
      "2016 P2 4.3": ("Choque séptico em fase irreversível (anúria, falência)", ["k-irreversivel", "k-estagios"]), "2016 P2 4.4": ("CIVD: trombos em capilares; lesão endotelial por meningococo", ["k-civd-gatilhos", "k-civd-microtrombos"]),
      "2016 P2 4.5": ("Hemorragia cerebral por consumo de plaquetas e fatores", ["k-civd-hemorragia"]), "2016 P2 4.6": ("Séptico inicial: vasodilatação e DC aumentado", ["k-perfil-septico", "k-lps-dose"])}
OBJ = [("Definir choque e sua relação com a perfusão tecidual", ["k-choque-def", "k-choque-causas"]),
 ("Efeitos sobre volume e débito nos choques cardiogênico, hemorrágico e distributivo", ["k-tipos-componente", "k-perfil-hipovolemico", "k-perfil-cardiogenico", "k-perfil-septico"]),
 ("Dois tipos de choque distributivo e suas características", ["k-distributivos", "k-neurogenico", "k-anafilatico"]),
 ("Três fatores contribuintes do choque séptico", ["k-endotelio-septico", "k-hiperglicemia", "k-adrenal-insuf", "k-imunossupressao", "k-complemento"]),
 ("Endotoxina, falência de órgãos, perfusão, febre e ativação endotelial", ["k-lps-tlr4", "k-lps-dose", "k-autoperpetuacao"]),
 ("Pontos positivos e negativos do corticoide no choque séptico", ["k-corticoide", "k-adrenal-insuf"]),
 ("Três fases evolutivas do choque com uma característica de cada", ["k-estagios", "k-compensacao", "k-progressiva-acidose", "k-irreversivel"]),
 ("Três alterações sistêmicas do choque em diferentes tecidos", ["k-pulmao-dad", "k-nta", "k-esplenite", "k-adrenal-morfo"]),
 ("Definir CIVD e por que é secundária", ["k-civd-def"]),
 ("Três mecanismos de ativação endotelial que levam à CIVD", ["k-civd-gatilhos", "k-civd-endotoxina"]),
 ("Três situações clínicas com CIVD", ["k-civd-gatilhos"]),
 ("Cadeia evolutiva de eventos da CIVD", ["k-civd-hemorragia", "k-civd-eventos", "k-civd-fibrinolise"]),
 ("Plaquetas, função plaquetária e PDF na CIVD", ["k-civd-lab", "k-civd-fibrinolise"]),
 ("Uma alteração clínica e uma microscópica da CIVD", ["k-civd-peteq", "k-civd-microtrombos"]),
 ("Por que a CIVD é coagulopatia de consumo", ["k-consumo", "k-civd-nao-sela"])]
L += [{"fonte": "apostila", "ref": f"objetivo {n}", "item": o, "cards": c} for n, (o, c) in enumerate(OBJ, 1)]
for ref, (it, c) in PV.items():
    L.append({"fonte": "prova", "ref": ref, "item": it, **({"cards": c} if c else {"motivo": "eco: febre e AINE são da aula de inflamação"})})
for i in itens:
    if "Robbins" in i[3]:
        L.append({"fonte": "livro", "ref": "Robbins " + i[3].split("Robbins ")[1].split(";")[0], "item": i[2][:120], "cards": [i[5]]})
L.append({"fonte": "livro", "ref": "Bibliografia II (Hook & Abrams)", "item": "FT em monócitos, queda de anticoagulantes, PAI-1, laboratório", "cards": ["k-civd-endotoxina", "k-civd-lab", "k-civd-maha"]})
L.append({"fonte": "livro", "ref": "Bibliografia I (Artero)", "item": "SIRS, sepse, sepse grave, choque séptico", "cards": ["k-sirs-sepse"]})
L.append({"fonte": "video", "ref": "Armando Approach to Shock", "item": "PAM = DC × RVP; tipos", "cards": ["k-pam", "k-distributivos"]})
FALA = {4: (2, 3), 6: (3,), 8: (5,), 10: (6,), 12: (7, 8), 14: (10,), 16: (13,), 18: (16,), 20: (17,), 22: (18, 19), 24: (20,), 26: (21,), 28: (22,), 30: (23,),
        32: (24,), 34: (25,), 36: (25,), 38: (26,), 40: (27,), 42: (28,), 44: (29,), 46: (30,), 48: (31,), 50: (32,), 52: (33,)}
import re as _re
_tr = (H / "fontes" / "transcricao.txt").read_text(encoding="utf-8")
for _m in _re.finditer(r"===== página (\d+) =====\n(.*?)(?=\n===== página |\Z)", _tr, _re.S):
    _p = int(_m.group(1))
    if len(_m.group(2).split()) >= 40:
        _sl = FALA.get(_p) or FALA.get(_p + 1) or FALA.get(_p - 1)
        L.append({"fonte": "transcricao", "ref": str(_p), "item": f"Fala p.{_p}: " + " ".join(_m.group(2).split()[:14]), "cards": sorted({it[5] for s in _sl for it in POR[s]})})
json.dump({"_como": "F-20261110-CLAUDE-01: fontes cruzadas da 70 (E3); chaves k-* trocadas pelas reais na E5", "linhas": L}, open(H / "matriz-fontes.json", "w"), ensure_ascii=False, indent=1)
print(len(itens), "itens;", len({i[5] for i in itens}), "chaves;", len(L), "linhas na matriz")
