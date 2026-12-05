"""Banco de exemplares (04/12/2026, F-20261204-CLAUDE-01/02): tudo o que Davi elogiou ou reprovou, na íntegra e comentado, e a
CARTILHA curta com o que mais importa.

Davi (04/12): “os exemplares ficarão também em um banco na íntegra comentados todos para podermos puxar quando precisar”; “cada vez
que eu rodar a skill de arrumar comentários, seja feito um feedback para um banco […] se são 10 comentários com o mesmo erro, nem
sempre todos esses precisam virar parte do banco […] mas uma parte sim […] um banco progressivo em tamanho e em qualidade”.

    flashcards/exemplares/exemplares.jsonl  um card por linha: campos vivos, comentários do MODELOS-AUTORAL (literais) e todo o
                                            histórico das rodadas (fala, antes, depois). Só cresce; nada é cortado.
    flashcards/exemplares/familias.jsonl    uma família = um defeito ou acerto; até 5 casos escolhidos, contagem e reincidência.
    flashcards/exemplares/CARTILHA.md       gerada: a leitura de quem monta e revisa deck.

    python3 -m nebli.banco_exemplares semear                 # (re)lê MODELOS-AUTORAL, rodadas e o Anki (só leitura)
    python3 -m nebli.banco_exemplares ver <nid>              # o exemplar inteiro, com tudo o que foi dito dele
    python3 -m nebli.banco_exemplares buscar <termo> …       # famílias e exemplares que citam os termos
    python3 -m nebli.banco_exemplares familia <id>           # a família e os casos dela
    python3 -m nebli.banco_exemplares incorporar <rodada>    # fim da rodada de comentários: alimenta o banco e refaz a cartilha
    python3 -m nebli.banco_exemplares cartilha               # só refaz a cartilha
"""
from __future__ import annotations

import base64
import hashlib
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PASTA = RAIZ / "flashcards" / "exemplares"
BANCO = PASTA / "exemplares.jsonl"
FAMILIAS = PASTA / "familias.jsonl"
CARTILHA = PASTA / "CARTILHA.md"
MIDIA = PASTA / "midia"
MODELOS = RAIZ / "flashcards" / "projeto" / "MODELOS-AUTORAL.md"
TRABALHO = RAIZ / "arquivos-trabalho"
CARTILHA_MAX = 40_000   # bytes; o banco não tem teto, a cartilha escolhe
CASOS_MAX = 5           # por família
CASOS_NOVOS_MAX = 2     # por família em cada rodada: dez comentários iguais não viram dez exemplos
NID = re.compile(r"(?<!\d)1[4-9]\d{11}(?!\d)")
DIMENSOES = ("conteudo", "explica", "repeticao", "aula-certa", "precisao", "contexto", "lacuna", "resposta-entregue", "negrito",
             "verso", "organizador", "imagem", "idioma", "io-kenhub", "deck") + tuple(f"T{i}" for i in range(1, 8))


def _jsonl(p):
    p = Path(p)
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] if p.exists() else []


def _gravar_jsonl(p, linhas):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(str(p) + ".tmp")
    tmp.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in linhas), encoding="utf-8")
    tmp.replace(p)


def _json(p, padrao=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def banco():
    return {e["nid"]: e for e in _jsonl(BANCO)}


def familias():
    return {f["id"]: f for f in _jsonl(FAMILIAS)}


def nids():
    return {e["nid"] for e in _jsonl(BANCO)}


def _novo(nid):
    return {"nid": str(nid), "papeis": [], "comentarios": [], "historico": [], "vivo": None, "midia": []}


def blocos_modelos(texto):
    """{nid: [{secao, texto literal, papel}]} de cada parágrafo ou tópico do MODELOS-AUTORAL que cita o nid."""
    out, secao, bloco = {}, "", []

    def fecha():
        t = "\n".join(bloco).strip()
        bloco.clear()
        for nid in dict.fromkeys(NID.findall(t)):
            antes = [m.group(1) for m in re.finditer(r"(Modelo|Anti|✓|✗)[^\n]{0,80}?" + nid, t)]
            papel = ("anti" if antes[-1] in ("Anti", "✗") else "modelo") if antes else "citado"
            out.setdefault(nid, []).append({"secao": secao, "texto": t, "papel": papel})

    for linha in texto.splitlines():
        if linha.startswith("#"):
            fecha()
            secao = linha.lstrip("# ").strip()
        elif not linha.strip() or re.match(r"\s{0,1}[-*] |\d+\. |\|", linha):
            fecha()
            if linha.strip():
                bloco.append(linha)
        else:
            bloco.append(linha)
    fecha()
    return out


def _item_rodada(rodada, it):
    return {"rodada": rodada, "fala": it.get("fala") or it.get("feedback_original") or "", "tipos": it.get("tipos") or [],
            "familia": it.get("familia") or "", "causa": it.get("causa") or "", "antes": it.get("antes_campos") or {},
            "depois": it.get("depois_campos") or {}, "como_melhorou": (it.get("memoria") or {}).get("como_melhorou", ""),
            "reincidencia": bool(it.get("reincidencia"))}


def juntar_rodada(b, pasta):
    r = _json(Path(pasta) / "RODADA.json") or {}
    itens = r.get("itens") or []
    itens = list(itens.values()) if isinstance(itens, dict) else itens
    n = 0
    for it in itens:
        nid = str(it.get("nid") or "")
        if not NID.fullmatch(nid):
            continue
        e = b.setdefault(nid, _novo(nid))
        novo = _item_rodada(Path(pasta).name, it)
        e["historico"] = [h for h in e["historico"] if h["rodada"] != novo["rodada"]] + [novo]
        n += 1
    return n


def ler_vivo(b, call, com_midia=True):
    """Campos atuais de cada exemplar (só leitura). Nota apagada fica com o que o banco já tinha."""
    ids = [int(n) for n in b]
    achadas = 0
    for i in range(0, len(ids), 100):
        for n in call("notesInfo", notes=ids[i:i + 100]):
            if not n or not n.get("noteId"):
                continue
            e = b[str(n["noteId"])]
            e["vivo"] = {"modelo_anki": n["modelName"], "tags": n["tags"],
                         "campos": {k: v["value"] for k, v in n["fields"].items() if v["value"]}}
            achadas += 1
    if com_midia:
        MIDIA.mkdir(parents=True, exist_ok=True)
        for e in b.values():
            if not (e["vivo"] and set(e["papeis"]) & {"modelo", "anti"}):
                continue
            nomes = re.findall(r'<img[^>]+src="([^"]+)"', " ".join(e["vivo"]["campos"].values()))
            for nome in dict.fromkeys(nomes):
                destino = MIDIA / Path(nome).name
                if not destino.exists():
                    dado = call("retrieveMediaFile", filename=nome)
                    if not dado:
                        continue
                    destino.write_bytes(base64.b64decode(dado))
                if destino.name not in e["midia"]:
                    e["midia"].append(destino.name)
    return achadas


def juntar_registro(b, caminho=None):
    """O card como estava a cada comentário (comentarios-cards.jsonl): é o retrato certo de um anti-exemplar antigo."""
    porn = {}
    for r in _jsonl(caminho or RAIZ / "flashcards" / "projeto" / "comentarios-cards.jsonl"):
        nid = str(r.get("nid"))
        if nid in b:
            porn.setdefault(nid, []).append({k: r.get(k) for k in ("visto_em", "comentario", "card", "campos")})
    for nid, rs in porn.items():
        b[nid]["registro"] = rs


def semear(call=None):
    b = banco()
    for nid, blocos in blocos_modelos(MODELOS.read_text(encoding="utf-8")).items():
        e = b.setdefault(nid, _novo(nid))
        e["comentarios"] = blocos
        e["papeis"] = sorted(set(e["papeis"]) | {x["papel"] for x in blocos if x["papel"] != "citado"})
    rodadas = sorted(p.parent for p in TRABALHO.glob("comentarios-*/RODADA.json"))
    itens = sum(juntar_rodada(b, p) for p in rodadas)
    for f in familias().values():
        for papel in ("modelo", "anti"):
            if f.get(papel):
                e = b.setdefault(str(f[papel]), _novo(f[papel]))
                e["papeis"] = sorted(set(e["papeis"]) | {papel})
    juntar_registro(b)
    if call is None:
        from nebli.decks import Anki
        call = Anki()
    vivos = ler_vivo(b, call)
    _gravar_jsonl(BANCO, [b[k] for k in sorted(b)])
    cartilha()
    print(f"{len(b)} exemplares ({vivos} lidos no Anki; {len(rodadas)} rodadas, {itens} comentários); "
          f"{sum(bool(e['comentarios'] or e['historico']) for e in b.values())} com comentário")


# leitura ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def limpo(h, limite=None):
    t = str(h or "")
    t = re.sub(r'<img[^>]*src="([^"]+)"[^>]*>', r" [figura \1] ", t)
    t = re.sub(r"</?(b|strong)\b[^>]*>", "**", t)
    t = re.sub(r"</?u\b[^>]*>", "__", t)
    t = re.sub(r"<br\s*/?>|</(div|p|li|tr)>", " / ", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = re.sub(r"\s+", " ", t).strip(" /")
    t = re.sub(r"( / )+", " / ", t)
    return t if not limite or len(t) <= limite else t[:limite].rsplit(" ", 1)[0] + " …"


def frente_verso(campos):
    c = campos or {}
    frente = c.get("Text") or c.get("Front") or c.get("Header") or c.get("Nome PT") or ""
    verso = c.get("Extra") or c.get("Back Extra") or c.get("Back") or ""
    return frente, verso


def versao_do_exemplar(e, papel):
    """O texto que representa o exemplar: o Anti é o card como estava quando foi reprovado; o Modelo, como está aprovado hoje."""
    hist = sorted(e.get("historico") or [], key=lambda h: h["rodada"])
    if papel == "anti":
        for h in hist:
            if h.get("antes") and frente_verso(h["antes"])[0]:
                return h["antes"], "como estava quando reprovado"
        for r in e.get("registro") or []:
            if limpo(r.get("comentario")):
                campos = r.get("campos") or {"Text": r.get("card") or ""}
                if frente_verso(campos)[0]:
                    return campos, "como estava no dia do comentário"
        for c in e.get("comentarios") or []:  # o texto ✗ citado no MODELOS-AUTORAL ao lado deste nid
            t = c["texto"]
            i = t.find(e["nid"])
            m = None
            if i >= 0:
                depois = re.search(r"✗[^`✓]{0,80}`([^`]{25,})`", t[i:i + 500])
                antes = list(re.finditer(r"✗[^`✓]{0,80}`([^`]{25,})`", t[max(0, i - 500):i]))
                m = depois or (antes[-1] if antes else None)
            if m:
                return {"Text": m.group(1)}, "citado no MODELOS-AUTORAL"
        if e.get("vivo") and not any(h.get("depois") for h in hist):
            return e["vivo"]["campos"], "texto de hoje, sem correção registrada"
        return None, ""
    if e.get("vivo"):
        return e["vivo"]["campos"], "vivo"
    for h in reversed(hist):
        if h.get("depois"):
            return h["depois"], f"depois da rodada {h['rodada']}"
    return None, ""


def _citacao(e, limite):
    for h in reversed(sorted(e.get("historico") or [], key=lambda h: h["rodada"])):
        if str(h.get("fala")).strip():
            return limpo(h["fala"], limite)
    for c in reversed(e.get("comentarios") or []):
        return limpo(c["texto"], limite)
    return ""


def _fala_davi(e, limite):
    for h in sorted(e.get("historico") or [], key=lambda h: h["rodada"]):
        t = limpo(h.get("fala"), limite)
        if len(t) > 3:
            return t
    return ""


def _linha_card(e, papel, limite, prova=""):
    campos, _ = versao_do_exemplar(e, papel)
    sinal = "✓ Modelo" if papel == "modelo" else "✗ Anti"
    if not campos:
        return f"- {sinal} {e['nid']} (card e comentários no banco: `ver {e['nid']}`)"
    f, v = frente_verso(campos)
    v = re.sub(r"(?s)(<b>)?Em português.*?(<br\s*/?>\s*<br\s*/?>|$)", "", (v or "").split("<table")[0])  # tabela e tradução ficam no banco
    s = f"- {sinal} {e['nid']}: {limpo(f, limite) or '(card de imagem: ver o banco)'}"
    if papel == "modelo" and v:
        s += f"\n  verso: {limpo(v, limite * 2 // 3)}"
    if papel == "anti":
        if v:
            s += f"\n  verso: {limpo(v, limite // 3)}"
        fala = limpo(prova, limite // 2) or _fala_davi(e, limite // 2)
        if fala:
            s += f"\n  Davi disse deste: “{fala}”"
    return s


def _ordem(f):
    return (-int(f.get("reincidencias") or 0), -int(f.get("contagem") or 0), f["id"])


def montar_cartilha(fams, b, limite):
    L = ["# CARTILHA — o que mais importa num card", "",
         "Gerada por `python3 -m nebli.banco_exemplares cartilha` do banco (não editar à mão: mudar `familias.jsonl`). **Negrito** = `**`, "
         "sublinhado = `__`. Exemplar inteiro, com tudo o que Davi disse: `python3 -m nebli.banco_exemplares ver <nid>`; por assunto: "
         "`buscar <termo>`; a família: `familia <id>`.", "",
         "Regra de uso: todo autoral é comparado com um exemplar. Lacuna e negrito não se justificam por escrito: têm de existir e ser tão bons quanto os do Modelo.", "",
         "## 1. O que mais pesa (conferir em todo card)", ""]
    fs = list(fams.values())
    nucleo = sorted((f for f in fs if f.get("prioridade") == 1 and not re.fullmatch(r"T\d", f["dimensao"])), key=_ordem)
    for i, f in enumerate(nucleo, 1):
        L += [f"### 1.{i} {f['dimensao']} · `{f['id']}`" + (f" · voltou {f['reincidencias']}×" if f.get("reincidencias") else ""),
              f["regra"]]
        if f.get("fala"):
            L.append(f"> “{f['fala']}”")
        for papel in ("modelo", "anti"):
            e = b.get(str(f.get(papel) or ""))
            if e:
                L.append(_linha_card(e, papel, limite, (f.get("prova_anti") or {}).get("texto", "")))
        L.append("")
    L += ["## 2. Modelo por tipo de card", ""]
    for f in sorted((f for f in fs if re.fullmatch(r"T\d", f["dimensao"])), key=lambda f: f["dimensao"]):
        L += [f"### {f['dimensao']} · `{f['id']}`", f["regra"]]
        e = b.get(str(f.get("modelo") or ""))
        if e:
            L.append(_linha_card(e, "modelo", limite))
        L.append("")
    L += ["## 3. Também vale (puxar o exemplar quando o card for desse tipo)", ""]
    for f in sorted((f for f in fs if f.get("prioridade") == 2 and not re.fullmatch(r"T\d", f["dimensao"])), key=lambda f: (f["dimensao"], _ordem(f))):
        ex = " ".join(x for x in (f"✓{f['modelo']}" if f.get("modelo") else "", f"✗{f['anti']}" if f.get("anti") else "") if x)
        L.append(f"- **{f['dimensao']}** `{f['id']}`: {f['regra']} {ex}".rstrip())
    raros = [f for f in fs if f.get("prioridade") == 3]
    L += ["", f"## 4. No banco, para quando precisar ({len(raros)} famílias específicas)", "",
          ", ".join(f"`{f['id']}`" for f in sorted(raros, key=lambda f: f["id"])), ""]
    return "\n".join(L)


def cartilha():
    fams, b = familias(), banco()
    if not fams:
        return None
    for limite in (300, 220, 160, 110):
        t = montar_cartilha(fams, b, limite)
        if len(t.encode()) <= CARTILHA_MAX:
            break
    CARTILHA.write_text(t, encoding="utf-8")
    return len(t.encode())


def ver(nid):
    e = banco().get(str(nid))
    if not e:
        return f"{nid} não está no banco"
    L = [f"# Exemplar {nid} ({', '.join(e['papeis']) or 'citado'})"]
    if e.get("vivo"):
        L += ["", f"## No Anki ({e['vivo']['modelo_anki']})"] + [f"**{k}:** {v}" for k, v in e["vivo"]["campos"].items()]
    if e.get("midia"):
        L += ["", "Figuras: " + ", ".join(str(MIDIA / m) for m in e["midia"])]
    for c in e.get("comentarios") or []:
        L += ["", f"## MODELOS-AUTORAL › {c['secao']} ({c['papel']})", c["texto"]]
    for h in e.get("historico") or []:
        L += ["", f"## Rodada {h['rodada']}" + (" (reincidência)" if h.get("reincidencia") else ""), f"Fala: {limpo(h['fala'])}"]
        for k in ("causa", "como_melhorou"):
            if h.get(k):
                L.append(f"{k.replace('_', ' ')}: {h[k]}")
        for k in ("antes", "depois"):
            if h.get(k):
                L.append(f"{k}: " + " | ".join(f"{a}: {v}" for a, v in h[k].items()))
    return "\n".join(L)


def buscar(termos):
    rx = [re.compile(re.escape(t), re.I) for t in termos]
    out = [f"família `{f['id']}` ({f['dimensao']}, p{f['prioridade']}): {f['regra']}" for f in familias().values()
           if all(r.search(json.dumps(f, ensure_ascii=False)) for r in rx)]
    for e in banco().values():
        if all(r.search(json.dumps(e, ensure_ascii=False)) for r in rx):
            campos, _ = versao_do_exemplar(e, "modelo")
            out.append(f"{e['nid']} ({', '.join(e['papeis']) or 'citado'}): {limpo(frente_verso(campos)[0], 140)} — {_citacao(e, 120)}")
    return out


def auditados():
    """[(nid, papel, família)] dos Modelos e Anti das famílias: são os que passaram por revisão independente."""
    out, vistos = [], set()
    for fam in familias().values():
        for papel in ("modelo", "anti"):
            n = str(fam.get(papel) or "")
            if n and (n, papel) not in vistos:
                vistos.add((n, papel))
                out.append((n, papel, fam))
    return out


def parecidos(textos, k=3):
    """Para cada texto, os k exemplares (Modelo ou Anti) mais parecidos, com o comentário: o revisor compara com eles."""
    base, b = [], banco()
    for nid, papel, fam in auditados():
        e = b.get(nid)
        if e:
            campos, _ = versao_do_exemplar(e, papel)
            t = limpo(frente_verso(campos)[0]) if campos else ""
            if len(t) > 20:
                base.append({"nid": nid, "papel": papel, "frente": t, "verso": limpo(frente_verso(campos)[1], 240),
                             "comentario": limpo((fam.get(f"prova_{papel}") or {}).get("texto"), 300) or fam["regra"][:300]})
    if not base or not textos:
        return [[] for _ in textos]
    from fastembed import TextEmbedding
    import numpy as np
    emb = TextEmbedding("BAAI/bge-small-en-v1.5")
    E = np.array(list(emb.embed([x["frente"] for x in base]))); E /= np.linalg.norm(E, axis=1, keepdims=True)
    T = np.array(list(emb.embed(list(textos)))); T /= np.linalg.norm(T, axis=1, keepdims=True)
    with np.errstate(all="ignore"):  # o Accelerate do macOS avisa à toa na multiplicação; o NaN é conferido logo abaixo
        S = T @ E.T
    if not np.isfinite(S).all():
        raise ValueError("semelhança inválida entre cards e exemplares")
    return [[base[j] for j in np.argsort(-s)[:k]] for s in S]


# rodada de comentários → banco ─────────────────────────────────────────────────────────────────────────────────────────────
def _familias_rodada(pasta):
    return _json(Path(pasta) / "familias.json") or {}


def falas_de(e):
    t = [h.get("fala") for h in e.get("historico") or []] + [r.get("comentario") for r in e.get("registro") or []]
    t += [c.get("texto") for c in e.get("comentarios") or []]
    return " ".join(_chave(x) for x in t if x)


def _chave(t):
    return re.sub(r"\s+", " ", limpo(t).lower().replace("**", "").replace("__", "")).strip()


def problemas_banco(fams_rodada, atuais, b=None):
    """Cada família da rodada diz a que família do banco pertence e quais poucos casos novos merecem ficar nela."""
    pend = []
    for nome, f in fams_rodada.items():
        x = f.get("banco") or {}
        fid = str(x.get("id") or "")
        if not fid:
            pend.append(f"{nome}: sem 'banco': {{\"id\": …}}")
            continue
        if fid not in atuais:
            falta = [c for c in ("dimensao", "prioridade", "regra", "fala") if not x.get(c)]
            if falta or x.get("dimensao") not in DIMENSOES:
                pend.append(f"{nome}: família nova '{fid}' precisa de {falta or ['dimensao válida']}")
        muda = fid not in atuais or any(x.get(c) and str(x[c]) != str(atuais[fid].get(c, "")) for c in ("regra", "modelo", "anti"))
        rv = x.get("revisao") or {}
        if muda and not (rv.get("identidade") and rv.get("execucao") and rv.get("veredito") == "ok"):
            pend.append(f"{nome}: família nova ou mudança de regra/Modelo/Anti sem revisão independente ('revisao': identidade, execucao, veredito ok)")
        for papel in ("modelo", "anti"):
            nid = str(x.get(papel) or "")
            if nid and nid != str((atuais.get(fid) or {}).get(papel, "")):
                prova = _chave(x.get(f"prova_{papel}"))
                e = (b or {}).get(nid)
                if len(prova) < 3 or not e or prova not in falas_de(e):
                    pend.append(f"{nome}: {papel} {nid} sem 'prova_{papel}' copiada de uma fala de Davi sobre esse card")
        casos = [str(c) for c in x.get("casos") or []]
        if len(casos) > CASOS_NOVOS_MAX:
            pend.append(f"{nome}: {len(casos)} casos novos (máximo {CASOS_NOVOS_MAX}: só os que mostram outra face)")
        da_rodada = {str(n) for n in f.get("nids") or []}
        if set(casos) - da_rodada:
            pend.append(f"{nome}: caso que não é desta família na rodada: {sorted(set(casos) - da_rodada)[:3]}")
        if casos and len(str(x.get("porque_estes", "")).strip()) < 20:
            pend.append(f"{nome}: dizer por que estes casos entram ('porque_estes', ≥ 20 caracteres)")
        ja = [str(c) for c in (atuais.get(fid) or {}).get("casos", [])]
        sobra = len(dict.fromkeys(ja + casos)) - len([s for s in x.get("sai") or [] if str(s) in ja]) - CASOS_MAX
        if sobra > 0:
            pend.append(f"{nome}: família cheia ({CASOS_MAX}): declarar em 'sai' {sobra} caso(s) menos claro(s)")
    return pend


def _marca(pasta):
    return hashlib.sha256((Path(pasta) / "familias.json").read_bytes()).hexdigest()


def incorporar(pasta, call=None):
    pasta = Path(pasta)
    rodada = _json(pasta / "RODADA.json")
    if not rodada:
        raise SystemExit("RODADA.json ausente")
    fr = _familias_rodada(pasta) if (pasta / "familias.json").exists() else {}
    fams, b = familias(), banco()
    juntar_rodada(b, pasta)
    juntar_registro(b)
    pend = problemas_banco(fr, fams, b)
    if pend:
        raise SystemExit("banco não alimentado:\n  " + "\n  ".join(pend))
    itens = rodada.get("itens") or []
    itens = list(itens.values()) if isinstance(itens, dict) else itens
    rein = {str(i.get("nid")) for i in itens if i.get("reincidencia")}
    elogios = {str(i.get("nid")) for i in itens if any("gostei" in str(t) or "elogio" in str(t) for t in i.get("tipos") or [])}
    data = (re.search(r"\d{4}-\d{2}-\d{2}", pasta.name) or [""])[0]
    relato = []
    for nome, f in fr.items():
        x = f["banco"]
        fid = x["id"]
        nova = fid not in fams
        alvo = fams.setdefault(fid, {"id": fid, "dimensao": x.get("dimensao"), "prioridade": int(x.get("prioridade") or 2), "regra": x.get("regra"),
                                     "fala": x.get("fala"), "modelo": "", "anti": "", "casos": [], "secoes": [], "contagem": 0, "reincidencias": 0})
        for papel in ("modelo", "anti"):
            if x.get(papel) and x.get(f"prova_{papel}"):
                alvo[f"prova_{papel}"] = {"tipo": "elogio", "texto": x[f"prova_{papel}"]} if papel == "modelo" else {"texto": x[f"prova_{papel}"]}
        for c in ("regra", "fala", "modelo", "anti", "prioridade"):
            if x.get(c):
                alvo[c] = str(x[c]) if c in ("modelo", "anti") else x[c]
        vistos = {str(n) for n in alvo.get("vistos") or []}
        meus = {str(n) for n in f.get("nids") or []}
        alvo["contagem"] = int(alvo.get("contagem") or 0) + len(meus - vistos)
        alvo["vistos"] = sorted(vistos | meus)
        voltou = pasta.name not in (alvo.get("rodadas") or []) and bool(meus & rein)
        if voltou:  # erro que volta depois de estar no banco sobe na cartilha
            alvo["reincidencias"] = int(alvo.get("reincidencias") or 0) + 1
            if not nova:
                alvo["prioridade"] = max(1, int(alvo.get("prioridade") or 2) - 1)
        alvo["rodadas"] = sorted(set(alvo.get("rodadas") or []) | {pasta.name})
        sai = {str(s) for s in x.get("sai") or []}
        casos = [c for c in dict.fromkeys([str(c) for c in alvo.get("casos") or []] + [str(c) for c in x.get("casos") or []]) if c not in sai]
        alvo["casos"] = casos[:CASOS_MAX]
        alvo["ultima"] = data or alvo.get("ultima", "")
        for papel in ("modelo", "anti"):
            if alvo.get(papel):
                e = b.setdefault(str(alvo[papel]), _novo(alvo[papel]))
                e["papeis"] = sorted(set(e["papeis"]) | {papel})
        relato.append(f"{'nova' if nova else 'soma'} `{fid}`: +{len(meus - vistos)} (total {alvo['contagem']}), casos {len(alvo['casos'])}"
                      + (f", VOLTOU ({alvo['reincidencias']}×)" if voltou else "")
                      + (" → criar checagem automática se der para medir" if alvo["reincidencias"] >= 2 and not alvo.get("checagem") else ""))
    for nid in elogios:
        e = b.setdefault(nid, _novo(nid))
        e["papeis"] = sorted(set(e["papeis"]) | {"modelo"})
    if call is None:
        from nebli.decks import Anki
        call = Anki()
    ler_vivo(b, call)
    _gravar_jsonl(BANCO, [b[k] for k in sorted(b)])
    _gravar_jsonl(FAMILIAS, [fams[k] for k in sorted(fams)])
    tam = cartilha()
    if fr:
        rodada["banco_incorporado"] = _marca(pasta)
        (pasta / "RODADA.json").write_text(json.dumps(rodada, ensure_ascii=False, indent=1), encoding="utf-8")
    relato.append(f"banco: {len(b)} exemplares, {len(fams)} famílias; cartilha {tam} bytes")
    (pasta / "BANCO.md").write_text("# O que esta rodada ensinou ao banco\n\n" + "\n".join(f"- {r}" for r in relato) + "\n", encoding="utf-8")
    print("\n".join(relato))


def gate_rodada(pasta, rodada):
    pasta = Path(pasta)
    if not rodada.get("itens"):
        return []
    if not (pasta / "familias.json").exists():
        return ["familias.json ausente"]
    if rodada.get("banco_incorporado") != _marca(pasta):
        return ["rodada ainda não alimentou o banco (python3 -m nebli.banco_exemplares incorporar <pasta>)"]
    return []


def main(a):
    if a[:1] == ["semear"]:
        semear()
    elif a[:1] == ["cartilha"]:
        print(cartilha(), "bytes")
    elif a[:1] == ["ver"] and len(a) == 2:
        print(ver(a[1]))
    elif a[:1] == ["buscar"] and len(a) > 1:
        r = buscar(a[1:])
        print("\n".join(r[:40]) or "nada")
    elif a[:1] == ["familia"] and len(a) == 2:
        f = familias().get(a[1])
        print(json.dumps(f, ensure_ascii=False, indent=1) if f else "família inexistente")
        for c in (f or {}).get("casos", []):
            print("\n" + ver(c))
    elif a[:1] == ["incorporar"] and len(a) == 2:
        incorporar(a[1])
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
