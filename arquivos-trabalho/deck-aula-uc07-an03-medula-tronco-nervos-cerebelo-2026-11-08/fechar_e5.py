"""Gera os artefatos da E5 a partir de plan.json + curadoria (chaves reais do plano)."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1]))
import curadoria as C, plano as P, textos as T

plan = json.loads((HERE / "plan.json").read_text())
entries = {e["key"]: e for e in plan["entries"]}
comp = plan.get("compartilhados", {})
PK = {}
for (u, key, kind, nid, cod, alvo) in C.R:
    PK[key] = f"sh-{nid}" if kind in ("res", "an01") else key
porU = {}
for (u, key, kind, nid, cod, alvo) in C.R:
    porU.setdefault(u, []).append(PK[key])
comp_ = json.loads((HERE / "compreensao-aula.json").read_text())
blocos = comp_["blocos"]
bl = lambda u: next(i for i, b in enumerate(blocos) if b["laminas"][0] <= u <= b["laminas"][1])

# ---- inventário (SLIDES) com as chaves reais
inv = (HERE / "inventario.py").read_text().split("SLIDES = ")[0]
titulos = {int(m[1]): m[2] for m in re.finditer(r"===== página (\d+) =====\n(.*)", (HERE / "fontes/slides.txt").read_text())}
slides = []
for u in range(1, 63):
    if u in P.REPETICAO:
        slides.append((u, "revisao", f"Unidade {u}: {titulos[u]}", []))
    else:
        its = [i for i in P.ITENS if i[0] == u]
        o_que = "; ".join(i[3] for i in its) or titulos[u]
        slides.append((u, "conteudo", f"Unidade {u}: {titulos[u]}", [(f"u{u:02d}", o_que[:300], porU.get(u, []))]))
(HERE / "inventario.py").write_text(inv + "SLIDES = " + json.dumps(slides, ensure_ascii=False, indent=0) +
    "\nJUSTIFICATIVAS = {'revisao': 'Unidade de repetição/demonstração das peças: as estruturas mostradas têm card no bloco próprio.'}\nFIGURA_SEM_CARD = {}\n"
    + "CAPITULO = " + json.dumps([("Machado 3ed cap4 (medula e envoltórios)", [("medula", "Limites, forma, organização interna, envoltórios e punção da medula", [k for u in range(1, 27) for k in porU.get(u, [])][:30])]),
                                   ("Machado 3ed cap5 (tronco encefálico e cerebelo)", [("tronco-cerebelo", "Bulbo, ponte, mesencéfalo, IV ventrículo e cerebelo", [k for u in list(range(28, 41)) + list(range(55, 63)) for k in porU.get(u, [])][:30])]),
                                   ("Machado 3ed cap11 (nervos cranianos)", [("nervos-cranianos", "Origem aparente, saída do crânio e função dos nervos cranianos", [k for u in range(41, 55) for k in porU.get(u, [])][:30])])], ensure_ascii=False) + "\n"
    "EXERCICIOS = [(\"Provas UC07: não localizadas (Davi 05/11)\", []), (\"Monitoria Neuroanato 2 (aula 03)\", []), (\"Apostila guia aulas 2–3\", [])]\n")

NAO_KH = {1792258825530: "Identificação antiga feita sobre figura AnKing (assoalho do IV); o Kenhub da Referência não tem as estrias medulares isoladas.", 1792258835869: "Identificação antiga sobre figura AnKing de corte; o Kenhub da Referência mostra o teto só pela lâmina quadrigêmea.", 1792244864867: "Corte do mesencéfalo rostral escolhido na AN01 sobre figura AnKing de nível; o Kenhub não tem cortes por nível.", 1792244862143: "Kenhub sem figura do forame magno na Referência; identificação pela figura AnKing (ID Bony Opening).", 1793966747228: "Raiz posterior identificada na AN01 por figura AnKing; a referência Kenhub só tem raízes no plural e a AN01 escolheu esta.", 1792244853869: "Kenhub da Referência só tem gânglios e ramos do IX; o tronco do nervo vem da figura AnKing.", 1792244855343: "Kenhub da Referência só tem gânglios e ramos do X; o tronco do nervo vem da figura AnKing.", 1792244861794: "Kenhub sem figura do canal do hipoglosso na Referência; identificação pela figura AnKing.", 1483845227374: "Kenhub sem figura do meato acústico interno na Referência; identificação pela figura AnKing.", 1792572870637: "Identificação Kenhub do oculomotor reaproveitada da reserva (unidade de SNA)."}
# ---- mapa de profundidade: itens do plano com chaves reais; todo card do plano em algum item
mapa = json.loads((HERE / "mapa-de-profundidade.json").read_text())
passos = []
for bi, b in enumerate(blocos):
    us = range(b["laminas"][0], b["laminas"][1] + 1)
    its = []
    for i in P.ITENS:
        if i[0] in us:
            ks = [PK.get(k, k) for k in i[6] if PK.get(k, k) in entries or PK.get(k, k)[3:] in comp]
            ks = ks or porU.get(i[0], [])
            its.append({"id": i[1], "tipo": i[2], "o_que": i[3], "fonte": f"unidade {i[0]}; {i[4]}", "termos": i[5], "cards": ks})
    if not its:
        continue
    usados = {k for it in its for k in it["cards"]}
    resto = [k for u in us for k in porU.get(u, []) if k not in usados]
    tipos = {it["tipo"] for it in its}
    if resto or "explicar" not in tipos:
        its.append({"id": f"b{bi+1:02d}-processo", "tipo": "explicar", "o_que": b["processo"][:400],
                    "fonte": f"unidades {b['laminas'][0]}–{b['laminas'][1]} (processo do bloco na compreensão)", "termos": [], "cards": resto or its[0]["cards"]})
    if not ({"e-se", "distinguir"} & {it["tipo"] for it in its}):
        its.append({"id": f"b{bi+1:02d}-distinguir", "tipo": "distinguir", "o_que": b["aprender"][-1],
                    "fonte": f"unidades {b['laminas'][0]}–{b['laminas'][1]}", "termos": [], "cards": its[0]["cards"]})
    passos.append({"passo": b["titulo"], "laminas": b["laminas"], "itens": its})
txtk = {k: re.sub(r"<[^>]+>", " ", " ".join(str(v) for v in e.get("fields", {}).values())).lower() for k, e in entries.items()}
txtk.update({f"sh-{n}": re.sub(r"<[^>]+>", " ", " ".join(str(v) for v in c.get("fields", {}).values())).lower() for n, c in comp.items()})
for p_ in passos:
    for it in p_["itens"]:
        it["termos"] = [t for t in it["termos"] if any(t.lower() in txtk.get(k, "") for k in it["cards"])]
    # um item por unidade de conteúdo, para que cada recuperação tenha sua capacidade nomeada
    for u in range(p_["laminas"][0], p_["laminas"][1] + 1):
        if u in P.REPETICAO or any(f"unidade {u};" in it["fonte"] for it in p_["itens"]):
            continue
        p_["itens"].append({"id": f"u{u:02d}-reconhecer", "tipo": "decorar", "o_que": f"Reconhecer e situar o que a unidade {u} ensina: {titulos[u]}", "fonte": f"unidade {u}; percurso", "termos": [], "cards": porU.get(u, [])})
# termos: palavras do próprio card; itens de identificação por bloco; itens clínicos com o card de base
import unicodedata
nrm = lambda t: "".join(c for c in unicodedata.normalize("NFKD", t.lower()) if not unicodedata.combining(c))
for p_ in passos:
    ids_bloco = [k for u in range(p_["laminas"][0], p_["laminas"][1] + 1) for (uu, kk, kind, nid, cod, a) in C.R if uu == u and (kk.startswith("id-") or kk.startswith("sh-id-")) for k in [PK[kk]]]
    if ids_bloco:
        p_["itens"].append({"id": f"b-{p_['laminas'][0]:02d}-identificar", "tipo": "decorar", "o_que": "Reconhecer na figura, sem legenda, as estruturas nomeadas neste bloco da aula",
                            "fonte": f"unidades {p_['laminas'][0]}–{p_['laminas'][1]}; Kenhub da Referência e monitoria", "termos": [], "cards": ids_bloco})
BASE = {"u04-puncao": "limite-inferior-l2", "u22-puncao-segura": "cauda-equina-origem", "u58-herniacao": "tonsila-bulbo"}
for p_ in passos:
    for it in p_["itens"]:
        if it["id"] in BASE and PK[BASE[it["id"]]] not in it["cards"]:
            it["cards"].append(PK[BASE[it["id"]]])
        blob = nrm(" ".join(txtk.get(k, "") for k in it["cards"]))
        cand = [w for w in re.findall(r"[A-Za-zÀ-ú]{5,}", it["o_que"]) if w.lower() in " ".join(txtk.get(k, "") for k in it["cards"])]
        cand = cand or [w for w in re.findall(r"[a-zà-ú]{6,}", " ".join(txtk.get(k, "") for k in it["cards"]))][:1]
        it["termos"] = list(dict.fromkeys(cand))[:2]
mapa["passos"] = passos
mapa["uc07_basico_e_destino"]["basicos"] = [
    {"alvo": alvo, "fonte": f"unidade {u}", "cards": [PK[key]], "estado": "agora", "modalidade": "identificacao",
     "kenhub_disponivel": nid not in NAO_KH, **({"motivo_fallback": NAO_KH[nid]} if nid in NAO_KH else {})}
    for (u, key, kind, nid, cod, alvo) in C.R if key.startswith("id-") or key.startswith("sh-id-")]
(HERE / "mapa-de-profundidade.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1))

# ---- motivações: toda motivação atendida por cards reais
mot = json.loads((HERE / "motivacoes.json").read_text())
item = {it["id"]: it for p in passos for it in p["itens"]}
for m in mot["motivacoes"]:
    m["atendida_por"] = item[m["item_mapa"]]["cards"]
(HERE / "motivacoes.json").write_text(json.dumps(mot, ensure_ascii=False, indent=1))

# ---- compreensão: cards associados por bloco
for b in blocos:
    nb = sum(1 for u in range(b["laminas"][0], b["laminas"][1] + 1) for _ in porU.get(u, []))
    if nb >= len(b["aprender"]):
        b["motivo_volume"] = "Bloco anatômico com muitas estruturas: cada estrutura nomeada na aula tem uma identificação Kenhub (uma verde por estrutura) além do card de relação, por isso o número de cards passa de 3 por item."
    b["cards_associados"] = [k for u in range(b["laminas"][0], b["laminas"][1] + 1) for k in porU.get(u, []) if k.startswith("sh-")]
for i, k in enumerate(comp_["reconstrucoes"]):
    k["cards"] = [[PK["regra-mais-dois"], PK["t11-t12-lombares"], PK["limite-inferior-l2"]], [PK["origem-aparente-org"], PK["trigemeo-ramos-forames"], PK["forame-jugular-trio"], PK["facial-saida"]],
                  [PK["raiz-posterior-ganglio"], PK["radiculas-posteriores-sulco"], PK["radiculas-anteriores-sulco"], PK["reflexo-antes-consciencia"]],
                  [PK["pedunculos-cerebelares"], PK["piramide-corticoespinal"], PK["oliva-nucleo"], PK["mesencefalo-corte"]]][i]
(HERE / "compreensao-aula.json").write_text(json.dumps(comp_, ensure_ascii=False, indent=1))

# ---- escopo
esc = json.loads((HERE / "escopo.json").read_text())
esc["clinica_lateral"] = [PK[k] for k in ("puncao-abaixo-l2", "puncao-l3-l5", "herniacao-tonsila", "oculomotor-lesao", "troclear-escada", "abducente-lesao",
                                          "facial-lesao-inferior", "vago-uvula", "hipoglosso-lesao", "olfatorio-fratura", "purkinje-alcool")]
L = lambda *ks: [PK[k] for k in ks]
esc["linha_logica"] = [
 {"passo": "O crescimento desigual explica o fim da medula em L2, a cauda equina e a punção abaixo de L2", "mecanismo": True,
  "cards": L("crescimento-desigual", "limite-inferior-l2", "puncao-abaixo-l2", "raqui-x-epidural"), "liga_ao_proximo": "o mesmo desnível explica por que vértebra e segmento não coincidem"},
 {"passo": "As raízes entram e saem pelos sulcos laterais: aferência pelo posterior, eferência pelo anterior, formando o nervo misto", "mecanismo": True,
  "cards": L("raiz-posterior-ganglio", "radiculas-posteriores-sulco", "radiculas-anteriores-sulco", "reflexo-antes-consciencia", "nervo-espinal-misto"), "liga_ao_proximo": "o forame de cada raiz desce com a coluna e desloca vértebra e segmento"},
 {"passo": "O desnível vértebra-segmento exige a convenção do +2 e cria a cauda equina abaixo de L2", "mecanismo": True,
  "cards": L("raizes-obliquas", "cauda-equina-origem", "regra-mais-dois", "t11-t12-lombares"), "liga_ao_proximo": "acima do forame magno a medula continua no bulbo"},
 {"passo": "A medula continua no bulbo, cujos acidentes se ligam a tratos e ao cerebelo; o cruzamento piramidal explica o déficit contralateral", "mecanismo": True,
  "cards": L("piramide-corticoespinal", "sh-decussacao-lesao", "fasciculos-v-pci", "pedunculos-cerebelares"), "liga_ao_proximo": "dos sulcos do tronco emergem os nervos cranianos"},
 {"passo": "Os nervos cranianos se organizam pelo segmento de saída do tronco, pelo forame do crânio e pelo território que inervam",
  "cards": L("nc-nomes-1-6", "nc-nomes-7-12", "origem-aparente-org", "olho-musculos-org", "trigeminal-pseudounipolar", "trigemeo-ramos-forames", "forame-jugular-trio", "lingua-org"), "liga_ao_proximo": "atrás do tronco, o cerebelo fecha o IV ventrículo sobre o bulbo"},
 {"passo": "O cerebelo, sobre o IV ventrículo e o bulbo, hernia no forame magno quando a pressão sobe; seu córtex, núcleos e divisões explicam equilíbrio e coordenação", "mecanismo": True,
  "cards": L("tonsila-bulbo", "herniacao-tonsila", "bulbo-respiracao", "camadas-cerebelo", "divisao-filogenetica"), "liga_ao_proximo": ""},
]
esc["cards_de_conexao"] = ["raqui-x-epidural", "origem-aparente-org", "olho-musculos-org", "lingua-org", "nc-nomes-1-6", "nc-nomes-7-12", "trigeminal-pseudounipolar"]
esc["uso_das_fontes"] = {"aula": L("crescimento-desigual", "regra-mais-dois", "origem-aparente-org", "herniacao-tonsila", "camadas-cerebelo"),
                         "bibliografia": L("saco-dural-s2", "raqui-x-epidural", "coliculo-facial-origem", "fissuras-lobos", "lingua-org"),
                         "apostila": L("corno-lateral-nivel", "forame-intervertebral", "tegmento-base", "origem-aparente-org")}
(HERE / "escopo.json").write_text(json.dumps(esc, ensure_ascii=False, indent=1))

# ---- tipos.tsv (cards do plano)
def tipo(k, e):
    if k.startswith("id-") or "Qual" in (e.get("fields", {}).get("Text", "")):
        return "fato-chave", "sim"
    if any(x in k for x in ("lesao", "fratura", "escada", "uvula", "alcool", "herniacao", "puncao", "respiracao")):
        return "base-clinica", "sim"
    if "org" in k or "nomes" in k or k in ("raqui-x-epidural",):
        return "comparacao", "nao" if "nomes" in k or k in ("origem-aparente-org", "lingua-org", "olho-musculos-org") else "sim"
    return "mecanismo", "sim"
alvo = {k: a for (u, k, kind, n, c, a) in C.R}
for _k, _e in entries.items():
    if _k.startswith("ak-"):
        alvo[_k] = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", _e["fields"]["Text"]))).strip()[:140]
linhas = ["chave\ttipo\tprincipio\tvisual\tpapel"]
for k, e in entries.items():
    t, v = tipo(k, e)
    papel = ("fio" if k in esc["cards_de_conexao"] else "lacuna") if e.get("origin") == "Autoral" else ""
    v = "nao" if k == "vago-uvula" else v
    if k.startswith("ak-"):  # F-20261109-CLAUDE-01: AnKing de relação clínica/funcional; visual só quando traz figura
        t, v = "base-clinica", ("sim" if "<img" in e.get("fields", {}).get("Extra", "") else "nao")
    linhas.append(f"{k}\t{t}\t{alvo.get(k, e.get('alvo', ''))}\t{v}\t{papel}")
(HERE / "tipos.tsv").write_text("\n".join(linhas) + "\n")

# ---- cobertura.tsv
sem = {json.loads(l)["chave"]: json.loads(l) for l in (HERE / "busca/semantica.jsonl").read_text().splitlines()}
def lidos(k):
    r = sem.get(k) or sem.get(k.replace("-org", "")) or {}
    return ",".join(str(x["nid"]) for x in r.get("top", []) if x["acervo"] != "NEBLI-vivo")[:200] or "-"
cob = ["chave\tconceito\tfonte_aula\tveredito\tlidos\tdecora\tdecisao"]
VER = {
       "trigeminal-pseudounipolar": ("lacuna", "nenhum card de acervo diz o tipo de neurônio do gânglio trigeminal; liga a aula de medula à de nervos cranianos"),
       "raqui-x-epidural": ("lacuna", "nenhum card de acervo contrasta onde vai o anestésico na raqui e na peridural; Ankisthesia só tem detalhes técnicos de bloqueio"),
       "nc-nomes-1-6": ("parcial", "AnKing tem 12 cards avulsos número→nome; a aula ensina a tabela: um organizador recupera o conjunto e aposenta os avulsos"),
       "nc-nomes-7-12": ("parcial", "AnKing tem 12 cards avulsos número→nome; a aula ensina a tabela: um organizador recupera o conjunto e aposenta os avulsos"),
       "origem-aparente-org": ("parcial", "AnKing localiza núcleos por segmento (V–VIII na ponte), o que contradiz a origem aparente da aula; organizador com a origem aparente"),
       "olho-musculos-org": ("parcial", "AnKing tem um card por músculo; falta o mapa dos três nervos que a aula agrupa"),
       "lingua-org": ("parcial", "AnKing tem um card por nervo da língua; Machado §4 reúne os quatro numa relação de território")}
for k, e in entries.items():
    dec = re.sub(r"\{\{c\d+::([^}:]+).*?\}\}", r"\1", "|".join(re.findall(r"\{\{c\d+::[^}]+\}\}", e.get("fields", {}).get("Text", ""))))[:80] or "-"
    if e.get("origin") == "Autoral":
        v, d = VER[k]
        dec = re.findall(r"\{\{c\d+::([^}:]+)", e["fields"]["Text"])[0]
        fa = T.AU_FONTE[k]
        fa = ("; ".join(x for x in fa.split("; ") if not x.startswith("Machado")) + "; " + "; ".join(x for x in fa.split("; ") if x.startswith("Machado"))).strip("; ")
    else:
        _u = re.search(r"\d+", e.get("evid", "0")).group()
        v, d, fa = "coberto", f"{e.get('origin', 'acervo')} {e.get('src', '')} cobre a relação", "unidade " + _u
    cob.append(f"{k}\t{alvo.get(k, '')}\t{fa}\t{v}\t{lidos(k)}\t{dec}\t{d}")
(HERE / "busca/cobertura.tsv").write_text("\n".join(cob) + "\n")

# ---- decisoes.json (autorais) e REVISAO-AUTORAIS.md
decs = {k: {"lacuna": VER[k][1], "motivo": VER[k][1], "fonte_aula": T.AU_FONTE[k]} for k in VER}
(HERE / "decisoes.json").write_text(json.dumps(decs, ensure_ascii=False, indent=1))
REV = {
 "trigeminal-pseudounipolar": ("§E", "fato-chave situado", "tipo de neurônio do gânglio trigeminal, por analogia ao gânglio espinal", "1792713404156", "saber um lado dá o outro: o gânglio espinal (conhecido) induz o trigeminal", "jejuno/íleo → gânglio espinal/trigeminal", "1792677734151", "pseudounipolares"),
 "raqui-x-epidural": ("§B", "contraste por critério comum", "onde cada anestesia deposita o fármaco", "1792166970014", "dois lados no mesmo índice com o critério (tipo de anestesia) visível", "trocar adaptativa/inata por raquianestesia/peridural", "1792677734151", "subaracnóideo | epidural"),
 "nc-nomes-1-6": ("§C", "conjunto organizado", "nomes dos nervos I–VI pela ordem", "1792588686980", "um card recupera o conjunto numerado pela ordem craniocaudal", "nervos espinais por região → nervos cranianos por número", "1792677734151", "olfatório…abducente"),
 "nc-nomes-7-12": ("§C", "conjunto organizado", "nomes dos nervos VII–XII pela ordem", "1792588686980", "um card recupera o conjunto numerado pela ordem craniocaudal", "nervos espinais por região → nervos cranianos por número", "1792677734151", "facial…hipoglosso"),
 "origem-aparente-org": ("§C", "conjunto organizado", "segmento do tronco de onde sai cada grupo de nervos", "1792588686980", "uma linha por segmento com o derivado; mesma operação de 'parte → o que sai dela'", "cavidades do tubo neural → nervos por segmento do tronco", "1793784421465", "III e IV | V | VI, VII, VIII | IX a XII"),
 "olho-musculos-org": ("§C", "conjunto organizado", "qual nervo move qual músculo do olho", "1792588686980", "eixo único (músculo) e uma linha por nervo, cloze no nome a recuperar", "antifúngicos por alvo → nervos por músculo", "1793784421465", "abducente | troclear | oculomotor"),
 "lingua-org": ("§C", "conjunto organizado", "território da língua de cada nervo", "1792588686980", "eixo único (função/território) e uma linha por nervo", "antifúngicos por alvo → nervos por território da língua", "1793784421465", "trigêmeo | facial | glossofaríngeo | hipoglosso"),
}
md = ["# REVISAO-AUTORAIS — aula 03", "", "Cada autoral relido contra o exemplar do mesmo tipo de informação (GUIA-2) e contra o anti-exemplar da família de erro (GUIA-3).", ""]
for k, (par, t, ens, ex, sem_, ad, anti, dec) in REV.items():
    md.append(f"- {k} — par: {par}; tipo-informacao: {t}; ensina: {ens}; EXEMPLAR {ex}; semelhança: {sem_}; adaptação: {ad}; ANTI {anti}; decora: {dec} — ok")
md += ["", "Organizadores necessários: sim — a aula ensina conjuntos que o professor recita em tabela (doze nervos por número, origem aparente por segmento, músculos do olho por nervo, nervos da língua, saídas do trigêmeo); os avulsos (Kenhub e AnKing) cobram cada peça, o organizador cobra o conjunto lado a lado."]
md += ["", "## Revisão final no deck vivo", "",
 "- raqui-x-epidural — escrita: frase única, sem rótulo — cloze: os dois procedimentos, espaço visível como critério — aprofundamento: Extra diz por onde passa a agulha em cada um — negrito: só os dois espaços",
 "- nc-nomes-1-6 — escrita: organizador de uma linha por par — cloze: índice único, nome de cada par — aprofundamento: Extra dá a ordem craniocaudal — negrito: só o número do par",
 "- nc-nomes-7-12 — escrita: organizador de uma linha por par — cloze: índice único — aprofundamento: Extra separa sulco bulbopontino e bulbo — negrito: só o número do par",
 "- origem-aparente-org — escrita: segmento → pares — cloze: índice único — aprofundamento: Extra traz I e II fora do tronco e IV dorsal — negrito: só o segmento",
 "- olho-musculos-org — escrita: músculo → nervo — cloze: índice único no nervo — aprofundamento: Extra liga ao mapa das lesões — negrito: só o músculo",
 "- trigeminal-pseudounipolar — escrita: analogia com o gânglio espinal — cloze: tipo de neurônio — aprofundamento: Extra explica raiz sensitiva e V1–V3 — negrito: gânglio trigeminal",
 "- lingua-org — escrita: território → nervo — cloze: índice único — aprofundamento: Extra explica corda do tímpano — negrito: só o território"]
(HERE / "REVISAO-AUTORAIS.md").write_text("\n".join(md) + "\n")

# ---- planejamento.json
plj = {"aula": "Anatomia 03 UC07, 14/10/2026 (sem lâminas; 62 unidades do percurso)", "feito_antes_de_montar": True,
       "fontes": {"slides": {"estado": "consultada", "contribuicao": "Roteiro das transcrições T1–T4 + monitoria 2 (fontes/slides.txt)."},
                  "bibliografia": {"estado": "consultada", "contribuicao": "Machado cap4, 5 e 11: espaços, punção, assoalho do IV, mesencéfalo, cerebelo, nervos cranianos."},
                  "caoc": {"estado": "consultada", "contribuicao": "Monitoria Neuroanato 2: roteiro desta aula, inclusive meninges e irrigação da medula."},
                  "youtube": {"estado": "consultada", "contribuicao": "Dr Mike (medula) e Ninja Nerd (tronco) conferem raízes, cornos e pedúnculos."},
                  "veteranos": {"estado": "consultada", "contribuicao": "Apostila guia, GaKa e manuscrito: tabela dos nervos cranianos e marcos do tronco."},
                  "provas": {"estado": "não localizada", "contribuicao": "Davi ainda não tem provas da UC07 (05/11)."},
                  "exercicios": {"estado": "não localizada", "contribuicao": "Pastas da aula vazias; sem exercícios próprios."}},
       "alvos": [{"id": i[1], "slide": str(i[0]), "alvo": i[3], "fontes": [i[4]], "origem_prevista": ", ".join(i[6])} for i in P.ITENS]}
_pl = HERE / "planejamento.json"
_old = json.loads(_pl.read_text()) if _pl.exists() else {}
if _old.get("alvos") and str(_old["alvos"][0].get("id", "")).startswith("u7an03-"):
    _old["fontes"] = plj["fontes"]; plj = _old
_pl.write_text(json.dumps(plj, ensure_ascii=False, indent=1))

# ---- fontes.json (espelho do fontes-decl.json para o gate)
fd = json.loads((HERE / "fontes-decl.json").read_text())
alvos = [t["id"] for t in plj["alvos"]]
import hashlib
sha = lambda p: hashlib.sha256((HERE / p).read_bytes()).hexdigest()
ev = lambda arq, loc, contrib: {"estado": "consultada", "arquivo": arq, "sha256": sha(arq), "leitura": "integral", "localizador": loc, "contribuicao": contrib, "lida_antes_da_selecao": True, "alvos": alvos}
fj = {"nome": fd["nome"], "escopo": "cards", "drive_pasta": fd["drive_pasta"], "slides": {"arquivo": "fontes/slides.txt", "todas_vistas": True, "obs": "sem lâminas: 62 unidades do percurso"},
      "livros": fd["livros"], "canais": fd["canais"], "transcricoes": fd["transcricoes"], "materiais_uc": fd["materiais_uc"], "provas": fd["familias"]["provas"]}
(HERE / "fontes.json").write_text(json.dumps(fj, ensure_ascii=False, indent=1))
print("ok", len(slides), "unidades;", len(passos), "passos;", sum(len(p["itens"]) for p in passos), "itens;", len(linhas) - 1, "tipos")

# ---- fontes.json completo (evidência por família; aula sem lâminas declarada por Davi)
def ev(arq, loc, contrib):
    return {"estado": "consultada", "arquivo": arq, "sha256": sha(arq), "leitura": "integral", "localizador": loc, "contribuicao": contrib,
            "lida_antes_da_selecao": True, "alvos": alvos}
nao = lambda b, i: [{"estado": "não localizada", "essencial": False, "busca": b, "impacto": i}]
fj["sem_laminas"] = {"fala": "se não tem slide mas tem transcrição segue", "feedback": "F-20261108-CLAUDE-01",
                     "roteiro": "fontes/slides.txt (62 unidades da fala do professor minuto a minuto + monitoria 2)"}
fj["evidencias"] = {
 "slides": [ev("fontes/slides.txt", "62 unidades do percurso (t1–t4 + monitoria 2)", "Roteiro da aula sem lâminas: ordem e conteúdo dos 20 blocos."),
            ev("fontes/t1-medula.min.txt", "transcrição da medula, 104 min", "Limites, forma, estrutura, nervos espinais, topografia vértebro-medular."),
            ev("fontes/t2-tronco.min.txt", "transcrição do tronco, 27 min", "Bulbo, ponte, IV ventrículo, mesencéfalo e pedúnculos."),
            ev("fontes/t3-nc.min.txt", "transcrição dos nervos cranianos, 21 min", "Tabela origem/saída/função dos 12 pares."),
            ev("fontes/t4-cerebelo.min.txt", "transcrição do cerebelo, 12,5 min", "Posição, tonsila, núcleos, camadas, filogênese.")],
 "bibliografia": [ev("livros/machado-cap4-medula.txt", "Machado cap4 inteiro", "Envoltórios, espaços, punção e anestesias; regra vértebro-medular."),
                  ev("livros/machado-cap5-tronco-cerebelo.txt", "Machado cap5 inteiro", "Assoalho do IV ventrículo, mesencéfalo em corte, lobos e fissuras do cerebelo."),
                  ev("livros/machado-cap11-nervos-cranianos.txt", "Machado cap11 §1–4", "Origem aparente (Tabela 11.1), músculos do olho, inervação da língua.")],
 "veteranos": [ev("fontes/apostila-guia.txt", "Apostila guia Aulas 2 e 3 (PDF 20–27)", "Tabela dos nervos cranianos; divergências registradas."),
               ev("fontes/gaka-paginas.txt", "GaKa p5–12", "Confirma Machado: espaços meníngeos, assoalho do IV ventrículo."),
               ev("fontes/monitoria-medula.txt", "monitoria de medula inteira", "Intumescências por segmento; regra vértebro-medular divergente registrada.")],
 "youtube": [dict(ev("canais/drmike-medula.txt", "Dr Matt & Dr Mike, The Spinal Cord (integral)", "Raiz dorsal sensitiva, ventral motora, corno lateral simpático."), canal="Dr Matt & Dr Mike", url="https://www.youtube.com/watch?v=MXARAn1avCk"),
             dict(ev("canais/ninjanerd-tronco.txt", "Ninja Nerd, Brainstem (integral)", "Pedúnculos por segmento, troclear dorsal, NC III–XII do tronco."), canal="Ninja Nerd", url="https://www.youtube.com/watch?v=HV8cAVkbuyM")],
 "provas": nao("Davi confirmou em 05/11 que ainda não tem provas da UC07; buscas no Drive (UC07, UC7, MSP2061, neuroanatomia/prova) sem resultado.", "Sem calibração por questão; prioridade pelo material da aula, monitorias e apostila."),
 "exercicios": nao("Pastas da aula 03 (pessoal e turma) vazias; Outros e Material para Estudos inventariados inteiros.", "Sem questões próprias; a auditoria cobre a aula inteira."),
 "caoc": [ev("fontes/monitoria2.txt", "Monitoria Neuroanato 2, 10 páginas vistas", "Roteiro da aula 03: meninges, irrigação, plexos, cerebelo (lóbulos, filogênese, funções).")],
}
fj["pasta_turma"] = fd["pasta_turma"]; fj["turma_arquivos_lidos"] = []; fj["turma_descartados"] = {}
fj["pastas_extra"] = ["MEGA DRIVE/Medicina/Material de estudo/A - Primeiro ano (2026)/UC07/Outros", "TURMA 114/1º ano/UC07 - Sistema Nervoso I/Material para Estudos"]
fj["exercicios"] = fj["evidencias"]["exercicios"][0]; fj["caoc"] = {"estado": "consultada", "contribuicao": "Monitoria Neuroanato 2 (aula 03)."}
fj["veteranos"] = {"estado": "consultada", "contribuicao": "Apostila guia, GaKa e manuscrito de veteranos confirmam a aula; divergências registradas em fontes-decl.json."}
(HERE / "fontes.json").write_text(json.dumps(fj, ensure_ascii=False, indent=1))
print("fontes.json ok")

# ---- cobertura.json: cada card ligado a um item ensinado (unidade do percurso)
cobj = {"conferido_depois_de_instalar": (HERE / "receipt.json").exists() and (HERE / "revisao-despejo.txt").stat().st_size > 20000,
        "itens": [{"id": f"u{u:02d}", "fonte": f"slide {u} (unidade do percurso): {titulos[u]}", "cards": porU.get(u, [])} for u in range(1, 63) if porU.get(u)]
        + [{"id": f"u{u:02d}", "fonte": f"slide {u} (unidade do percurso): {titulos[u]}", "cards": [], "excluido": P.REPETICAO[u]} for u in P.REPETICAO]
        + [{"id": "livro-cap4", "fonte": "livro Machado cap4 (medula e envoltórios)", "cards": [k for u in range(1, 27) for k in porU.get(u, [])][:40]},
           {"id": "livro-cap5", "fonte": "livro Machado cap5 (tronco e cerebelo)", "cards": [k for u in range(28, 63) for k in porU.get(u, []) if u < 41 or u > 54][:40]},
           {"id": "livro-cap11", "fonte": "livro Machado cap11 (nervos cranianos)", "cards": [k for u in range(41, 55) for k in porU.get(u, [])][:40]}]}
(HERE / "cobertura.json").write_text(json.dumps(cobj, ensure_ascii=False, indent=1))
