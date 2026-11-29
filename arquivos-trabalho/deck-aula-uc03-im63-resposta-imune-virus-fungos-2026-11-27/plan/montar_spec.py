# -*- coding: utf-8 -*-
"""Monta spec.py a partir das partes em plan/ (cabecalho, sh, ak, autorais, organizadores)."""
import pathlib, sys, json
H = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(H))
from plan import s0_header as S0, s1_autorais_virus as A1, s2_autorais_fungos as A2
from plan import s3_sh as S3, s4_ak as S4, s5_org_virus as O1, s6_org_fungos as O2, s7_extra as S7X, s8_faltantes as S8, s10_sim_alta as S10
try:
    from plan import s7_ak_secoes as S7
    AK_EXTRA = S7.K
except ImportError:
    AK_EXTRA = []

VISTAS = {
 "im63n-curva-temporal.png": "grafico da lamina 20 (Janeway): IFN-alfa/beta, TNF e IL-12 sobem nos dias 1-3, a morte por NK vem no dia 3-4 e a morte por celula T so no dia 7, com o titulo viral caindo depois; figura aberta e conferida",
 "im63n-via-mhc1.jpeg": "esquema da lamina 26: cada etapa da via do MHC I com o virus que a bloqueia (proteassoma EBV e CMV, TAP do HSV, retencao no RE por adenovirus e CMV, remocao pelo CMV, isca do CMV murino); figura aberta e conferida",
 "im63n-influenza-virion.png": "corte do virion de influenza da lamina 33, com hemaglutinina e neuraminidase na superficie e os oito segmentos nomeados; figura aberta e conferida",
 "im63n-variabilidade-ha-na.png": "grafico da lamina 34: HA1 (69%) e NA (61%) tem a maior variacao de aminoacidos entre as proteinas do virus; figura aberta e conferida",
 "im63n-parede-doce.png": "esquema da lamina 58: as camadas de acucar da parede fungica (alfa e beta-glucana, quitina, galactomanana, manose) sobre a membrana plasmatica; figura aberta e conferida",
 "im63n-prr-fungo.png": "quadro da lamina 61 (Wuthrich): cada PAMP fungico com o receptor que o le (dectina-1, dectina-2, Mincle, receptor de manose, TLRs), a via de sinalizacao, a citocina e o subtipo de T gerado; figura aberta e conferida",
 "im63n-inata-adaptativa-fungo.png": "esquema da lamina 65: o circuito completo da resposta antifungica, do reconhecimento na mucosa ao linfonodo e de volta, com Th1, Th2 e Treg; figura aberta e conferida",
 "im63n-tlr2-treg.png": "esquema da lamina 67: TLR2 levando a Treg e Th2 por IL-10 e TGF-beta, enquanto TLR4 leva a Th1 e dectina-1 a Th17; figura aberta e conferida",
 "im63n-granuloma-pulmao.png": "histologia da lamina 70: dois granulomas no pulmao em HE, com a coroa de linfocitos em volta dos macrofagos; figura aberta e conferida",
 "im63n-subtipos-t-fungo.png": "quadro da lamina 75 (Verma): CD8 e os quatro subtipos de CD4 com suas citocinas e contra quais fungos protegem ou pioram; figura aberta e conferida",
 "im63n-inflamassoma-nod2.png": "esquema da lamina 51: a mesma bacteria do fagossomo lida por NOD2 e por NALP3, com NF-kB de um lado e caspase-1 com IL-1beta do outro; figura aberta e conferida",
}

L = [S0.HEADER, "\nCARDS = [\n"]

L.append(" # --- copias NEBLI vivas de outras aulas, puxadas para este deck (F-20261127-CLAUDE-01) ---\n")
for nid, cor, bloco, alvo, lam, motivo, itens in list(S3.S) + list(S7X.SH) + list(S10.SH):
    L.append(f" sh({nid}, {cor!r}, {bloco!r}, {alvo!r}, {lam}, {motivo!r}, itens={itens!r}),\n")

L.append("\n # --- copias novas do AnKing ---\n")
for t in list(S4.K) + list(S7X.K) + list(S10.K) + list(AK_EXTRA):
    key, nid, cod, bloco, alvo, lam, motivo, itens = t[:8]
    org = f", origin={t[8]!r}" if len(t) > 8 and t[8] else ""
    extra = f", extra_add={t[9]!r}" if len(t) > 9 and t[9] else ""
    L.append(f" ak({key!r}, {nid}, {cod!r}, {bloco!r}, {alvo!r}, {lam}, {motivo!r}, itens={itens!r}{org}{extra}),\n")

L.append("\n # --- autorais: o fio da aula (o porque que nenhum card de acervo diz) ---\n")
for a in list(A1.A) + list(A2.A) + list(S8.A):
    L.append(f" au({a['key']!r}, {a['text']!r},\n    {a['cod']!r}, {a['bloco']!r}, {a['alvo']!r}, {a['lam']}, {a['motivo']!r},\n"
             f"    extra={a['extra']!r}, itens={a['itens']!r}, porque_no_card={a['porque']!r},\n"
             f"    lacuna={a['lacuna']!r}, busca={a['lacuna']!r}),\n")

L.append("\n # --- organizadores das listas da aula (gate o1: um card traz todos os elementos) ---\n")
for o in list(O1.O) + list(O2.O):
    lac = ('busca por item em AnKing e em todos os acervos: os cards achados ensinam os elementos um a um, '
           'nenhum os reune num quadro como a aula faz (organizador exigido pelo gate o1)')
    import re as _r
    corpo = _r.sub(r"\s+", " ", _r.sub(r"<[^>]+>", " ", _r.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", o["text"]))).strip()
    pq = " ".join(corpo.split()[:12])
    L.append(f" au({o['key']!r}, ORG({o['text']!r}),\n    {o['cod']!r}, {o['bloco']!r}, {o['alvo']!r}, {o['lam']}, {o['motivo']!r},\n"
             f"    extra={o['extra']!r}, itens={o['itens']!r}, organizador=True, organizacao_preferencia_davi=True, porque_no_card={pq!r},\n"
             f"    lacuna={lac!r}, busca={lac!r}),\n")

L.append("]\n\nITENS_EXTRA = " + repr(S8.ITENS_EXTRA) + "\n")
L.append("for _c in CARDS:\n    for _i in ITENS_EXTRA.get(_c[\"key\"], []):\n        if _i not in _c.setdefault(\"itens\", []):\n            _c[\"itens\"].append(_i)\n\nfinalizar(CARDS, HERE, BUSCA)\n\nVERSO = {}\nREVISAO = {}\n")
L.append("IMAGENS_VISTAS = " + repr(VISTAS) + "\n")
L.append('ESCOPO = {"objetivo": "como o sistema imune responde a virus (IFN tipo I, NK, CTL, anticorpo) e a fungos (parede de acucares, '
         'Th1/Th17 x Th2/Treg), e como cada um escapa",\n          "centrais": [], "exemplos": ["influenza e variacao antigenica", '
         '"paracoccidioidomicose"], "outras_aulas": ["hipersensibilidade 64", "imunidade de mucosas 67", "imunologia dos tumores 81", '
         '"micoses 43-50", "virologia 57-59"]}\n')
L.append('ESCOPO["centrais"] = [["nucleo da aula"] + [c["key"] for c in CARDS if c["kind"] != "compartilhado" '
         'and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]]\n')
L.append('CARDS.sort(key=lambda c: int(_re.search(r"\\d+", c["evid"]).group()))\n')
(H / "spec.py").write_text("".join(L), encoding="utf-8")
print("spec.py escrito:", sum(1 for x in L if x.startswith(" sh(") or x.startswith(" ak(") or x.startswith(" au(")), "cards")
