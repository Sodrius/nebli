"""Linha lógica, provas e uso das fontes da UC08 FI12 (roda depois de planejar.py, que reescreve escopo.json)."""
import json
p = json.load(open("plan.json")); E = {e["key"] for e in p["entries"]} | {f"sh-{k}" for k in p["compartilhados"]}
SRC = {str(v.get("source_nid")): f"sh-{k}" for k, v in p["compartilhados"].items() if v.get("source_nid")}
r = lambda n: f"ak{n}" if f"ak{n}" in E else SRC[str(n)]
e = json.load(open("escopo.json"))
e["cards_de_conexao"] = ["k-alcalinizar", "k-sequestrante"]
e["uso_das_fontes"] = {"aula": ["k-alcalinizar", "k-secretina-camp-cftr", "k-fases-pancreas", "k-entero-hepatica", "k-fxr-fgf19", "k-vesicula-concentra"],
 "prova": ["k-inibidor-tripsina", "k-sequestrante", r(1482115492876), r(1472673121602)],
 "apostila": ["k-secundarios-difusao", "k-h-atpase", "k-inibidor-tripsina", "k-fxr-fgf19"],
 "bibliografia": ["k-colipase", "k-endo-exo", "k-anidrase-ductal", "k-na-agua-paracelular", r(1482115290110)]}
P = lambda *c: {"cards": list(c)}
pv = {"Exercício lâmina 4 q1": P(r(1482115500165), "k-inibidor-tripsina", r(1482115492876), r(1482971291518)),
      "Exercício lâmina 7 q2": P("k-sequestrante", "k-fxr-fgf19", r(1472673105758), r(1472673121602))}
for v in pv.values():
    assert set(v["cards"]) <= E, set(v["cards"]) - E
e["provas"] = [dict(id=k, **v) for k, v in pv.items()]
L = lambda passo, mec, liga, *c: {"passo": passo, "mecanismo": mec, "liga_ao_proximo": liga, "cards": list(c)}
e["linha_logica"] = [
 L("O quimo ácido e gorduroso no duodeno libera secretina e CCK, que vão pelo sangue ao pâncreas e às vias biliares", True, "cada hormônio age numa célula do pâncreas", r(1482021911657), r(1482021864452), "k-alcalinizar"),
 L("A CCK faz o ácino secretar enzimas por Ca2+, com as proteases inativas; a secretina faz o ducto secretar bicarbonato por cAMP e CFTR", True, "a soma das fases dá 1,5 L de suco alcalino", r(1482115337224), "k-endo-exo", "k-secretina-camp-cftr", "k-anidrase-ductal"),
 L("A fase intestinal domina porque o próprio quimo dispara os hormônios, e o suco isotônico fica mais alcalino com o fluxo", True, "o pâncreas precisa se proteger das próprias enzimas", "k-fases-pancreas", r(1482021861281), r(1482115290110)),
 L("Zimogênios em grânulos e o inibidor de tripsina impedem a autodigestão; só a enteropeptidase do duodeno inicia a cascata", True, "a outra metade da digestão de gordura é a bile", r(1482115500165), "k-inibidor-tripsina", r(1482115492876)),
 L("O fígado transforma colesterol em ácidos biliares pela CYP7A1, conjuga, bombeia pela BSEP e a vesícula concentra; a CCK a esvazia", True, "o que vai ao intestino volta ao fígado", r(1482115388869), "k-primarios", "k-vesicula-concentra", "k-colagogo-coleretico"),
 L("95% dos sais voltam pelo íleo (ASBT) e pela porta (NTCP), e o FXR/FGF19 do íleo freia a síntese", True, "bloquear a volta mostra o freio funcionando", r(1472673086434), "k-entero-hepatica", "k-fxr-fgf19"),
 L("Sem reabsorção o freio some, a síntese gasta colesterol, sobem os receptores de LDL e a colesterolemia cai", True, "fim da aula", "k-sequestrante", r(1472673105758), r(1472673121602))]
for x in e["linha_logica"]:
    assert set(x["cards"]) <= E, set(x["cards"]) - E
e["historia"] = json.load(open("compreensao-aula.json"))["o_que_a_aula_ensina"]
json.dump(e, open("escopo.json", "w"), ensure_ascii=False, indent=1)
print("escopo ok")
