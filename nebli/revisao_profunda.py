"""Revisão profunda de deck já entregue (Davi, 20/11, F-20261120-CLAUDE-03): cruzar todo o material, achar o raso e consertar.

    python3 -m nebli.revisao_profunda abrir <corrida>      # base: plano instalado, plano do spec, deck vivo, manifesto de fontes
    python3 -m nebli.revisao_profunda mesclar <corrida>    # depois de editar o spec e rodar `build.py --delta`: preserva o que só mudou no vivo
    python3 -m nebli.revisao_profunda verificar <corrida>  # trava funcional: o que falta para a revisão estar fechada
    python3 -m nebli.revisao_profunda painel UC02          # onde cada deck da UC está

Rota inteira em flashcards/projeto/REVISAO-PROFUNDA-DECKS.md. Artefatos em <corrida>/revisao-profunda/.

Por que a mescla existe: build.py refaz o plano a partir do spec, e rpe_instalar sobrescreve no Anki todo campo que difere do
plano quando o card não tem revisão (os decks antigos estão suspensos, sem revisão). Correção feita direto no vivo (rodada de
comentários, formatação final) não está no spec e voltaria. A mescla é de três vias, campo a campo:
spec-antes (build do spec intocado) × spec-depois (build com as edições da revisão) × vivo (Anki no abrir).
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APRENDIZADO = ROOT / "flashcards/projeto/APRENDIZADO-REVISOR.md"
PASTA = "revisao-profunda"
ESTADOS_REL = {"recuperavel", "parcial", "so_verso", "ausente"}
ESTADOS_PROVA = {"reconstruivel", "parcial", "nao"}
DECISOES = {"aceito", "ajustado", "rejeitado", "adiado"}
DIM_TEXTO = ("lacuna", "negrito_sublinhado", "verso")


def ler(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def gravar(p, d):
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest() if Path(p).exists() else ""


def h16(x):
    return hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def rehash(plan):
    """Mesma conta do molde/build.py (conferida contra planos instalados)."""
    for e in plan["entries"]:
        e["fields_hash"] = h16(e["fields"])
    plan["selection_hash"] = h16([(e["key"], e["fields_hash"], e["cards"]) for e in plan["entries"]])
    return plan


# ─────────────────────────── manifesto de fontes ───────────────────────────

def _faixa(txt):
    out = []
    for parte in str(txt or "").split(","):
        parte = parte.strip()
        if not parte:
            continue
        a, _, b = parte.partition("-")
        try:
            out += list(range(int(a), int(b or a) + 1))
        except ValueError:
            continue
    return out


def texto_na_cache(original):
    """Texto já extraído do mesmo livro em .cache/fontes/<UC>/<hash>-<nome>.txt (qualquer UC), se existir."""
    nome = Path(str(original)).stem
    if not nome:
        return None
    for t in sorted((ROOT / ".cache" / "fontes").glob(f"*/*-{nome}.txt")):
        return str(t.relative_to(ROOT))
    return None


def manifesto(fontes, lista):
    """Toda unidade que o auditor tem de ler e decidir: página de arquivo lido (trecho declarado ou inteiro),
    questão de prova/exercício da lista, arquivo descartado (conferir o descarte) e achado da busca na UC."""
    trechos = lista.get("trechos") or {}
    unidades, descartes = [], []
    for a in fontes.get("arquivos", []):
        if a.get("estado") == "descartado":
            d = {"arquivo": a["id"], "categoria": a.get("categoria"), "local": a.get("texto") or a.get("local"),
                 "motivo_original": a.get("motivo", "")}
            cache = texto_na_cache(a.get("original") or a.get("local") or "")
            if cache:  # 20/11: o Marzzoco foi descartado sem leitura em 3 decks seguidos, com o texto pronto na cache
                d["texto_na_cache"] = cache
            descartes.append(d)
            continue
        if a.get("estado") != "lido":
            continue
        # arquivo da pasta da aula entra inteiro (achar a página que o planejamento pulou); material da UC, só o trecho da aula
        inteiro = a.get("categoria") == "aula" or a["id"] not in trechos
        pags = list(range(1, int(a.get("paginas") or 1) + 1)) if inteiro else _faixa(trechos.get(a["id"]))
        for p in pags:
            unidades.append({"id": f"{a['id']} p.{p}", "arquivo": a["id"], "categoria": a.get("categoria"),
                             "texto": a.get("texto"), "pagina": p})
    run_dir = Path(fontes["_run"]) if fontes.get("_run") else None
    def _txt(rel):
        try:
            return (run_dir / rel).read_text(errors="ignore") if run_dir and rel else None
        except OSError:
            return None
    slides_txt = _txt("fontes/slides.txt")
    ja_lido = slides_txt is not None and any(a.get("estado") == "lido" and _txt(a.get("texto")) == slides_txt
                                             for a in fontes.get("arquivos", []))
    if fontes.get("slides") and not ja_lido:  # 20/11: slide igual a um arquivo lido da aula não entra duas vezes
        n = len(re.findall(r"^===== página \d+ =====", Path(fontes["_run"], "fontes/slides.txt").read_text(errors="ignore"), re.M)) \
            if fontes.get("_run") and Path(fontes["_run"], "fontes/slides.txt").exists() else 0
        for p in range(1, n + 1):
            unidades.append({"id": f"slides p.{p}", "arquivo": "slides", "categoria": "lamina", "texto": "fontes/slides.txt", "pagina": p})
    provas = [{"id": i["id"], "fonte": i["fonte"], "ref": i.get("ref"), "arquivo": i.get("arquivo"), "saber": i.get("saber")}
              for i in lista.get("itens", []) if i.get("fonte") in ("prova", "exercicio")]
    achados = [{"arquivo": x.get("arquivo"), "pagina": x.get("pagina"), "termos": x.get("termos")}
               for x in (fontes.get("busca_uc") or {}).get("achados", [])]
    return {"unidades": unidades, "provas": provas, "descartes": descartes, "achados_busca_uc": achados}


# ─────────────────────────── abrir ───────────────────────────

def _anki():
    from nebli.anki_apply import call
    return call


def vivo(run, call):
    plan, rec = ler(run / "plan.json"), ler(run / "receipt.json")
    nids = {n["key"]: n["nid"] for n in rec["notes"]}
    info = {n["noteId"]: n for n in call("notesInfo", notes=list(nids.values())) if n}
    cards = {}
    cids = [c for n in info.values() for c in n.get("cards", [])]
    for c in (call("cardsInfo", cards=cids) if cids else []):
        cards[c["cardId"]] = {"ord": c["ord"], "flags": c["flags"], "queue": c["queue"], "reps": c["reps"]}
    notas = {}
    for k, nid in nids.items():
        n = info.get(nid)
        if not n:
            notas[k] = {"nid": nid, "apagada": True}
            continue
        notas[k] = {"nid": nid, "modelo": n["modelName"], "tags": n["tags"],
                    "fields": {f: v["value"] for f, v in n["fields"].items()},
                    "cards": [dict(cards.get(c, {}), cid=c) for c in n["cards"]]}
    assoc = []
    tag = f"NEBLI::{plan['lesson_id']}"
    for n in call("notesInfo", notes=[x for x in call("findNotes", query=f'"tag:{tag}"') if x not in set(nids.values())]):
        if n:
            assoc.append({"nid": n["noteId"], "modelo": n["modelName"],
                          "fields": {f: v["value"] for f, v in n["fields"].items() if f in ("Text", "Extra", "Front", "Back", "Header", "Back Extra")}})
    return {"lesson": plan["lesson_id"], "deck": plan["deck"], "notas": notas, "associadas": assoc}


def build_spec(run):
    """Roda build.py da corrida e devolve o plano gerado, sem deixar plan.json alterado."""
    guardado = (run / "plan.json").read_bytes()
    try:
        r = subprocess.run([sys.executable, "build.py", "--delta"], cwd=run, capture_output=True, text=True)  # deck já instalado
        if r.returncode != 0:
            raise SystemExit(f"build.py falhou:\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
        return ler(run / "plan.json")
    finally:
        (run / "plan.json").write_bytes(guardado)


def abrir(run, call=None, construir=True):
    run = Path(run)
    rp = run / PASTA
    from nebli import gates_v20
    lab, ok = gates_v20.g1_leitura(run)
    if not ok:
        raise SystemExit("leia inteiros nesta conversa MEMORY, MODELOS-AUTORAL, GUIA-4 e pipeline e rode "
                         f"`python3 -m nebli.leitura registrar {run}` antes de abrir (o build recusa sem isso):\n  {lab[:300]}")
    if (rp / "estado.json").exists():
        raise SystemExit(f"{rp} já aberta (estado.json existe); continue de onde parou")
    rp.mkdir(exist_ok=True)
    shutil.copy(run / "plan.json", rp / "plan-instalado.json")
    if construir:
        gravar(rp / "plan-spec-antes.json", build_spec(run))
    call = call or _anki()
    gravar(rp / "vivo.json", vivo(run, call))
    fontes = ler(run / "fontes.json")
    fontes["_run"] = str(run)
    lista = ler(run / "lista.json") if (run / "lista.json").exists() else {}
    gravar(rp / "manifesto.json", manifesto(fontes, lista))
    gravar(rp / "estado.json", {"aberto_em": datetime.now().isoformat(timespec="seconds"),
                                "aprendizado_sha": sha(APRENDIZADO), "plan_hash_instalado": ler(run / "plan.json")["selection_hash"]})
    m = ler(rp / "manifesto.json")
    print(f"{run.name}: {len(m['unidades'])} páginas a auditar, {len(m['provas'])} questões, {len(m['descartes'])} descartes a conferir, "
          f"{len(ler(rp / 'vivo.json')['notas'])} notas vivas + {len(ler(rp / 'vivo.json')['associadas'])} associadas")


# ─────────────────────────── mesclar ───────────────────────────

def mesclar3(antes, depois, vivo_notas):
    """antes/depois: planos do spec; vivo_notas: {key: {fields}}. Devolve (plano, registro)."""
    base = {e["key"]: e for e in antes["entries"]}
    reg = {"do_vivo": [], "editados": [], "novos": [], "conflitos": []}
    for e in depois["entries"]:
        k = e["key"]
        b, v = base.get(k), (vivo_notas.get(k) or {}).get("fields")
        if b is None or v is None:
            reg["novos"].append(k)
            continue
        for f, novo in list(e["fields"].items()):
            velho, atual = b["fields"].get(f), v.get(f)
            if atual is None or novo == atual:
                continue
            if novo == velho:            # a revisão não mexeu: o vivo manda
                e["fields"][f] = atual
                reg["do_vivo"].append(f"{k}.{f}")
            elif atual == velho:         # só a revisão mexeu
                reg["editados"].append(f"{k}.{f}")
            else:                        # os dois mudaram: o executor resolve no spec partindo do vivo
                reg["conflitos"].append(f"{k}.{f}")
    return rehash(depois), reg


def externas(run, call=None):
    """Campo vivo que difere da foto do abrir e do último plano mesclado (instalado): edição de outra sessão (rodada de
    comentários, Davi). Sem isso a mescla sobrescreveria a edição alheia (20/11, rodada de comentários em paralelo)."""
    rp = run / PASTA
    foto = ler(rp / "vivo.json")["notas"]
    versoes = {}  # tudo o que esta revisão já mesclou (uma instalação pode ter falhado no meio)
    planos = [ler(rp / "plan-mesclado.json")] if (rp / "plan-mesclado.json").exists() else []
    if (rp / "mesclados.jsonl").exists():
        planos += [json.loads(l) for l in (rp / "mesclados.jsonl").read_text().splitlines() if l.strip()]
    for pl in planos:
        for e in pl.get("entries", []):
            for f, v in e.get("fields", {}).items():
                versoes.setdefault((e["key"], f), set()).add(v)
    atual = vivo(run, call or _anki())["notas"]
    out = []
    for k, n in atual.items():
        for f, v in (n.get("fields") or {}).items():
            a = (foto.get(k) or {}).get("fields", {}).get(f)
            if a is not None and v != a and v not in versoes.get((k, f), set()):
                out.append(f"{k}.{f}")
    return out


def mesclar(run, call=None, conferir_vivo=True):
    run = Path(run)
    rp = run / PASTA
    if conferir_vivo:
        ext = externas(run, call)
        if ext:
            raise SystemExit("o vivo mudou fora desta revisão (outra sessão ou Davi): " + ", ".join(ext[:10])
                             + " — leve o texto vivo dessas chaves ao spec/correcoes-revisor e à foto revisao-profunda/vivo.json antes de mesclar")
    antes = ler(rp / "plan-spec-antes.json")
    depois = ler(run / "plan.json")
    plano, reg = mesclar3(antes, depois, ler(rp / "vivo.json")["notas"])
    if reg["conflitos"]:
        gravar(rp / "mesclagem.json", dict(reg, plan_hash=None))
        raise SystemExit("conflito vivo × revisão (copie o texto vivo para o spec e edite a partir dele): " + ", ".join(reg["conflitos"][:10]))
    gravar(run / "plan.json", plano)
    gravar(rp / "plan-mesclado.json", plano)
    with (rp / "mesclados.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"entries": [{"key": e["key"], "fields": e["fields"]} for e in plano["entries"]]}, ensure_ascii=False) + "\n")
    gravar(rp / "mesclagem.json", dict(reg, plan_hash=plano["selection_hash"]))
    if (run / "RELATORIO-ANKING.json").exists():
        relatorio_anking(run, plano, reg)
    print(f"mescla: {len(reg['do_vivo'])} campos preservados do vivo, {len(reg['editados'])} editados, {len(reg['novos'])} notas novas; "
          f"plan {plano['selection_hash']}")


def relatorio_anking(run, plano, reg, call=None):
    """Refaz RELATORIO-ANKING (F-20261111-CODEX-03) sobre o plano mesclado: fonte AnKing lida do Anki, motivos antigos mantidos,
    campo mudado na mescla com o motivo dela (correção viva preservada ou edição da revisão profunda)."""
    from nebli import relatorio_anking as ra
    velho = ler(run / "RELATORIO-ANKING.json")
    motivos = {}
    for row in velho.get("notas", []):
        for c in row.get("alteracoes", []):
            if c.get("motivo"):
                motivos.setdefault(row["key"], {})[c["campo"]] = c["motivo"]
    for x in reg.get("do_vivo", []):
        k, f = x.split(".", 1)
        motivos.setdefault(k, {}).setdefault(f, "correção feita no Anki vivo antes da revisão profunda, preservada pela mescla de três vias")
    for x in reg.get("editados", []):
        k, f = x.split(".", 1)
        motivos.setdefault(k, {}).setdefault(f, "revisão profunda 20/11 (revisao-profunda/auditoria.json e qualidade.json): linha acrescentada ao Extra, original preservado")
    srcs = sorted({int(e["src"]) for e in plano["entries"] + plano.get("anking_compartilhados", []) if e.get("origin") == "AnKing" and str(e.get("src", "")).isdigit()})
    call = call or _anki()
    fontes = {n["noteId"]: n for n in call("notesInfo", notes=srcs) if n}
    ra.generate(run, plano, fontes, motivos)


# ─────────────────────────── aprendizado ───────────────────────────

def secao_aprendizado(texto, corrida):
    """Bullets da seção '## … — <corrida>' do APRENDIZADO-REVISOR.md."""
    m = re.search(rf"^## [^\n]*{re.escape(corrida)}[^\n]*\n(.*?)(?=^## |\Z)", texto, re.M | re.S)
    if not m:
        return []
    return [l.strip() for l in m.group(1).splitlines() if l.strip().startswith("- ")]


def problemas_aprendizado(texto, corrida, minimo=3):
    bullets = secao_aprendizado(texto, corrida)
    if not bullets:
        return [f"APRENDIZADO-REVISOR.md sem seção '## <data> — {corrida}'"]
    bons = [b for b in bullets if re.search(r"\(([a-z_]+);\s*[^)]+\)", b) and len(b) >= 120]
    if len(bons) < minimo:
        return [f"aprendizado com {len(bons)} lição(ões) válidas; mínimo {minimo} (cada bullet ≥120 caracteres com '(dimensão; chave ou nid)')"]
    return []


# ─────────────────────────── verificar ───────────────────────────

def _achados(*docs):
    for d in docs:
        for a in (d or {}).get("achados", []):
            yield a


def problemas_auditoria(aud, man, estado):
    out = []
    if not (aud.get("revisor") or {}).get("execucao"):
        out.append("auditoria sem execução rastreável do revisor")
    if aud.get("aprendizado_lido_sha") != estado.get("aprendizado_sha"):
        out.append("auditoria não declara ter lido o APRENDIZADO-REVISOR.md da abertura (aprendizado_lido_sha)")
    vistas = {u.get("id"): u for u in aud.get("unidades", [])}
    falt = [u["id"] for u in man["unidades"] if u["id"] not in vistas]
    if falt:
        out.append(f"{len(falt)} página(s) do manifesto sem parecer: {falt[:5]}")
    for uid, u in vistas.items():
        if u.get("estado") in ("sem_conteudo", "fora"):
            if len(str(u.get("motivo", ""))) < 10:
                out.append(f"{uid}: {u.get('estado')} sem motivo")
            continue
        rels = u.get("relacoes") or []
        if not rels:
            out.append(f"{uid}: página com conteúdo sem relação extraída")
        for r in rels:
            if r.get("estado") not in ESTADOS_REL:
                out.append(f"{uid}: relação sem estado válido")
            elif r.get("estado") == "recuperavel" and not r.get("cards"):
                out.append(f"{uid}: 'recuperavel' sem a chave do card que obriga a lembrar")
            elif r.get("estado") != "recuperavel" and r.get("decisao") not in DECISOES:
                out.append(f"{uid}: relação {r.get('estado')} sem decisão do executor")
            if r.get("estado") != "recuperavel" and r.get("decisao") == "rejeitado" and len(str(r.get("motivo_decisao", ""))) < 30:
                out.append(f"{uid}: raso/ausente rejeitado sem motivo")
    pv = {p.get("id"): p for p in aud.get("provas", [])}
    for p in man["provas"]:
        q = pv.get(p["id"])
        if not q:
            out.append(f"questão {p['id']} sem tentativa de resposta pelos cards")
        elif q.get("estado") not in ESTADOS_PROVA or len(str(q.get("resposta_pelos_cards", ""))) < 20:
            out.append(f"questão {p['id']}: resposta pelos cards ausente ou estado inválido")
        elif q["estado"] != "reconstruivel" and q.get("decisao") not in DECISOES:
            out.append(f"questão {p['id']} {q['estado']} sem decisão do executor")
    dv = {d.get("arquivo"): d for d in aud.get("descartes", [])}
    falt = [d["arquivo"] for d in man["descartes"] if d["arquivo"] not in dv or "confere" not in dv[d["arquivo"]]]
    if falt:
        out.append(f"descartes não reconferidos: {falt[:6]}")
    for d0 in man["descartes"]:
        if d0.get("texto_na_cache") and not (dv.get(d0["arquivo"]) or {}).get("lido_na_cache"):
            out.append(f"descarte {d0['arquivo']} tem o texto na cache ({d0['texto_na_cache']}): ler e marcar lido_na_cache: true")
    for a, d in dv.items():
        if d.get("confere") is False and d.get("decisao") not in DECISOES:
            out.append(f"descarte errado de {a} sem decisão (ler e auditar o arquivo)")
    ak = aud.get("anking") or {}
    if not ak.get("secoes") or not ak.get("candidatos"):
        out.append("varredura AnKing ampliada ausente (secoes lidas e decisão por candidato)")
    for c in ak.get("candidatos", []):
        if not str(c.get("decisao", "")).startswith(("entra", "fora:", "ja_no_deck")):
            out.append(f"AnKing {c.get('nid')}: decisão inválida")
            break
    return out


def problemas_qualidade(q, vivo_d, plan, estado):
    out = []
    if not (q.get("revisor") or {}).get("execucao"):
        out.append("qualidade sem execução rastreável do revisor")
    if q.get("aprendizado_lido_sha") != estado.get("aprendizado_sha"):
        out.append("qualidade não declara ter lido o APRENDIZADO-REVISOR.md da abertura")
    origem = {e["key"]: e.get("origin") for e in plan.get("entries", [])}
    cards = q.get("cards") or {}
    for k, n in vivo_d["notas"].items():
        if n.get("apagada") or k not in origem:
            continue
        c = cards.get(k)
        if not c:
            out.append(f"{k}: sem parecer de qualidade")
            continue
        d = c.get("dimensoes") or {}
        io = "occlusion" in n.get("modelo", "").lower() or "Question Mask" in n.get("fields", {})
        if io:
            if (d.get("io") or {}).get("veredito") not in ("ok", "defeito") or not (d.get("io") or {}).get("vista"):
                out.append(f"{k}: IO sem parecer com a prévia vista (alvo, máscara, rótulo)")
        else:
            for dim in DIM_TEXTO:
                if (d.get(dim) or {}).get("veredito") not in ("ok", "defeito"):
                    out.append(f"{k}: dimensão {dim} sem veredito")
                    break
        if origem.get(k) == "Autoral" and c.get("profundidade") not in ("explica", "descreve"):
            out.append(f"{k}: autoral sem profundidade explica|descreve")
        if any("<img" in v for v in n.get("fields", {}).values()) and not (d.get("imagem") or {}).get("vista"):
            out.append(f"{k}: imagem não aberta")
    deck = q.get("deck") or {}
    for campo in ("fio", "duplicados", "organizadores", "peso_principio_exemplo", "imagens"):
        if not deck.get(campo):
            out.append(f"parecer do deck sem '{campo}'")
    return out


def problemas_achados(*docs):
    out = []
    for a in _achados(*docs):
        if not all(a.get(x) for x in ("dimensao", "localizador", "evidencia", "proposta")):
            out.append(f"achado incompleto: {str(a)[:80]}")
        elif a.get("decisao") not in DECISOES:
            out.append(f"achado {a.get('localizador')} sem decisão do executor")
        elif a.get("decisao") in ("rejeitado", "adiado") and len(str(a.get("motivo_decisao", ""))) < 30:
            out.append(f"achado {a.get('localizador')} {a['decisao']} sem motivo")
    return out


def verificar(run, call=None, com_anki=True):
    run = Path(run)
    rp = run / PASTA
    out = []
    if not (rp / "estado.json").exists():
        return ["revisão não aberta: python3 -m nebli.revisao_profunda abrir <corrida>"]
    estado, man, vivo_d = ler(rp / "estado.json"), ler(rp / "manifesto.json"), ler(rp / "vivo.json")
    plan = ler(run / "plan.json")
    aud = ler(rp / "auditoria.json") if (rp / "auditoria.json").exists() else None
    q = ler(rp / "qualidade.json") if (rp / "qualidade.json").exists() else None
    out += problemas_auditoria(aud, man, estado) if aud else ["auditoria.json ausente (passada 1: completude e profundidade)"]
    out += problemas_qualidade(q, vivo_d, plan, estado) if q else ["qualidade.json ausente (passada 2: cards, imagens, IO, deck)"]
    out += problemas_achados(aud, q)
    mudou = plan["selection_hash"] != estado["plan_hash_instalado"]
    if mudou:
        mz = ler(rp / "mesclagem.json") if (rp / "mesclagem.json").exists() else {}
        if mz.get("plan_hash") != plan["selection_hash"]:
            out.append("plano mudou sem 'mesclar' depois do último build (risco de desfazer correção viva)")
    out += problemas_aprendizado(APRENDIZADO.read_text(encoding="utf-8") if APRENDIZADO.exists() else "", run.name)
    if sha(APRENDIZADO) == estado.get("aprendizado_sha"):
        out.append("APRENDIZADO-REVISOR.md não mudou desde a abertura")
    if not (rp / "RELATO.md").exists():
        out.append("RELATO.md da revisão ausente")
    if com_anki:
        from nebli import gates_v20, formatacao_final, relatorio_anking
        call = call or _anki()
        res = gates_v20.verificar(run, plan, fase="pos", com_anki=True) + formatacao_final.verificar(run, plan, call) \
            + relatorio_anking.verify(run, plan)
        out += [lab[:200] for lab, ok in res if ok is not True and not lab.startswith("[1]")]
    return out


# ─────────────────────────── painel ───────────────────────────

def painel(uc):
    linhas = []
    for run in sorted((ROOT / "arquivos-trabalho").glob(f"deck-aula-{uc.lower()}-*")):
        rp = run / PASTA
        if not (rp / "estado.json").exists():
            linhas.append((run.name, "não aberta"))
            continue
        p = verificar(run, com_anki=False)
        linhas.append((run.name, "fechada (falta só o Anki)" if not p else f"{len(p)} pendência(s): {p[0][:90]}"))
    for n, s in linhas:
        print(f"{n:62} {s}")


def main(argv):
    if len(argv) < 2 or argv[0] not in ("abrir", "mesclar", "verificar", "painel"):
        print(__doc__)
        return 2
    cmd, alvo = argv[0], argv[1]
    if cmd == "abrir":
        abrir(Path(alvo))
    elif cmd == "mesclar":
        mesclar(Path(alvo))
    elif cmd == "painel":
        painel(alvo)
    else:
        p = verificar(Path(alvo))
        for x in p:
            print("✗", x)
        print("✓ revisão profunda fechada" if not p else f"→ {len(p)} pendência(s)")
        return 1 if p else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
