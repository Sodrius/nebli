"""Recorte em massa das figuras do Kenhub (rodada 27/11, item 1). NÃO grava no Anki nem em collection.media: lê notas (só leitura),
lê a mídia, escreve arquivos novos em ~/NEBLI-privado/kenhub/azul-2711/img e o plano em plano-recorte.json + registro-recorte.json.

    /usr/bin/python3 -m nebli.kenhub.recorte_massa [--limite N]
"""
from __future__ import annotations

import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image

from nebli.kenhub import recorte
from nebli.kenhub.caminhos import RAIZ

OUT = RAIZ / "azul-2711"
IMG = OUT / "img"
MIDIA = os.path.expanduser("~/Library/Application Support/Anki2/User 1/collection.media")
SRC = re.compile(r'<img src="([^"]+)">')
LIMITE_OCUPACAO = 0.85


def _um(tarefa):
    nid, arqs = tarefa            # arqs: {campo: nome de mídia}; o 1º é a frente
    reg = {"nid": nid, "arquivos": arqs}
    try:
        ims = {c: Image.open(os.path.join(MIDIA, n)).convert("RGB") for c, n in arqs.items()}
        tam = {im.size for im in ims.values()}
        if len(tam) != 1:
            reg["fora"] = "tamanhos diferentes entre frente/verso/original"
            return reg
        frente_verso = [ims[c] for c in list(ims) if c in ("Imagem Frente", "Imagem Verso", "MascaraP", "MascaraR")]
        plano = recorte.planejar(frente_verso)
        if plano is None:
            reg["fora"] = "figura vazia"
            return reg
        occ = recorte.ocupacao(np.asarray(frente_verso[0]))
        reg["ocupacao_antes"] = [round(occ[0], 3), round(occ[1], 3)]
        ganho = recorte.ganho_area(plano)
        reg["caixa"], reg["ganho_area"] = plano["caixa"], ganho
        if min(occ) >= LIMITE_OCUPACAO or ganho > 0.96:
            reg["fora"] = "sem margem a recortar (ocupação ≥ 85% ou ganho < 4%)"
            return reg
        novos = {}
        for c, n in arqs.items():
            stem, ext = os.path.splitext(n)
            if c == "Imagem":
                novo = f"{stem}-n{nid}-r{ext}"
            else:
                novo = f"{stem}-r{ext}"
            recorte.salvar(recorte.aplicar(ims[c], plano), IMG / novo)
            novos[c] = novo
        reg["novos"] = novos
        reg["tamanho_depois"] = list(Image.open(IMG / list(novos.values())[0]).size)
    except Exception as e:  # noqa: BLE001
        reg["fora"] = f"erro: {str(e)[:100]}"
    return reg


def coletar(excluir=()):
    from nebli.decks import Anki
    A = Anki()
    tarefas, campos_orig = [], {}
    for modelo in ("NEBLI Kenhub Referência v1", "NEBLI Kenhub IO v1"):
        nids = A("findNotes", query=f'"note:{modelo}"')
        for i in range(0, len(nids), 200):
            for n in A("notesInfo", notes=nids[i:i + 200]):
                nid = n["noteId"]
                if nid in excluir:
                    continue
                f = {k: v["value"] for k, v in n["fields"].items()}
                if modelo.endswith("Referência v1"):
                    mf, mv = SRC.findall(f["Imagem Frente"]), SRC.findall(f["Imagem Verso"])
                    if len(mf) != 1 or not mv or not mf[0].startswith("khazul-") or not mv[0].startswith("khazul-"):
                        continue
                    arqs = {"Imagem Frente": mf[0], "Imagem Verso": mv[0]}
                else:
                    mp, mr, im = SRC.findall(f["MascaraP"]), SRC.findall(f["MascaraR"]), SRC.findall(f["Imagem"])
                    if len(mp) != 1 or len(mr) != 1 or len(im) != 1 or not mp[0].startswith("khazul-") or not mr[0].startswith("khazul-"):
                        continue
                    arqs = {"MascaraP": mp[0], "MascaraR": mr[0], "Imagem": im[0]}
                if not all(os.path.exists(os.path.join(MIDIA, a)) for a in arqs.values()):
                    continue
                tarefas.append((nid, arqs))
                campos_orig[nid] = (modelo, f)
    return tarefas, campos_orig


def main(limite=None):
    IMG.mkdir(parents=True, exist_ok=True)
    plano_itens = json.load(open(OUT / "plano-itens.json")) if (OUT / "plano-itens.json").exists() else {}
    tarefas, orig = coletar({int(k) for k in plano_itens})
    if limite:
        tarefas = tarefas[:limite]
    print("notas com khazul:", len(tarefas), flush=True)
    regs, plano = [], {}
    with ProcessPoolExecutor() as ex:
        for k, reg in enumerate(ex.map(_um, tarefas, chunksize=6)):
            regs.append(reg)
            if "novos" in reg:
                modelo, f = orig[reg["nid"]]
                novos = reg["novos"]
                campos, midia = {}, {n: str(IMG / n) for n in novos.values()}
                if modelo.endswith("Referência v1"):
                    campos["Imagem Frente"] = f'<img src="{novos["Imagem Frente"]}">'
                    ve = f["Imagem Verso"]
                    campos["Imagem Verso"] = f'<img src="{novos["Imagem Verso"]}">' + ve[ve.index(">") + 1:]
                else:
                    campos["MascaraP"] = f'<img src="{novos["MascaraP"]}">'
                    campos["MascaraR"] = f'<img src="{novos["MascaraR"]}">'
                    campos["Imagem"] = f'<img src="{novos["Imagem"]}">'
                plano[str(reg["nid"])] = {"campos": campos, "midia": midia,
                                           "motivo": f"Recorte da margem branca (área {reg['ganho_area']:.0%} da original; ocupação antes {reg['ocupacao_antes']})",
                                           "item": "1"}
            if k % 500 == 0:
                print(k, "/", len(tarefas), flush=True)
    json.dump(plano, open(OUT / "plano-recorte.json", "w"), ensure_ascii=False)
    json.dump(regs, open(OUT / "registro-recorte.json", "w"), ensure_ascii=False, indent=1)
    ok = [r for r in regs if "novos" in r]
    print(f"recortadas {len(ok)} de {len(regs)}; ganho médio de área {np.mean([r['ganho_area'] for r in ok]):.2f}")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[a.index("--limite") + 1]) if "--limite" in a else None)
