"""Família destaques (comando r): no deck de origem inteiro de cada card marcado, a resposta do cloze vai em negrito (padrão v21
aprovado por Davi em 25/11). Mecânico: só envolve em <b> a resposta que não tem negrito; texto e lacunas ficam iguais.
Notas já reescritas à mão (texto.json) ficam de fora. Também lista as que não têm destaque fora do cloze (lidas à mão)."""
import json, re, sys
from pathlib import Path
A_ = Path(__file__).resolve().parent
sys.path.insert(0, str(A_.parents[1]))
from nebli.decks import Anki
from nebli.lint_cards import check_v21_destaques
A = Anki()
r = json.loads((A_ / "RODADA.json").read_text())
manual = set(json.loads((A_ / "texto.json").read_text()))
CL = re.compile(r"\{\{(c\d+)::(.*?)(::[^{}]*?)?\}\}", re.S)
def negritar(t):
    def f(m):
        ans = m.group(2)
        if re.search(r"<(b|strong)\b", ans, re.I) or "<img" in ans or not re.sub(r"<[^>]+>|&nbsp;|\s", "", ans):
            return m.group(0)
        return "{{%s::<b>%s</b>%s}}" % (m.group(1), ans, m.group(3) or "")
    return CL.sub(f, t)
out, ler, vistos = {}, [], set()
for did, d in r["decks_destaques"].items():
    nids = sorted({c["note"] for c in A("cardsInfo", cards=d["cards"])})
    for n in A("notesInfo", notes=nids):
        nid = n["noteId"]
        if nid in vistos: continue
        vistos.add(nid)
        t = n["fields"].get("Text", {}).get("value")
        if t is None or str(nid) in manual: continue
        novo = negritar(t)
        if novo != t:
            out[str(nid)] = {"antes": t, "depois": novo, "did": did,
                             "anking": any(x.startswith("NEBLI::source::") for x in n["tags"])}
        if any("fora do cloze" in m for _, m in check_v21_destaques(novo)):
            ler.append((nid, t))
(A_ / "negrito.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(out), "notas com negrito na resposta;", len(ler), "sem destaque fora do cloze")
for nid, t in ler: print(nid, t[:300])
# 7 sem destaque fora do cloze: lidos e escritos à mão (pista sublinhada)
M = {
 1792713410955: '{{c2::Varizes do <b>cólon descendente</b>}} podem envolver <u>anastomoses</u> entre a {{c1::<b>veia cólica esquerda</b>}} e veias {{c1::<b>retroperitoneais</b>}} sistêmicas.',
 1795667046146: 'A depressão hepática relacionada à <u>flexura cólica direita</u> é a {{c1::<b>impressão cólica</b>}}.',
 1794245960265: 'O {{c1::<b>fascículo longitudinal medial</b>}} <u>liga os núcleos</u> dos nervos cranianos {{c2::<b>VI</b>}} e {{c2::<b>III</b>}}',
 1794245978516: 'O nervo {{c2::<b>facial (VII)</b>}} dá a inervação <u>parassimpática</u> das glândulas {{c1::<b>submandibular</b>}} e {{c1::<b>sublingual</b>}}',
 1794495624668: 'Sobre o encéfalo, a {{c1::<b>pia-máter</b>}} <u>desce ao fundo</u> de cada sulco, enquanto a {{c1::<b>aracnoide</b>}} <u>passa por cima</u> dos sulcos como um véu',
 1794844465218: 'Of the <b>Epstein-Barr virus</b> latency programmes, the one expressing <u>most oncogenic proteins</u>, linked to lymphoma, is latency {{c1::<b>III</b>}}',
 1795185229002: 'Mutations in <u>PTEN</u> lead to overactivity of {{c1::<b>mTOR</b>}} proto-oncogene',
}
for nid, t in M.items():
    e = out.get(str(nid)) or {"antes": dict(ler)[nid], "did": None, "anking": False}
    e["depois"] = t; e["manual"] = True
    out[str(nid)] = e
    assert not check_v21_destaques(t), nid
(A_ / "negrito.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(out), "no total")
