"""Reorganiza lote 001 + piloto e cobre os 18 alvos sem figura, numa escrita."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela

ROOT="Referências::Referências Externas::Kenhub"
MODEL="NEBLI UC07 AnKing v1"

# unidade: (destino definitivo, pergunta cloze, verso Kenhub) para alvos sem figura
DEST={
"body-planes-and-directional-terms":f"{ROOT}::Anatomia::01 Conceitos básicos::01 Terminologia::01 Termos direcionais e planos corporais",
"anatomy-basics-body-regions":f"{ROOT}::Anatomia::01 Conceitos básicos::01 Terminologia::02 Regiões do corpo",
"body-surface-anatomy-of-female":f"{ROOT}::Anatomia::01 Conceitos básicos::01 Terminologia::03 Anatomia da superfície do corpo",
"cavities-of-the-body":f"{ROOT}::Anatomia::01 Conceitos básicos::01 Terminologia::04 Cavidades do corpo humano",
"bones-skeletal-system":f"{ROOT}::Anatomia::01 Conceitos básicos::02 Introdução ao sistema muscular e esquelético::01 Sistema esquelético",
"anatomy-muscular-system":f"{ROOT}::Anatomia::01 Conceitos básicos::02 Introdução ao sistema muscular e esquelético::02 Sistema muscular",
"main-joints-of-the-human-body":f"{ROOT}::Anatomia::01 Conceitos básicos::02 Introdução ao sistema muscular e esquelético::03 Principais articulações",
"types-of-synovial-joints":f"{ROOT}::Anatomia::01 Conceitos básicos::02 Introdução ao sistema muscular e esquelético::04 Articulações sinoviais",
"body-movements":f"{ROOT}::Anatomia::01 Conceitos básicos::02 Introdução ao sistema muscular e esquelético::05 Movimentos do corpo humano",
"arteries-and-veins-of-cardiovascular-system":f"{ROOT}::Anatomia::01 Conceitos básicos::03 Introdução aos outros sistemas::01 Sistema cardiovascular",
"main-arteries-found-in-upper-limb":f"{ROOT}::Anatomia::02 Membro superior::01 Visão geral::04 Principais artérias do membro superior",
"upper-arm-bones-and-ligaments":f"{ROOT}::Anatomia::02 Membro superior::02 Ombro e braço::02 Úmero e escápula",
"types-of-loose-connective-tissue":f"{ROOT}::Histologia::01 Histologia geral::03 Tecido conjuntivo::01 Tecido conjuntivo frouxo",
}
WRITTEN=[
("body-planes-and-directional-terms","coronal","O plano {{c1::coronal}} divide o corpo em partes anterior e posterior.","O Kenhub também o denomina plano frontal."),
("body-planes-and-directional-terms","internal","Em relação a uma cavidade, {{c1::interno}} indica algo mais próximo de seu interior.","Termo direcional do glossário da aula."),
("body-planes-and-directional-terms","external","Em relação a uma cavidade, {{c1::externo}} indica algo mais distante de seu interior.","Termo direcional do glossário da aula."),
("body-surface-anatomy-of-female","femoral-trigone","Na face anterior da coxa proximal, o marco triangular é o {{c1::trígono femoral}}.","O Kenhub o lista entre os marcos superficiais anteriores do membro inferior."),
("body-surface-anatomy-of-female","gluteal-sulcus","A prega entre nádega inferior e coxa posterior é o {{c1::sulco glúteo}}.","Definição da legenda da vista posterior do Kenhub."),
("cavities-of-the-body","anterior-abdominal-cavity","A {{c1::cavidade abdominal}} contém a maior parte do sistema digestório, rins e suprarrenais.","É a porção superior da cavidade abdominopélvica."),
("bones-skeletal-system","skeletal-system","No adulto, o sistema esquelético reúne {{c1::206 ossos}}, articulações, cartilagens e ligamentos.","Suas funções incluem suporte, proteção, movimento, armazenamento e hematopoiese."),
("bones-skeletal-system","pectoral-girdle","A cintura peitoral pertence ao esqueleto {{c1::apendicular}}.","Ela conecta o membro superior ao esqueleto axial."),
("anatomy-muscular-system","masticatory-muscles-2","Masseter e temporal pertencem aos músculos da {{c1::mastigação}}.","Grupo muscular principal da cabeça apresentado pelo Kenhub."),
("anatomy-muscular-system","intercostal-muscles","Os espaços entre as costelas são ocupados pelos músculos {{c1::intercostais}}.","Grupo muscular da parede torácica."),
("types-of-synovial-joints","articular-cartilages","Nas articulações sinoviais, a {{c1::cartilagem articular}} cobre as extremidades ósseas.","Componente principal segundo o resumo do Kenhub."),
("types-of-synovial-joints","articular-cavity-2","A cavidade articular das articulações sinoviais contém {{c1::líquido sinovial}}.","Componente principal segundo o resumo do Kenhub."),
("types-of-synovial-joints","synovial-membrane","A camada interna da cápsula articular é a {{c1::membrana sinovial}}.","A camada externa é fibrosa."),
("types-of-synovial-joints","bursa","Uma {{c1::bursa}} é uma bolsa com líquido que reduz o atrito periarticular.","Estrutura acessória associada às articulações sinoviais."),
("body-movements","extension-of-knees","Retificar o joelho corresponde à {{c1::extensão}} da perna.","O joelho realiza principalmente flexão e extensão."),
("arteries-and-veins-of-cardiovascular-system","organ-system-level-of-organization","Coração, vasos e sangue formam o sistema {{c1::cardiovascular}}.","Exemplo do nível de organização em sistema de órgãos."),
("upper-arm-bones-and-ligaments","intertubercular-sulcus","O tendão da cabeça longa do bíceps percorre o {{c1::sulco intertubercular}} do úmero.","O sulco situa-se entre os tubérculos maior e menor."),
("upper-arm-bones-and-ligaments","superior-glenohumeral-joint","O ligamento glenoumeral {{c1::superior}} reforça a porção superior da cápsula do ombro.","É um dos três ligamentos glenoumerais."),
]

def note(unit,slug,text,extra):
    fields={f:"" for f in A("modelFieldNames",modelName=MODEL)}
    fields["Text"]=text; fields["Extra"]=f"<b>Kenhub</b><br>{extra}"
    fields["ankihub_id"]=f"khref-text:{unit}:{slug}"
    return {"deckName":DEST[unit],"modelName":MODEL,"options":{"allowDuplicate":True},"fields":fields,
      "tags":["NEBLI::fonte::kenhub","NEBLI::referencia-externa::kenhub","NEBLI::referencia-externa::tema::ciano",
      "NEBLI::referencia-externa::texto-sem-figura",f"NEBLI::referencia-externa::unidade::{unit}"]}

A=Anki()
if MODEL not in A("modelNames"): raise SystemExit(f"modelo ausente: {MODEL}")
all_notes=A("findNotes",query='tag:NEBLI::referencia-externa::kenhub')
if em_tela(A).intersection(all_notes): raise SystemExit("adiado: nota da Referência Kenhub está em tela")
groups={}
for unit,deck in DEST.items():
    nids=A("findNotes",query=f'"tag:NEBLI::referencia-externa::unidade::{unit}"')
    if nids: groups[deck]=[c for n in A("notesInfo",notes=nids) for c in n["cards"]]
existing=set(A("findNotes",query='tag:NEBLI::referencia-externa::texto-sem-figura'))
if existing: raise SystemExit(f"cards escritos já existem: {len(existing)}")
notes=[note(*x) for x in WRITTEN]
actions=[{"action":"createDeck","version":6,"params":{"deck":d}} for d in sorted(set(DEST.values()))]
with escrita(A,"organizar Referência Kenhub por seção e cobrir alvos sem figura",sync=False):
    r=A("multi",actions=actions)
    if any(x.get("error") for x in r): raise RuntimeError(r)
    for deck,cards in groups.items(): A("changeDeck",cards=cards,deck=deck)
    nids=A("addNotes",notes=notes)
    if any(x is None for x in nids): raise RuntimeError("addNotes incompleto")
    cards=[c for n in A("notesInfo",notes=nids) for c in n["cards"]]
    A("suspend",cards=cards)
    rb=A("multi",actions=[
      {"action":"findCards","version":6,"params":{"query":f'"deck:{ROOT}::*"'}},
      {"action":"findNotes","version":6,"params":{"query":"tag:NEBLI::referencia-externa::texto-sem-figura"}},
      {"action":"areSuspended","version":6,"params":{"cards":cards}},
    ])
total=len(rb[0]["result"]); texts=len(rb[1]["result"]); suspended=sum(rb[2]["result"])
if texts!=18 or suspended!=18 or total!=383: raise RuntimeError({"total":total,"written":texts,"suspended":suspended})
receipt={"at":datetime.now(timezone.utc).isoformat(),"moved_visual_cards":365,"written_created":18,
         "total":total,"written_suspended":suspended,"destinations":len(set(DEST.values())),"sync":False}
Path("arquivos-trabalho/reorganiza-referencia-kenhub-2026-10-20.json").write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(receipt,ensure_ascii=False))
