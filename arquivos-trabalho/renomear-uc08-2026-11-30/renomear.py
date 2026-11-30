"""Davi, 30/11: “tem que voltar os nomes dos decks a ter os números”. Os 14 decks-aula da UC08 nunca tiveram o número
(as pastas deck-aula-uc08-<cod>NN-* têm). Move os cards para o nome com número, copia o preset de opções e apaga o
deck antigo só se ficou vazio. Uso: python3 renomear.py [--aplicar]"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki, escrita, em_tela

R = "NEBLI::Primeiro ano::Segundo semestre::UC08::"
NUM = {
 "P1::Anatomia::Esôfago, estômago e intestino delgado": "01",
 "P1::Anatomia::Intestino grosso e canal anal": "02",
 "P1::Biologia Tecidual::Estrutura do estômago": "03",
 "P1::Biologia Tecidual::Intestinos": "04",
 "P2::Fisiologia::Digestão e absorção dos nutrientes": "05",
 "P2::Fisiologia::Secreção gástrica": "06",
 "P1::Anatomia::Vascularização das vísceras": "07",
 "P1::Fisiologia::Motilidade I": "08",
 "P1::Fisiologia::Motilidade II": "09",
 "P2::Biologia Celular::Embriologia do digestório, fígado e pâncreas": "10",
 "P2::Anatomia::Fígado, pâncreas e vias biliares": "11",
 "P2::Fisiologia::Função hepatobiliar e secreção pancreática": "12",
 "P2::Anatomia::Cavidade abdominal e peritônio": "13",
 "P2::Anatomia::Inervação do sistema digestório": "14",
}
A = Anki()
aqui = Path(__file__).parent
vivos = set(A("deckNames"))
plano = []
for rel, n in NUM.items():
    velho = R + rel
    base, _, nome = velho.rpartition("::")
    novo = f"{base}::{n} {nome}"
    if velho not in vivos:
        print("já não existe:", velho); continue
    cards = A("findCards", query=f'"deck:{velho}" -"deck:{velho}::*"')
    plano.append({"velho": velho, "novo": novo, "cards": cards, "conf": A("getDeckConfig", deck=velho)["id"]})
    print(f"{len(cards):5d}  {velho.split('::')[-1]}  →  {novo.split('::')[-1]}")
(aqui / "plano.json").write_text(json.dumps(plano, ensure_ascii=False, indent=1))
if "--aplicar" not in sys.argv:
    sys.exit()
tela = em_tela(A)
if tela:
    deck_tela = A("guiCurrentCard").get("deckName", "")
    if "::UC08::" in deck_tela:
        sys.exit(f"Davi está estudando a UC08 agora ({deck_tela}): não mexer; tentar depois")
with escrita(A, "renomear decks UC08 com número", sync=True):
    for p in plano:
        A("createDeck", deck=p["novo"])
        A("setDeckConfigId", decks=[p["novo"]], configId=p["conf"])
        for i in range(0, len(p["cards"]), 500):
            A("changeDeck", cards=p["cards"][i:i + 500], deck=p["novo"])
        resto = A("findCards", query=f'"deck:{p["velho"]}"')
        if resto:
            print("NÃO apagado (ainda tem cards):", p["velho"], len(resto)); continue
        A("deleteDecks", decks=[p["velho"]], cardsToo=True)
vivos = set(A("deckNames"))
for p in plano:
    n = len(A("findCards", query=f'"deck:{p["novo"]}"'))
    print("ok" if n == len(p["cards"]) and p["velho"] not in vivos else "CONFERIR", n, p["novo"].split("::")[-1])
