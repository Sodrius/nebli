#!/usr/bin/env python3
import re
from nebli.decks import Anki, escrita, em_tela

A = Anki()
TAGS = [
    "NEBLI::2026-uc03-biologia-molecular-46-expressao-eucariotos-i",
    "NEBLI::2026-uc03-biologia-molecular-52-expressao-eucariotos-ii",
]
CLOZE = re.compile(r"\{\{(c\d+)::(.*?)(::[^}]*)?\}\}", re.S)


def bold(match):
    body = match.group(2)
    if re.search(r"<(?:b|strong)>", body, re.I):
        return match.group(0)
    return "{{" + match.group(1) + "::<b>" + body + "</b>" + (match.group(3) or "") + "}}"


current = em_tela(A)
changed = []
skipped = []
with escrita(A, "negrito autorais próximos aos comentários 2026-10-20", sync=False):
    for tag in TAGS:
        ids = A("findNotes", query=f'tag:"{tag}" tag:NEBLI::origem::Autoral')
        for note in A("notesInfo", notes=ids):
            nid = note["noteId"]
            if nid in current:
                skipped.append(nid)
                continue
            old = note["fields"].get("Text", {}).get("value", "")
            new = CLOZE.sub(bold, old)
            if new == old:
                continue
            A("updateNoteFields", note={"id": nid, "fields": {"Text": new}})
            A("addTags", notes=[nid], tags="NEBLI::feedback::negrito-proximidade-20261020")
            changed.append(nid)
print({"corrigidos": changed, "pulados_em_tela": skipped})
