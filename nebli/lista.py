"""Passo 3 do pipeline v20 — a lista do que tem que ser sabido (F-20261112-CLAUDE-03: “UMA LISTA COM TUDO QUE TEM QUE SABER,
CONFORME AS FONTES […] UM PLANEJAMENTO PRÉ-BUSCA DE CARDS”). Substitui compreensão, mapa, matriz, motivações, escopo, inventário e tipos.

    python3 -m nebli.lista esqueleto <corrida>   # cria lista.json com uma linha por lâmina e por questão de prova (a preencher)
    python3 -m nebli.lista ver <corrida>         # o que falta
    python3 -m nebli.lista congelar <corrida>    # confere e congela (etapas/lista-congelada.json); a busca só roda depois

lista.json:
  o_que_a_aula_ensina / onde_se_encaixa / o_que_lembrar   (três frases pensadas, GUIA-4 §1)
  clinica_e_tema (bool) + motivo_clinica                    (só Grand Round, distúrbios…: libera o teto de clínica)
  blocos: [{id, laminas:[a,b], papel: principio|exemplo|motivacao|resumo|repeticao, titulo, ilustra (exemplo → id do princípio)}]
  itens:  [{id, fonte: lamina|transcricao|prova|exercicio|apostila|resumo|livro|video|monitoria, ref, arquivo (id do fontes.json),
            bloco, saber (o que Davi tem de lembrar, como relação, ≥ 25 caracteres), tipo: T1..T7, fora (motivo, se não vira card)}]
  laminas_sem_conteudo: {"1": "capa", …}
Item de prova/exercício só fica fora com motivo que começa por “outra aula:” ou “não dado na aula:” (F-20261112-CLAUDE-08: no deck só o que a aula deu), seguido do porquê. Todo arquivo lido do fontes.json tem ≥ 1 item.

Lista versão 2 (16/11, F-20261116-CLAUDE-03: “não tá cobrindo todo o material da aula (arrumar isso no planejamento e na revisão,
para o planejamento ser completo e a revisão só garantir)”; “card superficial não me agrega entendimento do pq”):
  - cobertura página a página: todo arquivo lido da pasta da aula (transcrição, segundo bloco de lâminas, roteiro) tem cada página
    coberta por item (`paginas: [n]` ou “p. n” no ref) ou declarada em `paginas_sem_conteudo: {"F12": {"7": "repete L7"}}`;
    arquivo lido da UC, de prova, de exercício ou livro com mais de uma página declara `trechos: {"F21": "561-566"}` (as páginas da aula)
    e cada página do trecho fica coberta do mesmo jeito.
  - `porque`: todo item de mecanismo, processo, contraste, conjunto ou clínica (T1–T4, T7) diz o porquê/como que a fonte dá
    (≥ 30 caracteres); é o que o card vai ter de fazer entender, não só lembrar.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import time
from pathlib import Path

FONTES = ("lamina", "transcricao", "prova", "exercicio", "apostila", "resumo", "livro", "video", "monitoria")
PAPEIS = ("principio", "exemplo", "motivacao", "resumo", "repeticao")
TIPOS = tuple(f"T{i}" for i in range(1, 8))
TIPOS_COM_PORQUE = ("T1", "T2", "T3", "T4", "T7")
VERSAO = 2
# Desde este instante (16/11, F-20261116-CLAUDE-03/04) a versão 2 é obrigatória: só a corrida cuja lista já estava congelada antes
# segue a regra antiga. Lista sem 'versao' numa corrida nova reprova (não há como escapar da cobertura página a página).
CORTE_V2 = 1794877046
RAIZ = Path(__file__).resolve().parent.parent


def _ler(run):
    p = Path(run) / "lista.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def paginas_slides(run):
    p = Path(run) / "fontes" / "slides.txt"
    if not p.exists():
        return {}
    t = p.read_text(encoding="utf-8")
    return {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"===== página (\d+) =====\n(.*?)(?=\n===== página |\Z)", t, re.S)}


def _paginas_texto(txt):
    return {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"===== página (\d+) =====\n(.*?)(?=\n===== página |\Z)", txt, re.S)}


def paginas_arquivo(run, a):
    """Páginas com texto de um arquivo do fontes.json ({n: texto}); {} se o texto não tem marcas de página."""
    for base in (Path(run), RAIZ):
        p = base / str(a.get("texto") or "")
        if a.get("texto") and p.is_file():
            return {n: t for n, t in _paginas_texto(p.read_text(encoding="utf-8", errors="replace")).items() if len(t) >= 40}
    return {}


def paginas_ref(item):
    """Páginas que um item cobre: campo `paginas` ou números do ref depois de p./pág./página/lâmina (aceita intervalo 12-14)."""
    out = set()
    for n in item.get("paginas") or []:
        try:
            out.add(int(n))
        except (TypeError, ValueError):
            pass
    pad = r"(?:pp?\.?|p[aá]g(?:ina)?s?\.?|l[aâ]minas?|slides?)\s*(\d+)(?:\s*[-–]\s*(\d+))?"
    for m in re.finditer(pad, str(item.get("ref", "")), re.I):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if 0 <= b - a <= 60:
            out.update(range(a, b + 1))
    return out


def intervalo(txt):
    out = set()
    for m in re.finditer(r"(\d+)(?:\s*[-–]\s*(\d+))?", str(txt or "")):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if 0 <= b - a <= 400:
            out.update(range(a, b + 1))
    return out


def questoes_banco(run):
    p = Path(run) / "fontes" / "banco-questoes.txt"
    return re.findall(r"===== (q-\d+) =====", p.read_text(encoding="utf-8")) if p.exists() else []


def esqueleto(run):
    run = Path(run)
    if (run / "lista.json").exists():
        raise SystemExit("lista.json já existe (não sobrescrevo)")
    itens = [{"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": "", "saber": "", "tipo": "", "fora": ""}
             for n, txt in sorted(paginas_slides(run).items())]
    itens += [{"id": q.upper().replace("-", ""), "fonte": "prova", "ref": q, "arquivo": "banco", "bloco": "", "saber": "", "tipo": "", "fora": ""}
              for q in questoes_banco(run)]
    try:
        fontes = json.loads((run / "fontes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        fontes = {"arquivos": []}
    for i in itens:
        i["porque"] = ""
    for a in fontes.get("arquivos", []):
        if a.get("slides") or a.get("origem") == "banco":
            continue
        cat = {"prova": "prova", "aula": "apostila", "uc": "resumo", "material": "exercicio"}.get(a.get("categoria"), "apostila")
        nome = Path(str(a.get("original", ""))).name[:60]
        pags = paginas_arquivo(run, a) if a.get("categoria") == "aula" else {}
        if pags:  # pasta da aula: uma linha por página, como as lâminas (transcrição, segundo bloco de lâminas, roteiro)
            fonte = "transcricao" if re.search(r"transcri", nome, re.I) else cat
            itens += [{"id": f"{a['id']}p{n}", "fonte": fonte, "ref": f"{nome}, p. {n}", "paginas": [n], "arquivo": a["id"],
                       "bloco": "", "saber": "", "porque": "", "tipo": "", "fora": ""} for n in sorted(pags)]
            continue
        itens.append({"id": f"{a['id']}-1", "fonte": cat, "ref": nome, "arquivo": a["id"], "bloco": "", "saber": "", "porque": "",
                      "tipo": "", "fora": "", "_nota": "ler o trecho da aula; uma linha por ponto, com 'p. N' no ref; declarar trechos[id]"})
    d = {"versao": VERSAO, "revisao_feedback": 1, "o_que_a_aula_ensina": "", "onde_se_encaixa": "", "o_que_lembrar": "", "clinica_e_tema": False, "motivo_clinica": "",
         "blocos": [], "itens": itens, "laminas_sem_conteudo": {}, "paginas_sem_conteudo": {}, "trechos": {}}
    (run / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"lista.json criada com {len(itens)} linhas para preencher")


PREFIXOS_FORA = ("outra aula:", "não dado na aula:")


def fora_valido(fora):
    """Prova/exercício fora da lista: de outra aula, ou assunto que a aula não deu (F-20261112-CLAUDE-08), com o porquê (≥ 15 caracteres)."""
    f = str(fora).strip().lower()
    return any(f.startswith(p) and len(f) - len(p) >= 15 for p in PREFIXOS_FORA)


def problemas(run):
    run = Path(run)
    d = _ler(run)
    if not d:
        return ["lista.json ausente (python3 -m nebli.lista esqueleto <corrida>)"]
    probs = []
    for campo, n in (("o_que_a_aula_ensina", 150), ("onde_se_encaixa", 60), ("o_que_lembrar", 80)):
        if len(str(d.get(campo, "")).strip()) < n:
            probs.append(f"{campo} não escrito (≥ {n} caracteres)")
    if d.get("clinica_e_tema") and len(str(d.get("motivo_clinica", "")).strip()) < 40:
        probs.append("clinica_e_tema sem motivo (≥ 40 caracteres)")
    blocos = {b.get("id"): b for b in d.get("blocos", []) if isinstance(b, dict)}
    if not blocos:
        probs.append("sem blocos de lâminas (papel princípio/exemplo…)")
    for b in blocos.values():
        if b.get("papel") not in PAPEIS:
            probs.append(f"bloco {b.get('id')}: papel inválido")
        if b.get("papel") == "exemplo" and b.get("ilustra") not in blocos:
            probs.append(f"bloco {b.get('id')}: exemplo sem 'ilustra' (id do bloco de princípio)")
    itens = d.get("itens", [])
    ids = [i.get("id") for i in itens]
    if len(set(ids)) != len(ids):
        probs.append("ids de item repetidos")
    for i in itens:
        rid = i.get("id")
        if i.get("fonte") not in FONTES:
            probs.append(f"{rid}: fonte inválida")
        if len(str(i.get("saber", "")).strip()) < 25:
            probs.append(f"{rid}: 'saber' vazio ou vago (o que Davi tem de lembrar, ≥ 25 caracteres)")
        fora = str(i.get("fora", "")).strip()
        if fora:
            if i.get("fonte") in ("prova", "exercicio") and not fora_valido(fora):
                probs.append(f"{rid}: questão de {i.get('fonte')} só fica fora com 'outra aula: …' ou 'não dado na aula: …' e o porquê")
            elif len(fora) < 20:
                probs.append(f"{rid}: motivo de fora curto")
        else:
            if i.get("tipo") not in TIPOS:
                probs.append(f"{rid}: tipo de card T1–T7 ausente")
            if i.get("bloco") not in blocos:
                probs.append(f"{rid}: bloco ausente/inválido")
    sem = {str(k) for k in (d.get("laminas_sem_conteudo") or {})}
    com_item = {str(i.get("ref")) for i in itens if i.get("fonte") == "lamina"}
    for n, txt in paginas_slides(run).items():
        if str(n) not in com_item and str(n) not in sem:
            probs.append(f"lâmina/página {n} sem item nem motivo em laminas_sem_conteudo")
    for q in questoes_banco(run):
        if not any(i.get("fonte") == "prova" and str(i.get("ref")) == q for i in itens):
            probs.append(f"questão {q} do banco sem item")
    try:
        fontes = json.loads((run / "fontes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        fontes = {"arquivos": []}
    usados = {str(i.get("arquivo")) for i in itens}
    for a in fontes.get("arquivos", []):
        if a.get("estado") == "lido" and not a.get("slides") and a.get("origem") != "banco" and a["id"] not in usados:
            probs.append(f"arquivo lido {a['id']} ({Path(str(a.get('original'))).name[:40]}) sem nenhum item na lista")
    if fontes.get("referencia") and sum(1 for i in itens if i.get("fonte") == "livro") < 3:
        probs.append("livro de referência com menos de 3 itens")
    if exige_v2(run, d):
        if int(d.get("versao") or 1) < 2:
            probs.append("lista sem 'versao': 2 (obrigatória desde 16/11): recriar pelo esqueleto ou acrescentar e cobrir página a página")
        probs += problemas_v2(run, d, fontes)
    return probs


def legado(run):
    meta = Path(run) / "etapas" / "lista-congelada.meta.json"
    try:
        return json.loads(meta.read_text())["em"] < CORTE_V2
    except (OSError, ValueError, KeyError):
        return False


def exige_v2(run, d=None):
    d = d if d is not None else (_ler(run) or {})
    return int(d.get("versao") or 1) >= 2 or not legado(run)


def problemas_v2(run, d, fontes):
    """Planejamento completo por construção (F-20261116-CLAUDE-03): cada página das fontes da aula e de cada trecho declarado tem item
    ou motivo; cada item de mecanismo diz o porquê. A revisão só confere."""
    probs = []
    itens = d.get("itens", [])
    for i in itens:
        if not str(i.get("fora", "")).strip() and i.get("tipo") in TIPOS_COM_PORQUE and len(str(i.get("porque", "")).strip()) < 30:
            probs.append(f"{i.get('id')}: 'porque' ausente (o porquê/como que o card vai fazer entender, ≥ 30 caracteres)")
    sem = d.get("paginas_sem_conteudo") or {}
    trechos = d.get("trechos") or {}
    for a in fontes.get("arquivos", []):
        if a.get("estado") != "lido" or a.get("slides") or a.get("origem") == "banco":
            continue
        pags = paginas_arquivo(run, a)
        if len(pags) <= 1:
            continue
        fid = a["id"]
        nome = Path(str(a.get("original"))).name[:40]
        if a.get("categoria") == "aula":
            alvo = set(pags)
        elif fid in trechos:
            alvo = intervalo(trechos[fid]) & set(pags)
            if not alvo:
                probs.append(f"{fid} ({nome}): trecho '{trechos[fid]}' sem página com texto")
                continue
        else:
            probs.append(f"{fid} ({nome}): declarar trechos['{fid}'] com as páginas da aula (ex.: \"561-566\")")
            continue
        cobertas = set()
        for i in itens:
            if str(i.get("arquivo")) == fid:
                cobertas |= paginas_ref(i)
        motivos = {int(k): v for k, v in (sem.get(fid) or {}).items() if str(k).isdigit() and len(str(v).strip()) >= 10}
        faltam = sorted(alvo - cobertas - set(motivos))
        if faltam:
            probs.append(f"{fid} ({nome}): {len(faltam)} página(s) sem item nem motivo em paginas_sem_conteudo: {faltam[:12]}")
    return probs


def congelar(run):
    run = Path(run)
    probs = problemas(run)
    if probs:
        raise SystemExit("lista incompleta, não congelada:\n  " + "\n  ".join(probs[:25]))
    raw = (run / "lista.json").read_bytes()
    (run / "etapas").mkdir(exist_ok=True)
    (run / "etapas" / "lista-congelada.json").write_bytes(raw)
    (run / "etapas" / "lista-congelada.meta.json").write_text(json.dumps(
        {"sha256": hashlib.sha256(raw).hexdigest(), "em": time.time()}, indent=1))
    print(f"lista congelada: {len(json.loads(raw)['itens'])} itens")


def congelada(run):
    p = Path(run) / "etapas" / "lista-congelada.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main(argv):
    if len(argv) != 2 or argv[0] not in ("esqueleto", "ver", "congelar"):
        print(__doc__)
        return 1
    cmd, run = argv
    if cmd == "esqueleto":
        esqueleto(run)
    elif cmd == "congelar":
        congelar(run)
    else:
        probs = problemas(run)
        print("\n".join(probs[:60]) or "lista completa")
        return 1 if probs else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
