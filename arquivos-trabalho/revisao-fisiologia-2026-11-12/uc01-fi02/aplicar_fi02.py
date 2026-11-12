"""Ajuste da UC01 Fisio 02 (F-20261112-CLAUDE-09, 12/11): só o que é da aula. Nada apagado; idempotente."""
import json
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela, now
A=Anki(); J=(Path(__file__).parent/"journal.jsonl").open("a")
LES="2026-uc01-fisiologia-02-compartimentos-homeostase"; SH="fi02"
DECK="NEBLI::UC01::P1::Fisiologia::02 Compartimentos e homeostase"
RESERVA="Referências::Referências Externas::Reserva histórica UC01::02 Compartimentos e homeostase"
RUN="NEBLI::run::revisao-fisio-20261112"
def log(**k): k["at"]=now(); J.write(json.dumps(k,ensure_ascii=False)+"\n"); print(k)
RESERVAR={1794507376990:"osmolalidade sérica 275–295 mOsm/kg: repete o 290 mOsm/L da lâmina em outra unidade, não dado",
          1794507374106:"inulina ou manitol: nome de marcador não dado; o card de diluição cobra a prova"}
DEVOLVER={1791729316389:("NEBLI::UC03::P2::Bioquímica::33 Integração metabólica II","insulina em músculo/fígado e glicogenólise: além da lâmina 32"),
          1792240376670:("NEBLI::UC03::P1::Bioquímica::10 Ação hormonal","Na+/K+-ATPase e metabolismo basal pela tireoide: além da lâmina 34"),
          1792346400518:("Referências::Referências Externas::Reserva histórica UC07","hipotálamo anterior: a aula diz só sistema nervoso")}
EXTRA={"uc01-fi02-volumes-litros":"Total body water is 42 L, and extracellular fluid is 14 liters.<br>Interstitial fluid is about 10.3 liters (exams round it to 10.5 liters).",
       "uc01-fi02-ph-ic":"Extracellular pH is a regulated variable, kept at 7.3 to 7.4.",
       "uc01-fi02-variaveis-referencia":"Feedback loops keep each one near its reference value.<br>Blood glucose is also regulated, with a reference of about 130 mg/dL."}
NOVOS=[("uc01-fi02-o2-referencia","fi02-36","<b>O2 homeostasis</b>: the nervous system keeps PO2 near a reference value of about {{c1::40}} mmHg, increasing breathing when it falls",
        "O2 comes from the air and crosses plasma and interstitial fluid to reach the cells.<br>Breathing is the effector of this loop.<br><br>"),
       ("uc01-fi02-adrenais-osmolaridade","fi02-38","In <b>osmolarity homeostasis</b>, the nervous system and the {{c1::adrenal glands}} act on the kidneys to keep extracellular osmolarity near 290 mOsm per liter",
        "The kidneys change how much water leaves in the urine.<br>Water gained or lost changes osmolarity and therefore cell volume.<br><br>")]
with escrita(A,"ajuste uc01 fi02",sync=False):
    tela=em_tela(A)
    if not A("findCards",query=f'deck:"{RESERVA}"'): A("createDeck",deck=RESERVA)
    for nid,mot in RESERVAR.items():
        if nid in tela: log(acao="em-tela",nid=nid); continue
        n=A("notesInfo",notes=[nid])[0]
        A("suspend",cards=n["cards"]); A("changeDeck",cards=n["cards"],deck=RESERVA)
        A("addTags",notes=[nid],tags=f"NEBLI::retirado::fora-da-aula-{SH} {RUN}"); log(acao="reserva",nid=nid,motivo=mot)
    for nid,(deck,mot) in DEVOLVER.items():
        if nid in tela: log(acao="em-tela",nid=nid); continue
        n=A("notesInfo",notes=[nid])[0]
        tira=[t for t in n["tags"] if t==f"NEBLI::{LES}" or t.startswith(f"NEBLI::cor::{LES}::") or t.startswith(f"NEBLI::ordem::{SH}-") or t==f"NEBLI::reavaliar::{LES}" or t.startswith("NEBLI::reavaliar::uc01")]
        A("changeDeck",cards=n["cards"],deck=deck)  # continuam suspensos, como Davi deixou
        if tira: A("removeTags",notes=[nid],tags=" ".join(tira))
        A("addTags",notes=[nid],tags=f"NEBLI::retirado::de-{SH} {RUN}"); log(acao="devolvido",nid=nid,deck=deck,tags_tiradas=tira,motivo=mot)
    for key,ex in EXTRA.items():
        nid=A("findNotes",query=f'"tag:NEBLI::author::{key}"')[0]
        if nid in tela: log(acao="em-tela",nid=nid); continue
        A("updateNoteFields",note={"id":nid,"fields":{"Extra":ex}}); log(acao="sem-metatexto",key=key,nid=nid)
    for key,ordem,text,extra in NOVOS:
        if A("findNotes",query=f'"tag:NEBLI::author::{key}"'): log(acao="ja-existe",key=key); continue
        nid=A("addNote",note={"deckName":DECK,"modelName":"NEBLI AnKing independente - v3","fields":{"Text":text,"Extra":extra},
              "tags":[f"NEBLI::{LES}",f"NEBLI::cor::{LES}::azul","NEBLI::escopo::aula",f"NEBLI::author::{key}",f"NEBLI::ordem::{ordem}","NEBLI::origem::Autoral",RUN],
              "options":{"allowDuplicate":False,"duplicateScope":"deck"}})
        cards=A("findCards",query=f"nid:{nid}"); A("suspend",cards=cards)
        for c in cards:
            try: A("setSpecificValueOfCard",card=c,keys=["flags"],newValues=[4],warning_check=True)
            except RuntimeError as e: log(acao="bandeira-pendente",card=c)
        log(acao="criado",key=key,nid=nid,cards=cards)
