# -*- coding: utf-8 -*-
# Cards para os itens que ainda nao tinham card, e itens que ganham um card existente (ITENS_EXTRA).
# ITENS_EXTRA: {chave do card ja no spec: [itens a acrescentar]}
ITENS_EXTRA = {
 "sh-1793053714022": ["L18","F25p37-v-ifn","F36p9-3.2"],     # IFN tipo I feito pela infectada prepara a vizinha
 "sh-1793054287147": ["F36p9-3.2"],                            # NK mata quem perdeu classe I (resistencia ao sarampo)
 "ak-drift-pontual": ["L34"],                                  # a variacao se concentra em HA e NA
 "sh-1791743339860": ["L51"],                                  # inflamassoma: IL-1beta e IL-18 (esquema NOD2 + NALP3)
 "sh-1791625431383": ["F40p4-2.5"],                            # troca de classe depende de CD40L e citocina
 "org-citocina-subtipo": ["L65"],                              # circuito inata -> citocina -> subtipo
 "org-rota-tecido-linfonodo": ["F54p14-2.11","F42p13-2.9"],    # rota do antigeno ate a adaptativa
 "org-tlr-ligante": ["F52p15-5.3"],                            # TLR3 na influenza
}
A = [
 dict(key="au-curva-temporal",
  text="In the first days of a viral infection <u>interferon, TNF, IL-12 and NK killing</u> hold the viral load, so it only falls when {{c1::<b>CD8</b>}} cells arrive",
  cod="V-pilar", bloco="A-V2", alvo="curva temporal: inata contem, adaptativa erradica", lam=20,
  motivo="grafico das laminas 18 e 20, que e a espinha temporal da aula",
  extra="The innate arm buys the days the adaptive arm needs to be built<br><br><img src=\"im63n-curva-temporal.png\" style=\"width:100%;max-width:760px;height:auto\">",
  itens=["L20","L18"], porque="so it only falls when cd8 cells arrive the innate arm buys the days",
  lacuna="AnKing tem inata rapida e adaptativa lenta em cards gerais, nenhum com a curva da carga viral e a troca de turno",
  modelo="1793984252802", anti="1791625427783", tipo="T1"),
 dict(key="au-nod2-nalp3",
  text="A microbe in the <u>phagosome</u> is read twice in the cytosol: {{c1::<b>NOD2</b>}} turns on NF-kB to make pro-IL-1beta, and {{c2::<b>NALP3</b>}} assembles the inflammasome whose caspase-1 cleaves it",
  cod="A-aula", bloco="A-G3", alvo="NOD2 e inflamassoma agem em sinergia", lam=51,
  motivo="lamina 51 e a fala: um unico micro-organismo lido de duas formas dentro do citoplasma",
  extra="Two sensors in the same cytoplasm add up: one transcribes the cytokine, the other cleaves it<br><br><img src=\"im63n-inflamassoma-nod2.png\" style=\"width:100%;max-width:820px;height:auto\">",
  itens=["L51"], porque="and NALP3 assembles the inflammasome whose caspase-1 cleaves it",
  lacuna="AnKing tem NOD2 na doenca de Crohn e o inflamassoma isolado; nenhum card mostra a sinergia dos dois sensores",
  modelo="1791631347467", anti="1791631346241", tipo="T1"),
 dict(key="au-apresentacao-cruzada-fungo",
  text="A fungus swallowed by a <u>macrophage</u> would reach only MHC class II, so the CD8 answer against it depends on the dendritic cell doing {{c1::<b>cross presentation</b>}}",
  cod="V-prova", bloco="A-F4", alvo="CD8 antifungico por apresentacao cruzada", lam=72,
  motivo="a P2 2017 2.9 pergunta exatamente como o fungo fagocitado induz CD8",
  extra="The same route explains the CD8 answer to hepatitis B core protein",
  itens=["F42p13-2.9","L72"], porque="so the cd8 answer against it depends on the dendritic cell doing cross presentation",
  lacuna="AnKing tem apresentacao cruzada no contexto viral e tumoral, nenhum card no caso do fungo fagocitado",
  modelo="1792786399910", anti="1792695021189", tipo="T2"),
 dict(key="au-barreira-quebrada",
  text="In the <u>brain</u>, tolerance breaks because inflammatory cytokines and the fungus damage the {{c1::<b>blood brain barrier</b>}} and let immune cells in",
  cod="V-prova", bloco="A-F3", alvo="quebra da tolerancia no SNC na infeccao fungica", lam=70,
  motivo="a P3 2024 2.11 (0,8 pt) pede as etapas dessa quebra",
  extra="Only then can the adaptive answer start: antigen presented, subset chosen, effector returns",
  itens=["F54p14-2.11"], porque="tolerance breaks because inflammatory cytokines and the fungus damage the blood brain barrier and",
  lacuna="AnKing descreve a barreira hematoencefalica em fisiologia e farmacologia; nenhum card trata a quebra de tolerancia na infeccao",
  modelo="1791631347467", anti="1791631346241", tipo="T1"),
 dict(key="au-herpes-ganglio",
  text="Latent herpes simplex hides in a <u>neuron</u>, which displays little {{c1::<b>MHC class I</b>}}, so the CD8 cell cannot see the viral antigen",
  cod="A-aula", bloco="A-V4", alvo="latencia no ganglio como santuario", lam=28,
  motivo="resumo da P3 e lamina 28: latencia do virus nao citopatico",
  extra="Herpes simplex stays in the trigeminal ganglion, varicella-zoster in dorsal root ganglia<br>Immunosuppression lets both return as lesions",
  itens=["F23p71-v-herpes"], porque="so the cd8 cell cannot see the viral antigen herpes simplex stays in the",
  lacuna="AnKing tem latencia do herpes por familia viral; nenhum card explica por que o ganglio e um santuario imune",
  modelo="1791575691218", anti="1791631346241", tipo="T1"),
dict(key="au-inflamassoma-dois-sinais",
  text="The cell only releases IL-1beta after <u>two signals</u>: the first, through a Toll-like receptor, turns on {{c1::<b>NF-kB</b>}} to make the precursor, and the second assembles the inflammasome, whose {{c2::<b>caspase-1</b>}} cleaves it",
  cod="A-aula", bloco="A-G3", alvo="inflamassoma em dois sinais", lam=11,
  motivo="falta apontada pelo revisor (29/11): o item L11 pede os dois sinais e nenhum card os fazia reconstruir",
  extra="The second signal is real damage: ATP entry, potassium efflux or damage by reactive oxygen species<br>NF-kB: nuclear factor kappa B",
  itens=['L11', 'F21p55-f-inata'], porque="the cell only releases il-1beta after two signals : the first, through a toll-like",
  lacuna="AnKing tem NLRP3 e IL-1beta soltos; nenhum card exige os dois sinais na ordem, que e o que a aula cobra",
  modelo="1791631347467", anti="1791628675323", tipo="T1"),
 dict(key="au-carboidrato-igm",
  text="A fungal <u>carbohydrate</u> is a T-independent antigen, so it induces only {{c1::<b>IgM</b>}} and no memory, whereas a fungal protein is T-dependent",
  cod="V-prova", bloco="A-F5", alvo="antigeno T-independente x T-dependente no fungo", lam=56,
  motivo="falta apontada pelo revisor (29/11): F21 p. 56 cobra a relacao carboidrato x IgM, que so existia como pergunta sim/nao",
  extra="Without T cell help there is no class switching, so no opsonising IgG and no memory for the next encounter",
  itens=["F21p56-f-ag"], porque="so it induces only igm and no memory, whereas a fungal protein is t-dependent",
  lacuna="AnKing tem antigeno timo-independente em bacteria encapsulada; nenhum card faz a ponte com a parede do fungo",
  modelo="1791631347467", anti="1791628675323", tipo="T1"),
 dict(key="au-interferon-atacado",
  text="Viruses also attack the <u>interferon</u> itself: the coronavirus lowers its {{c1::<b>production</b>}}, whereas hepatitis C blocks its {{c1::<b>signalling</b>}} through PKR",
  cod="A-aula", bloco="A-V4", alvo="virus que atacam o interferon tipo I", lam=54,
  motivo="falta apontada pelo revisor (29/11): o item F62p54 existia sem card; a fala liga menos interferon a covid mais grave",
  extra="Interferon is the whole early defence, so attacking it is attacking the first line before the adaptive answer exists",
  itens=["F62p54"], porque="viruses also attack the interferon itself: the coronavirus lowers its production , whereas hepatitis",
  lacuna="AnKing tem evasao do HCV; nenhum card poe producao x sinalizacao como dois alvos do mesmo sistema",
  modelo="1792695019413", anti="1791631346241", tipo="T1"),
]
