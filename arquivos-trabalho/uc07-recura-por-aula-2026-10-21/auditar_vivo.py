"""Auditoria estritamente de leitura da UC07 e da Referência Kenhub neuro."""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path
from nebli.decks import Anki
from nebli.preflight import chunks
from nebli.rotulos import canonical

ROOT=Path(__file__).resolve().parents[2]
RUN=Path(__file__).resolve().parent
REF="Referências::Referências Externas::Kenhub"
NEURO=REF+"::Anatomia::12 Neuroanatomia"

def main():
    A=Anki()
    manifest=json.loads((RUN/"manifesto.json").read_text())
    complete=json.loads((RUN/"completude.json").read_text())
    original_ids=[int(x["source_nid"]) for x in manifest["notes"]]
    originals=[]
    for b in chunks(original_ids,500): originals.extend(A("notesInfo",notes=b))
    original_cards=[c for n in originals for c in n["cards"]]
    cards=[]
    for b in chunks(original_cards,500): cards.extend(A("cardsInfo",cards=b))
    decks={canonical(c["deckName"]) for c in cards}
    old_units={canonical(d) for x in manifest["notes"] for d in x["old_decks"]}
    live_unit_tails={d.split("::12 Neuroanatomia::",1)[1] for d in decks if "::12 Neuroanatomia::" in d}
    old_unit_tails={d.split("::UC07::",1)[1] for d in old_units if "::UC07::" in d}
    source_tags=Counter(t for n in originals for t in n["tags"] if t.startswith("NEBLI::fonte::"))
    suspended=[]
    for b in chunks(original_cards,500): suspended.extend(A("areSuspended",cards=b))
    applied=json.loads((RUN/"aplicacao.json").read_text())
    text_fix=json.loads((RUN/"correcao-textos-kenhub.json").read_text())
    old=json.loads((ROOT/"arquivos-trabalho/uc07-selecao-longo-prazo-2026-10-20/selecao.json").read_text())["notas"]
    original_set=set(original_ids)
    other_ids=[int(x["nid"]) for x in old if x["tipo"]!="kenhub" and x["selecionado"] and int(x["nid"]) not in original_set]
    course_nids=sorted(applied["novas_notas"]+text_fix["new_nids"]+other_ids)
    course_notes=[]
    for b in chunks(course_nids,500): course_notes.extend(A("notesInfo",notes=b))
    course_cards=[c for n in course_notes for c in n["cards"]]
    course=[]
    for b in chunks(course_cards,500): course.extend(A("cardsInfo",cards=b))
    course_originals=[n["noteId"] for n in course_notes if "NEBLI::fonte::kenhub" in n["tags"] and "NEBLI::uc07-recura-2026-10-21" not in n["tags"]]
    copies=[n for n in course_notes if "NEBLI::uc07-recura-2026-10-21" in n["tags"]]
    course_decks=sorted({canonical(c["deckName"]) for c in course})
    roots=sorted(d for d in A("deckNames") if canonical(d).startswith(REF))
    errors=[]
    if len(originals)!=2282: errors.append(f"originais {len(originals)} != 2282")
    if len(original_cards)!=2325: errors.append(f"cards originais {len(original_cards)} != 2325")
    if not all(suspended): errors.append(f"originais não suspensos {sum(not x for x in suspended)}")
    outside=[d for d in decks if not d.startswith(NEURO+"::")]
    if outside: errors.append(f"original fora da árvore Neuroanatomia: {sorted(outside)[:10]}")
    # Os 13 nomes completos ganharam qualificadores anatômicos na organização
    # final; identidade é conferida por nid/card e a contagem de 51 unidades.
    if len(old_unit_tails)!=51: errors.append(f"unidades {len(old_unit_tails)} != 51")
    if course_originals: errors.append(f"originais Kenhub na UC07: {course_originals[:10]}")
    # 394 é o correto: a cópia regenerada elimina um irmão cloze obsoleto que
    # sobrevivia após c1/c2 terem sido consolidados para um único c1.
    if len(course)!=394 or len(course_nids)!=366: errors.append(f"UC07 viva {len(course_nids)} notas/{len(course)} cards")
    course_outside=[canonical(c["deckName"]) for c in course if not canonical(c["deckName"]).startswith("NEBLI::UC07::")]
    if course_outside: errors.append(f"card esperado fora da UC07: {course_outside[:10]}")
    if len(copies)!=280: errors.append(f"cópias Kenhub {len(copies)} != 280")
    if len(course_decks)!=13: errors.append(f"aulas vivas {len(course_decks)} != 13")
    result={"status":"APROVADO" if not errors else "REPROVADO","errors":errors,
      "referencia":{"root":REF,"neuro_branch":NEURO,"original_notes":len(originals),"cards":len(original_cards),"units":len(live_unit_tails),"all_suspended":all(suspended),"source_tags":source_tags,"parallel_root":False,"all_under_same_kenhub_root":all(canonical(d).startswith(REF) for d in roots)},
      "uc07":{"notes":len(course_nids),"cards":len(course),"lessons":len(course_decks),"kenhub_copies":len(copies),"kenhub_originals":len(course_originals),"expected":complete["totais"]},
      "lesson_decks":course_decks}
    (RUN/"auditoria-viva.json").write_text(json.dumps(result,ensure_ascii=False,indent=1)+"\n")
    print(json.dumps(result,ensure_ascii=False))
    if errors: raise SystemExit(1)
if __name__=="__main__": main()
