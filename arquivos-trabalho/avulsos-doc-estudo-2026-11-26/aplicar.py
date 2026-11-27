"""Lote do Docs 26/11: qualidade da leva de 25/11 + pedidos novos.
Sem `--aplicar` só simula, roda o lint v21 e grava plano.json. Com `--aplicar`, escreve numa janela curta."""
import json, re, shutil, sys
from pathlib import Path

sys.path.insert(0, "/Users/davisousa/NEBLI")
from nebli.decks import Anki, em_tela, escrita
from nebli.rotulos import canonical
from nebli.lint_cards import check_v21_destaques

root = Path(__file__).parent
run = "NEBLI::run::avulsos-doc-estudo-20261126"
MODEL = "NEBLI AnKing independente - v3"
BANDEIRA = {"verde": 3, "azul": 4, "rosa": 5}
IMG = '<img src="{}" style="width:100%;max-width:850px;height:auto">'
CLOZE = re.compile(r"\{\{c(\d+)::(.*?)(::[^}]*)?\}\}")

# Codex está com rodada de comentários aberta: estas notas não recebem escrita nossa.
CODEX = set(re.findall(r"\b(17\d{11})\b", (root.parent / "comentarios-2026-11-26-codex/RODADA.json").read_text()))

MIDIA = {"avulsos2611-robbins-7-8-anaplasia.png": root / "img/avulsos2611-robbins-7-8-anaplasia.png"}

# ---------- 1. Correções da leva de 25/11 ----------
# negrito: resposta em negrito dentro do cloze (regra v21, F-20261126-CLAUDE-01)
SO_NEGRITO = [1795667017094, 1795667017596, 1795667017971, 1795667018344, 1795667018771, 1795667019265,
              1795667019646, 1795667020020, 1795667020421, 1795667022496, 1795667022921, 1795667023388,
              1795667023771, 1795667024194, 1795667024571, 1795667024946, 1795667025418, 1795667025796,
              1795667026171, 1795667027521, 1795667016323]
# figura real acrescentada ao verso (conceito visual sem figura)
FIGURA = {1795667016323: "avulsos2611-robbins-7-8-anaplasia.png",   # Robbins 7-8: pleomorfismo, hipercromasia, gigantes
          1795667020020: "khatlas-4676-en.jpg",                     # Kenhub: um oligodendrócito, vários axônios
          1795667023771: "khatlas-4811-en.jpg",                     # Kenhub: esplâncnicos maior/menor/imo → gânglios
          1795667020896: "khazul-bf9ad51a61ac-back.jpg",            # Kenhub: recesso subfrênico entre fígado e diafragma
          1795667021369: "khatlas-3591-en.jpg"}                     # Kenhub: bolsa omental aberta, forame omental
# reescritas (texto inteiro)
REESCRITA = {
    # “lógica abstrata inventada por IA” (MODELOS H1): troca por fato da fonte (Robbins cap. 7)
    1795667016745: dict(
        Text="Tumor cells that no longer <u>resemble their tissue of origin</u> are {{c1::<b>undifferentiated</b>}}, "
             "and this loss of differentiation, called <b>anaplasia</b>, marks malignancy",
        Extra="Benign tumors stay well differentiated<br>The more anaplastic, the faster it usually grows<br><br>"),
    # pista “a surface receptor” entregava “receptor blockade” (MODELOS F3/H3, raiz visível)
    1795667026971: dict(
        Text="<b>Monoclonal antibody</b>, by target:<br><br>Anti-<u>VEGF</u>, a circulating ligand: {{c1::<b>neutralization</b>}}"
             "<br>Anti-<u>HER2</u>, stops growth signaling at the cell surface: {{c1::<b>receptor blockade</b>}}"
             "<br>Binds a <u>marker</u> on the cell itself: {{c2::<b>Fc-mediated killing</b>}}"),
    # verso sem “;” (MODELOS C3)
    1795667022921: dict(Extra="Secretin raises cAMP there and opens CFTR<br>The chloride that leaves is swapped for "
                              "bicarbonate, and water follows<br><br>"),
}

# ---------- 2. Pedidos novos / imagens do Docs que ainda não tinham card ----------
ANCORA = {"70": 1794491888992, "bq83": 1795724928927, "78": 1794844471296, "81": 1795655492562}
NOVAS = [
    # “montar card de: fases do choque: compensado, progressivo (descompensado) e irreversível” — Modelo 1793875228525
    ("70", "choque-fases", "verde",
     "<b>Shock</b> stages, from reversible to fatal:<br><br>Reflexes still keep <u>heart and brain</u> perfused: "
     "{{c1::<b>compensated</b>}}<br><u>Lactic acidosis</u> dilates arterioles and organs fail: {{c1::<b>progressive</b>}}"
     "<br>Restoring flow can no longer <u>prevent death</u>: {{c1::<b>irreversible</b>}}",
     "Progressive is the decompensated stage<br>Irreversible: lysosomal leakage and heart failure persist after reperfusion"),
    # imagem da IA sobre caquexia: o que o organizador 1795724929179 não tinha (ciclo de Cori) — Modelo 1791631347467
    ("bq83", "caquexia-cori", "azul",
     "Tumor <u>lactate</u> goes back to the liver and is rebuilt into glucose by the {{c1::<b>Cori</b>}} cycle, "
     "an energy-wasting loop that deepens <b>cancer cachexia</b>",
     "Glycolysis gives 2 ATP per glucose and rebuilding it costs 6, so each turn loses 4 ATP"),
    # pendência de 25/11, fim do slide da 78 (p. 47: tipo 1, 2A, 2B) — Modelo 1794420136378
    ("78", "iarc-grupos", "azul",
     "<b>IARC</b> grade, by strength of evidence in humans:<br><br><u>Proven</u> (HBV, HPV 16): group {{c1::<b>1</b>}}"
     "<br><u>Probable</u> (Merkel cell polyomavirus): group {{c1::<b>2A</b>}}"
     "<br><u>Possible</u> (HIV-2, JC virus): group {{c1::<b>2B</b>}}",
     "International Agency for Research on Cancer (WHO)<br>The grade rates certainty of evidence, not potency"),
    # imagem da IA (Burnet × Prehn × Schreiber): Prehn é a única visão sem card vivo — Modelo 1791625434983
    ("81", "prehn-imunoestimulacao", "azul",
     "Prehn noted that a <u>weak</u> immune response can <u>feed</u> tumor growth instead of stopping it, "
     "an idea called {{c1::<b>immunostimulation</b>}}",
     "Burnet proposed surveillance and Schreiber immunoediting<br>Editing joins both: immunity kills sensitive cells and selects resistant clones"),
]

# tabela da imagem da IA (contraste × modalidade × mecanismo) no verso do organizador que já cobra os agentes
TABELA_CONTRASTE = (1792141769157,
    '<table><tr><th>Agent</th><th>Method</th><th>How it shows up</th></tr>'
    '<tr><td>Iodine</td><td>CT, angiography</td><td>absorbs X-rays</td></tr>'
    '<tr><td>Barium sulfate</td><td>radiography, GI studies</td><td>absorbs X-rays</td></tr>'
    '<tr><td>Gadolinium</td><td>MRI</td><td>shortens T1</td></tr>'
    '<tr><td>Microbubbles</td><td>ultrasound</td><td>reflect the sound back</td></tr>'
    '<tr><td>FDG-18F (tracer)</td><td>PET</td><td>emits positrons</td></tr></table>')


def negrito(texto):
    def f(m):
        c, ans, hint = m.group(1), m.group(2), m.group(3) or ""
        if re.search(r"<b>", ans):
            return m.group(0)
        return "{{c%s::<b>%s</b>%s}}" % (c, ans, hint)
    return CLOZE.sub(f, texto)


def palavras(html):
    return len(re.sub(r"<[^>]+>|\{\{c\d+::|\}\}|::[^}]*", " ", html).split())


anki = Anki()


def info(ids):
    return {x["noteId"]: x for x in anki("notesInfo", notes=sorted(set(ids)))}


alvo = sorted(set(SO_NEGRITO) | set(FIGURA) | set(REESCRITA) | {TABELA_CONTRASTE[0]})
assert not {str(n) for n in alvo} & CODEX, "nota em rodada do Codex"
vivas = info(alvo + list(ANCORA.values()))

edicoes, problemas = [], []
for nid in alvo:
    f = {k: v["value"] for k, v in vivas[nid]["fields"].items()}
    novo = dict(Text=f["Text"], Extra=f["Extra"])
    if nid in REESCRITA:
        novo.update(REESCRITA[nid])
    if nid in SO_NEGRITO:
        novo["Text"] = negrito(novo["Text"])
    if nid in FIGURA and FIGURA[nid] not in novo["Extra"]:
        novo["Extra"] = novo["Extra"].rstrip() + ("" if novo["Extra"].rstrip().endswith("<br><br>") else "<br><br>") + IMG.format(FIGURA[nid])
    if nid == TABELA_CONTRASTE[0] and "<table>" not in novo["Extra"]:
        novo["Extra"] = novo["Extra"].rstrip() + "<br><br>" + TABELA_CONTRASTE[1]
    mud = {k: v for k, v in novo.items() if v != f[k]}
    if mud:
        edicoes.append(dict(nid=nid, antes={k: f[k] for k in mud}, depois=mud))
    if nid != TABELA_CONTRASTE[0]:
        for nivel, msg in check_v21_destaques(novo["Text"]):
            problemas.append((nid, msg))

decks = {}
for k, nid in ANCORA.items():
    n = vivas[nid]
    tag, = [t for t in n["tags"] if re.match(r"NEBLI::20\d\d-uc", t)]
    deck, = {canonical(c["deckName"]) for c in anki("cardsInfo", cards=n["cards"])}
    decks[k] = dict(tag=tag, deck=deck)

novas = []
for k, chave, cor, frente, verso in NOVAS:
    tag = decks[k]["tag"]
    for nivel, msg in check_v21_destaques(frente):
        problemas.append((chave, msg))
    w = palavras(frente) + palavras(verso)
    if w > 45:
        problemas.append((chave, f"{w} palavras > 45"))
    novas.append(dict(destino=k, chave=chave, cor=cor, deck=decks[k]["deck"], palavras=w,
                      fields=dict(Text=frente, Extra=verso + "<br><br>"),
                      tags=sorted({tag, f"NEBLI::cor::{tag.removeprefix('NEBLI::')}::{cor}", "NEBLI::origem::Autoral",
                                   "NEBLI::escopo::aula", run, f"NEBLI::author::avulsos-20261126-{chave}",
                                   "NEBLI_comentario::pendente"})))

(root / "plano.json").write_text(json.dumps(dict(edicoes=edicoes, novas=novas, problemas=problemas),
                                            ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(edicoes)} edições, {len(novas)} notas novas, {len(problemas)} problemas de lint")
for p in problemas:
    print("  LINT", p)
for n in novas:
    print(f"  nova {n['chave']:24} {n['palavras']:3} palavras  {n['deck'].split('::')[-1]}")

if "--aplicar" not in sys.argv:
    raise SystemExit(0)
assert not problemas, "lint reprovou"


def diario(**r):
    with (root / "instalacao.jsonl").open("a", encoding="utf-8") as j:
        j.write(json.dumps(r, ensure_ascii=False) + "\n")


nomes = {canonical(d): d for d in anki("deckNames")}
suspenso = {}
for k, d in decks.items():
    q = f'deck:"{nomes[d["deck"]]}"'
    todos, parados = anki("findCards", query=q), anki("findCards", query=q + " is:suspended")
    suspenso[k] = bool(todos) and set(todos) == set(parados)

for nome, caminho in MIDIA.items():
    anki("storeMediaFile", filename=nome, path=str(caminho))

with escrita(anki, "avulsos-doc-estudo-20261126"):
    protegidas = set(em_tela(anki))
    atuais = info([e["nid"] for e in edicoes])
    for e in edicoes:
        nid = e["nid"]
        if nid in protegidas:
            diario(acao="protegida", nid=nid)
            continue
        cur = {k: v["value"] for k, v in atuais[nid]["fields"].items()}
        if any(cur[k] != v for k, v in e["antes"].items()):
            diario(acao="mudou-desde-a-leitura", nid=nid)
            continue
        anki("updateNoteFields", note=dict(id=nid, fields=e["depois"]))
        lido = {k: v["value"] for k, v in info([nid])[nid]["fields"].items()}
        assert all(lido[k] == v for k, v in e["depois"].items()), nid
        diario(acao="editada", nid=nid, antes=e["antes"], depois=e["depois"])
    for n in novas:
        tag_autor = f"NEBLI::author::avulsos-20261126-{n['chave']}"
        if anki("findNotes", query=f"tag:{tag_autor}"):
            diario(acao="ja-existia", chave=n["chave"])
            continue
        nid = anki("addNote", note=dict(deckName=n["deck"], modelName=MODEL, fields=n["fields"], tags=n["tags"]))
        nota = info([nid])[nid]
        for cid in nota["cards"]:
            anki("setSpecificValueOfCard", card=cid, keys=["flags"], newValues=[BANDEIRA[n["cor"]]], warning_check=True)
        if suspenso[n["destino"]]:
            anki("suspend", cards=nota["cards"])
        assert {k: v["value"] for k, v in nota["fields"].items()}["Text"] == n["fields"]["Text"]
        diario(acao="nova", nid=nid, chave=n["chave"], destino=n["destino"], cor=n["cor"], suspensa=suspenso[n["destino"]])
print("instalado")
