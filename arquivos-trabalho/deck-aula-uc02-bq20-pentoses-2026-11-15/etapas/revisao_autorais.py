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
 ("destinos-g6p", "T4", "o eixo (o que a célula precisa) fica visível em cada linha e a lacuna cai no nome do destino", "troquei mecanismo de RNA por necessidade da célula; os três destinos da G6P da lâmina 3"),
 ("sem-atp", "T1", "causa visível (elétrons capturados pelo NADP+) leva à consequência sem ATP", "receptor e tropismo viraram aceptor de elétrons e ausência de ATP"),
 ("tecidos-produto", "T4b", "um critério concreto por linha (tecido e por que precisa) e a lacuna no uso", "fases da cicatrização viraram grupos de tecido do Lehninger e da monitoria"),
 ("nadph-estrutura", "T5b", "fato-chave com a consequência funcional na mesma frase", "capilar descontínuo e passagem viraram fosfato no carbono 2 e enzima que o reconhece"),
 ("rbc-sem-mito", "T1", "condição celular (sem mitocôndria) explica a dependência; lacuna no agente protegido", "receptor restrito e tropismo viraram ausência de mitocôndria e fonte única de NADPH"),
 ("fase-unico-sentido", "T1b", "ação e consequência em uma frase, lacuna no tipo de enzima", "inibição de síntese de ergosterol virou ΔG das desidrogenases e irreversibilidade"),
 ("nao-ox-reacoes", "T2", "passos em ordem com o agente visível e a lacuna no produto", "Dicer e Argonaute viraram transcetolase e transaldolase com contagem de carbonos"),
 ("ribose-sem-g6pd", "T1", "condição (reversibilidade) explica de onde vem a ribose; lacuna nos precursores", "receptor e tropismo viraram reversibilidade e precursores glicolíticos"),
 ("ribulose-destinos", "T3b", "dois destinos do mesmo substrato lado a lado, mesmo índice", "brotamento e fissão viraram isomerização e epimerização da ribulose-5-P"),
 ("fase-oxidativa", "T2", "etapas em ordem com o que cada uma faz visível, lacuna no nome da enzima", "siRNA virou fase oxidativa, três lacunas no limite C4"),
 ("reciclagem", "T2b", "processo de formação com o resultado na lacuna, mesmo índice para o par numérico", "fusão das pregas virou rearranjo de 6 pentoses em 5 hexoses"),
 ("oxidacao-completa", "T3", "os dois destinos contrastados pelo critério (aceptor) na mesma frente", "ectotrix e endotrix viraram NADPH e ATP a partir da mesma glicose"),
 ("tc-ta", "T4", "título com o eixo e critério concreto por linha (tamanho do bloco e cofator), lacuna no nome da enzima", "mecanismos de RNA viraram bloco de 2 ou 3 carbonos trocado entre açúcares"),
 ("estresse-oxidativo", "T1c", "causa (gasto de NADPH) e consequência (via acelera), lacuna no sinal que ativa a enzima", "consumo de O2 pelas células proliferantes virou consumo de NADPH pela glutationa"),
 ("destino-g6p-org", "T4", "eixo (estado da célula) visível em cada linha, lacuna no destino", "mecanismos de RNA viraram estados de energia e de NADPH que decidem o destino da G6P"),
 ("modos-1", "T4", "título com o eixo (demanda), critério por linha e lacuna na fase", "mecanismos de RNA viraram demanda celular da monitoria A e da prova"),
 ("modos-2", "T4b", "critério concreto por linha e lacuna no destino do carbono", "fases da cicatrização viraram os modos 3 e 4 das lâminas 22 e 23"),
 ("g6pd-freio", "T1c", "causa (produto inibe) e consequência (via segue o consumo) com lacuna no agente", "consumo de O2 pelas células proliferantes virou consumo de NADPH regulando a enzima"),
 ("pools-nad", "T5", "números situados pelo porquê (pool oxidado e pool reduzido)", "75% e 3 meses viraram 1000 e 0,1 das razões"),
 ("nadph-alto-glicolise", "T1", "causa e consequência, lacuna no destino que recebe a G6P", "receptor e tropismo viraram NADPH alto e G6P para a glicólise"),
 ("atp-alto-vpp", "T1c", "cadeia de condição (ATP alto) até o destino nomeado", "O2 baixo na ferida virou ATP alto desviando a G6P"),
 ("fe2-hb", "T1", "mecanismo (GSH mantém reduzido) leva ao estado do ferro na lacuna", "receptor e tropismo viraram glutationa e Fe2+"),
 ("gsh-cys", "T1b", "ação química visível e lacuna no resíduo que a executa", "inibição da síntese de ergosterol virou SH da cisteína reduzindo peróxido"),
 ("radical-cadeia", "T1", "mecanismo visível (roubar elétron) e lacuna no nome do processo", "receptor e tropismo viraram elétron roubado e reação em cadeia"),
 ("vazamento", "T5", "número com o porquê na mesma frase", "75% da cicatriz virou 0,2% do O2 que vaza"),
 ("hemolise-g6pd", "T7", "condição visível, achado na lacuna, mecanismo na frente", "deficiência de vitamina K no recém-nascido virou deficiência de G6PD com oxidante"),
 ("gsh-dissulfeto", "T1b", "ação química e efeito na proteína, lacuna na ligação", "ergosterol virou ponte dissulfeto"),
]
L = ["# REVISÃO DOS AUTORAIS — 11 Via das pentoses e radicais livres (UC02 P2)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
