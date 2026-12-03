"""Fechamento da rodada de comentários com evidência por nota e alcance real por deck (Davi, 03/12).

Davi (03/12, depois da rodada 03/12b, 74/74 corrigidas e Anki sem marcação, mas gate com parecer, destaques e
varredura em aberto): “O relatório precisa mostrar, por nota, o que foi corrigido e conferido no Anki e, por deck,
o alcance real da revisão. Assim, uma tag removida nunca vira prova de que o deck inteiro foi inspecionado.”

Três ajustes, todos ligados a rodadas abertas com "fechamento": 1 (as antigas seguem o contrato delas):

1. Evidência junto da proposta. Frente reescrita leva `evidencia_proposta` = {"campos": {"Text", "Extra"} propostos,
   "lacunas": [{resposta, pista, alternativa, porque_nao}], "destaques": {campo: [{trecho, funcao}]}, "clareza"}.
   Depois da leitura de volta, `parecer <pasta>` copia isso para `revisao_feedback` com o sha256 do texto VIVO, só
   quando o vivo é igual ao proposto (texto mudou depois = parecer de novo). Imagem leva, em
   `comandos_evidencias.imagem`, `alvo_visivel` (o que se vê e onde) e `melhora` (o que ganhou em relação à anterior).
2. Remarcação = reincidência. `abrir` procura o nid nas rodadas anteriores e grava `reincidencia` com as rodadas e
   `reincidencias.json` com o antes/depois de cada tentativa. Fechar exige `o_que_passou` (o que a tentativa anterior
   deixou passar) e `diferenca_agora` (a troca útil desta vez). Ex.: vertebral — a figura nova mostra o vaso entrando
   no forame transversário, que era a relação cobrada.
3. Irmãos antes da escrita. `irmaos_faltando` diz que índices de cloze do texto novo não têm card na coleção; o Anki
   criaria um irmão novo ao gravar. Sem `irmao_novo` declarado no item, a nota não é escrita. O gate confere no vivo
   que nenhum card apareceu fora de `cards_antes` sem essa declaração.

    python3 -m nebli.fechamento_comentarios parecer <pasta>    # depois do readback: parecer = evidência da proposta
    python3 -m nebli.fechamento_comentarios relatorio <pasta>  # FECHAMENTO.md + fechamento.json (lê o Anki)
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TRABALHO = RAIZ / "arquivos-trabalho"
CLOZE_ORD = re.compile(r"\{\{c(\d+)::")


def _ler(p, padrao):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def _gravar(p, dado):
    Path(p).write_text(json.dumps(dado, ensure_ascii=False, indent=1), encoding="utf-8")


def _lotes(xs, n=100):
    xs = list(xs)
    for i in range(0, len(xs), n):
        yield xs[i:i + n]


# ---------- 3. irmãos ----------

def ords_previstos(texto):
    return sorted({int(m) - 1 for m in CLOZE_ORD.findall(texto or "")})


def irmaos_faltando(ords_existentes, texto_novo):
    """Índices (0-based) que o texto novo cria e a coleção não tem: gravar faria o Anki recriar/criar um irmão."""
    return sorted(set(ords_previstos(texto_novo)) - set(ords_existentes))


def conferir_irmaos(A, textos):
    """{nid: texto novo} → {nid: [ords faltando]} lendo o vivo. Usar no aplicar antes de cada janela de escrita."""
    nids = [int(n) for n in textos]
    notas = {n["noteId"]: n for g in _lotes(nids) for n in A("notesInfo", notes=g) if n}
    cids = [c for n in notas.values() for c in n["cards"]]
    ords = {}
    for g in _lotes(cids):
        for c in A("cardsInfo", cards=g):
            if c and c.get("cardId"):
                ords.setdefault(c["note"], set()).add(c["ord"])
    out = {}
    for nid, txt in textos.items():
        falta = irmaos_faltando(ords.get(int(nid), set()), txt)
        if falta:
            out[int(nid)] = falta
    return out


# ---------- 2. reincidência ----------

def historico_rodadas(nids, pasta_atual, trabalho=TRABALHO):
    """{nid: [{rodada, antes, depois, como_melhorou, comandos}]} das rodadas anteriores em que o nid foi dado como corrigido."""
    nids = {int(n) for n in nids}
    atual = Path(pasta_atual).resolve()
    out = {}
    for rod in sorted(trabalho.glob("comentarios-*/RODADA.json")):
        if rod.parent.resolve() == atual:
            continue
        for it in _ler(rod, {}).get("itens", []):
            try:
                nid = int(it.get("nid"))
            except (TypeError, ValueError):
                continue
            if nid in nids and it.get("corrigido") is True:
                out.setdefault(nid, []).append({
                    "rodada": rod.parent.name, "antes": it.get("antes_campos") or {},
                    "depois": it.get("depois_campos") or {},
                    "como_melhorou": (it.get("memoria") or {}).get("como_melhorou", ""),
                    "comandos": [t for t in it.get("tipos", []) if t.startswith("comando:")]})
    return out


def marcar_reincidencias(pasta, itens):
    """Chamado por rodada_comentarios.abrir: grava reincidencia no item e o antes/depois em reincidencias.json."""
    hist = historico_rodadas(itens, pasta)
    for nid, tentativas in hist.items():
        itens[nid]["reincidencia"] = {"rodadas": [t["rodada"] for t in tentativas], "o_que_passou": "",
                                      "diferenca_agora": ""}
    if hist:
        _gravar(Path(pasta) / "reincidencias.json", {str(k): v for k, v in hist.items()})
    return sorted(hist)


# ---------- 1. evidência → parecer ----------

def _campos_tx(n):
    return {k: v["value"] for k, v in n.get("fields", {}).items() if k in ("Text", "Extra")}


def parecer(pasta, A):
    """Depois da leitura de volta: parecer de cada frente reescrita = a evidência guardada com a proposta,
    amarrada ao sha256 do texto vivo, só se o vivo for exatamente o texto proposto."""
    from nebli.revisao_feedback import hash_campos, conferir
    pasta = Path(pasta)
    r = _ler(pasta / "RODADA.json", {})
    alvo = [it for it in r.get("itens", []) if it.get("corrigido") is True and it.get("reescrito")]
    notas = {n["noteId"]: n for g in _lotes([int(i["nid"]) for i in alvo]) for n in A("notesInfo", notes=g) if n}
    res = {"emitidos": [], "divergentes": [], "sem_evidencia": [], "falhas": {}}
    agora = datetime.now(timezone.utc).isoformat()
    for it in alvo:
        nid, ev = int(it["nid"]), it.get("evidencia_proposta") or {}
        vivo = _campos_tx(notas.get(nid, {}))
        if not ev.get("lacunas") and not ev.get("clareza"):
            res["sem_evidencia"].append(nid); continue
        proposto = {k: v for k, v in (ev.get("campos") or {}).items() if k in vivo}
        if not proposto or any(vivo.get(k) != v for k, v in proposto.items()):
            res["divergentes"].append(nid); continue
        p = {"lacunas": ev.get("lacunas", []), "destaques": ev.get("destaques", {}), "clareza": ev.get("clareza", ""),
             "sha256": hash_campos(vivo), "origem": "evidencia_proposta", "emitido_em": agora}
        falhas = conferir(vivo, p)
        if falhas:
            res["falhas"][nid] = falhas[:3]; continue
        it["revisao_feedback"] = p
        res["emitidos"].append(nid)
    _gravar(pasta / "RODADA.json", r)
    return res


# ---------- gate ----------

def problemas(pasta, r, A):
    """Travas do fechamento (rodadas com "fechamento": 1), usadas por rodada_comentarios.verificar."""
    pasta = Path(pasta)
    itens = [i for i in r.get("itens", []) if i.get("corrigido") is True]
    erros = []
    for it in itens:
        rc = it.get("reincidencia")
        if rc and (len(str(rc.get("o_que_passou", "")).strip()) < 40
                   or len(str(rc.get("diferenca_agora", "")).strip()) < 30):
            erros.append(f"{it['nid']}: reincidência sem o que a tentativa anterior deixou passar e a troca útil agora")
        im = (it.get("comandos_evidencias") or {}).get("imagem")
        if "comando:imagem" in it.get("tipos", []) and im and not im.get("retirado_por_davi"):
            if len(str(im.get("alvo_visivel", "")).strip()) < 20 or len(str(im.get("melhora", "")).strip()) < 20:
                erros.append(f"{it['nid']}: imagem sem alvo visível e melhora em relação à anterior")
    com_antes = [i for i in itens if i.get("cards_antes")]
    if com_antes:
        vivos = {n["noteId"]: n for g in _lotes([int(i["nid"]) for i in com_antes]) for n in A("notesInfo", notes=g) if n}
        for it in com_antes:
            novos = set(vivos.get(int(it["nid"]), {}).get("cards", [])) - set(it["cards_antes"])
            if novos and not it.get("irmao_novo"):
                erros.append(f"{it['nid']}: card irmão novo no vivo sem irmao_novo declarado {sorted(novos)[:3]}")
    if not (pasta / "FECHAMENTO.md").exists():
        erros.append("FECHAMENTO.md ausente: rodar `nebli.fechamento_comentarios relatorio <pasta>`")
    return erros


# ---------- relatório ----------

def _txt(s, n=150):
    s = re.sub(r"\s+", " ", re.sub("<[^>]*>", " ", str(s or ""))).strip()
    return s if len(s) <= n else s[:n - 1] + "…"


def relatorio(pasta, A):
    from nebli.rodada_comentarios import pendencias
    from nebli.revisao_feedback import conferir
    pasta = Path(pasta)
    r = _ler(pasta / "RODADA.json", {})
    itens = r.get("itens", [])
    nids = [int(i["nid"]) for i in itens]
    notas = {n["noteId"]: n for g in _lotes(nids) for n in A("notesInfo", notes=g) if n}
    vivas = set(pendencias(A))
    card_deck = {}

    def decks_de(cids):
        falta = [c for c in cids if c not in card_deck]
        for g in _lotes(falta):
            for c in A("cardsInfo", cards=g):
                if c and c.get("cardId"):
                    card_deck[c["cardId"]] = c["deckName"]

    decks_de([c for n in notas.values() for c in n["cards"]])
    linhas, por_nota = [], []
    for it in itens:
        nid = int(it["nid"]); n = notas.get(nid)
        vivo = _campos_tx(n) if n else {}
        dep = {k: v for k, v in (it.get("depois_campos") or {}).items() if k in ("Text", "Extra")}
        readback = "nota ausente" if not n else ("igual ao registrado" if dep and dep == vivo
                                                 else "sem registro" if not dep else "DIVERGE")
        parecer_st = "n/a"
        if it.get("reescrito"):
            f = conferir(vivo, it.get("revisao_feedback")) if n else ["nota ausente"]
            parecer_st = "ok" if not f else f[0]
        ce = it.get("comandos_evidencias") or {}
        o_que = (it.get("memoria") or {}).get("como_melhorou") or "; ".join(
            f"{k}: {v.get('motivo', '')}" for k, v in ce.items() if isinstance(v, dict)) or it.get("corrigido")
        deck = card_deck.get(n["cards"][0], "") if n and n["cards"] else ""
        reg = {"nid": nid, "deck": deck, "familia": it.get("familia", ""), "corrigido": it.get("corrigido"),
               "o_que_mudou": _txt(o_que, 300), "readback": readback, "marcacao_aberta": nid in vivas,
               "parecer": parecer_st, "reincidencia": bool(it.get("reincidencia"))}
        por_nota.append(reg)
        linhas.append(f"| {nid} | {_txt(deck.split('::')[-1], 40)} | {reg['familia']} | {_txt(o_que, 110)} | "
                      f"{readback} | {'ABERTA' if reg['marcacao_aberta'] else 'fechada'} | {parecer_st} | "
                      f"{'sim' if reg['reincidencia'] else ''} |")

    # alcance por deck: o que foi efetivamente inspecionado, de três fontes
    inspec = {}  # cid -> fonte
    for n in notas.values():
        for c in n["cards"]:
            inspec.setdefault(c, "nota comentada")
    for d in (r.get("decks_destaques") or {}).values():
        for cid, p in (d.get("avaliados") or {}).items():
            if p.get("veredito") in ("bom", "corrigido") and len(str(p.get("evidencia", "")).strip()) >= 15:
                inspec.setdefault(int(cid), "revisão de destaques")
    lat = _ler(pasta / "varredura-decisoes.json", {})
    lat_notas = [n for g in _lotes([int(x) for x in lat]) for n in A("notesInfo", notes=g) if n] if lat else []
    for n in lat_notas:
        for c in n["cards"]:
            inspec.setdefault(c, "varredura lateral")
    decks_de(list(inspec))
    nomes = sorted({card_deck[c] for c in inspec if c in card_deck})
    por_deck, dlin = [], []
    for nome in nomes:
        q = '"deck:' + nome.replace('"', '\\"') + '" -"deck:' + nome.replace('"', '\\"') + '::*"'
        todos = set(A("findCards", query=q))
        vistos = {c for c in inspec if card_deck.get(c) == nome}
        fontes = {}
        for c in vistos:
            fontes[inspec[c]] = fontes.get(inspec[c], 0) + 1
        tot = len(todos) or len(vistos)
        alcance = "deck inteiro" if todos and todos <= vistos else f"parcial: {len(vistos)}/{tot}"
        por_deck.append({"deck": nome, "cards": tot, "inspecionados": len(vistos), "fontes": fontes, "alcance": alcance})
        dlin.append(f"| {nome} | {len(vistos)}/{tot} ({100 * len(vistos) // max(tot, 1)}%) | "
                    f"{', '.join(f'{k} {v}' for k, v in sorted(fontes.items()))} | {alcance} |")

    abertas = [p["nid"] for p in por_nota if p["marcacao_aberta"]]
    diverg = [p["nid"] for p in por_nota if p["readback"] not in ("igual ao registrado",)]
    sem_par = [p["nid"] for p in por_nota if p["parecer"] not in ("ok", "n/a")]
    md = [f"# Fechamento — {pasta.name}", "",
          f"Gerado {datetime.now().strftime('%d/%m/%Y %H:%M')} lendo o Anki. Marcação retirada não prova inspeção do deck:"
          " o alcance por deck abaixo conta só cards com registro de inspeção nesta rodada.", "",
          f"- Notas: {len(por_nota)} · marcação ainda aberta: {len(abertas)} · leitura de volta fora do registrado: "
          f"{len(diverg)} · frente reescrita sem parecer válido: {len(sem_par)}",
          f"- Reincidências: {sum(p['reincidencia'] for p in por_nota)}", "",
          "## Por nota", "", "| nid | deck | família | o que mudou | no Anki | marcação | parecer | reincidência |",
          "|---|---|---|---|---|---|---|---|", *linhas, "",
          "## Alcance por deck", "", "| deck | inspecionados | fontes | alcance |", "|---|---|---|---|", *dlin, ""]
    (pasta / "FECHAMENTO.md").write_text("\n".join(md), encoding="utf-8")
    _gravar(pasta / "fechamento.json", {"por_nota": por_nota, "por_deck": por_deck})
    return {"notas": len(por_nota), "abertas": abertas, "readback_fora": diverg, "sem_parecer": sem_par,
            "decks": [(d["deck"], d["alcance"]) for d in por_deck]}


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    if len(a) != 2 or a[0] not in ("parecer", "relatorio"):
        print(__doc__); return 2
    from nebli.decks import Anki
    A = Anki()
    if a[0] == "parecer":
        res = parecer(a[1], A)
        print(f"pareceres emitidos {len(res['emitidos'])}; texto vivo ≠ proposto {res['divergentes'][:8]}; "
              f"sem evidência {res['sem_evidencia'][:8]}; evidência reprovada {dict(list(res['falhas'].items())[:4])}")
        return 0 if not (res["divergentes"] or res["sem_evidencia"] or res["falhas"]) else 1
    res = relatorio(a[1], A)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
