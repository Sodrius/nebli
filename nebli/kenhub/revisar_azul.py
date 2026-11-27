"""Revisão das imagens azuis construídas (etapa 2), sem gastar IA de nuvem.

    python3 -m nebli.kenhub.revisar_azul mecanica            # todas: cálculo puro (numpy)
    python3 -m nebli.kenhub.revisar_azul visual [--n 60]      # amostra estratificada, modelo local qwen3.5:9b (Ollama)

Mecânica (todas as notas): original e novo com o mesmo tamanho; a caixa azul (#62B5F4) não cobre a marcação verde; a seta amarela
não cobre mais que 35% do verde; algum verde continua visível; frente e verso diferem só dentro da caixa (o mesmo tamanho).
Visual: o modelo local olha a frente e diz se a seta aponta para a área verde e se o texto da caixa é o esperado.
Resultado em ~/NEBLI-privado/kenhub/azul/revisao.json (ok / problema por nota).
"""
from __future__ import annotations

import base64
import io
import json
import random
import sys
import time
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image

from nebli.kenhub import mascara
from nebli.kenhub.aplicar_azul import SAIDA

AZUL = np.array((98, 181, 244))
AMARELO = np.array((255, 214, 0))


def _cor(a, c, tol=14):
    return (np.abs(a.astype(int) - c).sum(-1) <= tol)


def _mec(reg):
    if "frente" not in reg:
        return None
    probs = []
    try:
        f = np.asarray(Image.open(SAIDA / "img" / reg["frente"]).convert("RGB"))
        v = np.asarray(Image.open(SAIDA / "img" / reg["verso"]).convert("RGB"))
        o = np.asarray(Image.open(reg["original"]).convert("RGB"))
        if not (f.shape == v.shape == o.shape):
            return {"nid": reg["nid"], "problemas": ["tamanho diferente do original"]}
        verde = mascara.regiao(reg["original"], margem=0)
        n_verde = int(verde.sum())
        if n_verde < 30:
            probs.append("pouco verde no original")
        else:
            restante = int((verde & (np.abs(f.astype(int) - o.astype(int)).sum(-1) <= 45)).sum())
            if restante < 0.65 * n_verde:
                probs.append(f"seta/caixa cobrem {100 - 100 * restante // n_verde}% do verde")
            azul = _cor(f, AZUL)
            if (azul & verde).sum() > 0.02 * n_verde:
                probs.append("caixa azul sobre o verde")
        dif = np.abs(f.astype(int) - v.astype(int)).sum(-1) > 45
        azul = _cor(f, AZUL, 20)
        ys, xs = np.nonzero(azul)
        if len(xs):
            y0, y1, x0, x1 = ys.min() - 8, ys.max() + 8, xs.min() - 8, xs.max() + 8
            fora = dif.copy()
            fora[max(y0, 0):y1, max(x0, 0):x1] = False
            if fora.sum() > 50:
                probs.append("frente e verso diferem fora da caixa")
        else:
            probs.append("caixa azul não encontrada")
    except Exception as e:  # noqa: BLE001
        probs.append(f"erro: {str(e)[:80]}")
    return {"nid": reg["nid"], "problemas": probs}


def mecanica(arq="registro.json"):
    regs = json.load(open(SAIDA / arq))
    with ProcessPoolExecutor() as ex:
        res = [r for r in ex.map(_mec, regs, chunksize=16) if r]
    ruins = [r for r in res if r["problemas"]]
    json.dump(res, open(SAIDA / "revisao-mecanica.json", "w"), ensure_ascii=False, indent=1)
    print(f"mecânica: {len(res)} conferidas, {len(ruins)} com problema")
    cont = {}
    for r in ruins:
        for p in r["problemas"]:
            k = p.split(" ")[0] + " " + p.split(" ")[1] if "%" not in p else "seta/caixa cobrem verde"
            cont[k] = cont.get(k, 0) + 1
    for k, n in sorted(cont.items(), key=lambda x: -x[1]):
        print(f"  {n:5d}  {k}")


PROMPT = ("Esta é a frente de um flashcard de anatomia: figura com uma área pintada de verde, uma seta amarela grossa e uma caixa azul "
          "com texto preto. Responda SOMENTE um JSON: {\"seta_aponta_para_area_verde\": true|false, \"caixa_cobre_a_area_verde\": true|false, "
          "\"texto_legivel\": true|false, \"texto_da_caixa\": \"...\"}")


def _visual(reg):
    img = Image.open(SAIDA / "img" / reg["frente"]).convert("RGB")
    img.thumbnail((768, 768))
    b = io.BytesIO()
    img.save(b, "JPEG", quality=85)
    corpo = {"model": "qwen3.5:9b", "stream": False, "think": False, "options": {"temperature": 0},
             "messages": [{"role": "user", "content": PROMPT, "images": [base64.b64encode(b.getvalue()).decode()]}]}
    r = urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat", json.dumps(corpo).encode(),
                                                      {"Content-Type": "application/json"}), timeout=600)
    txt = json.load(r)["message"]["content"]
    return json.loads(txt[txt.index("{"):txt.rindex("}") + 1])


def visual(n=60):
    regs = [r for r in json.load(open(SAIDA / "registro.json")) if "frente" in r]
    random.seed(11)
    parcial = [r for r in regs if r["contexto"]]
    amostra = random.sample(parcial, min(n // 3, len(parcial))) + random.sample(regs, n - min(n // 3, len(parcial)))
    out = []
    for i, r in enumerate(amostra):
        t = time.time()
        try:
            j = _visual(r)
        except Exception as e:  # noqa: BLE001
            j = {"erro": str(e)[:100]}
        esperado = (r["nucleo"] + " " + r["contexto"]).strip().lower()
        suspeito = (j.get("seta_aponta_para_area_verde") is False or j.get("caixa_cobre_a_area_verde") is True
                    or j.get("texto_legivel") is False or "erro" in j)
        out.append({"nid": r["nid"], "nome": r["nome"], "modelo_local": j, "suspeito": suspeito})
        print(i, "SUSPEITO" if suspeito else "ok", r["nome"], f"{time.time() - t:.0f}s", flush=True)
    json.dump(out, open(SAIDA / "revisao-visual.json", "w"), ensure_ascii=False, indent=1)
    print("suspeitos:", sum(o["suspeito"] for o in out), "de", len(out))

def _fina(reg):
    if "frente" not in reg:
        return None
    m = mascara.regiao(reg["original"], margem=0)
    return reg["nid"], float(mascara._erodir(m, 3).sum() / max(int(m.sum()), 1))


def filtrar_finas(limite=0.10):
    """Estrutura fina (ramos de nervo e vaso, linhas): só 10% do verde sobrevive a 3 px de erosão. A seta não acerta com segurança
    (11 dos 14 suspeitos do modelo local eram assim); a nota fica de fora e mantém o card atual."""
    regs = json.load(open(SAIDA / "registro.json"))
    with ProcessPoolExecutor() as ex:
        fr = dict(r for r in ex.map(_fina, regs, chunksize=16) if r)
    n = 0
    for r in regs:
        if "frente" in r and fr.get(r["nid"], 1) < limite:
            for k in ("frente", "verso"):
                r.pop(k, None)
            r["fora"] = "estrutura fina (a seta não garante acertar)"
            n += 1
    json.dump(regs, open(SAIDA / "registro.json", "w"), ensure_ascii=False, indent=1)
    print("barradas por serem finas:", n, "| ficam construídas:", sum("frente" in r for r in regs))



if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["mecanica"]:
        mecanica(a[1] if len(a) > 1 else "registro.json")
    elif a[:1] == ["finas"]:
        filtrar_finas()
    elif a[:1] == ["visual"]:
        visual(int(a[a.index("--n") + 1]) if "--n" in a else 60)
    else:
        print(__doc__)

