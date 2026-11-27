"""Comentários do Kenhub em DUAS frases (Davi, 26/11: “o dobro do que é hoje”), escritos pelo modelo local (Ollama qwen3.5:9b).

    python3 -m nebli.kenhub.comentarios_azul gerar-io [--n N]     # UC07 primeiro
    python3 -m nebli.kenhub.comentarios_azul amostra

Regra: a 1ª frase mantém a informação do comentário que Davi já tem; a 2ª acrescenta UM fato certo (relação com vizinhos, função ou
consequência clínica). Em dúvida, o modelo devolve só o comentário atual (e a nota fica sem mudança). Padrão aprendido dos comentários
que Davi aprovou em 26/11 (função e reconhecer servem; “importa” só quando é fato clássico, nunca inventado).
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.request

from nebli.kenhub.aplicar_azul import SAIDA, _ac

EXEMPLOS = """Exemplos aprovados (estilo certo):
- Estrutura: Forame omental. Atual: Única comunicação entre a <b>bolsa omental</b> e a cavidade peritoneal maior
  Novo: Única comunicação entre a <b>bolsa omental</b> e a cavidade peritoneal maior. Fica atrás da borda livre do <b>ligamento hepatoduodenal</b> e na frente da veia cava inferior.
- Estrutura: Recesso subfrênico. Atual: Local comum de abscesso subfrênico depois de peritonite
  Novo: Espaço entre o <b>diafragma</b> e a face superior do fígado, dividido pelo ligamento falciforme. Local comum de <b>abscesso subfrênico</b> depois de peritonite.
- Estrutura: Plexo mioentérico. Atual: Controla a motilidade do tubo digestório
  Novo: Controla a <b>motilidade</b> do tubo digestório. Fica entre as camadas <b>circular e longitudinal</b> da muscular externa.
"""

PROMPT = """Você escreve o comentário de um flashcard de neuroanatomia/anatomia para um estudante de medicina brasileiro.
{ex}
Agora a estrutura: {nome} (EN: {en}; latim: {lat}).
Comentário atual (uma frase, já revisado): {atual}

Escreva o comentário novo em português, em EXATAMENTE DUAS frases curtas (22 a 32 palavras no total):
1ª frase: mantém a informação do comentário atual (pode reorganizar). 2ª frase: acrescenta UM fato anatômico ou clínico CERTO e clássico, diferente do da 1ª (relação com estruturas vizinhas, função, ou consequência clínica).
Use <b>negrito</b> em 1 ou 2 termos-chave. Não repita o nome da estrutura. Não invente números nem eponímias.
Se você não tiver certeza absoluta de um segundo fato, responda exatamente: SEM_CERTEZA
Responda só com o comentário, sem aspas nem explicações."""


def _llm(prompt):
    corpo = {"model": "qwen3.5:9b", "stream": False, "think": False, "options": {"temperature": 0.2},
             "messages": [{"role": "user", "content": prompt}]}
    with urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat", json.dumps(corpo).encode(),
                                                       {"Content-Type": "application/json"}), timeout=600) as r:
        return json.load(r)["message"]["content"].strip()


def valido(txt, atual):
    if txt == "SEM_CERTEZA" or not txt:
        return False
    limpo = re.sub(r"<[^>]+>", "", txt)
    frases = [f for f in re.split(r"(?<=[.!?])\s+", limpo.strip()) if f]
    pal = len(limpo.split())
    return len(frases) == 2 and 18 <= pal <= 40 and "<b>" in txt and "\n" not in txt and not re.search(r"[A-Za-z]{3,}:", limpo[:0])


def gerar_io(n=None):
    cat = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "flashcards", "projeto", "KENHUB-CATALOGO.json")))
    nids = [r["nid"] for r in cat if r["modelo"] == "IO"][: n or None]
    saida = SAIDA / "comentarios-io.json"
    feitos = json.load(open(saida)) if saida.exists() else {}
    for i in range(0, len(nids), 100):
        for nt in _ac("notesInfo", notes=nids[i:i + 100]):
            k = str(nt["noteId"])
            if k in feitos:
                continue
            f = {a: b["value"] for a, b in nt["fields"].items()}
            atual = f["Extra"].strip()
            if not atual:
                feitos[k] = {"nid": nt["noteId"], "novo": None, "motivo": "sem comentário atual"}
                continue
            t = time.time()
            novo = _llm(PROMPT.format(ex=EXEMPLOS, nome=re.sub(r"<[^>]+>", "", f["Nome PT"]), en=f["Nome EN"], lat=f["Latim"] or "—", atual=atual))
            ok = valido(novo, atual)
            feitos[k] = {"nid": nt["noteId"], "nome": f["Nome PT"], "atual": atual, "novo": novo if ok else None,
                         "motivo": None if ok else f"recusado: {novo[:60]}"}
            print(len(feitos), "ok" if ok else "SEM", f["Nome PT"], f"{time.time() - t:.0f}s", flush=True)
            json.dump(feitos, open(saida, "w"), ensure_ascii=False, indent=1)
    print("com comentário novo:", sum(1 for v in feitos.values() if v["novo"]), "de", len(feitos))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["gerar-io"]:
        gerar_io(int(a[a.index("--n") + 1]) if "--n" in a else None)
    else:
        print(__doc__)
