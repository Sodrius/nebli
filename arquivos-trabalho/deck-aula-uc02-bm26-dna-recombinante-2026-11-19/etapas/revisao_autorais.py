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
 ("clone", "T1", "origem do termo explicada pela descendência de uma célula, lacuna no nome", "receptor e tropismo viraram colônia e células idênticas"),
 ("usos", "T4", "critério concreto por linha, lacuna na aplicação", "mecanismos de RNA viraram aplicações do DNA rec"),
 ("dois-estagios", "T2", "etapas em ordem com o papel visível, lacuna no nome", "Dicer e Argonaute viraram vetor e transformação"),
 ("mullis", "T5", "fato situado (1983, PCR) e nome na lacuna", "75% virou Mullis"),
 ("bordas", "T1", "condição (primers pareiam nas bordas) explica a exigência, lacuna no termo", "receptor e tropismo viraram primers e sequência flanqueadora"),
 ("taq", "T1", "causa (sobrevive a 95 °C) explica por que viabilizou a PCR", "receptor e tropismo viraram termoestabilidade e ciclos"),
 ("taq-erro", "T3", "contraste Taq × Pfu pela revisão, lacuna na atividade", "brotamento e fissão viraram com e sem revisão"),
 ("ciclo-temp", "T4", "etapa por linha, lacuna na temperatura", "fases da cicatrização viraram etapas do ciclo"),
 ("dobra", "T1", "causa (cada cópia vira molde) e consequência numérica", "receptor e tropismo viraram molde e duplicação"),
 ("str", "T1", "mecanismo (repetições polimórficas) explica a identificação", "receptor e tropismo viraram repetições e perfil"),
 ("metilacao", "T1", "condição (sítio metilado) explica a proteção, lacuna no grupo", "receptor e tropismo viraram metilação e corte"),
 ("tipo-ii", "T1", "consequência (pontas previsíveis) explica o uso, lacuna na classe", "receptor e tropismo viraram tipo II e sítio"),
 ("reto-coesivo", "T3", "dois cortes contrastados pelo eixo, lacuna no nome da ponta", "ectotrix e endotrix viraram corte reto e coesivo"),
 ("nomenclatura", "T5b", "fato com a regra que o gera", "capilar descontínuo virou HindIII"),
 ("gel", "T1", "causa (fosfato negativo) leva ao polo na lacuna", "receptor e tropismo viraram carga e migração"),
 ("brometo", "T1b", "ação (intercala e fluoresce) e lacuna na luz", "ergosterol virou brometo de etídio"),
 ("mesma-enzima", "T1", "causa (a enzima define a ponta) explica a exigência", "receptor e tropismo viraram enzima e pontas"),
 ("ligase-grupos", "T1b", "ação (forma fosfodiéster) com os grupos exigidos", "ergosterol virou 3'-OH"),
 ("vetores", "T4", "critério de tamanho por linha, lacuna no vetor", "mecanismos de RNA viraram vetores"),
 ("pbr322", "T1", "condição (origem e marcador) explica o desenho do vetor", "receptor e tropismo viraram origem e resistência"),
 ("selecao", "T2b", "processo (plaquear no antibiótico) com o resultado na lacuna", "fusão das pregas virou seleção dos clones"),
 ("lambda-meio", "T3", "dois estados pelo meio, lacuna na condição", "brotamento e fissão viraram lítico e lisogênico"),
 ("cos", "T1", "mecanismo (pontas complementares) leva ao nome do sítio", "receptor e tropismo viraram pontas coesivas do fago"),
 ("cacl2", "T1c", "condição (frio e CaCl2) e consequência (competência), lacuna no passo", "O2 baixo virou choque térmico"),
 ("outros-metodos", "T4", "critério concreto por linha, lacuna no método", "mecanismos de RNA viraram métodos de transformação"),
 ("ddntp", "T1", "causa (falta o 3'-OH) explica a parada da síntese", "receptor e tropismo viraram ddNTP e terminação"),
 ("insulina", "T4", "etapas por linha com o agente na lacuna", "mecanismos de RNA viraram etapas da insulina recombinante"),
 ("puc19", "T5", "número de bandas situado pelo porquê (n sítios, n fragmentos)", "75% virou duas bandas"),
 ("mapa", "T1", "consequência (escolher a enzima) explica o mapa, lacuna no que ele mostra", "receptor e tropismo viraram mapa de restrição"),
 ("enzimas-celula", "T1", "causa (enzimas da célula) explica a facilidade", "receptor e tropismo viraram enzimas e técnicas"),
 ("sanger-auto", "T1", "mecanismo (cor por base) leva à leitura", "receptor e tropismo viraram fluoróforo e base"),
]
L = ["# REVISÃO DOS AUTORAIS — 22 DNA recombinante (UC02 P3)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
