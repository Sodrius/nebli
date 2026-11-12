"""E5 da 70: cobertura.tsv, decisoes.json, tipos.tsv, REVISAO-AUTORAIS-gerado.md, imagens-batem.json e mapa/motivações/matriz/inventário
com as chaves reais do plano. Rodar depois do build (e o build de novo, para a busca entrar no campo dos autorais)."""
import json, pathlib, re

H = pathlib.Path(__file__).parent
plan = json.load(open(H / "plan.json"))
E = {e["key"]: e for e in plan["entries"]}
SRC = {str(v.get("source_nid")): f"sh-{k}" for k, v in plan["compartilhados"].items() if v.get("source_nid")}
r = lambda nid: (f"ak{nid}" if f"ak{nid}" in E else SRC.get(str(nid), f"ak{nid}"))
lid = {}
if (H / "busca/semantica.jsonl").exists():
    for l in open(H / "busca/semantica.jsonl"):
        d = json.loads(l)
        hs = sorted([h for h in d.get("top", []) if h.get("acervo") in ("AnKing", "NEBLI-vivo")], key=lambda h: -h.get("sim", 0))
        lid[d["chave"]] = [str(h["nid"]) for h in hs][:4]
BUSCA = "Busca nos três caminhos (seções First Aid de choque, endotoxina, CIVD, SARA, NTA e Waterhouse; palavra-chave em AnKing e externos; significado em todos os acervos e NEBLI vivo, 11/11): "
MEC, EX_MEC, AN_MEC = "causa → mecanismo → consequência", "1791631347467", "1791631345113"
ORGZ, EX_ORG, AN_ORG = "conjunto organizado", "1792787420154", "1793784421465"
FATO, EX_FATO, AN_FATO = "fato-chave situado", "1791023354943", "1791627549152"
S2 = "os candidatos próximos (1557254707574, 1550333588033, 1557739493988, 1667253763586, 1580505173098, 1530914807960) são Only_Step_2"
A = {  # chave: (conceito, fonte, decora, decisão, princípio, tipo_info)
 "k-choque-causas": ("Hipotensão por débito ou volume efetivo", "lâmina 2", "effective circulating volume", "AnKing 1472161006747 define choque por perfusão, sem as duas causas da hipotensão que a lâmina 2 dá", "Choque baixa a pressão por queda do débito ou do volume circulante efetivo", MEC),
 "k-tipos-componente": ("Conteúdo, bomba e continente", "lâmina 3; transcrição p.4", "hypovolemic", "AnKing lista causas de cada tipo (1472161014695, 1472161040604, 1472161073961) sem o eixo conteúdo/bomba/continente da fala; " + S2, "Cada tipo de choque nasce de uma parte da circulação", ORGZ),
 "k-cardiogenico-congestao": ("Cardiogênico: PVC alta", "transcrição p.4", "central venous", "1557254707574 dá CVP aumentada no cardiogênico mas é Only_Step_2 e sem o mecanismo (SRAA devolve volume a coração que não bombeia)", "No cardiogênico o volume retido congestiona o sistema venoso", MEC),
 "k-fc-consequencia": ("FC é consequência", "transcrição p.4", "diastole", "Busca: nenhum AnKing diz que a frequência é sempre compensatória nem o limite diastólico", "A frequência cardíaca no choque é sempre adaptação", MEC),
 "k-neurogenico": ("Neurogênico: perda do tônus", "lâmina 3; transcrição p.6", "vasomotor tone", "1472161094503 dá só o débito baixo; 1530550011857 e 1536163199972 são Only_Step_2", "Lesão medular dilata vasos por perda do tônus simpático", MEC),
 "k-anafilatico": ("Anafilático: tipo I", "transcrição p.4; Robbins p.129", "IgE", "Busca: AnKing de anafilaxia trata epinefrina (1477011883318) e hipersensibilidade; nenhum o põe como choque distributivo", "Anafilaxia é choque distributivo por hipersensibilidade tipo I", MEC),
 "k-estagios": ("Três estágios", "lâmina 4; Robbins p.132", "nonprogressive", "Busca: nenhum AnKing dos estágios do choque", "O choque evolui de compensado a progressivo e irreversível", ORGZ),
 "k-compensacao": ("Compensação neuro-humoral", "lâmina 4; prova 2017 P4 3.1", "renin-angiotensin-aldosterone", "Busca: nenhum AnKing dos mecanismos compensatórios do choque", "Reflexos neuro-humorais mantêm a pressão no choque inicial", MEC),
 "k-areas-privilegiadas": ("Áreas privilegiadas", "lâmina 4; Robbins p.132", "sympathetic", "Busca: nenhum AnKing", "Coração e cérebro mantêm fluxo no choque compensado", MEC),
 "k-progressiva-acidose": ("Acidose da fase progressiva", "lâmina 4; Robbins p.132", "lactic acidosis", "Busca: nenhum AnKing", "A acidose lática tira o tônus arteriolar e o sangue se represa", MEC),
 "k-irreversivel": ("Fase irreversível", "Robbins p.132; prova 2016 P2 4.3", "anuria", "Busca (irreversible shock) só devolveu IAM e síndrome compartimental", "Na fase irreversível a lesão celular impede sobreviver", MEC),
 "k-hipovolemico-precarga": ("Pré-carga baixa", "transcrição p.8", "Frank-Starling", "1580505173098 (débito cai por pré-carga baixa) é Only_Step_2; 1472161020896 dá só PCWP", "Perda de volume reduz pré-carga e volume sistólico", MEC),
 "k-tamponamento-pvc": ("Tamponamento: PVC alta", "transcrição p.10", "high", "1667253763586 (obstrutivo com CVP alta) é Only_Step_2 e sem o contraste com o hipovolêmico", "No tamponamento o sangue volta mas não enche o coração", MEC),
 "k-ciclo-cardiogenico": ("Ciclo vicioso do cardiogênico", "lâminas 7–8; transcrição p.12", "coronary perfusion", "Busca: nenhum AnKing do ciclo hipotensão → perfusão coronária → isquemia", "A hipotensão do cardiogênico agrava a isquemia do próprio coração", MEC),
 "k-septico-uti": ("Séptico na UTI", "lâmina 9; Robbins p.129", "intensive care", "Busca: nenhum AnKing", "O séptico é a principal causa de morte em UTI", FATO),
 "k-septico-disseminada": ("Infecção disseminada", "lâmina 10; transcrição p.14", "disseminated", "Busca: AnKing dá sepse por Gram-negativo (1474059980809) sem exigir infecção disseminada nem citar Gram-positivo e fungo", "O choque séptico exige infecção sistêmica", MEC),
 "k-endotelio-septico": ("Endotélio ativado", "lâmina 10; Robbins p.130–131", "thrombosis", "Busca: nenhum AnKing reúne as três consequências do endotélio ativado na sepse", "O endotélio ativado explica trombose, edema e hipotensão", ORGZ),
 "k-hiperglicemia": ("Hiperglicemia da sepse", "lâmina 10; Robbins p.131", "neutrophil", "Busca: nenhum AnKing", "Sepse causa hiperglicemia que piora o neutrófilo", MEC),
 "k-adrenal-insuf": ("Insuficiência adrenal relativa", "lâmina 10; Robbins p.131", "adrenal insufficiency", "1530914807960 é Only_Step_2 e é caso clínico; 1585758201995 cobra a hemorragia, não a insuficiência funcional", "Sepse leva a insuficiência adrenal relativa", MEC),
 "k-imunossupressao": ("Imunossupressão", "lâmina 10; prova 2017 P4 3.2; cruzadas 29", "immunosuppression", "Busca: nenhum AnKing de imunossupressão na sepse", "A contra-regulação imune deixa o séptico imunossuprimido", MEC),
 "k-citocinas-ordem": ("Ordem das citocinas", "lâmina 12", "IL-6", "1500571909097 lista as três citocinas sem a sequência temporal da curva", "TNF e IL-1 precedem a IL-6", FATO),
 "k-estenose-aortica": ("Obstrução da via de saída", "lâmina 6; transcrição p.10", "residual volume", "Busca: nenhum AnKing", "Na obstrução da saída sobra volume residual e a fração de ejeção cai", MEC),
 "k-complemento": ("Complemento na sepse", "lâmina 10; prova 2017 P4 3.2", "complement", "Busca: 1500572318680 cobra LPS → complemento, não o elo com o endotélio", "Complemento ativado ajuda a ativar o endotélio", MEC),
 "k-fatores-figado": ("Onde se produzem os fatores", "lâmina 24", "mononuclear phagocyte", "Busca: nenhum AnKing", "Fígado e SFM produzem fatores; a produção não acompanha o consumo", MEC),
 "k-civd-nao-sela": ("Lesão nova não coagula", "lâmina 28; prova 2016 P2 4.5", "consumed", "Busca: 1474059969452 diz só que o consumo causa sangramento", "Sem plaquetas e fatores, lesão nova não sela", MEC),
 "k-corticoide": ("Corticoide no choque séptico", "objetivo e-Disciplinas 6; lâmina 10", "immunosuppression", "Busca: nenhum AnKing de corticoide no choque séptico além da insuficiência adrenal", "Dose fisiológica corrige a insuficiência adrenal relativa sem aprofundar a imunossupressão", MEC),
 "k-sirs-sepse": ("Choque séptico: hipotensão apesar de volume", "lâmina 9; Bibliografia I tabela 1", "hypotension", "Busca: 1552605404493 traz oito limiares de SIRS que a aula não ensina", "Choque séptico é sepse com hipotensão que persiste apesar de volume", FATO),
 "k-lps-dose": ("Efeito pela dose", "lâminas 14–15", "local inflammation", "Busca: nenhum AnKing do efeito dose-dependente do LPS", "A mesma resposta protege em dose baixa e mata em dose alta", ORGZ),
 "k-autoperpetuacao": ("Autoperpetuação", "lâmina 16; transcrição p.16; prova 2024 P4 2.5", "necrosis", "Busca: nenhum AnKing", "Necrose por hipoperfusão realimenta a inflamação", MEC),
 "k-esplenite": ("Esplenite séptica", "lâmina 17; transcrição p.20", "neutrophils", "Busca: nenhum AnKing", "Neutrófilos amolecem o baço séptico", MEC),
 "k-adrenal-morfo": ("Depleção lipídica adrenal", "lâminas 17 e 21; Robbins p.132", "lipids", "Busca: AnKing só tem Waterhouse (hemorragia); nada da depleção lipídica do córtex", "O córtex adrenal gasta lipídios para fazer corticoide no choque", MEC),
 "k-civd-gatilhos": ("Gatilhos da CIVD", "lâmina 25; prova 2016 P2 4.4", "thromboplastic", "AnKing dá cada causa solta (1474059992945, 1474059977107, 1474059996043, 1474059980809) sem os dois mecanismos da lâmina", "A CIVD começa por substância tromboplástica ou lesão endotelial", ORGZ),
 "k-civd-fibrinolise": ("Fibrinólise e sangramento", "lâmina 26; Bibliografia II", "fibrin degradation", "1473995163159 é a cascata normal; nenhum AnKing diz que os PDF da CIVD anticoagulam", "Os produtos de degradação da fibrina somam ao consumo no sangramento", MEC),
 "k-civd-endotoxina": ("Freio anticoagulante", "lâmina 27; transcrição p.40", "thrombomodulin", "Busca: nenhum AnKing de citocinas reduzindo trombomodulina/proteína C", "Citocinas aceleram a coagulação e tiram o freio", MEC),
 "k-civd-peteq": ("Petéquias e equimoses", "lâminas 29–30", "petechiae", "AnKing de petéquias é dos distúrbios plaquetários em geral (1473986144525) e da LMA, não da morfologia da CIVD", "O consumo deixa petéquias e equimoses", FATO),
 "k-civd-microtrombos": ("Microtrombos de fibrina", "lâminas 31–33; prova 2016 P2 4.4", "capillaries", "1474059967657 dá microtrombos com isquemia, sem a morfologia em capilares de vários órgãos e o porquê do consumo", "A marca microscópica da CIVD são microtrombos capilares", FATO),
 "k-civd-rim": ("Trombos glomerulares", "lâmina 33; transcrição p.52", "glomerular", "Busca devolveu SHU e síndrome nefrótica; nenhum de trombos glomerulares na CIVD", "Trombos glomerulares levam a insuficiência renal", MEC),
}
ITEM = {it["cards"][0]: it["id"] for p in json.load(open(H / "mapa-de-profundidade.json"))["passos"] for it in p["itens"] if it["cards"]}
cob = ["chave\tconceito\tfonte_aula\tveredito\tlidos\tdecora\tdecisao"]
dec, tip, rev = {}, ["chave\ttipo\tprincipio\tvisual\tpapel"], ["# Revisão dos autorais — 70 Choque e CIVD", ""]
for k, e in E.items():
    txt = e["fields"].get("Text", ""); ans = re.findall(r"\{\{c\d+::([^}:]+)", txt)
    vis = "sim" if "<img" in json.dumps(e["fields"]) else "nao"
    if k in A:
        c, f, deco, d, pr, ti = A[k]
        assert any(deco in a for a in ans), (k, deco, ans)
        ex, an = {MEC: (EX_MEC, AN_MEC), ORGZ: (EX_ORG, AN_ORG), FATO: (EX_FATO, AN_FATO)}[ti]
        cob.append(f"{k}\t{c}\t{f}\tlacuna\t{','.join(lid.get(k, [])[:4])}\t{deco}\t{BUSCA}{d}")
        dec[k] = ["lacuna", BUSCA + d]
        tip.append(f"{k}\t{'comparacao' if ti == ORGZ else 'mecanismo' if ti == MEC else 'fato-chave'}\t{pr}\t{vis}\tlacuna")
        par = {MEC: "§A", ORGZ: "§C", FATO: "§E"}[ti]
        rev.append(f"- {k} — par: {par}; tipo-informacao: {ti}; ensina: {pr}; EXEMPLAR {ex}; semelhança: {'uma linha por item com o critério visível' if ti == ORGZ else 'contexto visível e o alvo no cloze'}; adaptação: conteúdo da aula 70 ({f}); ANTI {an}; decora: {deco} — ok")
    else:
        cob.append(f"{k}\t{e.get('alvo','')}\t{e.get('evid','')}\tcoberto\t\t{ans[0] if ans else ''}\tacervo: entra")
        tip.append(f"{k}\tfato-chave\tPrincípio da {e.get('evid','').lower()}: {e.get('alvo','')}\t{vis}\t")
for k, v in plan["compartilhados"].items():
    cob.append(f"sh-{k}\t{v.get('alvo','')}\t{v.get('evid','')}\tcoberto\t\t\tassociado (cópia NEBLI viva)")
(H / "busca/cobertura.tsv").write_text("\n".join(cob) + "\n")
json.dump(dec, open(H / "decisoes.json", "w"), ensure_ascii=False, indent=1)
(H / "tipos.tsv").write_text("\n".join(tip) + "\n")
(H / "REVISAO-AUTORAIS-gerado.md").write_text("\n".join(rev) + "\n\nOrganizadores necessários: sim — a aula enumera tipos por componente, estágios, consequências do endotélio, efeito do LPS por dose e gatilhos da CIVD.\n")
N = lambda *ns: [r(n) for n in ns]
MAP = {k: [k] for k in A}
MAP.update({
 "k-choque-def": N(1472161006747), "k-pam": N(1471375678230),
 "k-perfil-hipovolemico": N(1472161020896, 1472161027631, 1472161030560), "k-perfil-cardiogenico": N(1472161054773, 1472161058426) + ["k-cardiogenico-congestao"],
 "k-perfil-septico": N(1472161090368, 1472161128581, 1472161087300), "k-distributivos": N(1472161073961), "k-neurogenico": ["k-neurogenico"] + N(1472161094503),
 "k-pele": N(1472161017955, 1472161049375, 1472161083979), "k-hipovolemico-causas": N(1472161014695), "k-hipovolemico-precarga": ["k-hipovolemico-precarga"] + N(1472161037446),
 "k-cardiogenico-causas": N(1472161040604), "k-tep-choque": N(1472161046165), 
 "k-lps-tlr4": N(1500571132898, 1500571400832, 1500572039288, 1500571909097, 1500572318680), "k-lps-dose": ["k-lps-dose"] + N(1500572412428), "k-complemento": ["k-complemento", "sh-1791667097913"],
 "k-pulmao-dad": N(1473707286558, 1473707295145, 1473707313998, 1473707401320), "k-edema-tipos": N(1473707300427),
 "k-nta": N(1475353508984, 1475353550626, 1475353605696), "k-adrenal-morfo": ["k-adrenal-morfo"] + N(1462390432656, 1462390449708, 1585758201995),
 "k-pulmao-hipovolemico": N(1473707286558),
 "k-civd-def": N(1474059964300, 1474059974028), "k-consumo": N(1474059969452, 1581706710885), "k-coag-revisao": N(1581706710885),
 "k-civd-gatilhos": ["k-civd-gatilhos"] + N(1474059992945, 1474059977107, 1474059996043, 1474059980809, 1500572728589),
 "k-civd-hemorragia": N(1474059969452, 1474059971725), "k-civd-eventos": N(1474059967657, 1474059971725), "k-civd-maha": N(1474060012250),
 "k-civd-lab": N(1553851782503, 1474060002782, 1474060006401, 1474060008420), "k-civd-tto": N(1474060029957),
})
validos = set(E) | {f"sh-{k}" for k in plan["compartilhados"]}
MAP = {k: [x for x in v if x in validos] for k, v in MAP.items()}
assert all(MAP.values()), [k for k, v in MAP.items() if not v]
todos = {x for v in MAP.values() for x in v}
assert not (validos - todos), validos - todos
m = json.load(open(H / "mapa-de-profundidade.json"))
for p in m["passos"]:
    for it in p["itens"]:
        it["cards"] = MAP.get(it["cards"][0], it["cards"])
json.dump(m, open(H / "mapa-de-profundidade.json", "w"), ensure_ascii=False, indent=1)
mot = json.load(open(H / "motivacoes.json"))
for x in mot["motivacoes"]:
    x["atendida_por"] = MAP.get(x["atendida_por"][0], x["atendida_por"])
json.dump(mot, open(H / "motivacoes.json", "w"), ensure_ascii=False, indent=1)
mt = json.load(open(H / "matriz-fontes.json"))
for l in mt["linhas"]:
    if l.get("cards"):
        l["cards"] = sorted({y for x in l["cards"] for y in MAP.get(x, [x])})
json.dump(mt, open(H / "matriz-fontes.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(E), "entradas,", len(plan["compartilhados"]), "compartilhados")
