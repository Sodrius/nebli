# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from plan import p0_meta as M, p1_lam_virus as LV, p2_lam_fungos as LF, p3_transcricao as TR, p4_provas as PR, p5_apostila_livro as AL
H = pathlib.Path(__file__).parent.parent

itens = []
def add(**kw): itens.append(kw)

for t in LV.I + LF.I:
    n, bloco, tipo, saber, porque = t[0], t[1], t[2], t[3], t[4]
    e = {"elementos": t[5]} if len(t) > 5 else {}
    add(id=f"L{n}", fonte="lamina", ref=str(n), arquivo="F5", paginas=[n], bloco=bloco, tipo=tipo, saber=saber, porque=porque, fora="", **e)
for t in TR.I:
    f, n, bloco, tipo, saber, porque = t[0], t[1], t[2], t[3], t[4], t[5]
    e = {"elementos": t[6]} if len(t) > 6 else {}
    add(id=f"{f}p{n}", fonte="transcricao", ref=f"{f}, p. {n}", arquivo=f, paginas=[n], bloco=bloco, tipo=tipo, saber=saber, porque=porque, fora="", **e)
for t in PR.I:
    f, n, suf, bloco, tipo, saber, porque = t[0], t[1], t[2], t[3], t[4], t[5], t[6]
    e = {"elementos": t[7]} if len(t) > 7 else {}
    add(id=f"{f}p{n}-{suf}", fonte="prova", ref=f"{f} p. {n}, questao {suf}", arquivo=f, paginas=[n], bloco=bloco, tipo=tipo, saber=saber, porque=porque, fora="", **e)
for t in AL.I:
    f, n, suf, bloco, tipo, fonte, saber, porque = t[0], t[1], t[2], t[3], t[4], t[5], t[6], t[7]
    e = {"elementos": t[8]} if len(t) > 8 else {}
    add(id=f"{f}p{n}-{suf}", fonte=fonte, ref=f"{f}, p. {n}", arquivo=f, paginas=[n], bloco=bloco, tipo=tipo, saber=saber, porque=porque, fora="", **e)

LAM_SEM = {1: "capa da aula", 12: "divisoria do bloco de virus", 32: "titulo da secao da influenza",
 35: "titulo do resumo da evasao", 37: "repete L36", 38: "repete L36", 39: "repete L36",
 42: "repete L2", 43: "repete L3", 44: "repete L4", 45: "repete L5", 46: "repete L6", 47: "repete L7",
 48: "repete L8", 49: "repete L9", 50: "repete L10", 52: "repete L11", 53: "divisoria do bloco de fungos",
 79: "titulo da secao da paracoccidioidomicose"}

F62 = {2:"repete L4",4:"repete L2",6:"repete L3",8:"repete L4",10:"repete L5",11:"repete L6",12:"repete L6",
 16:"repete L8",22:"repete L11",25:"repete L13",28:"repete L14",29:"repete L15",30:"repete L15",31:"repete L16",
 33:"repete L17",34:"repete L17",35:"repete L18",36:"repete L18",40:"repete L20",44:"repete L22",46:"repete L23",
 47:"repete L24",49:"repete L25",50:"repete L25",51:"repete L26",52:"repete L26",53:"repete L28",55:"repete L28",
 57:"repete L29",58:"repete L29",60:"repete L30",61:"repete L31",68:"repete L36",69:"repete L36",70:"repete L36",72:"repete L40"}
F3P = {2:"repete L54",6:"repete L3",8:"repete L4",10:"repete L5",11:"repete L6",12:"repete L6",13:"repete L7",
 16:"repete L8",18:"repete L9",22:"repete L51",24:"repete L11",27:"repete L54",28:"repete L54",29:"repete L55",
 31:"repete L56",32:"repete L56",36:"repete L58",38:"repete L59",40:"repete L59",42:"repete L61",43:"repete L62",
 44:"repete L62",45:"repete L63",46:"repete L63",48:"repete L64",50:"repete L65",52:"repete L66",54:"repete L67",
 56:"repete L68",57:"repete L69",58:"repete L69",60:"repete L70",62:"repete L71",63:"repete L72",66:"repete L73",
 68:"repete L74",70:"repete L75",71:"repete L76",74:"repete L77",75:"repete L78",76:"repete L78",78:"repete L78",
 79:"repete L80",80:"repete L80",81:"repete L81",82:"repete L81"}

d = {"versao": 3, "revisao_feedback": 1, **M.META, "clinica_e_tema": False, "motivo_clinica": "",
     "blocos": M.BLOCOS, "itens": itens,
     "laminas_sem_conteudo": {str(k): v for k, v in LAM_SEM.items()},
     "paginas_sem_conteudo": {"F62": {str(k): v for k, v in F62.items()},
                              "F3": {str(k): v for k, v in F3P.items()},
                              "F21": {"57": "repete F21p55-f-inata", "59": "repete L25"},
                              "F70": {"130": "repete F70p131-ab-cmi"}},
     "trechos": {"F34": "11", "F35": "6", "F36": "9", "F37": "12", "F40": "4", "F41": "21", "F42": "13",
                 "F43": "5", "F50": "9-10", "F51": "4,10", "F52": "5,15", "F54": "6,10,11,14", "F55": "8,15",
                 "F20": "21", "F21": "55-59", "F22": "29-30,63", "F23": "69-71", "F25": "37", "F14": "1",
                 "F70": "37-38,46-47,130-131"}}
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("itens:", len(itens), "| blocos:", len(M.BLOCOS))

# --- p6: elementos e nao_lista; paginas sem conteudo completas (toda pagina com texto) ---
from plan import p6_listas as P6
import re
d = json.loads((H / "lista.json").read_text(encoding="utf-8"))
for fid, pp in d["paginas_sem_conteudo"].items():   # motivo "repete Lx" precisa de >= 10 caracteres
    for n, mot in list(pp.items()):
        if re.fullmatch(r"repete [A-Za-z0-9_.:-]+", str(mot).strip()):
            pp[n] = f"{mot}: a pagina repete esse item, sem conteudo novo"
for i in d["itens"]:
    if i["id"] in P6.ELEMENTOS: i["elementos"] = P6.ELEMENTOS[i["id"]]
    if i["id"] in P6.NAO_LISTA: i["nao_lista"] = P6.NAO_LISTA[i["id"]]
d["laminas_sem_conteudo"]["41"] = "capa do bloco de fungos (titulo e autoria)"
fontes = json.loads((H / "fontes.json").read_text(encoding="utf-8"))
arqs = {a["id"]: a for a in fontes["arquivos"]}
com_item = {}
for i in d["itens"]:
    com_item.setdefault(str(i.get("arquivo")), set()).update(i.get("paginas") or [])
for fid in ("F62", "F3"):
    rel = str(arqs[fid]["texto"])
    cand = next(c for c in (H / rel, H.parent.parent / rel) if c.is_file())
    txt = cand.read_text(encoding="utf-8", errors="replace")
    pags = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"===== página (\d+) =====\n(.*?)(?=\n===== página |\Z)", txt, re.S)}
    sem = d["paginas_sem_conteudo"].setdefault(fid, {})
    for n, t in sorted(pags.items()):
        if len(t) < 40 or n in com_item.get(fid, set()) or str(n) in sem:
            continue
        sem[str(n)] = "pagina de lamina ou fala curta sem conteudo novo (coberta pelo item da lamina)"
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("elementos:", sum(1 for i in d["itens"] if i.get("elementos")), "| nao_lista:", sum(1 for i in d["itens"] if i.get("nao_lista")))
