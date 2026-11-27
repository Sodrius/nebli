"""Cura em lote fallbacks textuais usando Ollama, sempre ancorado na fonte local.

O modelo só propõe. Este script exige uma saída para cada alvo, nome oficial no
cloze, uma relação atômica e uma referência literal a trechos locais no Extra.
Não acessa o Anki.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import urllib.request
from pathlib import Path

from nebli.kenhub.fallbacks_locais import validar, normalizar


def source_text(payload: dict, limit: int = 5000) -> str:
    rows=[]
    for t in payload.get("texto", []):
        value=t.get("pt") or t.get("en") or ""
        if value.strip(): rows.append(f"[{t.get('chave','texto')}] {value.strip()}")
    return "\n".join(rows)[:limit]


def run_model(model: str, unit: dict, targets: list[dict], evidence: str) -> list[dict]:
    requested=[{"slug":x["slug"],"official_answer":x.get("nome_pt") or x.get("nome_en")} for x in targets]
    prompt=f"""/no_think
You make high-quality atomic Anki cloze cards from an official medical lesson.
Return JSON only: {{"cards":[{{"slug":"...","clue":"...","extra":"source key"}}]}}.
Rules: one card for EVERY requested target; write a concise Brazilian Portuguese clue WITHOUT repeating, translating or paraphrasing the target name;
the clue must test a specific
definition, mechanism, location, function, cause or consequence supported by SOURCE; never enumerate; never mention
Kenhub; never ask a question; never write "o que é" or "quais são"; start the clue with a relational verb whenever possible;
never invent beyond SOURCE; max 30 words in clue. Extra must be one exact SOURCE key such as txt:2 or obj:4.
LESSON: {unit['title']}
TARGETS: {json.dumps(requested,ensure_ascii=False)}
SOURCE:\n{evidence}"""
    body=json.dumps({"model":model,"prompt":prompt,"stream":False,"format":"json","think":False,
                     "options":{"temperature":0.15,"num_predict":min(1200,160+140*len(targets))}}).encode()
    req=urllib.request.Request("http://127.0.0.1:11434/api/generate",data=body,
                               headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=600) as response:
        envelope=json.loads(response.read())
    obj=json.loads(envelope["response"])
    return obj.get("cards",[]) if isinstance(obj,dict) else []


def main() -> None:
    ap=argparse.ArgumentParser();ap.add_argument("catalog",type=Path);ap.add_argument("--model",default="qwen3:4b")
    args=ap.parse_args(); catalog=json.loads(args.catalog.read_text())
    report_path=args.catalog.with_suffix(".fallbacks.json"); report=json.loads(report_path.read_text())
    pending={(r["unit"],r["slug"]) for r in report["resultados"] if r["status"]=="pendente"}
    generated=0; rejected=[]
    for unit in catalog["units"]:
        payload=json.loads((Path(unit["source_dir"])/"itens.json").read_text())
        allowed_keys={str(x.get("chave")) for x in payload.get("texto",[]) if x.get("chave")}
        targets=[x for x in payload["itens"] if (unit["slug"],x["slug"]) in pending]
        if not targets: continue
        cards=[]
        for start in range(0,len(targets),5):
            cards.extend(run_model(args.model,unit,targets[start:start+5],source_text(payload)))
        by_slug={x.get("slug"):x for x in cards if isinstance(x,dict)}
        current={x["structure"]:x for x in unit.get("written_cards",[])}
        for item in targets:
            slug=item["slug"]; answer=item.get("nome_pt") or item.get("nome_en")
            obj=by_slug.get(slug,{})
            clue=re.sub(r"\{\{c\d+::.*?\}\}","",obj.get("clue") or obj.get("text","")).strip(" —:-")
            text=f"{{{{c1::{answer}}}}} — {clue}"
            errors=validar(text,answer)
            raw_extra=obj.get("extra","")
            matches=[key for key in allowed_keys if key in raw_extra]
            key=max(matches,key=len) if matches else ""
            extra=f"[{key}]" if key else ""
            if key not in allowed_keys: errors.append("extra sem chave de fonte local válida")
            if errors:
                rejected.append({"unit":unit["slug"],"slug":slug,"errors":errors,"candidate":obj})
                continue
            current[slug]={"structure":slug,"text":text,"extra":extra}
            generated+=1
            for row in report["resultados"]:
                if row["unit"]==unit["slug"] and row["slug"]==slug:
                    row.update(status="resolvido",metodo=f"ollama_curado:{args.model}",fonte=extra,erro="")
        unit["written_cards"]=list(current.values())
        print(json.dumps({"unit":unit["slug"],"targets":len(targets),"accepted":sum(s in current for s in [x['slug'] for x in targets])},ensure_ascii=False),flush=True)
        args.catalog.write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+"\n")
        report["resolvidos"]=sum(x["status"]=="resolvido" for x in report["resultados"])
        report["pendentes"]=sum(x["status"]=="pendente" for x in report["resultados"])
        report["rejeitados_ollama"]=rejected
        report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"generated":generated,"pending":report["pendentes"],"rejected":len(rejected)},ensure_ascii=False))


if __name__=="__main__": main()
