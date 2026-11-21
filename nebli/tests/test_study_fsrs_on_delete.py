import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from nebli import anki_addon as addon


class SelectedStudyDeletion(unittest.TestCase):
    def test_native_deletion_restores_suspension_and_recalculates_selected_reviews(self):
        with tempfile.TemporaryDirectory() as tmp:
            registry = Path(tmp) / 'nebli-estudo-fsrs.json'
            col = MagicMock()
            mw = SimpleNamespace(state='deckBrowser', col=col, pm=SimpleNamespace(profileFolder=lambda: tmp))
            col.db.all.return_value = [(1, 10), (2, 20)]
            col.db.scalar.return_value = 42
            addon.arm_selected_study(mw, 90, 'UC07', [[1], [2]], [1])
            with patch.object(addon, 'LOCK', Path(tmp) / 'absent.lock'), patch.object(
                addon, '_memory_for', return_value=1,
            ) as recalculate:
                # O filtrado vazio ou aberto ainda existe e não encerra a sessão.
                self.assertEqual(addon.finalize_deleted_selected_studies(mw, MagicMock()), 0)
                recalculate.assert_not_called()
                col.db.scalar.return_value = None
                col.db.list.side_effect = [[], [2]]
                self.assertEqual(addon.finalize_deleted_selected_studies(mw, MagicMock()), 1)
                self.assertEqual(recalculate.call_args.args[1], [2])
            col.sched.suspend_cards.assert_called_once_with([1])
            self.assertEqual(json.loads(registry.read_text()), {})
            last = registry.with_name('nebli-estudo-fsrs-ultimo.json')
            self.assertEqual(json.loads(last.read_text())['90']['fsrs_recalculados'], 1)

    def test_keeps_pending_session_when_card_has_not_returned(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'nebli-estudo-fsrs.json'
            path.write_text(json.dumps({'90': {'nome':'UC07', 'origens': {'1':10}, 'suspensos': [1], 'revlog_inicial': 0}}))
            col = MagicMock()
            col.db.scalar.return_value = None
            col.db.all.return_value = []
            mw = SimpleNamespace(state='deckBrowser', col=col, pm=SimpleNamespace(profileFolder=lambda: tmp))
            with patch.object(addon, 'LOCK', Path(tmp) / 'absent.lock'):
                self.assertEqual(addon.finalize_deleted_selected_studies(mw, MagicMock()), 0)
            self.assertIn('90', json.loads(path.read_text()))
            col.sched.suspend_cards.assert_not_called()
