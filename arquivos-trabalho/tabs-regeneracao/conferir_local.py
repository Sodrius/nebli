"""Conferência barata dos Tabs novos da campanha (Davi, 01/12: “usa ia local e só confere, para gastarmos menos tokens”).

O Claude continua escrevendo; o qwen3.5:9b local só LÊ cada Tab publicado desde a última conferência e marca problema de
padrão (1º parágrafo repete o card, fala do card, último parágrafo sem aprofundamento lateral, língua). Checagens mecânicas
rodam em Python antes. Só o que for marcado vai para marcados.jsonl, que é o único arquivo que o executor lê.
Modelo local não julga fato médico (memória feedback-modelo-local-nao-escreve-medicina): marca só forma.

    python3 arquivos-trabalho/tabs-regeneracao/conferir_local.py [--max 40]
"""
import json, re, sys, urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))
from nebli.decks import Anki
from nebli.explicacoes import plain, _abrir_leitura, store_path, card_text, hidden_target, META

FEITOS = AQUI / "conferidos.json"
MARCADOS = AQUI / "marcados.jsonl"
PROMPT = """Você confere a FORMA de uma explicação (Tab) de flashcard de medicina. Não julgue se os fatos médicos estão certos.
CARD (frente com a lacuna [...]): {frente}
RESPOSTA DA LACUNA: {alvo}
TAB:
{tab}

Responda só JSON: {{"p1_repete_card": true se o 1º parágrafo apenas reescreve a frase do card sem explicar a resposta com informação nova,
"fala_do_card": true se o texto comenta o próprio card/lacuna/frente/verso/Extra,
"p1_explica_alvo": true se o 1º parágrafo nomeia e explica a resposta da lacuna,
"ultimo_lateral": true se o último parágrafo aprofunda um tema lateral ligado ao alvo,
"portugues": true se está em português do Brasil,
"nota": "até 15 palavras sobre o pior problema, ou vazio"}}"""


def qwen(prompt):
    req = urllib.request.Request("http://localhost:11434/api/generate", data=json.dumps(
        {"model": "qwen3.5:9b", "prompt": prompt, "stream": False, "think": False,
         "options": {"temperature": 0, "num_ctx": 8192}}).encode(), headers={"Content-Type": "application/json"})
    resp = json.loads(urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=300).read())["response"]
    return json.loads(re.search(r"\{.*\}", resp, re.S).group(0))   # esta versão do Ollama não aceita "format": "json"


def main(a):
    mx = int(a[a.index("--max") + 1]) if "--max" in a else 40
    feitos = set(json.loads(FEITOS.read_text())) if FEITOS.exists() else set()
    with _abrir_leitura(store_path()) as db:
        linhas = db.execute("select card_id, texto from explicacoes where status='ok' and modelo='opus' "
                            "and gerado_em >= '2026-11-29' order by gerado_em desc").fetchall()
    novos = [(c, t) for c, t in linhas if str(c) not in feitos][:mx]
    if not novos:
        return print("conferência local: nada novo")
    A = Anki()
    info = {c["cardId"]: c for c in A("cardsInfo", cards=[c for c, _ in novos])}
    n_marc = 0
    for cid, tab in novos:
        card = info.get(cid)
        if not card:
            continue
        frente, _ = card_text(card)
        campos = {k: v["value"] for k, v in card["fields"].items()}
        alvo = hidden_target(card["fields"], card["ord"]) or plain(campos.get("Nome PT") or campos.get("NEBLI_Resposta") or "")
        frente = frente or "(imagem com seta apontando a estrutura; o aluno diz o nome)"
        pars = [p for p in re.split(r"\n\s*\n", tab.strip()) if p.strip()]
        prob = []
        if len(pars) < 3:
            prob.append(f"só {len(pars)} parágrafos")
        if META.search(tab):
            prob.append("metacomentário (regex)")
        try:
            r = qwen(PROMPT.format(frente=frente[:600], alvo=alvo[:200], tab=tab[:6000]))
        except Exception as e:
            r = {"nota": f"qwen falhou: {e!r}"[:80]}
            prob.append("qwen falhou")
        for k, ruim in (("p1_repete_card", True), ("p1_explica_alvo", False),
                        ("ultimo_lateral", False), ("portugues", False)):
            if r.get(k) is ruim:
                prob.append(k + ("" if ruim else ": não"))
        if prob:
            n_marc += 1
            with open(MARCADOS, "a", encoding="utf-8") as f:
                f.write(json.dumps({"cid": cid, "problemas": prob, "nota": r.get("nota", ""), "alvo": alvo[:80]},
                                   ensure_ascii=False) + "\n")
        feitos.add(str(cid))
        FEITOS.write_text(json.dumps(sorted(feitos)))
    print(f"conferência local: {len(novos)} Tabs lidos pelo qwen, {n_marc} marcados (ver marcados.jsonl)")


if __name__ == "__main__":
    main(sys.argv[1:])
