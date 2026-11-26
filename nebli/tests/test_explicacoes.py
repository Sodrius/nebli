import hashlib
import json
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from nebli import explicacoes


def card(text, ord_, extra=""):
    return {"cardId": 1, "note": 9, "ord": ord_, "deckName": "NEBLI::UC03::Aula (12)",
            "question": "", "answer": "",
            "fields": {"Text": {"value": text, "order": 0}, "Extra": {"value": extra, "order": 1}}}


def fake_anki(action, **params):
    if action == "notesInfo":
        return [{"noteId": nid, "tags": []} for nid in params["notes"]]
    return []


class ExplicacoesTests(unittest.TestCase):
    TEXT = "{{c1::Tetracyclines}} bind the {{c2::30S}} subunit, blocking {{c3::aminoacyl-tRNA::what?}}"
    TAB_TEXT = ("O complemento é um conjunto de proteínas de defesa do plasma que, ativadas, marcam e destroem micróbios.\n\n"
                "C3b se liga ao micróbio e facilita sua ingestão por fagócitos, que têm receptores para ele.\n\n"
                "A opsonização liga a cascata do complemento à eliminação do micróbio; C3a, ao contrário, promove inflamação.\n\n"
                "C3b pode se ligar covalentemente à superfície microbiana graças ao tioéster que a clivagem de C3 expõe.")

    TAB_FONTES = [{"titulo": "Referência de teste", "url": "https://example.org/complemento"}]
    TAB_NOVA = ["conjunto de proteínas de defesa do plasma", "ativadas, marcam e destroem micróbios"]

    def test_list_missing_preserves_existing_and_reports_empty_sibling(self):
        cards = [
            dict(card("{{c1::alvo}}", 0), cardId=1),
            dict(card("{{c1::alvo}}", 1), cardId=2),
            dict(card("{{c1::outro}}", 0), cardId=3),
            dict(card("{{c1::revisar}}", 0), cardId=4),
        ]
        by_id = {c["cardId"]: c for c in cards}

        def call(action, **params):
            if action == "findCards":
                return [4, 3, 2, 1, 1, 5]
            return [by_id.get(cid, {}) for cid in params["cards"]]

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cache.sqlite"
            db = explicacoes.open_store(path)
            db.executemany("insert into explicacoes(card_id,status,texto) values (?,?,?)",
                           [(1, "ok", "Texto antigo"), (4, "revisar", None)])
            db.commit()
            db.close()
            found = explicacoes.listar_faltantes(call, "escopo", path)

        self.assertEqual(found, {"consulta": "escopo", "total": 5, "faltantes": [3, 4],
                                 "irmaos_sem_cloze": [2], "indisponiveis": [5]})

    def test_publish_staged_tab_checks_note_and_preserves_valid_text(self):
        current = card("{{c1::C3b}} opsonizes microbes", 0)
        active = True

        def call(action, **params):
            if action == "guiCurrentCard":
                return {"cardId": 1} if active else None
            if action == "cardsToNotes":
                return [9]
            if action == "cardsInfo":
                return [current]
            return fake_anki(action, **params)

        with tempfile.TemporaryDirectory() as tmp:
            stage, live = Path(tmp) / "stage.sqlite", Path(tmp) / "live.sqlite"
            model_sources = [{"titulo": "Título do modelo", "url": self.TAB_FONTES[0]["url"]},
                             {"titulo": "Outra fonte", "url": "https://example.net/nao-conferida"}]
            with patch.object(explicacoes, "collect", return_value=[current]), \
                    patch.object(explicacoes, "codex_cli", return_value=(
                        {"1": {"status": "ok", "abertura_nova": self.TAB_NOVA, "texto": self.TAB_TEXT, "fontes": model_sources}}, 0)):
                db = explicacoes.open_store(stage)
                try:
                    explicacoes.generate(call, "test", db=db, backend="codex", workers=1,
                                         fontes_lote=self.TAB_FONTES)
                finally:
                    db.close()
            self.assertEqual(explicacoes.publicar_base(call, stage, [1], destino=live)["pendentes"],
                             {1: "nota em tela"})
            active = False
            self.assertEqual(explicacoes.publicar_base(call, stage, [1], destino=live)["publicados"], [1])
            db = explicacoes.open_store(live)
            try:
                self.assertEqual(db.execute("select titulo,url from explicacao_fontes").fetchall(),
                                 [("Referência de teste", "https://example.org/complemento")])
            finally:
                db.close()
            self.assertEqual(explicacoes.publicar_base(call, stage, [1], destino=live)["pendentes"],
                             {1: "Tab válido preservado"})

    def test_coverage_rejects_pending_empty_stale_and_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = explicacoes.open_store(Path(tmp) / "cache.sqlite")
            current = card("{{c1::C3b}} opsonizes microbes", 0)
            version = explicacoes.style_version(explicacoes.STYLE.read_text())
            digest = explicacoes.card_hash([current["fields"]["Text"]["value"], ""], 0)
            with patch.object(explicacoes, "collect", return_value=[current]):
                self.assertEqual(explicacoes.cobertura("test", db=db)["faltando"], 1)
                db.execute("insert into explicacoes(card_id,hash,estilo,status,texto) values (?,?,?,?,?)",
                           (1, digest, version, "revisar", ""))
                self.assertEqual(explicacoes.summary(db=db, query="test"), 1)
                db.execute("update explicacoes set status='ok'")
                self.assertEqual(explicacoes.cobertura("test", db=db)["faltando"], 1)
                db.execute("update explicacoes set texto=?", (self.TAB_TEXT,))
                self.assertEqual(explicacoes.summary(db=db, query="test"), 0)
                db.execute("update explicacoes set texto='Básico: O complemento é defesa.'")
                self.assertEqual(explicacoes.cobertura("test", db=db)["formato_incompleto"], 1)
                db.execute("update explicacoes set texto=?", (self.TAB_TEXT,))
                db.execute("update explicacoes set estilo='old'")
                self.assertEqual(explicacoes.cobertura("test", db=db)["desatualizada"], 1)
            with patch.object(explicacoes, "collect", return_value=[]):
                self.assertEqual(explicacoes.summary(db=db, query="test"), 1)
            db.close()

    def test_each_sibling_hides_only_its_own_cloze(self):
        front, back = explicacoes.card_text(card(self.TEXT, 1))
        self.assertEqual(front, "Tetracyclines bind the [...] subunit, blocking aminoacyl-tRNA")
        self.assertEqual(back, "Tetracyclines bind the 30S subunit, blocking aminoacyl-tRNA")
        self.assertEqual(explicacoes.hidden_target(card(self.TEXT, 1)["fields"], 1), "30S")
        self.assertEqual(explicacoes.hidden_target(card(self.TEXT, 2)["fields"], 2), "aminoacyl-tRNA")

    def test_rendered_fallback_drops_anking_noise(self):
        c = {"fields": {"Header": {"value": "", "order": 0}}, "ord": 0,
             "question": "Q<br>#AK_Step1_v12::x", "answer": "Q<br>A<br>PSEUDO-FIELD #First Aid<br>421090<br>A"}
        self.assertEqual(explicacoes.card_text(c), ("Q", "Q\nA"))

    def test_kenhub_io_uses_portuguese_name_as_hidden_target(self):
        c = {"cardId": 7, "note": 8, "ord": 0, "deckName": "NEBLI::UC07::Tronco",
             "question": "<img src='mask.png'>", "answer": "<img src='answer.png'>",
             "fields": {
                 "Nome PT": {"value": "Mesencéfalo", "order": 0},
                 "Imagem": {"value": "<img src='brain.jpg'>", "order": 1},
                 "MascaraP": {"value": "<img src='mask.png'>", "order": 2},
                 "Extra": {"value": "", "order": 3},
             }}
        payload, _, _ = explicacoes.item(None, c)
        self.assertEqual(payload["alvo_oculto"], "Mesencéfalo")
        self.assertEqual(payload["verso"], "Mesencéfalo")
        self.assertIn("identify the marked structure", payload["frente"])

    def test_kenhub_reference_front_back_images_use_portuguese_name(self):
        c = {"cardId": 7, "note": 8, "ord": 0, "deckName": "NEBLI::UC08::Anatomia",
             "question": "<img src='front.jpg'>", "answer": "<img src='back.jpg'>",
             "fields": {
                 "Nome PT": {"value": "Lobo direito do fígado", "order": 0},
                 "Imagem Frente": {"value": "<img src='front.jpg'>", "order": 1},
                 "Imagem Verso": {"value": "<img src='back.jpg'>", "order": 2},
             }}
        payload, _, _ = explicacoes.item(None, c)
        self.assertEqual(payload["alvo_oculto"], "Lobo direito do fígado")
        self.assertEqual(payload["verso"], "Lobo direito do fígado")
        self.assertIn("identify the marked structure", payload["frente"])

    def test_hash_matches_the_addon_formula(self):
        fields = ["a", "b<br>c"]
        addon = hashlib.sha1(("\x1f".join(fields) + "\x1e2").encode("utf-8")).hexdigest()
        self.assertEqual(explicacoes.card_hash(fields, 2), addon)

    def test_resume_regenerates_changed_content_and_style(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = explicacoes.open_store(Path(tmp) / "cache.sqlite")
            current = card("{{c1::C3b}} opsonizes microbes", 0)
            answer = ({"1": {"status": "ok", "abertura_nova": self.TAB_NOVA, "texto": self.TAB_TEXT, "fontes": self.TAB_FONTES}}, 0)
            with patch.object(explicacoes, "collect", return_value=[current]), \
                    patch.object(explicacoes, "studied_related", return_value=[]), \
                    patch.object(explicacoes, "claude", return_value=answer) as generate:
                explicacoes.generate(fake_anki, "test", db=db)
                explicacoes.generate(fake_anki, "test", db=db)
                self.assertEqual(generate.call_count, 1)
                current["fields"]["Extra"]["value"] = "Edited mechanism"
                explicacoes.generate(fake_anki, "test", db=db)
                self.assertEqual(generate.call_count, 2)
                db.execute("update explicacoes set estilo='old'")
                explicacoes.generate(fake_anki, "test", db=db)
                self.assertEqual(generate.call_count, 3)
            db.close()

    def test_connections_search_requires_actual_reviews(self):
        queries = []
        def call(action, **kwargs):
            queries.append(kwargs["query"])
            return []
        self.assertEqual(explicacoes.studied_related(call, card("", 0), "complement"), [])
        self.assertIn("prop:reps>0", queries[0])

    def test_pending_requires_current_content_nonempty_prose_and_ok_status(self):
        current = card("{{c1::C3b}} opsonizes microbes", 0)
        values = [f["value"] for f in current["fields"].values()]
        digest = explicacoes.card_hash(values, current["ord"])
        self.assertIsNone(explicacoes.pendencia(current, (digest, "ok", self.TAB_TEXT)))
        self.assertEqual(explicacoes.pendencia(current, None), "faltando")
        self.assertEqual(explicacoes.pendencia(current, (digest, "ok", "")), "faltando")
        self.assertEqual(explicacoes.pendencia(current, (digest, "ok", "Um parágrafo.")), "formato_incompleto")
        self.assertEqual(explicacoes.pendencia(current, (digest, "revisar", self.TAB_TEXT)), "revisar")
        self.assertEqual(explicacoes.pendencia(current, ("outro", "ok", self.TAB_TEXT)), "alterado")
        self.assertIsNone(explicacoes.pendencia(current, (digest, "ok", "Texto no formato antigo."),
                                               preservar_formato_antigo=True))
        self.assertEqual(explicacoes.pendencia(current, ("outro", "ok", "Texto antigo."),
                                               preservar_formato_antigo=True), "alterado")

    def test_paid_api_key_prevents_launch(self):
        with patch.dict("os.environ", {"ANTHROPIC_API_KEY": "test"}), \
                patch.object(explicacoes.subprocess, "run") as launch:
            with self.assertRaises(RuntimeError):
                explicacoes.claude("rules", [])
            launch.assert_not_called()

        with patch.dict("os.environ", {"OPENAI_API_KEY": "test"}), \
                patch.object(explicacoes.subprocess, "run") as launch:
            with self.assertRaises(RuntimeError):
                explicacoes.codex_cli("rules", [])
            launch.assert_not_called()

    def test_codex_cli_keeps_batch_events_and_does_not_wait_for_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            def launch(cmd, **kwargs):
                self.assertIn('approval_policy="never"', cmd)
                self.assertIn("model_providers.openai.supports_websockets=false", cmd)
                self.assertIn("--json", cmd)
                self.assertEqual(kwargs["timeout"], 3000)
                kwargs["stdout"].write('{"type":"thread.started"}\n')
                output = Path(cmd[cmd.index("--output-last-message") + 1])
                output.write_text('{"1":{"status":"ok","texto":"example"}}')
                return explicacoes.subprocess.CompletedProcess(cmd, 0)
            with patch.dict("os.environ", {}, clear=True), \
                    patch.object(explicacoes, "ROOT", Path(tmp)), \
                    patch.object(explicacoes.shutil, "which", return_value="codex"), \
                    patch.object(explicacoes.subprocess, "run", side_effect=launch):
                answer, _ = explicacoes.codex_cli("rules", [{"id": str(i)} for i in range(50)])
            self.assertEqual(answer["1"]["status"], "ok")
            traces = list((Path(tmp) / "arquivos-trabalho/tabs-cli-logs").iterdir())
            self.assertEqual(len(json.loads((traces[0] / "cards.json").read_text())), 50)
            self.assertIn("thread.started", (traces[0] / "eventos.jsonl").read_text())

    def test_codex_cli_reports_usage_limit_from_json_events(self):
        with tempfile.TemporaryDirectory() as tmp:
            def launch(cmd, **kwargs):
                kwargs["stdout"].write(json.dumps({"type": "turn.failed", "error": {
                    "message": "You have hit your usage limit"}}) + "\n")
                return explicacoes.subprocess.CompletedProcess(cmd, 1)
            with patch.dict("os.environ", {}, clear=True), \
                    patch.object(explicacoes, "ROOT", Path(tmp)), \
                    patch.object(explicacoes.shutil, "which", return_value="codex"), \
                    patch.object(explicacoes.subprocess, "run", side_effect=launch):
                with self.assertRaisesRegex(RuntimeError, "usage limit"):
                    explicacoes.codex_cli("rules", [{"id": "1"}])

    def test_codex_backend_records_its_origin(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = explicacoes.open_store(Path(tmp) / "cache.sqlite")
            with patch.object(explicacoes, "collect", return_value=[card("{{c1::C3b}} opsonizes microbes", 0)]), \
                    patch.object(explicacoes, "studied_related", return_value=[]), \
                    patch.object(explicacoes, "codex_cli", return_value=({"1": {"status": "ok", "abertura_nova": self.TAB_NOVA, "texto": self.TAB_TEXT, "fontes": self.TAB_FONTES}}, 0)):
                explicacoes.generate(fake_anki, "test", db=db, backend="codex")
            self.assertEqual(db.execute("select modelo from explicacoes where card_id=1").fetchone()[0], "codex-cli")
            db.close()

    def test_auto_falls_back_to_codex(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = explicacoes.open_store(Path(tmp) / "cache.sqlite")
            current = card("{{c1::C3b}} opsonizes microbes", 0)
            answer = {"1": {"status": "ok", "abertura_nova": self.TAB_NOVA, "texto": self.TAB_TEXT, "fontes": self.TAB_FONTES}}
            with patch.object(explicacoes, "collect", return_value=[current]), \
                    patch.object(explicacoes, "studied_related", return_value=[]), \
                    patch.object(explicacoes, "claude", side_effect=RuntimeError("quota")), \
                    patch.object(explicacoes, "codex_cli", return_value=(answer, 0)):
                explicacoes.generate(fake_anki, "test", db=db)
            self.assertEqual(db.execute("select modelo from explicacoes where card_id=1").fetchone()[0], "codex-cli")
            db.close()

    def test_tab_opens_in_prose_and_accepts_topics_in_later_blocks(self):
        self.assertIsNone(explicacoes.problema_estilo(self.TAB_TEXT))
        self.assertIn("rótulos", explicacoes.problema_estilo(
            "Básico: Base.\n\nExplicação: Causa.\n\nNa aula: Contexto.\n\nNão confundir: Contraste."))
        abertura, mecanismo, _, profundidade = self.TAB_TEXT.split("\n\n")
        self.assertIn("pelo menos três", explicacoes.problema_estilo("\n\n".join((abertura, mecanismo))))
        self.assertIsNone(explicacoes.problema_estilo("\n\n".join((abertura, mecanismo, profundidade))))
        for topicos in ("- Primeira etapa\n- Segunda etapa", "1. Primeira etapa\n2. Segunda etapa"):
            self.assertIsNone(explicacoes.problema_estilo("\n\n".join((abertura, topicos, profundidade))))
            self.assertIsNone(explicacoes.problema_estilo("\n\n".join((abertura, mecanismo, topicos))))
        self.assertIn("abertura", explicacoes.problema_estilo("- item inicial\n\n" + self.TAB_TEXT))

    def test_bad_tab_stays_pending_until_explanation_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = explicacoes.open_store(Path(tmp) / "cache.sqlite")
            db.execute("insert into explicacoes(card_id,status,texto) values (?,?,?)",
                       (1, "ok", self.TAB_TEXT))
            event = {"em": "2026-10-12 10:00:00", "evento": "tab_ruim", "card": 1,
                     "nota": 9, "explicacao": hashlib.sha256(self.TAB_TEXT.encode()).hexdigest()[:16]}
            log = Path(tmp) / "tab-log.jsonl"
            log.write_text(json.dumps(event) + "\n")
            self.assertEqual(len(explicacoes.bad_tabs(log, db)), 1)
            db.execute("update explicacoes set texto=? where card_id=1",
                       (self.TAB_TEXT + "\nUma revisão útil.",))
            self.assertEqual(explicacoes.bad_tabs(log, db), [])
            db.close()

    def test_liked_cards_toggle(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "tab-log.jsonl"
            events = [
                {"em": "2026-10-16 10:00:00", "evento": "card_gostei", "card": 1, "nota": 10},
                {"em": "2026-10-16 10:01:00", "evento": "card_gostei", "card": 2, "nota": 20},
                {"em": "2026-10-16 10:02:00", "evento": "card_gostei_desfeito", "card": 1, "nota": 10},
            ]
            log.write_text("\n".join(json.dumps(event) for event in events), encoding="utf-8")
            liked = explicacoes.liked_cards(log)
            self.assertEqual([event["card"] for event in liked], [2])


if __name__ == "__main__":
    unittest.main()
