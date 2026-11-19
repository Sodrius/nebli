# Gera REVISAO-AUTORAIS.md: cada autoral com Modelo e Anti do seu tipo (trechos literais do MODELOS-AUTORAL conferidos).
import pathlib
R = pathlib.Path(__file__).resolve().parents[1]
M = (R.parents[1] / "flashcards/projeto/MODELOS-AUTORAL.md").read_text()
ANTI_T1 = ("1791628675323", "chromoblastomycosis mostly affects the {{c1::lower limbs}}")
ANTI_T2 = ("1792786400257", "silence its target by {{c1::Argonaute-mediated mRNA cleavage}}")
ANTI_T3 = ("1791023819869", "During peristalsis, circular muscle immediately behind the bolus {{c1::contracts}}")
ANTI_T4 = ("1792677734151", "Structural description of a virion: Capsid {{c1::symmetry}}")
ANTI_T5 = ("1792713388840", "O fígado ocupa principalmente o {{c1::hipocôndrio}} direito")
ANTI_T7 = ("1792166988890", "imunodeficiência mais comum num deck de base")
T = {
 "T1": ("1792695019413", "Adsorption binds a receptor that only some cells express, so the receptor largely determines viral {{c1::tropism}}", ANTI_T1),
 "T1b": ("1791557942606", "Azoles inhibit the conversion of {{c1::lanosterol}} to {{c1::ergosterol}}", ANTI_T1),
 "T1c": ("1793984252802", "In a healing wound, oxygen stays low after the inflammatory phase because {{c1::proliferating cells}} building new tissue consume it", ANTI_T1),
 "T2": ("1792786399910", "siRNA silencing / Long dsRNA cut into siRNAs: {{c2::Dicer}}", ANTI_T2),
 "T2b": ("1793889229410", "Na neurulação, as {{c2::pregas neurais}} fundem-se na linha mediana para formar o {{c1::tubo neural}}", ANTI_T2),
 "T3": ("1792175047836", "Dermatophyte spores coating the outside of the hair shaft form an {{c1::ectothrix}} infection, and spores inside it an {{c1::endothrix}} infection", ANTI_T3),
 "T3b": ("1791575690369", "Yeasts reproduce asexually mainly by {{c1::budding}}, which gives unequal cells, whereas {{c1::binary fission}} gives two equal cells", ANTI_T3),
 "T4": ("1792787231967", "<b>Regulatory RNAs</b> act by:<br><br>Folding into a ligand-sensitive shape: {{c1::riboswitch}}", ANTI_T4),
 "T4b": ("1793875228525", "Wound healing phases by time and event: / - platelet plug and fibrin: {{c1::hemostasis}}", ANTI_T4),
 "T5": ("1793875231450", "Scar formation results in {{c1::75%}} of tensile strength regained by {{c2::3}} months", ANTI_T5),
 "T5b": ("1792659604802", "Hepatic sinusoids are {{c1::discontinuous}} capillaries, allowing plasma macromolecules to reach hepatocytes.", ANTI_T5),
 "T7": ("1791000313954", "Vitamin K deficiency may occur in {{c1::newborns}} due to lack of {{c1::colonic bacteria}} that normally synthesize vitamin K", ANTI_T7),
}
for k, (m, mt, (a, at)) in T.items():
    assert mt in M, (k, "modelo"); assert at in M, (k, "anti")
A = [
 ("fase-leitura", "T1", "causa (leitura de três em três) explica o alcance da deleção, lacuna no que muda", "receptor e tropismo viraram leitura por códons e mudança de fase"),
 ("rara", "T5", "número com o porquê (revisão das polimerases)", "75% virou uma em um bilhão"),
 ("selecao", "T1", "consequência (deletérias) e agente que as remove na lacuna", "receptor e tropismo viraram seleção natural"),
 ("espontanea-induzida", "T3", "contraste pelo critério (taxa basal × agente), lacuna no nome", "ectotrix e endotrix viraram espontânea e induzida"),
 ("5bu", "T1", "mecanismo (bromo desloca elétrons) leva ao pareamento na lacuna", "receptor e tropismo viraram análogo de base e pareamento"),
 ("timina-uracila", "T1", "causa (desaminação da C) explica o uso de T, lacuna na enzima", "receptor e tropismo viraram uracila como sinal de dano"),
 ("uv-pele", "T3", "comprimentos de onda contrastados pela profundidade, lacuna no tipo", "ectotrix e endotrix viraram UV-B e UV-A"),
 ("uvr-corte", "T5", "número da incisão situado no processo", "75% virou 8 nucleotídeos do lado 5'"),
 ("humano-29", "T5b", "fato-chave com a comparação ao procarioto", "capilar descontínuo virou 29 nucleotídeos"),
 ("pola1", "T1", "condição (sem polimerase) explica a sensibilidade, lacuna na atividade perdida", "receptor e tropismo viraram atividade da pol I e UV"),
 ("sos-genes", "T4", "função por linha, lacuna no gene", "mecanismos de RNA viraram genes SOS"),
 ("fotoliase", "T1b", "ação (luz desfaz o dímero) e lacuna no agente", "ergosterol virou fotoliase"),
 ("mgmt", "T1", "causa (O6-metilG pareia com T) e mecanismo suicida, lacuna no resíduo", "receptor e tropismo viraram transferência do metil"),
 ("xp", "T7", "condição visível, consequência na lacuna, mecanismo na frente", "vitamina K virou excisão de nucleotídeos que falta"),
 ("dna-movel", "T4", "critério concreto por linha, lacuna no tipo de elemento", "mecanismos de RNA viraram plasmídeo, transposon e profago"),
 ("f-receptora", "T2b", "processo (conjugação) com o resultado na lacuna", "fusão das pregas virou receptora que vira doadora"),
 ("mcclintock", "T5", "fato situado (milho, anos 1950) e nome na lacuna", "75% virou McClintock"),
 ("genoma-45", "T5", "número comparado com o codificante", "75% virou 45% do genoma"),
 ("repeticoes-diretas", "T2", "etapa (corte escalonado, preenchimento) com o produto na lacuna", "Dicer virou corte escalonado"),
 ("retro", "T3", "dois mecanismos lado a lado, lacuna na enzima do que se multiplica", "brotamento e fissão viraram corta-cola e copia-cola"),
 ("lambda-att", "T1", "causa (integrase recombina attP) explica o local, lacuna no sítio", "receptor e tropismo viraram sítio de integração"),
 ("imunidade", "T1", "mecanismo (repressor) leva ao nome do fenômeno", "receptor e tropismo viraram repressor do profago"),
 ("profago-uv", "T1c", "causa (dano por UV) e consequência (ciclo) na lacuna", "O2 baixo virou dano ao DNA da bactéria"),
 ("tipos-mutacao", "T4", "critério por linha (troca, perda, ganho), lacuna no tipo", "mecanismos de RNA viraram tipos de mutação"),
 ("transposon-passivo", "T1", "condição (sem origem) explica a replicação passiva, lacuna no elemento que falta", "receptor e tropismo viraram origem de replicação"),
 ("genes-liticos", "T4", "grupo de genes por linha, lacuna no produto", "mecanismos de RNA viraram genes do ciclo lítico"),
 ("tres-reparos", "T4", "critério por linha, lacuna na via de reparo", "mecanismos de RNA viraram vias de reparo"),
 ("mal-pareamento", "T1", "mecanismo (proteínas atrás da forquilha) leva à fita na lacuna", "receptor e tropismo viraram fita molde e fita nova"),
 ("silenciamento", "T1", "consequência (limitar mutações) e mecanismo na lacuna", "receptor e tropismo viraram silenciamento"),
 ("sitio-especifico", "T3", "contraste pelo critério (homologia longa × sequência curta)", "ectotrix e endotrix viraram homóloga e sítio-específica"),
]
L = ["# REVISÃO DOS AUTORAIS — 12 DNA mutação, lesão e reparo (UC02 P2)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
