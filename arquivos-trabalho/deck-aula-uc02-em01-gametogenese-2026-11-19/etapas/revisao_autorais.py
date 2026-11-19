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
 ('pgc', 'T2', 'origem e migração em ordem, lacuna na célula', 'Dicer virou PGC'),
 ('meiose-sexos', 'T3', 'dois sexos pelo momento da meiose, lacuna no início masculino', 'ectotrix e endotrix viraram meiose feminina e masculina'),
 ('atresia', 'T5', 'número com o porquê (atresia)', '75% virou 400 mil'),
 ('n-c', 'T5', 'número situado pela replicação', '75% virou 92 cromátides'),
 ('crossing', 'T1b', 'ação (troca de segmentos) e consequência, lacuna no processo', 'ergosterol virou crossing over'),
 ('lh', 'T1', 'agente que retoma a meiose, lacuna no hormônio', 'receptor e tropismo viraram LH e meiose'),
 ('ovulado', 'T1', 'condição (meiose II só com fertilização) explica o que se ovula', 'receptor e tropismo viraram ovócito secundário'),
 ('um-gameta', 'T1', 'causa (citocinese desigual) explica um gameta, lacuna no produto descartado', 'receptor e tropismo viraram corpúsculos polares'),
 ('granulosa-zp', 'T1b', 'ação (nutrir por junções) e lacuna na junção', 'ergosterol virou gap junctions'),
 ('estruturas', 'T4', 'camada por linha com função, lacuna no nome', 'mecanismos de RNA viraram camadas do ovócito'),
 ('espermiogenese', 'T4', 'mudança por linha com função, lacuna na estrutura', 'mecanismos de RNA viraram etapas da espermiogênese'),
 ('cabeca', 'T5b', 'fato com a função das membranas', 'capilar descontínuo virou membranas acrossomais'),
 ('capacitacao', 'T1', 'condição (só fertiliza após o trato feminino) leva ao nome', 'receptor e tropismo viraram capacitação'),
 ('hialuronidase', 'T1b', 'ação da enzima sobre a matriz, lacuna na enzima', 'ergosterol virou hialuronidase'),
 ('zp3', 'T1', 'ligação espécie-específica dispara a reação, lacuna na proteína', 'receptor e tropismo viraram ZP3 e espécie'),
 ('calcio', 'T2', 'etapa com o íon que dispara a fusão, lacuna no íon', 'Dicer virou cálcio'),
 ('zp2', 'T1', 'condição (membrana interna exposta) leva à proteína ligada', 'receptor e tropismo viraram ZP2'),
 ('izumo', 'T1', 'mecanismo (receptor e ligante) e consequência (some o receptor)', 'receptor e tropismo viraram IZUMO1 e JUNO'),
 ('cortical', 'T1c', 'causa (onda de cálcio) e consequência (ZP alterada), lacuna nas vesículas', 'O2 baixo virou onda de cálcio'),
 ('triploide', 'T1c', 'causa (segundo espermatozoide) e consequência nomeada', 'O2 baixo virou triploidia'),
 ('pronucleos', 'T2b', 'processo (ativação, meiose II) com o resultado na lacuna', 'fusão das pregas virou pró-núcleos'),
 ('clivagem', 'T1', 'condição (divide sem crescer) e consequência nas células', 'receptor e tropismo viraram blastômeros'),
 ('genoma', 'T1', 'mudança (genes próprios) e nome do fenômeno', 'receptor e tropismo viraram ativação do genoma'),
 ('compactacao', 'T1', 'mecanismo (junções) explica a retenção de fluido', 'receptor e tropismo viraram junções oclusivas'),
 ('blastocele', 'T2', 'etapa (bomba de sódio, água) com o produto na lacuna', 'Dicer virou blastocele'),
 ('mci-trofo', 'T3', 'duas populações pelo destino, lacuna na massa interna', 'ectotrix e endotrix viraram MCI e trofoectoderme'),
 ('sertoli', 'T1', 'mecanismo (junções oclusivas) leva à barreira na lacuna', 'receptor e tropismo viraram Sertoli e barreira'),
 ('foliculo-inicial', 'T4', 'forma das células por linha, lacuna no estágio', 'mecanismos de RNA viraram estágios do folículo'),
 ('tuba', 'T1', 'função (levar o ovócito) com o mecanismo na lacuna', 'receptor e tropismo viraram batimento ciliar'),
 ('zigoto-nc', 'T5', 'número situado pela separação das cromátides', '75% virou 46 cromátides'),
 ('corpo-luteo', 'T2b', 'processo (células que ficam) com o resultado na lacuna', 'fusão das pregas virou corpo lúteo'),
 ('tecas', 'T4', 'função por linha, lacuna na teca', 'mecanismos de RNA viraram tecas'),
 ('onde-capacidades', 'T4', 'capacidade por linha, lacuna no local', 'mecanismos de RNA viraram locais de maturação'),
 ('imo', 'T1', 'agente que mantém a parada, lacuna no inibidor', 'receptor e tropismo viraram inibidor de maturação'),
 ('quatro-um', 'T1', 'mecanismo (divisão do citoplasma) explica o número de gametas', 'receptor e tropismo viraram divisão do citoplasma'),
 ('ciclo-clivagem', 'T1', 'mecanismo (sem fases de crescimento) explica o tamanho', 'receptor e tropismo viraram fases do ciclo'),
 ('morula', 'T5', 'fato situado no tempo com a forma na lacuna', '75% virou bola maciça'),
 ('eclosao', 'T1', 'causa (ZP antiadesiva) explica a eclosão', 'receptor e tropismo viraram eclosão'),
]
L = ["# REVISÃO DOS AUTORAIS — 24 Gametogênese e fertilização (UC02 P3)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
