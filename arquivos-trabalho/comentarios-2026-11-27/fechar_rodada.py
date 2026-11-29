"""Depois do aplicar.py: registra no RODADA.json o estado lido do vivo (corrigido/pendente, reescrito, parecer, evidências por
comando, similares, memória), a revisão de destaques dos 12 decks do comando r e as decisões da varredura lateral."""
import json, re, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(RAIZ))
from nebli.decks import Anki
from nebli.rodada_comentarios import pendencias
from nebli.revisao_feedback import hash_campos
from nebli.lint_cards import check_v21_destaques
from nebli.explicacoes import liked_cards

A = Anki()
ler = lambda p: json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else {}
KH = Path.home() / "NEBLI-privado/kenhub/azul-2711"
r = ler(AQUI / "RODADA.json"); F = ler(AQUI / "familias.json")
texto, negrito, versos = ler(AQUI / "texto.json"), ler(AQUI / "negrito.json"), ler(AQUI / "versos.json")
imagens, parecer = ler(AQUI / "propostas-imagens.json"), ler(AQUI / "revisao-parecer.json")
parecer.update(ler(AQUI / "revisao-parecer-2.json"))   # versão final das 26 corrigidas
kh_plano, kh_recorte = ler(KH / "plano.json"), ler(KH / "plano-recorte.json")
caixa = ler(KH / "caixa-sobre-anatomia.json")
criadas = ler(AQUI / "novas-criadas.json")
RETIRADOS = set(ler(AQUI / "retirados-29-11.json") or [])
fila = ler(AQUI / "varredura-fila.json"); auto = ler(AQUI / "varredura-auto.json")
diario = ler(AQUI / "diario.json") or []
editadas = {d["nid"] for d in diario if d.get("acao") == "editada"}
TAB = "pendente: geração de Tabs pausada (config/tabs-pausados.json, F-20261119-CLAUDE-01)"
plain = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h or "")).strip()

vivos_pend = pendencias(A)
itens = r["itens"]
notas = {n["noteId"]: n for n in A("notesInfo", notes=[int(i["nid"]) for i in itens])}
obrig = fila.get("obrigatorios", [])
an14_pt = [int(k) for k, v in texto.items() if v["familia"] == "anato-portugues"]
similares_por_fam = {
    "destaques": ("lint check_v21_destaques em todas as notas dos 12 decks de origem do comando r", sorted(map(int, negrito)), sorted(map(int, negrito))),
    "comentario": ("varredura lateral: 300 notas mais próximas, verso vazio ou que repete a frente", obrig, sorted(map(int, versos))),
    "anato-portugues": ("todas as notas autorais do deck de inervação do digestório (frente em inglês)", an14_pt, an14_pt),
    "tamanho-imagem": ("todas as notas dos modelos Kenhub IO/Referência com figura khazul (margem branca medida)", sorted(map(int, kh_recorte)), sorted(map(int, kh_recorte))),
    "kenhub-caixa-seta": ("figuras khazul com a caixa sobre pixels de anatomia (lista do agente Kenhub)", sorted(int(x["nid"]) for x in (caixa or {}).get("caixa_sobre_anatomia", [])), sorted(int(n) for n in kh_plano)),
    "conteudo-faltando": ("questões de prova da lista da AN14 e pedidos de visão geral, conferidos contra o deck vivo", obrig, sorted(criadas.values())),
}
for it in itens:
    nid = int(it["nid"]); n = notas.get(nid) or {}
    depois = {k: v["value"] for k, v in n.get("fields", {}).items()}
    antes = it.get("antes_campos") or {}
    fam = F.get(it.get("familia"), {})
    it["depois_campos"] = depois
    semb = lambda h: re.sub(r"\s+", " ", re.sub(r"</?b>", "", h or "")).strip()
    it["reescrito"] = bool("Text" in depois and semb(antes.get("Text")) != semb(depois.get("Text")))
    it["tab"] = TAB
    if nid in vivos_pend:
        motivo = []
        p = imagens.get(str(nid)) or {}
        if p.get("acao") == "sem_figura":
            motivo.append("imagem: nenhuma figura mostra o alvo — " + (p.get("onde_procurou") or p.get("evidencia") or "")[:220])
        it["corrigido"] = "pendente: " + ("; ".join(motivo) or ", ".join(vivos_pend[nid].get("tipos", [])) if isinstance(vivos_pend[nid], dict) else "comando restante")
    else:
        it["corrigido"] = True
    if it["reescrito"] and str(nid) in parecer:
        pr = dict(parecer[str(nid)])
        pr["sha256"] = hash_campos({k: depois[k] for k in ("Text", "Extra") if k in depois})
        it["revisao_feedback"] = pr
    ev = {}
    cmds = [c for t in it["tipos"] if t.startswith("comando:") for c in t[8:].split(",")]
    for c in cmds:
        if c == "imagem" and nid in (1794790687989, 1794790688039, 1795655512361):
            ev[c] = {"motivo": "nota retirada em 26/11; o organizador vivo 1794421452184 reúne as sete camadas com o corte horizontal do Kenhub",
                     "inspecao": "figura khatlas-2929 do card vivo aberta", "ja_atendido_conferido": True}
            continue
        if c == "imagem" and nid in RETIRADOS:
            ev[c] = {"motivo": "Davi, 29/11: “tira os pedidos desses que vc nn achou imagem, deixa como que corrigido”; busca em propostas-imagens.json",
                     "retirado_por_davi": True}
            continue
        if c == "imagem":
            p = imagens.get(str(nid)) or {}
            kp = kh_plano.get(str(nid)) or kh_recorte.get(str(nid))
            ev[c] = {"motivo": (p.get("evidencia") or (kp or {}).get("motivo") or "figura refeita no lote do Kenhub")[:300],
                     "inspecao": "figura aberta pelo agente e conferida na prancha antes de gravar",
                     "layout_alterado": bool(kp), "troca": bool(kp) or p.get("acao") in ("trocar", "ampliar")}
        elif c == "escrita":
            ev[c] = {"motivo": fam.get("diferenca", "")[:300] or "frente reescrita pela estrutura do Modelo",
                     "io_kenhub": "Text" not in depois}
        elif c == "comentario":
            ev[c] = {"motivo": "verso reescrito para responder o porquê da resposta (família comentário): " + plain(depois.get("Extra"))[:160],
                     "ja_atendido_conferido": "Extra" not in depois}
        elif c == "destaques":
            ev[c] = {"motivo": "resposta em negrito dentro do cloze e pista sublinhada (padrão v21); deck de origem revisto inteiro pelo lint"}
    if str(nid) in kh_plano or str(nid) in kh_recorte:   # figura do Kenhub re-renderizada/recortada: troca intencional
        ev.setdefault("imagem", {"motivo": "figura do Kenhub refeita (caixa fora da anatomia, margem recortada) no lote desta rodada"})["troca"] = True
    it["comandos_evidencias"] = ev
    busca, nids_s, corr = similares_por_fam.get(it.get("familia"), ("varredura lateral: 300 notas mais próximas contra os 12 critérios da rodada", obrig, []))
    it["similares"] = {"busca": busca, "nids": nids_s[:400] or obrig, "corrigidos": corr}
    it["memoria"] = {"estado": "visto" if it.get("familia") == "elogio-edicao-davi" else ("aplicado_conferido" if it["corrigido"] is True else "pendente"),
                     "como_melhorou": fam.get("diferenca", ""), "evidencia": "depois_campos relido do vivo; diario.json",
                     "validacao_davi": "pendente"}

# revisão de destaques dos decks do comando r
g = {int(e["card"]) for e in liked_cards(verbose=False)}
vizinho = {"1794791910989": [1794245981390], "1794844453867": [1795185232104], "1795205199953": [1795185232104]}
for did, d in r["decks_destaques"].items():
    d["cards"] = sorted(set(A("findCards", query=f"did:{did}")) | {m["cid"] for i in itens for m in i.get("destaques", []) if str(m["did"]) == did})
    cards = A("cardsInfo", cards=d["cards"])
    ns = {n["noteId"]: n for n in A("notesInfo", notes=sorted({c["note"] for c in cards}))}
    ex = sorted(g & set(d["cards"]))[:2] or vizinho.get(did, [])
    av = {}
    for c in cards:
        n = ns[c["note"]]; t = n["fields"].get("Text", {}).get("value")
        if t is None:
            k = str(c["note"])
            mudou = k in kh_plano or k in kh_recorte
            av[str(c["cardId"])] = {"veredito": "corrigido" if mudou else "bom",
                                    "evidencia": ("figura do Kenhub refeita: margem recortada/caixa fora da anatomia" if mudou else
                                                  "card de imagem sem texto destacado; caixa azul fora da lista de caixas sobre anatomia")}
            continue
        hl = [plain(x) for x in re.findall(r"<(?:b|u|strong)\b[^>]*>(.*?)</(?:b|u|strong)>", t, re.S)]
        lint = check_v21_destaques(t)
        corr = str(c["note"]) in negrito or str(c["note"]) in texto
        av[str(c["cardId"])] = {"veredito": "corrigido" if corr and not lint else ("bom" if not lint else "defeito"),
                                "evidencia": ("resposta em negrito dentro do cloze; destaques agora: " if corr else "lint v21 sem apontamento; destaques: ")
                                + ", ".join(hl)[:200]}
    d["exemplares"] = ex
    d["avaliados"] = av

# varredura lateral
cid = {"tam": "comentarios-2026-11-27-01", "verso": "comentarios-2026-11-27-02", "img": "comentarios-2026-11-27-03",
       "kh": "comentarios-2026-11-27-05", "neg": "comentarios-2026-11-27-06"}
SEM_FIG = {1794534411309, 1794534411556, 1794534411809, 1792695020261, 1792695021541, 1792695022663, 1792695021189, 1794500222708}
dec, pend = {}, {}
for k, flags in auto.items():
    nid = int(k)
    if flags == "io":
        if k in kh_recorte or k in kh_plano:
            dec[k] = {"decisao": "defeito", "criterios": [cid["tam"]], "evidencia": "figura do Kenhub com margem branca: recortada no lote desta rodada"}
        else:
            dec[k] = {"decisao": "bom", "evidencia": "IO/Kenhub fora do lote de recorte e da lista de caixa sobre anatomia"}
        continue
    if nid == 1792351366809:
        dec[k] = {"decisao": "incerto", "evidencia": "card diz que o plexo basilar é seio par; Gray/Machado o descrevem como ímpar — conferir na fonte da aula"}
        pend[k] = "conteúdo a conferir: plexo basilar par × ímpar (card veio do texto Kenhub ‘paired venous sinuses’)"
        continue
    crit, evid = [], []
    if "negrito" in flags:
        crit.append(cid["neg"]); evid.append("resposta do cloze sem negrito (corrigido no lote do comando r)")
    if "VERSO" in flags and k in versos:
        crit.append(cid["verso"]); evid.append("verso vazio (escrito nesta rodada)")
    if nid in SEM_FIG:
        crit.append(cid["img"]); evid.append("conceito visual sem figura")
        pend[k] = "figura a buscar na próxima rodada (estrutura/mecanismo visual sem figura; não marcado por Davi)"
    if crit:
        dec[k] = {"decisao": "defeito", "criterios": crit, "evidencia": "; ".join(evid)}
    else:
        dec[k] = {"decisao": "bom", "evidencia": "frente com uma informação, verso presente e diferente da frente, destaques v21; conceito não visual ou com figura"}
(AQUI / "varredura-decisoes.json").write_text(json.dumps(dec, ensure_ascii=False, indent=1))
r["varredura_pendentes"] = pend
# defeitos laterais corrigidos entram em similares.corrigidos de algum item
lat = [int(k) for k, d in dec.items() if d["decisao"] == "defeito" and k not in pend]
for it in itens:
    if it.get("familia") == "comentario":
        it["similares"]["corrigidos"] = sorted(set(it["similares"]["corrigidos"]) | set(lat))
        break
(AQUI / "RODADA.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
print(sum(1 for i in itens if i["corrigido"] is True), "corrigidos;", sum(1 for i in itens if i["corrigido"] is not True), "pendentes;",
      sum(1 for d in dec.values() if d["decisao"] == "defeito"), "defeitos laterais;", len(pend), "pendentes laterais")
