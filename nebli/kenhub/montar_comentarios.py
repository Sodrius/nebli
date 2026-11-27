"""Junta as frases escritas (frases/*.txt) com os comentários atuais dos IO da UC07 e valida (Davi, 26/11: comentário em duas frases).

    python3 -m nebli.kenhub.montar_comentarios

Formato de cada linha: índice|segunda frase[|primeira frase em português, quando a atual estava em inglês]. A 1ª frase fica como está
(com o negrito de Davi); a 2ª é nova. Resultado em azul/comentarios-io-final.json: {nid: {antes, depois}}. Nota fora do padrão fica sem mudança.
"""
from __future__ import annotations

import glob
import json
import os
import re

from nebli.kenhub.aplicar_azul import SAIDA


def _texto(h):
    return re.sub(r"<[^>]+>", "", h)


def _frases(t):
    return [f for f in re.split(r"(?<=[.!?])\s+", t.strip()) if f]


def montar():
    unicos = json.load(open(SAIDA / "io-unicos.json"))
    frases = {}
    for f in sorted(glob.glob(str(SAIDA / "frases" / "*.txt"))):
        for linha in open(f, encoding="utf-8").read().splitlines():
            if not linha.strip():
                continue
            p = linha.split("|")
            frases[int(p[0])] = (p[1].strip(), p[2].strip() if len(p) > 2 else None)
    out, recusadas = {}, []
    for i, u in enumerate(unicos):
        if i not in frases:
            recusadas.append((i, u["nome"], "sem frase"))
            continue
        s2, p1 = frases[i]
        primeira = (p1 or u["atual"]).strip()
        if not primeira.endswith((".", "!", "?")):
            primeira += "."
        if not s2.endswith((".", "!", "?")):
            s2 += "."
        novo = f"{primeira} {s2}"
        n_pal, n_fr = len(_texto(novo).split()), len(_frases(_texto(novo)))
        antes_pal = len(_texto(u["atual"]).split())
        if n_fr != 2 or "?" in s2 or "<b>" not in novo or n_pal < 9 or n_pal > 45 or s2.count("<b>") > 3:
            recusadas.append((i, u["nome"], f"fora do padrão ({n_fr} frases, {n_pal} palavras)"))
            continue
        for nid in u["nids"]:
            out[str(nid)] = {"antes": u["atual"], "depois": novo, "nome": u["nome"]}
    json.dump(out, open(SAIDA / "comentarios-io-final.json", "w"), ensure_ascii=False, indent=1)
    print(f"{len(out)} notas com comentário novo; recusadas: {len(recusadas)}")
    for r in recusadas[:30]:
        print("  ", r)
    import statistics
    print("palavras: antes", statistics.median(len(_texto(v['antes']).split()) for v in out.values()),
          "depois", statistics.median(len(_texto(v['depois']).split()) for v in out.values()))


if __name__ == "__main__":
    montar()
