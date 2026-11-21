"""Consulta as rodadas de comentários do NEBLI sem acessar o Anki."""
import argparse
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ler_json(path, padrao):
    if not path.exists():
        return padrao
    return json.loads(path.read_text(encoding="utf-8"))


def normalizar(valor):
    return "".join(c for c in unicodedata.normalize("NFD", str(valor).casefold())
                   if not unicodedata.combining(c))


def campos_readback(pasta):
    return {
        str(nota["noteId"]): {nome: dado["value"] for nome, dado in nota["fields"].items()}
        for nota in ler_json(pasta / "readback.json", [])
        if isinstance(nota, dict) and "noteId" in nota and "fields" in nota
    }


def consultar(termos, raiz=ROOT):
    trabalho = raiz / "arquivos-trabalho"
    buscas = [normalizar(termo) for termo in termos]
    arquivos = sorted(
        arquivo
        for pasta in trabalho.glob("comentarios-*") if pasta.is_dir()
        for arquivo in pasta.rglob("RODADA.json")
    )
    for arquivo in arquivos:
        rodada = ler_json(arquivo, {})
        readback = None
        for item in rodada.get("itens", []):
            memoria = item.get("memoria") or {}
            chave = normalizar(json.dumps({
                k: v for k, v in item.items()
                if k not in {"antes_campos", "revisao_feedback", "feedback_original"}
            }, ensure_ascii=False))
            if not all(termo == str(item["nid"]) if termo.isdecimal() else termo in chave
                       for termo in buscas):
                continue
            if readback is None:
                readback = campos_readback(arquivo.parent)
            nid = item["nid"]
            antes = item.get("antes_campos")
            depois = memoria.get("depois_campos", readback.get(str(nid)))
            alteracoes = None
            if isinstance(antes, dict) and isinstance(depois, dict):
                alteracoes = {
                    campo: {"antes": antes.get(campo), "depois": depois.get(campo)}
                    for campo in sorted(antes.keys() | depois.keys())
                    if antes.get(campo) != depois.get(campo)
                }
            yield {
                "rodada": str(arquivo.relative_to(raiz)),
                "aberta_em": rodada.get("aberta_em"),
                "nid": nid,
                "aula": item.get("aula"),
                "marcacoes": item.get("tipos"),
                "fala": item.get("fala"),
                "comentario_original_html": item.get("feedback_original"),
                "causa": item.get("causa"),
                "como_melhorou": memoria.get("como_melhorou"),
                "estado": memoria.get("estado"),
                "corrigido_na_rodada": item.get("corrigido"),
                "validacao_davi": memoria.get("validacao_davi"),
                "evidencia": memoria.get("evidencia") or item.get("comandos_evidencias"),
                "frentes_cobertura": memoria.get("frentes_cobertura"),
                "modelo": item.get("modelo"),
                "prevencao": item.get("prevencao"),
                "alteracoes": alteracoes,
                "fonte_depois": ("memoria.depois_campos" if "depois_campos" in memoria
                                 else "readback.json" if depois is not None else None),
            }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("termos", nargs="+", help="NID, aula, palavra ou frase. Combina os termos.")
    parser.add_argument("--limite", type=int, default=12, help="Quantidade de casos mais recentes.")
    args = parser.parse_args()
    if args.limite < 1:
        parser.error("--limite precisa ser positivo")
    casos = list(consultar(args.termos))
    print(json.dumps({"encontrados": len(casos), "casos": casos[-args.limite:]},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
