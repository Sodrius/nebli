# -*- coding: utf-8 -*-
"""Monta spec.py da 55 a partir das partes em plan/ (cabecalho, associadas, copias de acervo, autorais)."""
import json, pathlib, sys

H = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(H))
from plan import s0_header as S0, s1_sh as S1, s2_ak as S2, s2_osler as SO, s3_autorais as S3, s3b_organizadores as S3B

CENTRAIS = {"au-sequencia-diagnostica", "au-koh-queratina", "au-nanquim-contraste", "au-sabouraud-mycosel", "au-septo-filo", "org-dimorfismo-termico", "au-tubo-germinativo", "au-clamidoconidio-fuba", "au-urease-indicador", "au-cim-cfm"}
from plan import s4_reescrever as S4
V5 = json.loads((H / "plan" / "s5_revisao.json").read_text(encoding="utf-8"))
S0.RETIRADOS = list(S0.RETIRADOS) + V5["ret"]
S0.RETIRADOS_ASSOCIADAS = [str(x) for x in S0.RETIRADOS_ASSOCIADAS] + V5["ret_sh"]
for _a in list(S3.A) + list(S3B.O):  # 04/12: correcoes do revisor unico (revisao.json)
    _a.update(V5["corr"].get(_a["key"], {}))
_lam = {b: next(a["lam"] for a in list(S3.A) + list(S3B.O) if a["bloco"].endswith(b)) for b in {n[1] for n in V5["novos"]}}
_blo = {b: next(a["bloco"] for a in list(S3.A) + list(S3B.O) if a["bloco"].endswith(b)) for b in _lam}
for _k, _b, _l, _it, _tx, _ex in V5["novos"]:
    S3B.O.append({"key": _k, "text": _tx, "extra": _ex, "itens": _it, "cod": "A-aula", "bloco": _blo[_b], "alvo": _k, "lam": _l if _l is not None else _lam[_b],
                  "motivo": "falta apontada pelo revisor", "porque": "", "lacuna": "o revisor nao achou card que faca lembrar o item", "modelo": "", "anti": "", "tipo": ""})
S0.DUPLICACAO = {k: v for k, v in S0.DUPLICACAO.items() if k not in S0.RETIRADOS}
VISTAS = json.loads((H / "imagens-vistas.json").read_text(encoding="utf-8"))

L = [S0.HEADER, "\nCARDS = [\n"]

L.append(" # --- copias NEBLI vivas de outras aulas de micologia, puxadas para este deck (F-20261127-CLAUDE-01) ---\n")
for nid, cor, bloco, alvo, lam, motivo, itens in S1.S:
    if str(nid) in [str(x) for x in S0.RETIRADOS_ASSOCIADAS]:
        continue
    L.append(f" sh({nid}, {cor!r}, {bloco!r}, {alvo!r}, {lam}, {motivo!r}, itens={itens!r}),\n")

L.append("\n # --- copias novas de acervo (AnKing e externos) ---\n")
for t in S2.K:
    key, nid, cod, bloco, alvo, lam, motivo, itens, origem = t
    if key in S0.RETIRADOS:
        continue
    org = f", origin={origem!r}" if origem else ""
    # Osler Basic nao tem campo Text: entra com o Text/Extra remontados em plan/s2_osler.py (ver plan/gerar_sh_ak.py)
    ob = SO.O.get(key)
    rem = f", text={ob['text']!r}, extra={ob['extra']!r}" if ob else ""
    L.append(f" ak({key!r}, {nid}, {cod!r}, {bloco!r}, {alvo!r}, {lam}, {motivo!r}, itens={itens!r}{org}{rem}),\n")

L.append("\n # --- autorais: a sequencia do laboratorio e o par colonia + estrutura (o que nenhum acervo cobra) ---\n")
for a in S3.A:
    if a["key"] in S0.RETIRADOS:
        continue
    _t = f"ORG({a['text']!r})" if a['key'].startswith('org-') and 'data-nebli-organizacao' not in a['text'] and a['key'] not in V5['frases'] else repr(a['text'])
    _o = ", organizador=True, organizacao_preferencia_davi=True" if a['key'].startswith('org-') and a['key'] not in V5['frases'] else ""
    L.append(f" au({a['key']!r}, {_t},\n    {('V-pilar' if a['key'] in CENTRAIS else 'A-aula')!r}, {a['bloco']!r}, {a['alvo']!r}, {a['lam']}, {a['motivo']!r},\n"
             f"    extra={a['extra']!r}, itens={a['itens']!r}, porque_no_card={a['porque']!r}{_o},\n"
             f"    lacuna={a['lacuna']!r}, modelo={a['modelo']!r}, anti={a['anti']!r}, tipo={a['tipo']!r}),\n")

for a in S3B.O:
    if a["key"] in S0.RETIRADOS:
        continue
    _w = repr(a['text']) if ('data-nebli-organizacao' in a['text'] or not a['key'].startswith('org-') or a['key'] in V5['frases']) else f"ORG({a['text']!r})"
    _og = "organizador=True, organizacao_preferencia_davi=True, " if a['key'].startswith('org-') and a['key'] not in V5['frases'] else ""
    L.append(f" au({a['key']!r}, {_w},\n    {a['cod']!r}, {a['bloco']!r}, {a['alvo']!r}, {a['lam']}, {a['motivo']!r},\n"
             f"    extra={a['extra']!r}, itens={a['itens']!r}, porque_no_card={a['porque']!r}, {_og}\n"
             f"    lacuna={a['lacuna']!r}, modelo={a['modelo']!r}, anti={a['anti']!r}, tipo={a['tipo']!r}),\n")
L.append("]\n\nfinalizar(CARDS, HERE, BUSCA)\n\n")
L.append("VERSO = {}\nfor c in CARDS:\n    if c['key'] in VERSO and c['kind'] != 'autoral':\n"
         "        c['extra_add'] = VERSO[c['key']] + ('<br>' + c['extra_add'] if c.get('extra_add') else '')\n")
L.append("DUPLICACAO = " + json.dumps(S0.DUPLICACAO, ensure_ascii=False) + "\nfor _k, _v in DUPLICACAO.items():\n    next(c for c in CARDS if c['key'] == _k)['duplicacao_ok'] = _v\n")
L.append("IMAGENS_VISTAS = " + json.dumps({k: v["mostra"] for k, v in VISTAS.items()}, ensure_ascii=False, indent=1) + "\n")
L.append("MEDIA['mi55-blastomyces-foto.jpg'] = 'img/mi55-blastomyces-foto.jpg'\n")
for _n in ("mi55-ecto-endo.png", "mi55-canis-gypseum.png", "mi55-histoplasma-estalagmosporo-v2.png", "mi55-dermatofito-koh-v2.png", "mi55-levedura-base-larga-v2.png"):
    L.append(f"MEDIA[{_n!r}] = {'img/' + _n!r}\n")
L.append("REVISAO = {}\nREESCREVER = {}  # 04/12 (v22): copia de acervo entra como e; a reescrita de forma da v21 saiu\n")
L.append('ESCOPO = {"objetivo": "identificar um fungo no laboratorio: da colheita ao nome e a escolha do antifungico",\n'
         ' "centrais": [("sequencia diagnostica", "au-sequencia-diagnostica", "au-koh-queratina", "au-nanquim-contraste", "au-sabouraud-mycosel"),\n'
         '              ("leitura morfologica", "au-septo-filo", "org-micelio-tres-tipos", "org-dimorfismo-termico"),\n'
         '              ("provas que nomeiam a levedura", "org-identificacao-leveduras", "au-tubo-germinativo", "au-clamidoconidio-fuba", "au-urease-indicador"),\n'
         '              ("antifungigrama", "au-cim-cfm", "org-alvo-por-classe")],\n'
         ' "exemplos": ["au-aspergillus-vesicula", "au-penicillium-pincel", "au-rhizopus-rizoide", "au-malassezia-lipofilica",\n'
         '              "org-microsporum-canis-gypseum", "org-trichophyton-duas-especies", "au-sporothrix-margarida",\n'
         '              "au-histoplasma-estalagmosporo", "au-paracoccidioides-roda"],\n'
         ' "outras_aulas": ["43 Biologia geral dos fungos", "44 Micoses superficiais e cutaneas", "48 Micoses subcutaneas",\n'
         '                  "50 Micoses sistemicas", "63 Resposta imune a virus e fungos"]}\n')
L.append("CARDS.sort(key=lambda c: int(_re.search(r'\\d+', c['evid']).group()))\n")

(H / "spec.py").write_text("".join(L), encoding="utf-8")
print("spec.py escrito:", sum(1 for x in L if x.startswith((" sh(", " ak(", " au("))), "cards")
