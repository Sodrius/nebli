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
  text="In the first days of a viral infection the <u>viral load</u> is high and interferon, TNF, IL-12 and NK killing hold it, so the load only falls when {{c1::<b>CD8</b>}} cells arrive",
  cod="V-pilar", bloco="A-V2", alvo="curva temporal: inata contem, adaptativa erradica", lam=20,
  motivo="grafico das laminas 18 e 20, que e a espinha temporal da aula",
  extra='The innate arm buys the days the adaptive arm needs to be built<br><br><img src="im63n-curva-temporal.png" style="width:100%;max-width:760px;height:auto">',
  itens=["L20","L18"], porque="hold it, so the load only falls when CD8 cells arrive",
  lacuna="AnKing tem inata rapida e adaptativa lenta em cards gerais, nenhum com a curva da carga viral e a troca de turno",
  modelo="1793984252802", anti="1791625427783", tipo="T1"),
 dict(key="au-nod2-nalp3",
  text="A microbe already in the <u>phagosome</u> is read twice in the cytosol, by NOD2 and by NALP3, and the two signals add up to activate {{c1::<b>NF-kB</b>}} and caspase-1",
  cod="A-aula", bloco="A-G3", alvo="NOD2 e inflamassoma agem em sinergia", lam=51,
  motivo="lamina 51 e a fala: um unico micro-organismo lido de duas formas dentro do citoplasma",
  extra='One route transcribes the pro-inflammatory cytokines, the other cleaves pro-IL-1beta<br><br><img src="im63n-inflamassoma-nod2.png" style="width:100%;max-width:820px;height:auto">',
  itens=["L51"], porque="and the two signals add up to activate NF-kB and caspase-1",
  lacuna="AnKing tem NOD2 na doenca de Crohn e o inflamassoma isolado; nenhum card mostra a sinergia dos dois sensores",
  modelo="1791631347467", anti="1791631346241", tipo="T1"),
 dict(key="au-apresentacao-cruzada-fungo",
  text="A fungus swallowed by a <u>macrophage</u> would reach only MHC class II, so the CD8 answer against it depends on the dendritic cell doing {{c1::<b>cross presentation</b>}}",
  cod="V-prova", bloco="A-F4", alvo="CD8 antifungico por apresentacao cruzada", lam=72,
  motivo="a P2 2017 2.9 pergunta exatamente como o fungo fagocitado induz CD8",
  extra="The same route explains the CD8 answer to hepatitis B core protein",
  itens=["F42p13-2.9","L72"], porque="so the CD8 answer against it depends on the dendritic cell doing cross presentation",
  lacuna="AnKing tem apresentacao cruzada no contexto viral e tumoral, nenhum card no caso do fungo fagocitado",
  modelo="1792786399910", anti="1792695021189", tipo="T2"),
 dict(key="au-barreira-quebrada",
  text="The brain is tolerated as <u>immunoprivileged</u> only while its barrier holds: inflammatory cytokines and the fungus itself damage the blood brain barrier, so it lets {{c1::<b>immune cells</b>}} in and the adaptive answer starts",
  cod="V-prova", bloco="A-F3", alvo="quebra da tolerancia no SNC na infeccao fungica", lam=70,
  motivo="a P3 2024 2.11 (0,8 pt) pede as etapas dessa quebra",
  extra="From there the sequence is the usual one: antigen presented, subset chosen, effector returns",
  itens=["F54p14-2.11"], porque="damage the blood brain barrier, so it lets immune cells in",
  lacuna="AnKing descreve a barreira hematoencefalica em fisiologia e farmacologia; nenhum card trata a quebra de tolerancia na infeccao",
  modelo="1791631347467", anti="1791631346241", tipo="T1"),
 dict(key="au-herpes-ganglio",
  text="Herpes simplex and zoster survive for life in the <u>trigeminal ganglion</u> because almost no viral antigen is displayed there, and come back as lesions when {{c1::<b>immunity falls</b>}}",
  cod="A-aula", bloco="A-V4", alvo="latencia no ganglio como santuario", lam=28,
  motivo="resumo da P3 e lamina 28: latencia do virus nao citopatico",
  extra="A neuron expresses little MHC class I, which helps the virus stay hidden",
  itens=["F23p71-v-herpes"], porque="because almost no viral antigen is displayed there",
  lacuna="AnKing tem latencia do herpes por familia viral; nenhum card explica por que o ganglio e um santuario imune",
  modelo="1791575691218", anti="1791631346241", tipo="T1"),
]
