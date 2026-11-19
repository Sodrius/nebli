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
 ("lipolise-pka", "T1", "cadeia hormônio → PKA → alvo nomeado na lacuna, com o efeito de cada alvo visível", "receptor e tropismo viraram PKA e perilipina"),
 ("lipases-ordem", "T4", "eixo (qual ligação éster cai) visível por linha, lacuna na enzima", "mecanismos de RNA viraram as três lipases do adipócito"),
 ("glicerol-unico", "T1", "causa (ácido graxo vira acetil-CoA) explica por que só o glicerol vira glicose", "receptor e tropismo viraram destino do carbono"),
 ("sintese-espelho", "T3", "contraste por critério comum (coenzima e compartimento) na mesma frente", "ectotrix e endotrix viraram síntese e degradação"),
 ("ativacao-ppi", "T1b", "ação química e consequência (irreversível, custo de 2 ATP) com lacuna no produto hidrolisado", "inibição do ergosterol virou hidrólise do pirofosfato"),
 ("carnitina-cadeia-longa", "T1", "condição (membrana impermeável) explica a dependência, lacuna no carreador", "receptor e tropismo viraram carnitina e cadeia longa"),
 ("beta-ox-etapas", "T4", "o que cada etapa faz visível por linha, lacuna no nome da etapa", "mecanismos de RNA viraram etapas da β-oxidação"),
 ("anaerobio", "T1c", "causa (cofatores só reoxidados pela cadeia) e consequência (para sem O2)", "O2 baixo na ferida virou falta de O2 parando a β-oxidação"),
 ("palmitato-atp", "T5", "número com a conta visível e o porquê do desconto", "75% da cicatriz virou o saldo de 129 ATP"),
 ("estearato-dnp", "T1c", "condição (desacoplador) explica o número que sobra", "O2 baixo virou cadeia desacoplada sem ATP"),
 ("oaa-equilibrio", "T1", "condição necessária explicada, lacuna no composto que falta no jejum", "receptor e tropismo viraram oxaloacetato e entrada no Krebs"),
 ("figado-nao-usa", "T1", "causa (falta da transferase) explica por que o fígado exporta", "receptor ausente virou transferase ausente"),
 ("cetoacidose", "T1b", "ação (ácidos consomem tampão) e consequência nomeada", "ergosterol virou bicarbonato consumido"),
 ("quando-onde", "T1", "condição (excesso calórico) e lugar como consequência", "receptor e tropismo viraram excesso de acetil-CoA e citosol"),
 ("cetogenicos", "T5b", "critério que torna a resposta única (só acetil-CoA) com a consequência", "capilar descontínuo virou aminoácido só cetogênico"),
 ("citrato-sai", "T1", "cadeia ATP alto → citrato acumula → sai carregando acetil-CoA", "receptor e tropismo viraram ATP e exportação do citrato"),
 ("enzima-malica", "T2", "etapas em ordem com o agente na lacuna", "Dicer e Argonaute viraram malato desidrogenase e enzima málica"),
 ("malonil-co2", "T1c", "causa (descarboxilação) e consequência (condensação ocorre)", "consumo de O2 virou energia da descarboxilação"),
 ("fas-reacoes", "T4", "critério químico por linha, lacuna no nome da reação", "mecanismos de RNA viraram reações da sintase"),
 ("acp", "T3b", "dois carreadores lado a lado pelo mesmo critério", "brotamento e fissão viraram CoA e ACP"),
 ("fas-complexo", "T2", "processo com o resultado na lacuna", "Dicer e Argonaute viraram sítios da sintase e tioesterase"),
 ("palmitato-custo", "T5", "números situados pela reação que os consome", "75% e 3 meses viraram 7 ATP e 14 NADPH"),
 ("alongamento", "T5b", "fato-chave com o porquê (sintase para em 16C)", "capilar descontínuo virou retículo liso"),
 ("g3p-adiposo", "T1", "falta da enzima explica a rota única", "receptor ausente virou glicerol quinase ausente"),
 ("tag-sintese", "T2", "formação em ordem com o intermediário na lacuna", "Dicer e Argonaute viraram aciltransferases e fosfatase"),
 ("palmitoil-freio", "T1c", "causa (excesso de ácido graxo) e consequência (síntese para)", "O2 baixo virou palmitoil-CoA acumulado"),
 ("insulina-ativa", "T4b", "eixo (onde a insulina ativa) por linha, lacuna na enzima", "fases da cicatrização viraram etapas do carbono até ácido graxo"),
 ("ciclo-futil", "T1", "porquê (ciclo fútil) na frente, lacuna no sinal que separa", "receptor e tropismo viraram malonil-CoA e CAT I"),
 ("cerebro-hemacia", "T3b", "dois tecidos contrastados pelo motivo de cada um", "brotamento e fissão viraram hemácia e cérebro"),
 ("deficit", "T1", "condição hormonal e consequência nomeada", "receptor e tropismo viraram déficit calórico e lipólise"),
 ("colesterol-ldl", "T1b", "ação (colesterol reprime a enzima) e consequência quando o receptor falha", "ergosterol virou HMG-CoA redutase"),
]
L = ["# REVISÃO DOS AUTORAIS — 15 Metabolismo de lipídios I e II (UC02 P2)", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL Parte D).", ""]
for key, t, sem, ad in A:
    m, mt, (a, at) = T[t]
    tipo = t[:2]
    L.append(f'- {key} — par: §{tipo} — tipo: {tipo} — MODELO {m} — ANTI {a} — modelo: "{mt}" — anti: "{at}" — semelhança: {sem} — adaptação: {ad}')
(R / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n")
print(len(A))
