"""Imagens verificadas nas aulas e pequenos reparos de escrita da rodada."""
import json
import re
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
PICTURES = {
    1791625426108: "im22-63.png",
    1791628675824: "mb48-35.png",
    1792173500395: "mb43-44.png",
    1792695036313: "mb58-72.png",
    1793199679755: "nebli-mb60-direct-elisa-openstax.webp",
    1793476863707: "bt03-29.png",
}
for name in set(PICTURES.values()) | {"nebli-mb60-indirect-elisa-openstax.webp"}:
    shutil.copy2(HERE / "fontes-candidatas" / name, MEDIA / ("nebli-0411-" + name))

def img(name, width=850):
    return f'<img src="nebli-0411-{name}" style="width:100%;max-width:{width}px;height:auto">'

def changed(nid, before):
    result = {}
    if nid == 1791625426108:
        result["Extra"] = before["Extra"].rstrip() + '<br><br>' + img("im22-63.png")
    elif nid == 1791628675824:
        result["Extra"] = re.sub(r'<br><img src="mb48-micetoma-graos.png"[^>]*>', '', before["Extra"]) + '<br><br>' + img("mb48-35.png")
    elif nid == 1792173500395:
        result["Extra"] = before["Extra"].rstrip() + '<br><br>' + img("mb43-44.png")
    elif nid == 1792695036313:
        result["Text"] = '<div data-nebli-organizacao="true"><b>Retroviral RNA</b> becomes DNA, then new viral RNA:<br>- Reverse transcription starts from a host {{c1::tRNA}} primer.<br>- After integration, host {{c1::RNA polymerase II}} transcribes the provirus.</div>'
        result["Extra"] = 'Reverse transcriptase makes DNA before integration. Host RNA polymerase II then makes transcripts from the integrated provirus.<br><br>' + img("mb58-72.png")
    elif nid == 1793199679755:
        result["Extra"] = 'Direct ELISA detects sample antigen with an enzyme-linked antibody. Indirect diagnostic ELISA detects patient antibody bound to known antigen, then uses an enzyme-linked secondary antibody.<br><br><b>Direct</b><br>' + img("nebli-mb60-direct-elisa-openstax.webp") + '<br><br><b>Indirect</b><br>' + img("nebli-mb60-indirect-elisa-openstax.webp", 620)
    elif nid == 1793476863707:
        result["Extra"] = before["Extra"].rstrip() + '<br><br>' + img("bt03-29.png")
    elif nid == 1792713392838:
        result["Extra"] = 'A veia porta e a artéria hepática própria levam sangue ao fígado; os ductos hepáticos conduzem a bile para fora. As três estruturas seguem no pedículo hepático.<br><br><img src="khref-porta-hepatis-b9a6b90d-back.jpg" style="width:100%;max-width:850px;height:auto">'
    elif nid == 1792756972610:
        result["Text"] = '<div data-nebli-organizacao="true"><b>Rotavirus diarrhea</b> has two mechanisms:<br>- NSP4 raises Ca²⁺-linked Cl⁻ secretion: {{c1::secretory}} diarrhea<br>- Enterocyte injury reduces lactase; unabsorbed lactose retains water: {{c1::osmotic}} diarrhea</div>'
        result["Extra"] = 'The two mechanisms can occur together: NSP4 drives secretion and damaged enterocytes leave lactose unabsorbed.'
    elif nid == 1792786396137:
        result["Text"] = '<b>trp attenuation</b> depends on coupled transcription and translation: in bacteria, a ribosome translates the leader while its RNA is still being {{c1::transcribed}}. A eukaryotic {{c2::nucleus}} separates the two processes.'
    elif nid == 1793301693418:
        result["Extra"] = re.sub(r'width="778"', 'style="width:100%;max-width:676px;height:auto"', before["Extra"])
    elif nid in (1791629595197, 1791630174044):
        result["Extra"] = re.sub(r'<br>\s*<small>[^<]*(?:Aula|slide)[^<]*</small>', '', before["Extra"], flags=re.I)
    return result

nids = [1791625426108, 1791628675824, 1792173500395, 1792695036313,
        1793199679755, 1793476863707, 1792713392838, 1792756972610,
        1792786396137, 1793301693418, 1791629595197, 1791630174044]
protected = em_tela(A)
prepared, backup = {}, {}
for nid in nids:
    if nid in protected:
        print("EM TELA, ADIADO", nid)
        continue
    live = A("notesInfo", notes=[nid])[0]
    before = {k:v["value"] for k,v in live["fields"].items()}
    expected = snapshot[nid]["fields"] if nid in snapshot else before
    changes = changed(nid, before)
    if any(before.get(k) != expected.get(k) for k in changes):
        print("ALTERADO POR OUTRO EXECUTOR, ADIADO", nid)
        continue
    changes = {k:v for k,v in changes.items() if before.get(k) != v}
    if not changes: continue
    backup[str(nid)] = {"fields": {k:before[k] for k in changes}, "tags":live["tags"]}
    prepared[nid] = changes
(HERE / "backup-parte2.json").write_text(json.dumps(backup, ensure_ascii=False, indent=1), encoding="utf-8")
with escrita(A, "comentários 04/11 parte 2", sync=True):
    for nid, fields in prepared.items():
        A("updateNoteFields", note={"id":nid,"fields":fields})
        tags = [t for t in backup[str(nid)]["tags"] if t.startswith("NEBLI::comando::")]
        if tags: A("removeTags", notes=[nid], tags=" ".join(tags))
print("CORRIGIDOS", sorted(prepared))
