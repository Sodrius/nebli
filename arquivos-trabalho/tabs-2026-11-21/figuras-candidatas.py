"""Seleciona figuras que o próprio card já usa, para conferência visual."""
from collections import Counter
from html import unescape
from pathlib import Path
import re
import sqlite3

from PIL import Image, ImageDraw, ImageOps

from nebli import explicacoes as exp
from nebli.decks import Anki
from publicar import folder, read, write

inventory = read(folder / "inventario.json")
current = read(folder / "cobertura.json")
available = read(folder / "triagem.json")["aptos"]
details = inventory["cards"] | current["cards"]
anki = Anki()
candidates = []
seen_files = set()
counts = Counter()
media = exp.anki_base() / "User 1" / "collection.media"
query_ids = [cid for cid in available if details.get(str(cid), {}).get("alvo")]
for i in range(0, len(query_ids), 100):
    if len(candidates) >= 54:
        break
    for card in anki("cardsInfo", cards=query_ids[i:i+100]):
        if not card:
            continue
        cid = card["cardId"]
        label = details.get(str(cid), {}).get("deck", "")
        if counts[label] >= 6:
            continue
        target = exp.item(None, card)[0]["alvo_oculto"]
        if not target or len(target) > 100:
            continue
        fields = card["fields"]
        html = " ".join(fields[k]["value"] for k in ("Text", "Extra", "Nome PT", "Imagem Verso", "Answer Mask", "Original Mask") if k in fields)
        for f in re.findall(r'<img[^>]*?src=["\']([^"\']+)', html, re.I):
            filename = unescape(f)
            if filename in seen_files or "/" in filename or not (media / filename).is_file():
                continue
            try:
                with Image.open(media / filename) as img:
                    if img.width < 440 or img.height < 170:
                        continue
                    thumb = ImageOps.contain(img.convert("RGB"), (318, 214))
            except OSError:
                continue
            candidates.append((cid, filename, target, thumb))
            counts[label] += 1
            seen_files.add(filename)
            break
        if len(candidates) >= 54:
            break
record = [{"cid": cid, "arquivo": f, "alvo": a} for cid, f, a, _ in candidates]
write("figuras-candidatas.json", record)
for start in range(0, len(candidates), 12):
    sheet = Image.new("RGB", (1020, 1020), "white")
    draw = ImageDraw.Draw(sheet)
    for offset, (_, file, target, thumb) in enumerate(candidates[start:start+12]):
        x = offset % 3 * 340 + 5
        y = offset // 3 * 255 + 2
        draw.text((x, y), f"{start+offset}: {target[:44]}", fill="black")
        sheet.paste(thumb, (x, y+22))
    sheet.save(folder / f"figuras-{start//12+1}.jpg")
print(len(candidates), "candidatas")
