"""E5 da UC08 FI12: cobertura.tsv, decisoes.json, tipos.tsv, REVISAO-AUTORAIS-gerado.md (v19: tipo, MODELO, ANTI, trechos literais
do MODELOS-AUTORAL.md, semelhança e adaptação) e mapa/motivações/matriz com as chaves reais do plano. Rodar depois do build."""
import json, pathlib, re

H = pathlib.Path(__file__).parent
plan = json.load(open(H / "plan.json"))
E = {e["key"]: e for e in plan["entries"]}
SRC = {str(v.get("source_nid")): f"sh-{k}" for k, v in plan["compartilhados"].items() if v.get("source_nid")}
r = lambda nid: (f"ak{nid}" if f"ak{nid}" in E else SRC.get(str(nid), f"sh-{nid}"))
lid = {}
for l in open(H / "busca/semantica.jsonl"):
    d = json.loads(l)
    hs = sorted([h for h in d.get("top", []) if h.get("acervo") in ("AnKing", "NEBLI-vivo")], key=lambda h: -h.get("sim", 0))
    lid[d["chave"]] = [str(h["nid"]) for h in hs][:4]
BUSCA = "Busca nos três caminhos (seções First Aid de secreção pancreática, bile, secretina, CCK e resinas; palavra-chave em AnKing e externos; significado em todos os acervos e NEBLI vivo, 12/11): "
# chave: (conceito, fonte, decora, decisão, princípio, tipo geral, Tn, MODELO, trecho do modelo, ANTI, trecho do anti, semelhança, adaptação, chave de busca)
A = {
 "k-alcalinizar": ("Alcalinizar o quimo para digerir", "lâmina 2; Aires p.930", "bicarbonate", "Busca: AnKing dá insuficiência pancreática com pH duodenal baixo (1482359635387) e lipase inativada por ácido, sem a relação bicarbonato → enzimas que a lâmina 2 ensina", "Bicarbonato pancreático e biliar neutraliza o quimo para as enzimas funcionarem", "mecanismo",
   "T1", "1791575691218", "Hyphae grow by elongating at their {{c1::tips}}, and a hyphal fragment can start a new colony", "1791023819869", "During peristalsis, circular muscle immediately behind the bolus",
   "princípio geral que explica o fenômeno da aula numa frase, com a lacuna no nome", "crescimento pela ponta vira bicarbonato que neutraliza o ácido; figura da lâmina 2 no verso", "k-alcalinizar-quimo"),
 "k-sequestrante": ("Exercício: sequestrante e colesterolemia", "lâmina 7 (exercício)", "LDL", "Busca: AnKing dá as resinas aumentando a síntese e o receptor de LDL em cards separados, sem o elo FGF19 da lâmina 6 que o exercício pede", "Bloquear a reabsorção de sais biliares solta a CYP7A1, gasta colesterol e baixa o LDL", "mecanismo",
   "T1", "1791631347467", "HDAC inhibitors prevent histones from being {{c1::deacetylated}}", "1791627550702", "Insulin, via AKT, phosphorylates FOXO1 and keeps it out of the {{c1::nucleus}}",
   "intervenção farmacológica → mecanismo → consequência clínica nomeada", "agonista parcial → abstinência vira bloqueio da reabsorção → FGF19 baixo → mais síntese → LDL baixo", "k-sequestrante"),
 "k-h-atpase": ("Vacúolo ácido", "lâmina 3; exercício da lâmina 4; Aires p.936", "low pH", "Busca: nenhum AnKing do vacúolo ácido das células acinares (busca zymogen granules prevent: 0)", "O pH baixo dos vacúolos mantém as proteases inativas no pâncreas", "mecanismo",
   "T1", "1791557945582", "{{c1::Dermatophytes}} contain {{c2::keratinase}}, allowing them to subsist off keratin", "1791625435907", "Tregs depend on {{c1::IL-2 secreted by activated conventional T cells}}",
   "agente e ação visíveis levam ao efeito nomeado na lacuna", "dermatófito com queratinase vira bomba de prótons que acidifica o vacúolo; figura da célula acinar", "k-h-atpase"),
 "k-volumes-bile": ("Volumes da bile", "lâmina 6; Aires p.939", "900 mL", "Busca: AnKing dá composição e armazenamento sem os volumes da lâmina 6", "O fígado faz 900 mL/dia e a vesícula guarda 50 mL", "fato-chave",
   "T5", "1791023354943", "About two-thirds of all saliva comes from the {{c1::submandibular}} glands", "1793301691345", "assembly stops at the {{c1::scarcest}} component",
   "dois números situados no mesmo contexto, um dando sentido ao outro", "dois quintos do jejuno vira 900 mL produzidos × 50 mL guardados; verso explica a concentração", "k-volumes-bile"),
 "k-secundarios-difusao": ("Difusão × ASBT na absorção", "apostila Aula 7 p.29", "secondary", "Busca: AnKing dá íleo terminal e 95% reciclados, nenhum a difusão simples dos secundários", "Secundários lipossolúveis passam por difusão; primários conjugados precisam do ASBT", "comparacao",
   "T3", "1791575690369", "Yeasts reproduce asexually mainly by {{c1::budding}}, which gives unequal cells", "1791023819869", "During peristalsis, circular muscle immediately behind the bolus",
   "dois modos do mesmo processo com o critério visível em cada lado", "brotamento × fissão vira difusão × transportador na absorção dos ácidos biliares", "k-secundarios-difusao"),
 "k-na-h-ductal": ("Na+/H+ e Na+/K+/2Cl− no ducto", "lâmina 3; apostila Aula 7 p.28", "Na+/H+", "Busca: AnKing dá anidrase carbônica gástrica e trocadores renais, nenhum o lado basolateral do ducto pancreático", "O H+ sai pelo Na+/H+ e o Cl− entra pelo Na+/K+/2Cl−, movidos pela Na+/K+-ATPase", "mecanismo",
   "T1", "1791557942606", "Azoles inhibit the conversion of {{c1::lanosterol}} to {{c1::ergosterol}}", "1791631343592", "Histone N-terminal tails stick out of the nucleosome",
   "transportador nomeado na lacuna com a força que o move visível", "conversão química vira troca iônica movida pelo gradiente de Na+; figura da célula ductal", "k-na-h-ductal"),
 "k-colipase": ("Colipase ancora a lipase", "lâmina 3; Aires p.931", "colipase", "Busca: nenhum AnKing de colipase como cofator da lipase (1791780607096 é microbiota)", "A lipase pancreática precisa da colipase para agir sobre gordura coberta por sais biliares", "mecanismo",
   "T1", "1791625434983", "Tregs constitutively express {{c1::CTLA-4}}, which strips B7 from antigen-presenting cells", "1791627549152", "An activator has a DNA-binding domain and an {{c1::activation domain}}",
   "molécula auxiliar nomeada na lacuna e o que ela faz visível na mesma frase", "CTLA-4 que retira B7 vira colipase que ancora a lipase na gotícula; verso com o porquê (sais biliares afastam a lipase)", "k-colipase"),
 "k-endo-exo": ("Endopeptidases × exopeptidase", "lâmina 3; Aires p.931", "carboxypeptidase", "Busca: AnKing só dá a ativação de cada pró-enzima pela tripsina, sem o corte interno × terminal", "Proteases pancreáticas cortam dentro da cadeia ou na ponta", "comparacao",
   "T3", "1791575690369", "Yeasts reproduce asexually mainly by {{c1::budding}}, which gives unequal cells", "1791023819869", "During peristalsis, circular muscle immediately behind the bolus",
   "dois modos de um mesmo ato com o critério visível em cada lado", "brotamento × fissão vira corte interno × corte na ponta; só o nome da exopeptidase na lacuna", "k-endo-exo"),
 "k-secretina-camp-cftr": ("Secretina → cAMP → CFTR", "lâmina 3; Aires p.929", "CFTR", "Busca: AnKing dá cAMP da secretina (1482115329490) e CFTR em pulmão/suor/cólera, nenhum o liga à secreção ductal de bicarbonato", "No ducto, a secretina abre o CFTR e o Cl− volta trocado por bicarbonato", "mecanismo",
   "T1", "1791631347467", "HDAC inhibitors prevent histones from being {{c1::deacetylated}}", "1791628675323", "chromoblastomycosis mostly affects the {{c1::lower limbs}}",
   "intervenção → modificação → efeito numa cadeia só", "inibidor → histona → transcrição vira secretina → cAMP → CFTR → troca por bicarbonato; figura real da célula ductal", "k-secretina-camp-cftr"),
 "k-anidrase-ductal": ("Anidrase carbônica no ducto", "lâmina 3; Aires p.928", "carbonic anhydrase", "Busca: anidrase carbônica do AnKing é da célula parietal (1482030322556) e da hemácia, nenhuma do ducto pancreático", "O ducto produz o bicarbonato com anidrase carbônica e manda o H+ ao sangue", "mecanismo",
   "T1", "1791557942606", "Azoles inhibit the conversion of {{c1::lanosterol}} to {{c1::ergosterol}}", "1791631343592", "Histone N-terminal tails stick out of the nucleosome",
   "enzima que faz uma conversão química nomeada; verso com a consequência em poucas palavras", "conversão lanosterol → ergosterol vira CO2 + H2O → bicarbonato; verso com o espelho da célula parietal", "k-anidrase-ductal"),
 "k-na-agua-paracelular": ("Na+ e água pela via paracelular", "lâmina 3; Aires p.929", "paracellular", "Busca: nenhum AnKing da via paracelular no ducto pancreático", "Bicarbonato no lúmen puxa Na+ e água entre as células", "mecanismo",
   "T1", "1792695019413", "Adsorption binds a receptor that only some cells express", "1792677732026", "genomes and proteins are {{c1::assembled}} into particles",
   "a frente é uma cadeia causal curta e a lacuna é a consequência nomeada", "receptor → tropismo vira lúmen negativo → Na+ e água pela via nomeada", "k-na-agua-paracelular"),
 "k-fases-pancreas": ("Fases da secreção pancreática", "lâmina 3; Aires p.932–933", "10", "Busca: as fases do AnKing são da secreção gástrica (1482115208173), nenhuma da pancreática com os 10/10/80 da aula", "A secreção pancreática é 10% cefálica, 10% gástrica e 80% intestinal", "comparacao",
   "T4", "1793875228525", "Wound healing phases by time and event: / - platelet plug and fibrin: {{c1::hemostasis}}", "1792787428653", "The pattern of a viral infection depends on: the virus",
   "fases em ordem, uma linha por fase com o evento dominante visível", "fases do reparo viram fases da refeição; lacuna no mediador de cada fase e porcentagem visível da lâmina", "k-fases-pancreas"),
 "k-inibidor-tripsina": ("Inibidor de tripsina", "lâminas 3–4; Aires p.932, 935", "trypsin", "Busca: AnKing de pancreatite dá a ativação precoce (1482971291518), nenhum o inibidor nos grânulos", "O inibidor de tripsina nos grânulos protege o pâncreas da autodigestão", "mecanismo",
   "T1", "1793984252802", "In a healing wound, oxygen stays low after the inflammatory phase because {{c1::proliferating cells}}", "1791625435907", "Tregs depend on {{c1::IL-2 secreted by activated conventional T cells}}",
   "situação visível + porque + agente nomeado na lacuna", "oxigênio baixo por células proliferativas vira tripsina bloqueada pelo inibidor; lacuna curta no nome do inibidor", "k-inibidor-tripsina"),
 "k-primarios": ("Ácidos biliares primários", "lâmina 6; Aires p.940", "cholic", "Busca: nenhum AnKing nomeia cólico e quenodesoxicólico como primários", "O fígado faz dois ácidos biliares primários do colesterol", "fato-chave",
   "T5", "1792170508078", "In eukaryotes, {{c2::RNA polymerase II}} may be inhibited by {{c1::α-amanitin::toxin}}", "1791627548276", "a subunit of the general factor {{c1::TFIID}}",
   "fato situado num contexto que torna a resposta única; verso com o par", "jejuno/íleo vira os dois primários num índice; verso diz a via (CYP7A1) e a diferença de hidroxilas", "k-primarios"),
 "k-secundarios": ("Ácidos biliares secundários", "lâmina 6; Ninja Nerd; Aires p.940", "deoxycholic", "Busca: nenhum AnKing de 7α-desidroxilação bacteriana (1791780607423 é microbiota geral)", "Bactérias do cólon transformam primários em secundários", "mecanismo",
   "T1", "1791557945582", "{{c1::Dermatophytes}} contain {{c2::keratinase}}, allowing them to subsist off keratin", "1791625435907", "Tregs depend on {{c1::IL-2 secreted by activated conventional T cells}}",
   "agente e ação enzimática visíveis levam ao produto nomeado", "dermatófito com queratinase vira bactéria que remove hidroxila e gera secundários", "k-secundarios"),
 "k-vesicula-concentra": ("Vesícula concentra a bile", "lâmina 6; Aires p.943", "water and ions", "Busca: AnKing dá só que a vesícula armazena e concentra (1482115362763), sem a mudança de tonicidade da lâmina", "A vesícula absorve água e íons e torna a bile hipertônica", "fato-chave",
   "T5", "1792659604802", "Hepatic sinusoids are {{c1::discontinuous}} capillaries, allowing plasma macromolecules to reach hepatocytes.", "1793301691345", "assembly stops at the {{c1::scarcest}} component",
   "propriedade nomeada do órgão com a consequência funcional na própria frente", "sinusoide descontínuo vira bile hipertônica; o mecanismo (absorve água e íons) fica visível antes da lacuna", "k-vesicula-concentra"),
 "k-colagogo-coleretico": ("Colagogo × colerético", "lâmina 6; Aires p.939", "cholagogue", "Busca: AnKing dá CCK contraindo a vesícula e secretina aumentando a bile em cards separados, sem os nomes dos dois efeitos da lâmina", "CCK esvazia a vesícula (colagogo); secretina aumenta a bile (colerético)", "comparacao",
   "T3", "1792166970014", "Autoimmune diseases come from {{c1::adaptive}} immunity, and autoinflammatory diseases from {{c1::innate}} immunity", "1791023819869", "During peristalsis, circular muscle immediately behind the bolus",
   "os dois lados no mesmo índice, cada um com o critério visível", "autoimune × autoinflamatório vira CCK contrai × secretina acrescenta fluido; os nomes dos efeitos na lacuna", "k-colagogo-coleretico"),
 "k-entero-hepatica": ("Transportadores da êntero-hepática", "lâmina 6; Aires p.938–941", "BSEP", "Busca: AnKing dá 95% reciclados e o íleo terminal, nenhum nomeia BSEP, ASBT ou NTCP", "Cada etapa da circulação êntero-hepática tem seu transportador", "comparacao",
   "T4", "1792787231967", "Folding into a ligand-sensitive shape: {{c1::riboswitch}}", "1791984889849", "1) acute phase: …, 2) subacute…",
   "título com o eixo, uma linha por item com o critério concreto e o nome na lacuna", "alvo do antifúngico vira trecho do circuito; siglas expandidas no verso; OST-α/β visível para não passar de quatro lacunas", "k-entero-hepatica"),
 "k-fxr-fgf19": ("FXR → FGF19", "lâmina 6", "FGF19", "Busca: AnKing dá retroalimentação negativa pelos sais (1482115391361), nenhum o FXR/FGF19 do íleo", "Ácido biliar no íleo ativa FXR, e o FGF19 freia a síntese no fígado", "mecanismo",
   "T1", "1791625434983", "Tregs constitutively express {{c1::CTLA-4}}, which strips B7 from antigen-presenting cells", "1791631346241", "use SAM to methylate cytosine at CpG sites",
   "agente → molécula nomeada → efeito no alvo, com o verso dando a consequência para o sistema", "Treg → CTLA-4 → B7 vira ácido biliar → FXR → FGF19 → CYP7A1; verso explica o exercício da lâmina 7", "k-fxr-fgf19"),
}
cob = ["chave\tconceito\tfonte_aula\tveredito\tlidos\tdecora\tdecisao"]
dec, tip, rev = {}, ["chave\ttipo\tprincipio\tvisual\tpapel"], ["# Revisão dos autorais — UC08 Função hepatobiliar e secreção pancreática", ""]
for k, e in E.items():
    txt = e["fields"].get("Text", ""); ans = re.findall(r"\{\{c\d+::([^}:]+)", txt)
    vis = "sim" if "<img" in json.dumps(e["fields"]) else "nao"
    if k in A:
        c, f, deco, d, pr, tg, tn, mo, qmo, an, qan, sem, ada, kb = A[k]
        assert any(deco in a for a in ans), (k, deco, ans)
        cob.append(f"{k}\t{c}\t{f}\tlacuna\t{','.join(lid.get(kb, lid.get(k, []))[:4])}\t{deco}\t{BUSCA}{d}")
        dec[k] = ["lacuna", BUSCA + d]
        tip.append(f"{k}\t{tg}\t{pr}\t{vis}\tlacuna")
        rev.append(f'- {k} — par: §{tn}; tipo: {tn}; ensina: {pr}; MODELO {mo}; modelo: "{qmo}"; ANTI {an}; anti: "{qan}"; semelhança: {sem}; adaptação: {ada}; EXEMPLAR {mo}; decora: {deco} — ok')
    else:
        cob.append(f"{k}\t{e.get('alvo','')}\t{e.get('evid','')}\tcoberto\t\t{ans[0] if ans else ''}\tacervo: entra")
        tip.append(f"{k}\tfato-chave\tPrincípio da {e.get('evid','').lower()}: {e.get('alvo','')}\t{vis}\t")
for k, v in plan["compartilhados"].items():
    cob.append(f"sh-{k}\t{v.get('alvo','')}\t{v.get('evid','')}\tcoberto\t\t\tassociado (cópia NEBLI viva)")
(H / "busca/cobertura.tsv").write_text("\n".join(cob) + "\n")
json.dump(dec, open(H / "decisoes.json", "w"), ensure_ascii=False, indent=1)
(H / "tipos.tsv").write_text("\n".join(tip) + "\n")
(H / "REVISAO-AUTORAIS-gerado.md").write_text("\n".join(rev) + "\n\nOrganizadores necessários: sim — a aula enumera as fases da secreção pancreática e os transportadores da circulação êntero-hepática.\n")
N = lambda *ns: [r(n) for n in ns]
MAP = {k: [k] for k in A}
MAP.pop("k-secundarios-difusao", None)
MAP.update({
 "k-secretina-celula-s": N(1482021911657, 1482021883479), "k-cck-celula-i": N(1482021864452, 1482021827543),
 "k-secretina-x-cck": ["sh-1790999836655"] + N(1482115334134, 1482115326502), "k-alcalinizar-quimo": ["k-alcalinizar"] + N(1482359635387, 1482115547887),
 "k-acinar-ca": N(1482115337224, 1482021831523), "k-enzimas-substrato": N(1482115420919, 1482115541696, 1482115296382),
 "k-zimogenios": N(1482115442644, 1482115500165), "k-graos-zimogenio": N(1482115500165) + ["sh-1792659601722", "k-h-atpase"], "k-secretina-camp-cftr": ["k-secretina-camp-cftr"] + N(1482115329490, 1482115305907),
 "k-troca-cl-hco3": ["k-secretina-camp-cftr"] + N(1482115316095, 1482115311272), "k-fc-pancreas": N(1474670595105),
 "k-suco-isotonico": N(1482115280312, 1482115284201, 1482115290110, 1482021886990), "k-fase-cefalica": ["k-fases-pancreas"],
 "k-potencializacao": N(1482021861281),  "k-enteropeptidase": N(1482115492876, 1482115490061),
 "k-tripsina-ativa-outras": N(1482115504921, 1482115509710, 1482115513922, 1482115518484, 1482115525140), "k-pancreatite": N(1482971291518),
 "k-composicao-bile": N(1482115342571, 1482115360476) + ["k-volumes-bile"], "k-cyp7a1": N(1482115388869, 1472673075971),
 "k-conjugacao": N(1482115348463, 1482115351278), "k-micelas": N(1482115357618, 1482115554891, 1482115562039, 1482115393714),
 "k-bsep": ["k-entero-hepatica"], "k-vesicula-concentra": ["k-vesicula-concentra"] + N(1482115362763),
 "k-colagogo-colerético": ["k-colagogo-coleretico"] + N(1482115365440, 1482021838448, 1482021846216, 1482021894404),
 "k-sais-coleretico": ["k-colagogo-coleretico"], "k-asbt-ileo": N(1482115382071), "k-ost": ["k-entero-hepatica"], "k-secundarios-difusao": ["k-secundarios-difusao"], "k-ntcp": ["k-entero-hepatica"],
 "k-entero-hepatica": ["k-entero-hepatica"] + N(1472673086434), "k-fxr-fgf19": ["k-fxr-fgf19"] + N(1482115391361), "k-pool-ciclos": N(1472673086434),
 "k-sequestrante-sintese": ["k-sequestrante"] + N(1472673105758, 1472673114787, 1482115395969), "k-resinas-ligam": N(1472673094113), "k-resinas-ldlr": N(1472673121602, 1472673114787),
 "k-sequestrante-colesterol": ["k-sequestrante"] + N(1472673129980), "k-ileo-perda": N(1472673168254, 1476583124449),
})
MAP.pop("k-colagogo-coleretico", None)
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
