"""Linha lógica, provas e uso das fontes da 70 (roda depois de planejar.py, que reescreve escopo.json)."""
import json
p = json.load(open("plan.json")); E = {e["key"] for e in p["entries"]} | {f"sh-{k}" for k in p["compartilhados"]}
SRC = {str(v.get("source_nid")): f"sh-{k}" for k, v in p["compartilhados"].items()}
r = lambda n: f"ak{n}" if f"ak{n}" in E else SRC[str(n)]
e = json.load(open("escopo.json"))
e["cards_de_conexao"] = ["k-tipos-componente", "k-ciclo-cardiogenico", "k-autoperpetuacao", "k-lps-dose", "k-civd-endotoxina"]
e["uso_das_fontes"] = {"aula": ["k-tipos-componente", "k-fc-consequencia", "k-tamponamento-pvc", "k-esplenite", "k-civd-microtrombos"],
 "prova": ["k-estagios", "k-compensacao", "k-autoperpetuacao", "k-civd-gatilhos", r(1474059969452)],
 "bibliografia": ["k-irreversivel", "k-adrenal-morfo", "k-civd-fibrinolise", r(1553851782503)], "apostila": ["k-imunossupressao", "k-lps-dose"]}
P = lambda *c: {"cards": list(c)}; F = lambda m: {"fora": m}
pv = {"2025 P4 1.6": P(r(1472161046165), "k-estagios", "k-ciclo-cardiogenico"), "2024 P4 2.5": P("k-autoperpetuacao", r(1472161073961)),
 "2024 P4 2.6": P(r(1472161128581), r(1472161090368), r(1473707300427)), "2023 P2 1.9": F("febre e AINE: aula de inflamação; a chave só aparece no gabarito"),
 "2019 P4 2.16": P("k-tipos-componente", "k-cardiogenico-congestao", r(1472161128581)), "2018 P4 2.3": P("k-tipos-componente", "k-neurogenico", r(1472161073961)),
 "2017 P4 3.1": P("k-compensacao", "k-estagios"), "2017 P4 3.2": P(r(1500572039288), "k-imunossupressao", "k-lps-dose"),
 "2016 P2 4.3": P("k-irreversivel", "k-estagios"), "2016 P2 4.4": P("k-civd-gatilhos", r(1500572728589), "k-civd-microtrombos"),
 "2016 P2 4.5": P(r(1474059969452), "k-civd-fibrinolise"), "2016 P2 4.6": P(r(1472161090368), "k-lps-dose")}
for v in pv.values():
    if "cards" in v: assert set(v["cards"]) <= E, set(v["cards"]) - E
e["provas"] = [dict(id=k, **v) for k, v in pv.items()]
L = lambda passo, mec, liga, *c: {"passo": passo, "mecanismo": mec, "liga_ao_proximo": liga, "cards": list(c)}
e["linha_logica"] = [
 L("Choque é hipotensão com hipoperfusão e hipóxia celular, por queda do débito ou do volume efetivo", False, "cada tipo nasce de uma parte da circulação", r(1472161006747), "k-choque-causas"),
 L("Conteúdo, bomba e continente definem hipovolêmico, cardiogênico e distributivo, cada um com seu perfil de PVC, débito e resistência", True, "o organismo compensa com reflexos", "k-tipos-componente", "k-cardiogenico-congestao", "k-fc-consequencia", "k-ciclo-cardiogenico"),
 L("Reflexos neuro-humorais compensam; se a causa persiste, a acidose lática tira o tônus e o choque progride até ser irreversível", True, "no séptico a causa é a própria inflamação", "k-estagios", "k-compensacao", "k-progressiva-acidose", "k-irreversivel"),
 L("No séptico o LPS ativa TLR4, TNF e IL-1 ativam o endotélio (trombose, permeabilidade, vasodilatação) e a necrose realimenta a inflamação", True, "a falta de perfusão lesa os órgãos", r(1500572039288), "k-endotelio-septico", "k-lps-dose", "k-autoperpetuacao"),
 L("Pulmão (dano alveolar difuso), rim (necrose tubular), baço e adrenal mostram a hipoperfusão e a inflamação", True, "o endotélio pró-coagulante pode coagular o corpo inteiro", r(1473707286558), r(1475353508984), "k-adrenal-morfo"),
 L("Na CIVD, fator tecidual e lesão endotelial formam microtrombos difusos que consomem plaquetas e fatores, e o paciente sangra", True, "fim da aula", "k-civd-gatilhos", "k-civd-endotoxina", r(1474059969452), "k-civd-microtrombos")]
for x in e["linha_logica"]:
    assert set(x["cards"]) <= E, set(x["cards"]) - E
e["historia"] = json.load(open("compreensao-aula.json"))["o_que_a_aula_ensina"]
json.dump(e, open("escopo.json", "w"), ensure_ascii=False, indent=1)
print("escopo ok")
