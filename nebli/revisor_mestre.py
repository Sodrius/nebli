"""Prepara o parecer consultivo F01, registra aprendizado e mede avaliações cegas."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TREINO = ROOT / "arquivos-trabalho/treino-revisor-mestre-2026-11-19"
VERSAO = "F01-piloto-2"


def ler(path):
    return json.loads(path.read_text(encoding="utf-8"))


def gravar(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def feedback():
    for path in sorted((ROOT / "arquivos-trabalho").rglob("revisor-mestre-feedback.json")):
        yield from ler(path)


def exemplos():
    reservados = set()
    for arquivo in [TREINO / "gabarito.json", TREINO / "comb20/gabarito.json"]:
        reservados.update(str(caso["nid"]) for caso in ler(arquivo).values())
    base = ler(TREINO / "treino.json")
    aprendidos = []
    for caso in feedback():
        if caso.get("particao") == "reservado":
            reservados.add(str(caso["nid"]))
        elif caso.get("particao") == "treino":
            aprendidos.append(caso)
    elegiveis = {}
    for caso in base + aprendidos:
        nid = str(caso["nid"])
        frente, verso = caso.get("frente", ""), caso.get("verso", "")
        if nid not in reservados and frente and caso.get("feedback") and caso.get("rotulo") in {"bom", "defeito"}:
            elegiveis[digest([nid, frente, verso, caso.get("dimensao")])] = caso
    return list(elegiveis.values())


def preparar(pasta, entrada=None):
    plan_path = pasta / "plan.json"
    if entrada is None:
        plan = ler(plan_path)
        cards = [
            {"id": e["key"], "origem": e.get("origin"), "campos": {
                k: v for k, v in (e.get("fields") or {}).items()
                if k not in {"NEBLI_Comentario", "NEBLI_Resposta", "ankihub_id"}
            }}
            for e in plan["entries"]
        ]
        identificador = plan.get("selection_hash") or digest(cards)
    else:
        cards = ler(entrada)
        identificador = digest(cards)
    ids = [str(c["id"]) for c in cards]
    if len(set(ids)) != len(ids):
        raise ValueError("A entrada contém IDs repetidos")
    memoria = exemplos()
    pacote = {
        "versao": VERSAO, "hash_revisado": identificador,
        "fontes_disponiveis": [n for n in ("fontes.json", "lista.json", "fontes", "livros") if (pasta / n).exists()],
        "cards": cards, "exemplos_sha256": digest(memoria),
        "exemplos_disponiveis": memoria,
    }
    gravar(pasta / "revisor-mestre-entrada.json", pacote)
    print(f"{VERSAO}: {len(cards)} cards e {len(memoria)} exemplos disponíveis")


def fechar(pasta):
    entrada = ler(pasta / "revisor-mestre-entrada.json")
    parecer = ler(pasta / "revisor-mestre-parecer.json")
    if parecer.get("hash_revisado") != entrada["hash_revisado"]:
        raise ValueError("Parecer de outra versão")
    estado = parecer.get("estado")
    if estado not in {"concluido", "parcial", "indisponivel", "sem_itens"}:
        raise ValueError("Estado do parecer inválido")
    if estado != "concluido" and not parecer.get("motivo"):
        raise ValueError("Informe o motivo do estado do parecer")
    if estado == "concluido" and not parecer.get("execucao"):
        raise ValueError("Declare a execução rastreável")
    achados = parecer.get("achados", [])
    for achado in achados:
        if not all(achado.get(k) for k in ("dimensao", "localizador", "evidencia", "decisao", "motivo")):
            raise ValueError("Achado sem evidência ou decisão do executor")
    feedback_path = pasta / "revisor-mestre-feedback.json"
    novos = ler(feedback_path) if feedback_path.exists() else []
    for caso in novos:
        if (caso.get("particao") not in {"treino", "reservado"}
                or caso.get("rotulo") not in {"bom", "defeito"}
                or not all(caso.get(k) for k in ("nid", "frente", "feedback", "dimensao", "proveniencia"))):
            raise ValueError("Feedback sem rótulo, versão do card, fala, dimensão ou proveniência")
    modelo = parecer.get("modelo")
    gravar(pasta / "revisor-mestre-fecho.json", {
        "versao": entrada["versao"], "hash_revisado": entrada["hash_revisado"],
        "exemplos_sha256": entrada["exemplos_sha256"], "modelo": modelo,
        "estado": estado, "motivo": parecer.get("motivo"), "achados": len(achados),
        "decisoes": dict(Counter(a["decisao"] for a in achados)),
        "feedback": dict(Counter(c["particao"] for c in novos)),
    })
    print(f"{VERSAO}: {estado}, {len(achados)} achados, {len(novos)} casos de feedback registrados")


def preparar_prova(pasta):
    """Exporta versões reservadas e mantém o gabarito em arquivo separado."""
    arquivos = [pasta / "prova-cega.json", pasta / "gabarito-cards.json"]
    if any(path.exists() for path in arquivos):
        raise FileExistsError("Use uma pasta nova para preservar a prova já registrada")
    casos = {}
    for caso in feedback():
        if (caso.get("particao") == "reservado" and caso.get("feedback") and caso.get("frente")
                and caso.get("rotulo") in {"bom", "defeito"}):
            chave = digest([caso["nid"], caso["frente"], caso.get("verso", ""), caso.get("dimensao")])
            if chave in casos and casos[chave]["rotulo"] != caso["rotulo"]:
                raise ValueError("Rótulos conflitantes para a mesma versão e dimensão")
            casos[chave] = caso
    if {c["rotulo"] for c in casos.values()} != {"bom", "defeito"}:
        raise ValueError("Ainda faltam casos reservados rotulados em uma ou nas duas classes")
    pasta.mkdir(parents=True, exist_ok=True)
    opacos = {f"RM{i:04d}": casos[chave] for i, chave in enumerate(sorted(casos), 1)}
    gravar(arquivos[0], [{"id": i, "frente": c["frente"], "verso": c.get("verso", ""),
                         "dimensao": c.get("dimensao")} for i, c in opacos.items()])
    gravar(arquivos[1], {i: c["rotulo"] for i, c in opacos.items()})
    print(f"{len(opacos)} casos exportados. Entregue somente prova-cega.json ao juiz.")


def taxa(n, d):
    return {"n": n, "d": d, "taxa": n / d if d else None}


def medir(gabarito, previsoes):
    if not gabarito or set(gabarito) != set(previsoes):
        raise ValueError("Gabarito não vazio e previsões sobre os mesmos IDs são obrigatórios")
    if set(gabarito.values()) - {"bom", "defeito"} or set(previsoes.values()) - {"bom", "defeito", "incerto"}:
        raise ValueError("Rótulo inválido")
    c = Counter((gold, previsoes[key]) for key, gold in gabarito.items())
    negativos = sum(v == "defeito" for v in gabarito.values())
    positivos = len(gabarito) - negativos
    acertos = c["bom", "bom"] + c["defeito", "defeito"]
    return {
        "acerto": taxa(acertos, len(gabarito)),
        "erro_ou_abstencao": taxa(len(gabarito) - acertos, len(gabarito)),
        "deteccao": taxa(c["defeito", "defeito"], negativos),
        "falso_alarme": taxa(c["bom", "defeito"], positivos),
        "defeito_omitido": taxa(c["defeito", "bom"], negativos),
        "abstencao": taxa(c["bom", "incerto"] + c["defeito", "incerto"], len(gabarito)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="acao", required=True)
    prep = sub.add_parser("preparar")
    prep.add_argument("pasta", type=Path)
    prep.add_argument("--entrada", type=Path)
    sub.add_parser("fechar").add_argument("pasta", type=Path)
    sub.add_parser("prova").add_argument("pasta", type=Path)
    prova = sub.add_parser("medir")
    prova.add_argument("gabarito", type=Path)
    prova.add_argument("previsoes", type=Path)
    args = parser.parse_args()
    if args.acao == "preparar":
        preparar(args.pasta, args.entrada)
    elif args.acao == "prova":
        preparar_prova(args.pasta)
    elif args.acao == "fechar":
        fechar(args.pasta)
    else:
        print(json.dumps(medir(ler(args.gabarito), ler(args.previsoes)), indent=2))


if __name__ == "__main__":
    main()
