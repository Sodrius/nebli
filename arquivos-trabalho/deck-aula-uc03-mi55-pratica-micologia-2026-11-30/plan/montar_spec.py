# -*- coding: utf-8 -*-
"""Monta spec.py da 55 a partir das partes em plan/ (cabecalho, associadas, copias de acervo, autorais)."""
import json, pathlib, sys

H = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(H))
from plan import s0_header as S0, s1_sh as S1, s2_ak as S2, s2_osler as SO, s3_autorais as S3, s3b_organizadores as S3B

CENTRAIS = {"au-sequencia-diagnostica", "au-koh-queratina", "au-nanquim-contraste", "au-sabouraud-mycosel", "au-septo-filo", "org-dimorfismo-termico", "au-tubo-germinativo", "au-clamidoconidio-fuba", "au-urease-indicador", "au-cim-cfm"}
from plan import s4_reescrever as S4
VISTAS = json.loads((H / "imagens-vistas.json").read_text(encoding="utf-8"))

L = [S0.HEADER, "\nCARDS = [\n"]

L.append(" # --- copias NEBLI vivas de outras aulas de micologia, puxadas para este deck (F-20261127-CLAUDE-01) ---\n")
for nid, cor, bloco, alvo, lam, motivo, itens in S1.S:
    if str(nid) in S0.RETIRADOS_ASSOCIADAS:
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
    _t = f"ORG({a['text']!r})" if a['key'].startswith('org-') else repr(a['text'])
    _o = ", organizador=True, organizacao_preferencia_davi=True" if a['key'].startswith('org-') else ""
    L.append(f" au({a['key']!r}, {_t},\n    {('V-pilar' if a['key'] in CENTRAIS else 'A-aula')!r}, {a['bloco']!r}, {a['alvo']!r}, {a['lam']}, {a['motivo']!r},\n"
             f"    extra={a['extra']!r}, itens={a['itens']!r}, porque_no_card={a['porque']!r}{_o},\n"
             f"    lacuna={a['lacuna']!r}, modelo={a['modelo']!r}, anti={a['anti']!r}, tipo={a['tipo']!r}),\n")

for a in S3B.O:
    if a["key"] in S0.RETIRADOS:
        continue
    L.append(f" au({a['key']!r}, ORG({a['text']!r}),\n    {a['cod']!r}, {a['bloco']!r}, {a['alvo']!r}, {a['lam']}, {a['motivo']!r},\n"
             f"    extra={a['extra']!r}, itens={a['itens']!r}, porque_no_card={a['porque']!r}, organizador=True, organizacao_preferencia_davi=True,\n"
             f"    lacuna={a['lacuna']!r}, modelo={a['modelo']!r}, anti={a['anti']!r}, tipo={a['tipo']!r}),\n")
L.append("]\n\nfinalizar(CARDS, HERE, BUSCA)\n\n")
L.append("VERSO = {}\nfor c in CARDS:\n    if c['key'] in VERSO and c['kind'] != 'autoral':\n"
         "        c['extra_add'] = VERSO[c['key']] + ('<br>' + c['extra_add'] if c.get('extra_add') else '')\n")
L.append("DUPLICACAO = " + json.dumps(S0.DUPLICACAO, ensure_ascii=False) + "\nfor _k, _v in DUPLICACAO.items():\n    next(c for c in CARDS if c['key'] == _k)['duplicacao_ok'] = _v\n")
L.append("IMAGENS_VISTAS = " + json.dumps({k: v["mostra"] for k, v in VISTAS.items()}, ensure_ascii=False, indent=1) + "\n")
L.append("MEDIA['mi55-blastomyces-foto.jpg'] = 'img/mi55-blastomyces-foto.jpg'\n")
L.append("REVISAO = {}\nREESCREVER = " + repr(S4.R) + "\nREESCRITA_MOTIVOS.update({k: {c: 'forma: lacuna de ate 3 palavras e destaque fora da lacuna (v21), sem mudar o fato' for c in ('Text','Extra')} for k in REESCREVER})\n")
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
