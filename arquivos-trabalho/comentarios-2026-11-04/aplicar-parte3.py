"""Fecha comandos de imagem/comentário restantes após inspeção das fontes."""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from nebli.decks import Anki, em_tela, escrita

HERE = Path(__file__).resolve().parent
MEDIA = Path.home() / "Library/Application Support/Anki2/User 1/collection.media"
A = Anki()
snapshot = {v["nid"]: v for v in json.loads((HERE / "retrato-vivo.json").read_text())["items"]}
sources = ["nebli-fi08-peristalse-jci143771-f2.jpg", "nebli-pt47-mtb-pmc3170014-f1.jpg", "nebli-uc07-ramo-ascendente-usf.gif"]
for name in sources:
    shutil.copy2(HERE / "fontes-candidatas" / name, MEDIA / name)

def changes(nid, f):
    if nid == 1790999270107:
        return {"Extra": 'Enterochromaffin cells release 5-HT after mucosal stimulation. Intrinsic sensory neurons trigger contraction above the bolus and relaxation below it.<br><br><img src="nebli-fi08-peristalse-jci143771-f2.jpg" style="width:100%;max-width:850px;height:auto">'}
    if nid == 1791716418424:
        return {"Extra": 'A macrophage normally fuses its phagosome with lysosomes and acidifies the compartment. Live <i>M. tuberculosis</i> can delay maturation and fusion, preserving an intracellular niche; IFN-γ activation helps restore killing.<br><br><img src="nebli-pt47-mtb-pmc3170014-f1.jpg" style="width:100%;max-width:658px;height:auto">'}
    if nid == 1792588687068:
        return {"Extra": 'The ascending ramus (S″ in the figure) rises from the lateral sulcus into the inferior frontal gyrus. It separates pars triangularis anteriorly from pars opercularis posteriorly.<br><br><img src="nebli-uc07-ramo-ascendente-usf.gif" style="width:100%;max-width:850px;height:auto">'}
    if nid == 1792065183130:
        return {"NEBLI_Comentario": f["NEBLI_Comentario"] + '<br>CORRIGIDO, 04, 11, 26 (Codex).'}
    return {}

nids = [1790999270107, 1791716418424, 1792588687068,
        1791625430082, 1792695052637, 1792065183130]
protected = em_tela(A)
backup, prepared = {}, {}
for nid in nids:
    if nid in protected:
        print("EM TELA, ADIADO", nid)
        continue
    live = A("notesInfo", notes=[nid])[0]
    f = {k:v["value"] for k,v in live["fields"].items()}
    ch = changes(nid, f)
    if any(f.get(k) != snapshot[nid]["fields"].get(k) for k in ch):
        print("ALTERADO POR OUTRO EXECUTOR, ADIADO", nid)
        continue
    tags = [t for t in live["tags"] if t.startswith("NEBLI::comando::")]
    if not ch and not tags: continue
    backup[str(nid)] = {"fields": {k:f[k] for k in ch}, "tags":live["tags"]}
    prepared[nid] = (ch, tags)
(HERE / "backup-parte3.json").write_text(json.dumps(backup, ensure_ascii=False, indent=1), encoding="utf-8")
with escrita(A, "comentários 04/11 parte 3", sync=True):
    for nid, (ch, tags) in prepared.items():
        if ch: A("updateNoteFields", note={"id":nid,"fields":ch})
        if tags: A("removeTags", notes=[nid], tags=" ".join(tags))
print("CORRIGIDOS", sorted(prepared))
