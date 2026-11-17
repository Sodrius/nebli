"""Gera REVISAO-AUTORAIS.md: cada autoral com o Modelo elogiado do seu tipo (MODELOS-AUTORAL, Parte D) e o Anti que evita."""
import pathlib
H = pathlib.Path(__file__).parent
M = {
 "antif": ("T4", 1792065031181, "Antifungals by target: / - bind ergosterol: {{c1::polyenes}} / - block ergosterol synthesis: {{c1::azoles}}"),
 "wound": ("T4", 1793875228525, "Wound healing phases by time and event: / - platelet plug and fibrin: {{c1::hemostasis}}"),
 "meso": ("T4", 1792659588301, "Mesentery of the stomach: / - <b>ventral</b> mesogastrium gives the {{c1::lesser omentum}}"),
 "nervos": ("T4", 1792588686955, "Há {{c1::8}} pares de nervos espinais cervicais, {{c1::12}} torácicos, {{c1::5}} lombares, {{c1::5}} sacrais e {{c1::1}} coccígeo"),
 "forame": ("T3", 1792697136054, "O forame {{c1::intervertebral}}, lateral, dá saída ao nervo espinal; o forame {{c2::vertebral}}, central, aloja a medula"),
 "autoim": ("T3", 1792166970014, "Autoimmune diseases come from {{c1::adaptive}} immunity, and autoinflammatory diseases from {{c1::innate}} immunity"),
 "jejuno": ("T5", 1790972069911, "The jejunum makes up the proximal {{c1::two-fifths}} of the small intestine beyond the duodenum"),
 "ima": ("T5", 1790981524153, "The three branches of the inferior mesenteric artery are the left colic, the {{c1::sigmoid}} and the superior rectal arteries"),
 "sinus": ("T5", 1792659604802, "Hepatic sinusoids are {{c1::discontinuous}} capillaries, allowing plasma macromolecules to reach hepatocytes."),
 "coledoco": ("T2", 1792713404156, "O ducto {{c2::colédoco}} resulta da união do ducto {{c1::cístico}} com o ducto {{c1::hepático comum}}."),
 "hifa": ("T1", 1791575691218, "Hyphae grow by elongating at their {{c1::tips}}, and a hyphal fragment can start a new colony"),
 "dermat": ("T1", 1791557945582, "{{c1::Dermatophytes}} contain {{c2::keratinase}}, allowing them to subsist off keratin, a protein resistant to most organisms"),
 "tb": ("T6", 1792081484462, "Post-primary pulmonary TB favors the {{c1::apices}}, where oxygen tension is relatively high"),
}
A = {
 "virion": (1792677734151, "Structural description of a virion: Capsid {{c1::symmetry}} / {{c2::Envelope}} / {{c1::Size}}"),
 "lista": (1792624477502, "lista tem que ter tudo, se não atrapalha"),
 "padrao": (1792787428653, "The pattern of a viral infection depends on: the virus"),
 "oposicao": (1791023819869, "During peristalsis, circular muscle immediately behind the bolus {{c1::contracts}}"),
 "sigla": (1791627548276, "a subunit of the general factor {{c1::TFIID}}"),
 "repetido": (1792713388840, "O fígado ocupa principalmente o {{c1::hipocôndrio}} direito"),
 "hemostasia": (1793984250726, "The first step of primary hemostasis is {{c1::transient vasoconstriction}}"),
 "decora": (1791628675323, "card ruim, não ensina nada, só decora"),
 "contexto": (1791023363069, "Progenitor cells that migrate down into the gland become {{c1::secretory}} cells"),
}
C = [
 ("au-coronariana", "sinus", "decora", "fato situado em que o atributo torna a resposta única", "circulação coronariana, como a aula dos grandes vasos apresenta"),
 ("au-trajeto-direito", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "trajeto do sangue no lado direito, como a aula dos grandes vasos apresenta"),
 ("au-trajeto-esquerdo", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "trajeto do sangue no lado esquerdo, como a aula dos grandes vasos apresenta"),
 ("au-aorta-partes", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "partes da aorta, como a aula dos grandes vasos apresenta"),
 ("au-colateral", "sinus", "decora", "fato situado em que o atributo torna a resposta única", "circulação colateral, como a aula dos grandes vasos apresenta"),
 ("au-terminais", "sinus", "decora", "fato situado em que o atributo torna a resposta única", "artérias terminais, como a aula dos grandes vasos apresenta"),
 ("au-arco", "antif", "padrao", "critério visível por linha e o nome na lacuna", "ramos do arco da aorta, como a aula dos grandes vasos apresenta"),
 ("au-tronco-braquiocefalico", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "tronco braquiocefálico só à direita, como a aula dos grandes vasos apresenta"),
 ("au-willis", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "artérias da circulação cerebral, como a aula dos grandes vasos apresenta"),
 ("au-ms-arterias", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "sequência das artérias do membro superior, como a aula dos grandes vasos apresenta"),
 ("au-toracica-interna", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "artéria torácica interna, como a aula dos grandes vasos apresenta"),
 ("au-toracica-ramos", "antif", "padrao", "critério visível por linha e o nome na lacuna", "ramos da aorta torácica, como a aula dos grandes vasos apresenta"),
 ("au-mesentericas", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "território das mesentéricas, como a aula dos grandes vasos apresenta"),
 ("au-abdominal-pares", "antif", "padrao", "critério visível por linha e o nome na lacuna", "ramos pares da aorta abdominal, como a aula dos grandes vasos apresenta"),
 ("au-iliacas", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "ilíaca externa e interna, como a aula dos grandes vasos apresenta"),
 ("au-trigono-limites", "antif", "padrao", "critério visível por linha e o nome na lacuna", "limites do trígono femoral, como a aula dos grandes vasos apresenta"),
 ("au-mi-arterias", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "sequência das artérias do membro inferior, como a aula dos grandes vasos apresenta"),
 ("au-drenagem-mi", "antif", "padrao", "critério visível por linha e o nome na lacuna", "veias profundas, superficiais e perfurantes, como a aula dos grandes vasos apresenta"),
 ("au-safenas", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "onde desembocam as safenas, como a aula dos grandes vasos apresenta"),
 ("au-femoral-iliaca", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "da veia femoral à ilíaca comum, como a aula dos grandes vasos apresenta"),
 ("au-cavas", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "formação das veias cavas, como a aula dos grandes vasos apresenta"),
 ("au-abdominais", "sinus", "decora", "fato situado em que o atributo torna a resposta única", "tributárias da veia cava inferior, como a aula dos grandes vasos apresenta"),
 ("au-porta-funcao", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "sistema porta hepático, como a aula dos grandes vasos apresenta"),
 ("au-porta-formacao", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "formação da veia porta, como a aula dos grandes vasos apresenta"),
 ("au-azigo", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "veia ázigo, como a aula dos grandes vasos apresenta"),
 ("au-azigo-lados", "forame", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "lados do sistema ázigo, como a aula dos grandes vasos apresenta"),
 ("au-superficial-tronco", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "retorno venoso superficial do tronco, como a aula dos grandes vasos apresenta"),
 ("au-ms-veias", "antif", "padrao", "critério visível por linha e o nome na lacuna", "veias superficiais do membro superior, como a aula dos grandes vasos apresenta"),
 ("au-braquiocefalica", "dermat", "contexto", "duas lacunas ligadas por relação na mesma frase", "formação da veia braquiocefálica, como a aula dos grandes vasos apresenta"),
 ("au-profundas-mi", "antif", "padrao", "critério visível por linha e o nome na lacuna", "as veias profundas do membro inferior em sequência, pela região"),
 ("au-cavas-territorio", "sinus", "decora", "fato situado em que o atributo torna a resposta única", "o território que cada veia cava recebe"),
]
linhas = ["# Revisão dos autorais — 2026-uc02-anatomia-06-circulatorio-linfatico-2", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL, Parte D), com o Anti que ele evita.", ""]
for k, m, a, sem, ada in C:
    t, nid, tr = M[m]; an, at = A[a]
    linhas.append(f'- {k} — par: §{t} — tipo: {t} — MODELO {nid} — ANTI {an} — modelo: "{tr}" — anti: "{at}" — semelhança: {sem} — adaptação: {ada}')
(H / "REVISAO-AUTORAIS.md").write_text("\n".join(linhas) + "\n"); print(len(C), "autorais")
