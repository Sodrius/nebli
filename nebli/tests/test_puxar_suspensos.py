import json
import tempfile
import unittest
from pathlib import Path

from nebli import puxar_suspensos as p


class FakeAnki:
    def __init__(self):
        self.notes = {1792000000001: {"noteId": 1792000000001, "tags": ["NEBLI::2026-uc03-velha", "AnKing::source::nid::1490000000001"], "cards": [11]},
                      1792000000002: {"noteId": 1792000000002, "tags": ["NEBLI::2026-uc03-velha", "NEBLI::retirado::refacao-v2"], "cards": [12]},
                      1792000000003: {"noteId": 1792000000003, "tags": ["NEBLI::2026-uc03-velha"], "cards": [13]}}
        self.cards = {11: {"cardId": 11, "queue": -1, "deckName": "NEBLI::Velha"}, 12: {"cardId": 12, "queue": -1, "deckName": "NEBLI::Velha"},
                      13: {"cardId": 13, "queue": 0, "deckName": "NEBLI::Velha"}}
        self.ops = []

    def __call__(self, a, **k):
        self.ops.append(a)
        if a == "notesInfo":
            return [self.notes[n] for n in k["notes"]]
        if a == "cardsInfo":
            return [self.cards[c] for c in k["cards"]]
        if a == "findCards":  # cards não suspensos do deck de origem (deck vivo, salvo se marcado como da fase)
            deck = k["query"].split('"')[1]
            return [] if deck in getattr(self, "decks_suspensos", ()) else [c for c, v in self.cards.items() if v["deckName"] == deck and v["queue"] != -1] or [99]


class PuxarTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory(); self.run = Path(self.d.name); (self.run / "busca").mkdir()
        top = [{"acervo": "NEBLI-vivo", "nid": n, "sim": 0.9, "rank_sem": 1} for n in (1792000000001, 1792000000002, 1792000000003)]
        (self.run / "busca" / "semantica.jsonl").write_text(json.dumps({"chave": "k1", "top": top}) + "\n")

    def tearDown(self):
        self.d.cleanup()

    def test_so_suspensa_por_davi_e_candidata(self):
        c = p.candidatos(self.run, {"lesson_id": "2026-uc03-nova"}, FakeAnki())
        self.assertEqual([x["nid"] for x in c], [1792000000001])

    def test_parcial_tambem_vem_e_so_suspensos_mudam(self):
        A = FakeAnki(); A.notes[1792000000003]["cards"] = [13, 14]
        A.cards[14] = {"cardId": 14, "queue": -1, "deckName": "NEBLI::Velha"}
        c = p.candidatos(self.run, {"lesson_id": "2026-uc03-nova"}, A)
        self.assertEqual(sorted(x["nid"] for x in c), [1792000000001, 1792000000003])
        log = []
        class Rec(FakeAnki):
            pass
        ops = []
        def AA(a, **k):
            ops.append((a, k)); return A(a, **k)
        self.assertTrue(p.puxar(AA, A.notes[1792000000003], [A.cards[13], A.cards[14]], "NEBLI::Nova", "x", lambda **k: log.append(k)))
        self.assertEqual([o for o in ops if o[0] == "changeDeck"][0][1]["cards"], [14])

    def test_excluir_so_outro_assunto(self):
        base = {"lesson_id": "2026-uc03-nova", "entries": []}
        r = p.verificar(self.run, dict(base, excluidos=[{"nid": 1792000000001, "motivo": "já coberto pelo autoral"}]), FakeAnki())
        self.assertFalse(r[0][1])
        r = p.verificar(self.run, dict(base, excluidos=[{"nid": 1792000000001, "motivo": "outro assunto: só vocabulário"}]), FakeAnki())
        self.assertTrue(r[0][1])

    def test_gate_exige_sh_e_recusa_copia_nova(self):
        plan = {"lesson_id": "2026-uc03-nova", "entries": [{"key": "ak1", "src": "1490000000001"}]}
        r = p.verificar(self.run, plan, FakeAnki())
        self.assertFalse(r[0][1]); self.assertFalse(r[1][1])
        plan = {"lesson_id": "2026-uc03-nova", "entries": [], "compartilhados": {"1792000000001": {}}}
        self.assertTrue(all(ok for _, ok in p.verificar(self.run, plan, FakeAnki())))

    def test_puxar_move_dessuspende_e_marca(self):
        A = FakeAnki(); log = []
        n = A.notes[1792000000001]
        self.assertTrue(p.puxar(A, n, [A.cards[11]], "NEBLI::Nova", "2026-uc03-nova", lambda **k: log.append(k)))
        self.assertEqual([o for o in A.ops if o != "findCards"], ["changeDeck", "unsuspend", "addTags"])
        self.assertFalse(p.puxar(A, A.notes[1792000000002], [A.cards[12]], "NEBLI::Nova", "x", lambda **k: None))

    def test_deck_de_origem_todo_suspenso_e_fase_nao_davi(self):
        A = FakeAnki(); A.decks_suspensos = {"NEBLI::Velha"}
        self.assertFalse(p.puxar(A, A.notes[1792000000001], [A.cards[11]], "NEBLI::Nova", "x", lambda **k: None))
        self.assertNotIn("changeDeck", A.ops)


if __name__ == "__main__":
    unittest.main()
