"""Correções de 04/11 com backup, conferência de concorrência e IDs preservados."""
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

edits = {
    1793476864207: {
        "Text": '<div data-nebli-organizacao="true"><b>Enteroendocrine cells</b>: identify the hormone from its main effect.<br>- L cell · satiety and slower gastric emptying: {{c1::GLP-1}}<br>- I cell · pancreatic enzymes and gallbladder contraction: {{c1::CCK}}<br>- K cell · insulin release after oral nutrients: {{c1::GIP}}<br>- Enterochromaffin cell · peristaltic reflex: {{c1::serotonin}}<br>- Gastric X/A-like cell · hunger: {{c1::ghrelin}}</div>',
        "Extra": 'L, I and K cells are intestinal. Enterochromaffin cells release 5-HT; gastric X/A-like cells release ghrelin.',
    },
    1793784421465: {
        "Text": '<div data-nebli-organizacao="true"><b>Hypersensitivity types</b> by the effector that causes tissue injury:<br>- I · mast-cell activation: {{c1::IgE}}<br>- II · antibody against a fixed cell or matrix antigen: {{c1::IgG/IgM}}<br>- III · deposited antigen–antibody aggregates: {{c1::immune complexes}}<br>- IV · direct cytotoxicity or macrophage activation: {{c1::T cells}}</div>',
    },
    1792787430076: {
        "Text": '<div data-nebli-organizacao="true"><b>How viruses injure the host</b>:<br>- direct infection: {{c1::cell destruction}} or dysfunction<br>- immune response: {{c1::inflammation}} and cytokine-mediated damage<br>- signals from infected cells: {{c1::paracrine effects}} on neighbors<br>- persistent change: tumor induction</div>',
        "Extra": 'Rotavirus NSP4 can affect neighboring enterocytes even when they are not infected.',
    },
    1792065183130: {
        "Text": '<b>Endemic systemic mycoses</b> begin when environmental fungal propagules in soil enter through {{c1::inhalation}}. Their geographic range follows the fungus’s ecological niche.',
        "Extra": 'At body temperature, these dimorphic fungi grow in a tissue form. Soil exposure and inhalation explain why a local environmental reservoir can cause lung infection.',
    },
    1790981519924: {"Extra": None},
    1791575029793: {"Extra": None},
    1791983681904: {"Extra": None},
    1791630172920: {"Extra": None},
    1792695020938: {"Extra": None},
    1793199677071: {"Extra": None},
}

def rewrite(nid, fields):
    result = dict(fields)
    if nid == 1790981519924:
        result["Extra"] = fields["Extra"] + '<br><br><img src="nebli-an07-ducto-toracico-slide9.png" style="width:100%;max-width:850px;height:auto">'
    elif nid in (1791575029793, 1791983681904):
        result["Extra"] = re.sub(r'\bwidth="(?:460|778)"', 'style="width:100%;max-width:850px;height:auto"', fields["Extra"])
    elif nid in (1791630172920, 1792695020938, 1793199677071):
        result["Extra"] = re.sub(r'<br>\s*<small>[^<]*(?:Aula|slide)[^<]*</small>', '', fields["Extra"], flags=re.I)
    if nid == 1793784421465:
        result["Extra"] = 'Types I–III are antibody-mediated; type IV is T-cell-mediated. The effector predicts the mechanism of tissue injury.<br><br><img src="im64-gell-slide2.png" style="width:100%;max-width:850px;height:auto">'
    if nid in (1793476864207, 1793784421465, 1792695020938, 1793199677071):
        result["NEBLI_Comentario"] = fields["NEBLI_Comentario"] + '<br>CORRIGIDO, 04, 11, 26 (Codex).'
    return result

protected = em_tela(A)
backup = {}
prepared = {}
for nid, change in edits.items():
    if nid in protected:
        print("EM TELA, ADIADO", nid)
        continue
    live = A("notesInfo", notes=[nid])[0]
    before = {k: v["value"] for k, v in live["fields"].items()}
    old = snapshot[nid]["fields"]
    changed_elsewhere = [field for field in set(change) | {"NEBLI_Comentario"} if before.get(field) != old.get(field)]
    if changed_elsewhere:
        print("ALTERADO POR OUTRO EXECUTOR, ADIADO", nid, changed_elsewhere)
        continue
    after = rewrite(nid, before)
    after.update({k:v for k,v in change.items() if v is not None})
    diff = {k:v for k,v in after.items() if before.get(k) != v}
    if diff:
        backup[str(nid)] = {"fields": {k:before[k] for k in diff}, "tags": live["tags"]}
        prepared[nid] = diff

(HERE / "backup-parte1.json").write_text(json.dumps(backup, ensure_ascii=False, indent=1), encoding="utf-8")
src = HERE / "fontes-candidatas/nebli-an07-ducto-toracico-slide9.png"
if 1790981519924 in prepared:
    shutil.copy2(src, MEDIA / src.name)
with escrita(A, "comentários 04/11 parte 1", sync=True):
    for nid, fields in prepared.items():
        A("updateNoteFields", note={"id": nid, "fields": fields})
    for nid in (1790981519924, 1791575029793, 1791983681904, 1791630172920, 1792695020938, 1793199677071, 1792787430076, 1793476864207, 1793784421465, 1792065183130):
        if nid not in prepared: continue
        tags = [t for t in snapshot[nid]["tags"] if t.startswith("NEBLI::comando::")]
        if tags: A("removeTags", notes=[nid], tags=" ".join(tags))
print("CORRIGIDOS", sorted(prepared))
