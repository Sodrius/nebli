"""Monta plan.json a partir de spec.py e faz dry-run somente leitura (identidades, clozes/rótulos, mídia, modelos, ordem, créditos)."""
import hashlib, json, re, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1]))
import spec
from nebli import ordem
from nebli.decks import Anki
from nebli.rotulos import arvore

A = Anki()
M_TEXT = "NEBLI AnKing independente - v3"
NOVO = int(getattr(spec, "PIPELINE_VERSAO", 1)) >= 22
# Clones v2: iguais aos v1 já curados, com NEBLI_Comentario ao fim (os v1 não têm o campo; criar clone evita mudar esquema de tipo existente).
CLONES = {"NEBLI Anatomy independente - v2": "NEBLI Anatomy independente - v1",
          "NEBLI Image Occlusion Enhanced+ independente - v2": "NEBLI Image Occlusion Enhanced+ independente - v1",
          "NEBLI AnatoKing independente - v2": "NEBLI UC08 AnatoKing V2 v1"}
M_DOPE, M_IOE, M_AK = CLONES
MODEL = {"text": M_TEXT, "autoral": M_TEXT, "dope": M_DOPE, "bluelink": M_IOE, "anatoking": M_AK, "slideio": M_IOE}
DOPE_EXTRA = ["Origin", "Insertion", "Attachments", "Innervation", "Actions"]
COR = {3: "verde", 4: "azul", 5: "rosa"}
LESSON_TAG = f"NEBLI::{spec.LESSON}"
UC = re.search(r"(?:^|-)uc\d+(?:-|$)", spec.LESSON, re.I)
if not UC:
    raise ValueError(f"LESSON sem identificador de UC: {spec.LESSON}")
UC = UC.group(0).strip("-").lower()
IDENTITY = f"{UC}-{spec.SHORT}"
ORIGIN = {"Anatomy": "Dope", "Image Occlusion Enhanced+": "BlueLink", "AnatoKingOverhaul V2": "AnatoKing"}
CLOZE = re.compile(r"\{\{c(\d+)::((?:(?!\}\}).)*?)(?:::((?:(?!\}\}).)*?))?\}\}", re.S)
KHAN = re.compile(r"(<br>\s*)*<div>\s*<a[^>]*khanacademy[^>]*>.*?</a>\s*(<br>)?\s*</div>|(<br>\s*)*<a[^>]*(khanacademy|youtu)[^>]*>.*?</a>", re.I | re.S)
WHITE = re.compile(r'\s*style="color: rgb\(255 255 255[^"]*"')
CREDIT = re.compile(r"(?:\s*<br\s*/?>\s*)*(?:<(?:em|span|i|div)[^>]*>\s*)*(?:Photo\s*cr(?:<[^>]*>)*edit|Image\s*cr(?:<[^>]*>)*edit|Image licensed|Image\(s\) licensed|Image\(s\) provided)[\s\S]*?(?=<img|\Z)", re.I)


def h(x): return hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]
def clozes(t): return sorted({int(n) for n in re.findall(r"\{\{c(\d+)::", t)})
def uncloze(t, nums): return CLOZE.sub(lambda m: m.group(2) if int(m.group(1)) in nums else m.group(0), t)


CREDIT2 = re.compile(r"(?:\s*<br\s*/?>\s*)*<(em|i|span)\b[^>]*>(?:(?!</\1>)[\s\S])*?(?:Wikimedia Commons|Public domain|CC BY)(?:(?!</\1>)[\s\S])*?</\1>", re.I)


def strip_credit(extra):
    removed = [re.sub(r"<[^>]+>", "", m.group(0)).strip() for m in CREDIT.finditer(extra)] + [re.sub(r"<[^>]+>", "", m.group(0)).strip() for m in CREDIT2.finditer(CREDIT.sub("", extra))]
    extra = CREDIT2.sub("", CREDIT.sub("", extra))
    return re.sub(r"(?:\s*<br\s*/?>\s*)+$", "", CREDIT.sub("", extra)).strip(), removed


def fields_of(model):
    return A("modelFieldNames", modelName=CLONES.get(model, model)) + (["NEBLI_Comentario"] if model in CLONES else [])


def build():
    issues, entries = [], []
    info = {n["noteId"]: n for n in A("notesInfo", notes=[c["src"] for c in spec.CARDS if c.get("src")]) if n}
    if any(c.get("origin") == "Dope" or c["kind"] == "dope" for c in spec.CARDS) and not all(c.get("sem_alternativa") for c in spec.CARDS if c.get("origin") == "Dope" or c["kind"] == "dope"): issues.append("Dope sem justificativa")
    from nebli import slide_io
    made = slide_io.build(HERE, "fontes/slides.pdf", f"nebli-{IDENTITY}", [c for c in spec.CARDS if c["kind"] == "slideio"])
    for m in made.values(): spec.MEDIA.update(m["media"])
    _fx = getattr(spec, "FAIXAS", [])  # F-20261021-CLAUDE-05: ordem falada (faixas de lâminas na ordem da transcrição), se declarada
    _ch = lambda c: (next((i for i, f in enumerate(_fx) if f[0] <= ordem.slide(c["evid"]) <= f[1]), len(_fx)), ordem.slide(c["evid"]))
    cards_in_order = sorted(spec.CARDS, key=_ch)  # ordem estrita dos slides (ou da fala; sort estável)
    shared = {}
    for order, c in enumerate(cards_in_order, 1):
        if c["kind"] == "compartilhado":
            _ni = A("notesInfo", notes=[c["nid"]])[0]
            if not _ni: issues.append(f"compartilhado ausente {c['nid']}")
            _src = next((t.split("nid-")[1] for t in (_ni or {}).get("tags", []) if "::source::nid-" in t), "")
            shared[str(c["nid"])] = {"source_nid": _src, "motivo": c["motivo"], "cor": c["cor"], "order": order, "ordem_tag": ordem.tag(spec.SHORT, order), "bloco": c["bloco"],
                                    "alvo": c["alvo"], "evid": c["evid"], "n_cards": len((_ni or {}).get("cards", [])),
                                    # F-20261016-CLAUDE-08: autoral antigo da própria aula mantido por sh() conta no teto de autoral (gate)
                                    "deck_proprio": any(re.sub(r" \(\d+\|\d+\|\d+\)", "", x["deckName"]) == spec.DECK
                                                        for x in A("cardsInfo", cards=(_ni or {}).get("cards", [])))}
            if c.get("itens"):  # v20: itens da lista que o associado faz lembrar
                shared[str(c["nid"])]["itens"] = list(c["itens"])
            if c.get("origin"):  # F-20261110-CLAUDE-03: suspenso puxado para Davi reavaliar declara a origem
                shared[str(c["nid"])]["origin"] = c["origin"]
            if UC == "uc07":
                from nebli.uc07_prioridades import bandeira
                source = _ni or {}
                fields_live = {k: v["value"] for k, v in source.get("fields", {}).items()}
                fields_live.update(getattr(spec, "SHARED_FIELDS", {}).get(str(c["nid"]), {}))
                origin_live = c.get("origin") or next((t.split("::origem::", 1)[1] for t in source.get("tags", []) if "::origem::" in t), "Kenhub" if "Kenhub" in source.get("modelName", "") else "Autoral")
                shared[str(c["nid"])].update(model=source.get("modelName", ""), fields=fields_live, origin=origin_live,
                                             cor=COR[bandeira(source.get("modelName", ""), fields_live, origin_live)])
            continue
        kind = c["kind"]
        model = info[c["src"]]["modelName"] if kind == "kenhub" and info.get(c["src"]) else MODEL.get(kind)
        tf = fields_of(model); fields = {f: "" for f in tf}
        if "NEBLI_Comentario" not in tf: issues.append(f"{model} sem NEBLI_Comentario")
        tags = [LESSON_TAG, "NEBLI::escopo::aula", f"NEBLI::objetivo::{c['bloco']}", ordem.tag(spec.SHORT, order), f"NEBLI::run::{spec.RUN_ID}"]
        src = c.get("src"); base = None; removed = []
        if src:
            n = info.get(src)
            if not n: issues.append(f"fonte ausente {src}"); continue
            base = {k: v["value"] for k, v in n["fields"].items()}
            origin = c.get("origin") or ORIGIN.get(n["modelName"], "AnKing")
            if kind == "kenhub":  # F-20261022-CLAUDE-10: cópia fiel; nome oficial da aula regera o rótulo da figura
                for k in tf:
                    if k in base and k != "NEBLI_Comentario": fields[k] = base[k]
                if "ID (hidden)" in fields: fields["ID (hidden)"] = (fields["ID (hidden)"] or f"kh-{src}") + f"-{IDENTITY}"
                if c.get("nome"):
                    from nebli.kenhub.renomear import renomear
                    novos, midia = renomear(base, c["nome"], HERE / "img", Path(A("getMediaDirPath")))
                    fields.update(novos)
                    spec.MEDIA.update({k: str(v.relative_to(HERE)) for k, v in midia.items()})
                cards = [{"n": 1, "ord": 0, "flag": c["flags"][1]}]
            elif kind == "text" and NOVO and n["fields"].get("Text"):  # v22 (Davi, 04/12): "o card King realmente entre como é"
                for k in tf:
                    if k in base and k != "NEBLI_Comentario": fields[k] = base[k]
                if base.get("Header", "").strip() and "Header" not in tf:
                    fields["Text"] = base["Header"] + "<br><br>" + fields["Text"]
                mexidas = [k for k in ("text", "extra", "extra_add", "fields_override", "uncloze") if c.get(k)] + (["REESCREVER"] if getattr(spec, "REESCREVER", {}).get(c["key"]) else [])
                if mexidas: issues.append(f"{c['key']}: cópia de acervo entra como é; retirar {mexidas}")
            elif kind == "text" and NOVO:  # nota de dois lados (Front/Back): só separa a resposta na lacuna e a explicação no verso
                palavras = lambda h: set(re.findall(r"\w+", re.sub(r"\{\{c\d+::|\}\}", " ", re.sub(r"<[^>]+>", " ", h))))
                novo, fonte = c.get("text", "") + " " + c.get("extra", ""), " ".join(base.values())
                if not c.get("text"): issues.append(f"{c['key']}: nota de dois lados precisa de text/extra feitos só com o texto dela")
                elif palavras(novo) - palavras(fonte): issues.append(f"{c['key']}: palavra que não está na nota de origem {sorted(palavras(novo) - palavras(fonte))[:5]}")
                sumiu = set(re.findall(r'<img[^>]*src="([^"]+)"', base.get("Front", "") + base.get("Back", ""))) - set(re.findall(r'<img[^>]*src="([^"]+)"', novo))
                if sumiu: issues.append(f"{c['key']}: figura da origem perdida {sorted(sumiu)[:3]}")
            elif kind == "text":
                fields["Text"] = base["Text"]
                if base.get("Header", "").strip() and "Header" not in tf:  # 16/10: AnatoKing põe pergunta e imagem no Header; o modelo NEBLI não tem o campo
                    fields["Text"] = base["Header"] + "<br><br>" + fields["Text"]
                fields["Extra"], removed = strip_credit(WHITE.sub("", KHAN.sub("", base.get("Extra", ""))))
                for _f in getattr(spec, "STRIP_IMG", {}).get(c["key"], []):  # F-20261022-CLAUDE-01: imagem do Extra que não bate com o card
                    fields["Extra"] = re.sub(r'<img[^>]*src="%s"[^>]*>' % re.escape(_f), "", fields["Extra"])
                if c.get("uncloze"): fields["Text"] = uncloze(fields["Text"], set(c["uncloze"]))
                if c.get("manter"):  # nota original do acervo: só os clozes do plano ficam (F-20261003-CLAUDE-13)
                    fields["Text"] = uncloze(fields["Text"], set(clozes(fields["Text"])) - set(c["flags"]))
                for _de, _para in getattr(spec, "REESCREVER", {}).get(c["key"], []):  # correção de forma na cópia (motivo em REESCRITA_MOTIVOS, antes/depois no RELATORIO-ANKING)
                    for _k in list(fields):
                        fields[_k] = fields[_k].replace(_de, _para)
            else:
                for k in tf:
                    if k in base and k != "ankihub_id": fields[k] = base[k]
            tags = n["tags"] + tags + [f"NEBLI::source::nid-{src}"]
            if A("findNotes", query=f'"tag:NEBLI::source::nid-{src}"'): issues.append(f"cópia NEBLI viva já existe para {src}")
        elif kind == "slideio":
            origin = "Slide"; fields.update(made[c["key"]]["fields"]); tags.append(f"NEBLI::slideio::{IDENTITY}-{c['key']}")
            cards = [{"n": 1, "ord": 0, "flag": c["flags"][1]}]
        else:
            origin = "Autoral"; tags.append(f"NEBLI::author::{IDENTITY}-{c['key']}")
            if A("findNotes", query=f'"tag:NEBLI::author::{IDENTITY}-{c["key"]}"'): issues.append(f"autoral já existe {c['key']}")
            if len(c.get("espelhos", [])) < 2: issues.append(f"{c['key']}: menos de 2 espelhos")
        tags.append(f"NEBLI::origem::{origin.replace(' ', '-')}")
        if "text" in c: fields["Text"] = c["text"]
        if "extra" in c: fields["Extra"] = c["extra"]
        if c.get("extra_add"): fields["Extra"] = (fields["Extra"] + "<br><br>" if fields["Extra"] else "") + c["extra_add"]  # figura de livro/AnKing (F-15)
        for k, v in c.get("fields_override", {}).items(): fields[k] = v
        if kind == "kenhub":
            pass
        elif kind in ("text", "autoral", "anatoking"):
            want, got = sorted(c["flags"]), clozes(fields["Text"])
            if got != want: issues.append(f"{c['key']}: clozes {got} != plano {want}")
            cards = [{"n": k, "ord": k - 1, "flag": v} for k, v in sorted(c["flags"].items())]
            if kind == "anatoking" and not re.sub(r"<[^>]+>|&nbsp;|\s", "", fields["Header"]): fields["Header"] = "ID structure"
        elif kind == "dope":
            for i in range(1, 21):
                if i not in c["labels"]: fields[f"{i}a"] = ""
                elif not fields[f"{i}a"].strip(): issues.append(f"{c['key']}: rótulo {i}a vazio")
            for k in DOPE_EXTRA: fields[k] = ""
            if c.get("clinical_new"): fields["Clinical"] = c["clinical_new"]
            cards = [{"n": k, "ord": k - 1, "flag": v} for k, v in sorted(c["labels"].items())]
        elif kind == "bluelink":
            fields["ID (hidden)"] = f"nebli-{IDENTITY}-" + re.sub(r"<[^>]+>", "", base["ID (hidden)"])
            fields["Remarks"] = c.get("remarks", "")
            if fields.get("Sources"): removed = [re.sub(r"<[^>]+>", " ", fields["Sources"]).strip()[:120]]; fields["Sources"] = ""  # crédito fora do card; origem fica no plano
            cards = [{"n": 1, "ord": 0, "flag": c["flags"][1]}]
        allf = " ".join(fields.values())
        if not (NOVO and src) and re.search(r"photo credit|image credit|licensed by|wikimedia commons|public domain|CC BY", allf, re.I): issues.append(f"{c['key']}: crédito visível restante")
        for im in re.findall(r'src="([^"]+)"', allf):
            if im in spec.MEDIA: continue
            if not A("retrieveMediaFile", filename=im): issues.append(f"{c['key']}: mídia ausente {im}")
        if not str(c["evid"]).startswith("Slide "): issues.append(f"{c['key']}: evid sem slide")
        for x in cards:
            if UC == "uc07":
                from nebli.uc07_prioridades import bandeira
                x["flag"] = bandeira(model, fields, origin)
            x["cor"] = COR[x["flag"]]
        tags += [f"NEBLI::cor::{spec.LESSON}::{x}" for x in sorted({x["cor"] for x in cards})]
        if all(x["flag"] == 5 for x in cards): tags.append("NEBLI::lateral")
        e = {k: v for k, v in c.items() if k not in ("text", "extra", "clinical_new", "remarks", "fields_override", "lines", "rects", "mask_rects", "search")}
        if kind == "slideio": e.update(rotulo=made[c["key"]]["rotulo"], parcial=made[c["key"]]["parcial"])
        e.update(order=order, origin=origin, model=model, tags=sorted(set(tags)), fields=fields, fields_hash=h(fields), cards=cards,
                 source_fields_hash=h(base) if base else None, credito_removido=removed,
                 hy=next((t.split("::")[-1][:1] for t in (info[src]["tags"] if src else []) if "Low/HighYield" in t), None))
        entries.append(e)
    for f in spec.MEDIA.values():
        if not (HERE / f).exists(): issues.append(f"mídia local ausente {f}")
    keys = [c["key"] for c in spec.CARDS if c["kind"] != "compartilhado"]
    issues = [i for i in issues if "já existe" not in i and "já usado" not in i] if "--delta" in sys.argv else issues
    if len(set(keys)) != len(keys): issues.append("chave repetida")
    if "--delta" not in sys.argv and A("findNotes", query=f'"tag:NEBLI::ordem::{spec.SHORT}-*"'): issues.append(f"prefixo de ordem '{spec.SHORT}' já usado")
    # HY do recorte precisa de pelo menos um card verde (MEMORY, Q048)
    for e in entries:
        if getattr(spec, "PIPELINE", "") != "anking-primeiro" and e["hy"] in ("1", "2") and e["origin"] == "AnKing" and not e.get("hy_repete") and not e.get("clinica_lateral") and not any(x["flag"] == 3 for x in e["cards"]): issues.append(f"{e['key']}: HY {e['hy']} sem verde")
    tot = lambda f: sum(1 for e in entries for x in e["cards"] if f(e, x))
    origens = sorted({e["origin"] for e in entries})
    scope_file = next((HERE / name for name in ("fontes.json", "fontes-decl.json") if (HERE / name).exists()), None)
    source_scope = json.loads(scope_file.read_text()).get("escopo", "cards") if scope_file else "cards"
    if int(getattr(spec, "PIPELINE_VERSAO", 1)) >= 20 and "--delta" not in sys.argv:  # 16/11: montar só com etapas 1–3 verdes
        from nebli import gates_v20
        gates_v20.exigir(HERE, 4, {"entries": []}, acao="build")
    if spec.DECK.startswith("NEBLI::") and not arvore(spec.DECK).startswith("NEBLI::Primeiro ano::"):
        raise SystemExit(f"DECK fora da árvore ano/semestre: {spec.DECK!r}; acrescentar a UC em nebli/rotulos.py SEMESTRE")
    plan = {"pipeline": getattr(spec, "PIPELINE", ""), "pipeline_versao": getattr(spec, "PIPELINE_VERSAO", 1), "modo": getattr(spec, "MODO", "aula"), "escopo": getattr(spec, "ESCOPO", None), "autoral_excecao": getattr(spec, "AUTORAL_EXCECAO", ""), "secoes_da_aula": list(getattr(spec, "SECOES_DA_AULA", [])), "secoes_motivo": getattr(spec, "SECOES_MOTIVO", ""), "run_id": spec.RUN_ID, "short": spec.SHORT, "lesson_id": spec.LESSON, "deck": arvore(spec.DECK), "criterios": spec.CRITERIOS,
            "E1": "solicitada junto ao deck" if source_scope == "e1+cards" else "não solicitada nesta corrida", "entries": entries, "compartilhados": shared,
            "excluidos": [{"nid": n, "motivo": m} for n, m in spec.EXCLUIDOS], "fora_do_recorte": spec.FORA_DO_RECORTE, "media": spec.MEDIA,
            "clones": CLONES, "busca_externos": "busca/ext.txt",
            "totais": {"notas": len(entries), "cards": tot(lambda e, x: True), "verdes": tot(lambda e, x: x["flag"] == 3),
                       "azuis": tot(lambda e, x: x["flag"] == 4), "rosas": tot(lambda e, x: x["flag"] == 5),
                       "origens_notas": {o: sum(e["origin"] == o for e in entries) for o in origens},
                       "origens_cards": {o: sum(len(e["cards"]) for e in entries if e["origin"] == o) for o in origens},
                       "compartilhados_associados": len(shared), "creditos_removidos": sum(bool(e["credito_removido"]) for e in entries)}}
    plan["selection_hash"] = h([(e["key"], e["fields_hash"], e["cards"]) for e in entries])
    if plan['pipeline_versao'] >= 18:
        from nebli.relatorio_anking import generate
        originals = {int(v['source_nid']) for v in shared.values() if str(v.get('source_nid', '')).isdigit()}
        source_info = {**info, **{n['noteId']: n for n in A('notesInfo', notes=sorted(originals)) if n}}
        linked = A('notesInfo', notes=[int(n) for n in shared]) if shared else []
        plan['anking_compartilhados'] = []
        for note in linked:
            src = shared[str(note['noteId'])].get('source_nid')
            if not src or int(src) not in source_info:
                continue
            original = source_info[int(src)]
            if 'AnKing' not in original.get('modelName', ''):
                continue
            fields = {k: v['value'] for k, v in note['fields'].items()}
            fields.update(getattr(spec, 'SHARED_FIELDS', {}).get(str(note['noteId']), {}))
            plan['anking_compartilhados'].append(dict(key=f"sh-{note['noteId']}", src=int(src), origin='AnKing', fields=fields))
        generate(HERE, plan, source_info, getattr(spec, 'REESCRITA_MOTIVOS', {}))
    return plan, issues


if __name__ == "__main__":
    plan, issues = build()
    if (HERE / "plan.json").exists():  # preserva busca das oclusões gravada por nebli.io_busca fora do spec (F-15)
        prev = {e["key"]: e for e in json.loads((HERE / "plan.json").read_text())["entries"]}
        for e in plan["entries"]:
            for k in ("busca", "busca_decisao", "duplicacao_ok"):
                if prev.get(e["key"], {}).get(k) and not e.get(k): e[k] = prev[e["key"]][k]
    (HERE / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1))
    print(json.dumps(plan["totais"], ensure_ascii=False), plan["selection_hash"])
    print("ISSUES:", issues or "nenhuma")
    if issues and not ("--delta" in sys.argv and all("já usado" in i or "já existe" in i for i in issues)):
        sys.exit(1)  # nunca aplicar plano com pendência (02/10: update interrompido no meio por cloze divergente)
    print("HY×cor:", [(e["key"], e["hy"], [x["cor"] for x in e["cards"]]) for e in plan["entries"] if e["hy"]])
