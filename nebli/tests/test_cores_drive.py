import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from nebli import cores_drive


class CoresDriveTest(unittest.TestCase):
    def test_sexta_e_setimo_dia(self):
        agora = datetime(2026, 11, 20, tzinfo=timezone.utc)
        self.assertEqual(cores_drive.cor(None, agora), "vermelho")
        self.assertEqual(cores_drive.cor(agora - timedelta(days=7, seconds=-1), agora), "azul")
        self.assertEqual(cores_drive.cor(agora - timedelta(days=7), agora), "branco")

    def test_deck_novo_com_card_antigo_e_deck_vazio(self):
        agora = datetime(2026, 11, 20, tzinfo=timezone.utc)
        novo = agora - timedelta(days=1)
        velho = agora - timedelta(days=20)
        decks = {
            "novo": [("Deck novo", int(novo.timestamp() * 1000))],
            "vazio": [("Deck vazio", int(velho.timestamp() * 1000))],
        }

        def anki(action, *, actions):
            self.assertEqual(action, "multi")
            return [[int(velho.timestamp() * 1000)], {"result": [], "error": None}]

        self.assertEqual(cores_drive.datas_vivas(anki, decks, decks, agora), {"novo": novo})

    def test_plano_preserva_primeira_instalacao_e_distingue_deck_vazio(self):
        agora = datetime(2026, 11, 20, tzinfo=timezone.utc)
        root = Path("/drive")
        aula1 = root / "UC03/Patologia/76 - Oncogenes"
        aula2 = root / "UC03/Patologia/81 - Tumores"
        chave1 = ("UC03", "patologia", "76 oncogenes")
        chave2 = ("UC03", "patologia", "81 tumores")
        decks = {chave1: [("Deck atual", 1)], chave2: [("Deck vazio", 2)]}
        with (
            patch.object(cores_drive, "pastas_aulas", return_value=[aula1, aula2]),
            patch.object(cores_drive, "id_drive", side_effect=["aula1", "aula2"]),
            patch.object(cores_drive, "decks_vivos", return_value=decks),
            patch.object(cores_drive, "datas_vivas", return_value={chave1: agora}),
            patch.object(cores_drive, "registros", return_value=({chave1: agora - timedelta(days=8)}, {})),
        ):
            plano = cores_drive.planejar(None, root, agora)
        self.assertEqual([aula["cor"] for aula in plano], ["branco", "vermelho"])

    def test_pastas_e_decks_com_numeracoes_diferentes(self):
        root = Path("/drive")
        pasta = root / "UC07/05 - Diencéfalo"
        outro = root / "UC07/04 - Aula prática I"
        correto = ("UC07", "anatomia", "04 diencefalo")
        aliases = {"UC07/05": ["anatomia/04 diencefalo"]}
        self.assertEqual(list(cores_drive.vincular([pasta, outro], [correto], root, aliases, {})),
                         [(pasta, [correto]), (outro, [])])

    def test_confere_cor_e_so_envia_patch_quando_muda(self):
        folders = {"pronta": "#ffffff", "nova": "#ffffff"}
        writes = []

        def drive(token, path, params, *, dados=None):
            if path == "about":
                return {"user": {"emailAddress": cores_drive.CONTA},
                        "folderColorPalette": ["#0000ff", "#ff0000", "#ffffff"]}
            folder_id = path.split("/")[-1]
            if dados:
                writes.append((folder_id, dados))
                folders[folder_id] = dados["folderColorRgb"]
            return {"mimeType": "application/vnd.google-apps.folder", "folderColorRgb": folders[folder_id]}

        with patch.object(cores_drive, "drive", side_effect=drive):
            resultados = cores_drive.aplicar([
                {"id": "pronta", "cor": "branco"},
                {"id": "nova", "cor": "azul"},
                {"id": "ambigua"},
            ], "fake-token")
        self.assertEqual(writes, [("nova", {"folderColorRgb": "#0000ff"})])
        self.assertEqual([a["resultado"] for a in resultados], ["conferida", "atualizada", "pendente"])


if __name__ == "__main__":
    unittest.main()
