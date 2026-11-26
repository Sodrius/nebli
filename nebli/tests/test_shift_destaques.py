"""A review tap must queue an exact card and deck, without stealing Shift chords."""
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import MagicMock, patch

from nebli import rodada_comentarios
from nebli.revisao_feedback import comandos_cumpridos


class ShiftDestaquesTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tags = []
        note = NS(tags=self.tags, add_tag=self.tags.append, remove_tag=self.tags.remove)
        self.card = NS(id=101, did=202, odid=303, note=lambda: note)
        self.mw = NS(state="review", reviewer=NS(card=self.card), col=NS(update_note=MagicMock()))
        self.window = self.mw
        self.pending = []
        app = NS(activeWindow=lambda: self.window, instance=lambda: MagicMock())
        key = NS(Key_Shift=16, Key_9=57, Key_CapsLock=20)
        mod = NS(NoModifier=0, ShiftModifier=1)
        self.kind = NS(KeyPress=1, KeyRelease=2, MouseButtonPress=3, WindowDeactivate=4)
        symbols = ("QAction QDialog QDialogButtonBox QKeySequence QLabel QObject QPlainTextEdit "
                   "QShortcut QTextCursor QVBoxLayout QWidget").split()
        qt = NS(**dict.fromkeys(symbols, object), QApplication=app, Qt=NS(Key=key, KeyboardModifier=mod),
                QEvent=NS(Type=self.kind), QTimer=NS(singleShot=lambda _, fn: self.pending.append(fn)))
        hooks = NS(state_shortcuts_will_change=[], state_did_change=[],
                   reviewer_did_show_question=[], reviewer_did_show_answer=[])
        modules = {"aqt": NS(gui_hooks=hooks, mw=self.mw), "aqt.qt": qt,
                   "aqt.utils": NS(tooltip=MagicMock()), "aqt.operations.note": None}
        self.patcher = patch.dict(sys.modules, modules)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)
        source = Path(__file__).resolve().parents[2] / "anki-addon/nebli_atalhos/__init__.py"
        ns = {"__file__": str(Path(tmp.name) / "__init__.py")}
        exec(compile(source.read_text(), str(source), "exec"), ns)
        self.filter = ns["_solo"]
        self.pending.clear()

    def event(self, kind, key=16, modifiers=1, repeat=False):
        event = NS(type=lambda: kind, key=lambda: key, modifiers=lambda: modifiers,
                   isAutoRepeat=lambda: repeat)
        self.assertFalse(self.filter.eventFilter(None, event))

    def finish(self):
        callbacks = self.pending[:]
        self.pending.clear()
        for callback in callbacks:
            callback()
        self.pending.clear()

    def tap(self):
        self.event(self.kind.KeyPress)
        self.event(self.kind.KeyRelease, modifiers=0)

    def test_tap_marks_origin_of_filtered_card_and_repeated_tap_unmarks(self):
        self.tap()
        self.finish()
        self.assertEqual(self.tags, ["NEBLI::comando::destaques::101::303"])
        self.card.did, self.card.odid = 303, 0
        self.tap()
        self.finish()
        self.assertEqual(self.tags, [])
        self.assertEqual(self.mw.col.update_note.call_count, 2)

    def test_duplicate_press_delivery_still_marks_and_warns(self):
        # O filtro da aplicação recebe o mesmo KeyPress do Shift duas vezes (janela e webview); antes isso desarmava.
        self.event(self.kind.KeyPress)
        self.event(self.kind.KeyPress)
        self.event(self.kind.KeyRelease, modifiers=0)
        self.event(self.kind.KeyRelease, modifiers=0)
        self.finish()
        self.assertEqual(self.tags, ["NEBLI::comando::destaques::101::303"])
        aviso = sys.modules["aqt.utils"].tooltip.call_args[0][0]
        self.assertIn("negrito e sublinhado", aviso)

    def test_chord_click_card_change_and_other_window_do_not_mark(self):
        for cancellation in ("chord", "click", "card change", "window"):
            with self.subTest(cancellation=cancellation):
                self.window, self.card.id = self.mw, 101
                self.event(self.kind.KeyPress)
                if cancellation == "chord":
                    self.event(self.kind.KeyPress, 65)
                elif cancellation == "click":
                    self.event(self.kind.MouseButtonPress)
                self.event(self.kind.KeyRelease, modifiers=0)
                if cancellation == "card change":
                    self.card.id = 102
                elif cancellation == "window":
                    self.window = None
                self.finish()
                self.assertEqual(self.tags, [])


class ShiftNaRodadaTests(unittest.TestCase):
    def test_marks_keep_card_and_origin_and_require_the_entire_deck(self):
        tag = "NEBLI::comando::destaques::101::303"
        note = {"noteId": 7, "tags": [tag, "NEBLI::comando::imagem"]}

        def call(action, **params):
            if action == "findNotes":
                return [7] if "tag:" in params["query"] else []
            if action == "notesInfo":
                return [note]
            if action == "deckNamesAndIds":
                return {"Deck de origem": 303}
            if action == "findCards":
                return [101, 102] if params["query"] == "did:303" else []
            raise AssertionError(action)

        with patch.object(rodada_comentarios, "_tabs_ruins", return_value=[]):
            item = rodada_comentarios.pendencias(call)[7]
        self.assertEqual(item["tipos"], ["comando:imagem", "comando:destaques"])
        self.assertEqual(item["destaques"], [{"cid": 101, "did": 303, "tag": tag}])
        item["corrigido"] = True
        record = rodada_comentarios.decks_destaques(call, [item])
        deck = record["303"]
        self.assertEqual(deck["cards"], [101, 102])
        deck["exemplares"] = [401]
        deck["avaliados"]["101"] = {"veredito": "corrigido", "evidencia": "Sublinhei a pista que distingue a relação."}
        with patch("nebli.explicacoes.liked_cards", return_value=[{"card": 401}]):
            self.assertIn("102", rodada_comentarios.problemas_destaques(call, [item], record)[0])
            deck["avaliados"]["102"] = {"veredito": "bom", "evidencia": "O negrito identifica o receptor discriminante."}
            self.assertEqual(rodada_comentarios.problemas_destaques(call, [item], record), [])

    def test_highlight_command_requires_visible_formatting_change(self):
        antes = {"Text": "<u><b>alvo</b></u> e pista"}
        depois = {"Text": "<u>alvo</u> e <span style='font-weight: 700'>pista</span>"}
        ev = {"destaques": {"motivo": "O negrito passou a sinalizar o critério que orienta a resposta."}}
        self.assertTrue(comandos_cumpridos(antes, antes, ["destaques"], ev))
        self.assertEqual(comandos_cumpridos(antes, depois, ["destaques"], ev), [])
