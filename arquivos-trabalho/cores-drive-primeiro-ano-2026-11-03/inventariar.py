"""Inventário das pastas de aulas do primeiro ano e presença de deck próprio."""

import csv
import re
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path.home() / "Library/CloudStorage/GoogleDrive-dpbdes@gmail.com/Mon Drive/MEGA DRIVE/Medicina/Material de estudo/A - Primeiro ano (2026)"
OUT = Path(__file__).with_name("aulas.csv")

# Números das pastas da UC03 que correspondem a decks de aula no Anki em 03/11.
# A pasta 01 é apresentação, sem deck. Números ausentes não têm pasta.
UC03_COM_DECK = {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,
                 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33,
                 34, 35, 37, 38, 39, 40, 43, 44, 45, 46, 47, 48, 49, 50, 51,
                 52, 54, 57, 58, 59, 60, 61, 62}
UC07_COM_DECK = {1, 3, 5, 6, 7, 8, 10, 11}
UC08_SEM_DECK = {12, 13, 14}
UC19_COM_DECK = {1, 2, 3}

UC07_DATAS = {1:"2026-10-13",2:"2026-10-13",3:"2026-10-14",4:"2026-10-21",
              5:"2026-10-27",6:"2026-11-03",7:"2026-11-04",8:"2026-11-04",
              9:"2026-11-11",10:"2026-11-18",11:"2026-11-18",12:"2026-11-25",
              13:"2026-11-25",14:"2026-11-25"}
UC08_DATAS = {1:"2026-08-03",2:"2026-08-10",3:"2026-08-17",4:"2026-08-24",
              5:"2026-08-24",6:"2026-08-31",7:"2026-09-11",8:"2026-09-14",
              9:"2026-09-28",10:"2026-10-19",11:"2026-10-26",12:"2026-11-09",
              13:"2026-11-16",14:"2026-11-23"}
UC19_DATAS = {1:"2026-10-05",2:"2026-10-19",3:"2026-10-26",4:"2026-11-09",
              5:"2026-11-16",6:"2026-11-23"}

uc03_dates = {}
try:
    import yaml
    for aula in yaml.safe_load((Path.home()/"NEBLI/banco/aulas_uc03.yml").read_text())["aulas"]:
        if aula.get("conteudo"):
            uc03_dates[int(aula["conteudo"])] = str(aula["data"])
except ImportError:
    pass
# Datas do cronograma mensal da UC03 (provisórias no banco de aulas).
uc03_dates.update({1:"2026-08-04",36:"2026-09-??",40:"2026-09-??",42:"2026-10-13",43:"2026-10-15",
                   44:"2026-10-06",45:"2026-10-06",46:"2026-10-08",47:"2026-10-08",
                   48:"2026-10-09",49:"2026-10-09",50:"2026-10-15",51:"2026-10-16",
                   52:"2026-10-15",53:"2026-10-29",54:"2026-10-23",55:"2026-10-16",
                   56:"2026-10-30",57:"2026-10-22",58:"2026-10-22",59:"2026-10-23",
                   60:"2026-10-27",61:"2026-10-27",62:"2026-10-30",63:"2026-10-20",
                   64:"2026-10-20",65:"2026-11-03",66:"2026-11-05",67:"2026-11-10",
                   68:"2026-11-12",69:"2026-11-03",70:"2026-11-10",71:"2026-11-27",
                   72:"2026-11-13",73:"",74:"2026-11-13",75:"2026-11-13",
                   76:"2026-11-19",77:"2026-11-17",78:"2026-11-19",79:"2026-11-17",
                   80:"",81:"2026-11-24",82:"2026-12-01",83:"2026-11-26",
                   84:"",85:"2026-12-01"})

rows = []
for uc in sorted(p for p in ROOT.iterdir() if p.is_dir()):
    for folder in sorted(p for p in uc.rglob("*") if p.is_dir() and re.match(r"^\d\d\b", p.name)):
        n = int(folder.name[:2])
        code = uc.name
        if code == "UC03":
            deck = n in UC03_COM_DECK
            data = uc03_dates.get(n, "")
        elif code == "UC07":
            deck = n in UC07_COM_DECK
            data = UC07_DATAS.get(n, "")
        elif code == "UC08":
            deck = n not in UC08_SEM_DECK
            data = UC08_DATAS.get(n, "")
        elif code == "UC19":
            deck = n in UC19_COM_DECK
            data = UC19_DATAS.get(n, "")
        else:
            deck = False
            data = "2026-1º semestre"
        folder_id = subprocess.check_output(["xattr", "-p", "com.google.drivefs.item-id#S", str(folder)], text=True).strip()
        rows.append({"uc":code, "pasta":str(folder.relative_to(ROOT)), "id_drive":folder_id,
                     "url":"https://drive.google.com/drive/folders/"+folder_id,
                     "deck_proprio":"sim" if deck else "não",
                     "cor_pedida":"preto" if deck else "vermelho",
                     "data_turma_b":data,
                     "situação_em_03_11":"passada" if data.startswith("2026-10") or data.startswith("2026-08") or data.startswith("2026-09") or (data.startswith("2026-11") and data < "2026-11-03") or code in {"UC01","UC02"} else ("hoje" if data == "2026-11-03" else "futura/indefinida")})

with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print(OUT)
for code in sorted({r['uc'] for r in rows}):
    sub = [r for r in rows if r['uc'] == code]
    print(code, len(sub), 'preto', sum(r['deck_proprio']=='sim' for r in sub),
          'vermelho', sum(r['deck_proprio']=='não' for r in sub))
