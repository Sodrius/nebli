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
 ("sem-estoque", "T1", "causa (sem estoque, parte oxidada) explica a necessidade diária", "receptor e tropismo viraram ausência de estoque e ingestão"),
 ("balanco-n", "T4", "estado da pessoa por linha, lacuna no sinal do balanço", "mecanismos de RNA viraram situações de balanço de nitrogênio"),
 ("complementar", "T1", "ação (combinar proteínas) e nome do efeito", "receptor e tropismo viraram proteínas complementares"),
 ("kwashiorkor", "T1b", "causa (albumina baixa) e consequência (edema)", "ergosterol virou albumina e pressão oncótica"),
 ("proteases", "T4", "critério de corte por linha, lacuna na enzima", "mecanismos de RNA viraram especificidade das proteases"),
 ("absorcao", "T5b", "fato-chave com o mecanismo do transporte", "capilar descontínuo virou transporte ativo secundário"),
 ("meia-vida", "T1c", "consequência funcional da meia-vida curta", "O2 baixo virou meia-vida curta das enzimas reguladoras"),
 ("glutamato-coletor", "T1", "causa (convergência) explica o papel do glutamato, lacuna no aceptor", "receptor e tropismo viraram aceptor e convergência"),
 ("transaminacao", "T1b", "ação química e consequência (reversível, sem amônia)", "ergosterol virou troca de grupo amino"),
 ("gdh", "T2", "etapa com agente na lacuna e produto visível", "Dicer virou glutamato desidrogenase"),
 ("glutamina-2n", "T1", "causa (atóxica, 2 N) explica o transporte", "receptor e tropismo viraram glutamina e nitrogênio"),
 ("argininossuccinato", "T2", "etapa em ordem com produto na lacuna", "Dicer e Argonaute viraram sintetase e liase"),
 ("bicicleta", "T1c", "causa (fumarato volta ao Krebs) e consequência (NADH paga ATP)", "O2 baixo virou NADH que compensa o custo"),
 ("custo-ureia", "T5", "número com a conta da fonte", "75% virou saldo de 2 ATP"),
 ("nag-arginina", "T1", "cadeia refeição → arginina → NAG → CPS-I", "receptor e tropismo viraram arginina e NAG"),
 ("esqueleto", "T3", "contraste glicogênico × cetogênico pelo destino", "ectotrix e endotrix viraram glicogênico e cetogênico"),
 ("alt-ast", "T1", "condição (enzima intracelular) explica o sinal no sangue", "receptor e tropismo viraram enzima intracelular e lesão"),
 ("pku", "T7", "condição visível, acúmulo na lacuna", "vitamina K virou fenilalanina hidroxilase"),
 ("pool", "T4", "destino por parte da molécula, lacuna no produto", "mecanismos de RNA viraram grupo amino e esqueleto de carbono"),
 ("ciclo-citosol", "T2", "etapas em ordem com a enzima visível, lacuna no produto", "Dicer e Argonaute viraram sintetase, liase e arginase"),
 ("cps1-etapa", "T2", "etapa com agente visível e custo na lacuna", "Dicer virou CPS-I fixando amônia"),
 ("cps1-limitante", "T1", "causa (compromete a amônia, precisa de ativador) explica o papel limitante", "receptor e tropismo viraram passo comprometido e controle"),
 ("plp", "T1b", "ação (carregar o grupo amino) e coenzima na lacuna", "ergosterol virou piridoxal fosfato"),
 ("nitrogenados", "T4", "precursor por linha, lacuna no produto excretado", "mecanismos de RNA viraram compostos nitrogenados"),
 ("sintese-11", "T5", "número com o porquê (sem reserva, dieta)", "75% virou 11 de 20"),
 ("lactente", "T5", "número com o porquê (crescimento, balanço positivo)", "75% virou oito vezes mais"),
 ("endopeptidases", "T4", "critério de corte por linha, lacuna na enzima", "mecanismos de RNA viraram endopeptidases"),
 ("bloqueios", "T4", "enzima faltante por linha, lacuna no que acumula", "mecanismos de RNA viraram bloqueios do ciclo"),
 ("alanina-pk", "T1c", "causa (alanina inibe) e consequência (piruvato livre para gliconeogênese)", "O2 baixo virou alanina freando a glicólise"),
 ("cps-deficiencia", "T1c", "causa (amônia não fixada) e consequência nomeada", "O2 baixo virou amônia não fixada"),
]
L = ["# REVISÃO DOS AUTORAIS — 25 Metabolismo de aminoácidos (UC02 P2)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
