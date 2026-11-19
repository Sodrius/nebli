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
 ("au-sistema-esqueletico", "jejuno", "decora", "fato situado com número curto na lacuna e um segundo dado de graça", "os dois componentes do sistema e a fração do peso, da lâmina 4"),
 ("au-funcoes", "wound", "virion", "uma linha por item com o critério concreto antes da lacuna, dois índices", "o critério é o que o osso faz mecanicamente em cada função da lâmina 5"),
 ("au-medula-adulto", "ima", "lista", "lista situada com parte visível e lacuna no item que se decora", "os locais da medula vermelha no adulto, com o destino do restante na segunda lacuna"),
 ("au-calcio", "jejuno", "decora", "número situado que dá o vizinho de graça", "a fração do cálcio guardada no osso e o segundo mineral"),
 ("au-axial-apendicular-numeros", "nervos", "repetido", "números em série num só card, no mesmo índice", "os dois números que somam 206, com o nome de cada parte em negrito"),
 ("au-origem", "forame", "oposicao", "dois lados com o critério de cada um visível", "cada folheto do mesoderma ligado aos ossos que forma"),
 ("au-intramembranosa", "coledoco", "hemostasia", "formação em ordem, com a etapa visível entre as lacunas", "a sequência da lâmina 12: célula de origem e produto"),
 ("au-endocondral-centros", "forame", "oposicao", "dois termos próximos separados pelo critério visível", "centro primário e secundários pelo local onde surgem, no mesmo índice"),
 ("au-sinostose", "coledoco", "hemostasia", "o resultado nomeado a partir do que se une", "a fusão que fecha a lâmina epifisial e a marca que ela deixa"),
 ("au-feto", "tb", "contexto", "leitura de figura com o achado na lacuna e a figura no verso", "o feto corado da lâmina 15 mostrando os dois tipos de ossificação"),
 ("au-orgao", "ima", "lista", "conjunto enumerado com parte visível", "os tecidos que fazem do osso um órgão, com a lacuna no que surpreende"),
 ("au-celulas", "antif", "virion", "título com o eixo, ação concreta por linha e lacuna no nome", "o critério é o que cada célula faz com a matriz"),
 ("au-massa-ossea", "wound", "padrao", "critério observável por linha antes do nome", "o sentido da massa óssea em cada termo da lâmina 17, sem clínica"),
 ("au-osteon", "sinus", "contexto", "estrutura em negrito definida pelo que a compõe", "as duas relações que montam o ósteon: lamelas e canais que os ligam"),
 ("au-cortical-esponjoso", "forame", "oposicao", "dois tipos separados pelo critério de posição", "cortical na superfície e esponjoso no interior, com o que o preenche"),
 ("au-superficies", "antif", "virion", "título com o eixo, critério visível por linha e lacuna no nome", "o critério é onde cada superfície fica, como na lâmina 22"),
 ("au-periosteo-funcoes", "wound", "lista", "lista da fonte com o critério antes da lacuna", "as funções do periósteo da lâmina 24, com as três que a prova cobra em lacuna"),
 ("au-aposicional", "hifa", "decora", "mecanismo visível levando ao nome", "depósito por fora e reabsorção por dentro, com a consequência na segunda lacuna"),
 ("au-morfologia", "antif", "virion", "título com o eixo, critério de forma por linha e lacuna no tipo", "os cinco tipos da aula, em três índices"),
 ("au-osso-longo-partes", "ima", "lista", "partes enumeradas com parte visível", "as partes do osso longo com a contagem de cada uma"),
 ("au-idade-ossea", "tb", "contexto", "leitura de imagem com o porquê visível", "a faixa da lâmina epifisial na radiografia e o tecido que a explica"),
 ("au-sesamoide", "dermat", "decora", "o que a estrutura tem e o que isso permite", "onde o sesamoide nasce, para que serve e o exemplo maior"),
 ("au-pneumaticos", "ima", "lista", "lista da fonte com parte visível", "os quatro ossos com seios paranasais"),
 ("au-localizacao", "antif", "virion", "título com o eixo, critério de origem por linha e lacuna no nome", "os quatro tipos de osso pela localização, da aula"),
 ("au-nutricia", "sinus", "contexto", "estrutura em negrito e o local na lacuna", "por onde a artéria entra e em que parte do osso"),
 ("au-vasos", "meso", "padrao", "linhas com uma palavra destacada cada e a lacuna no nome", "os grupos de vasos e nervos pela região do osso"),
 ("au-acidentes-def", "forame", "oposicao", "dois termos separados pelo que cada um liga", "tendão e ligamento definidos pelo que unem"),
 ("au-orificios", "wound", "virion", "critério concreto por linha antes do nome", "três orifícios da lâmina 50"),
 ("au-depressoes", "wound", "virion", "critério concreto por linha antes do nome", "três depressões da lâmina 50"),
 ("au-processos-articulares", "antif", "padrao", "critério de forma por linha e lacuna no nome", "os quatro processos articulares da lâmina 51"),
 ("au-processos-fixacao", "antif", "padrao", "critério de forma por linha e lacuna no nome", "quatro processos de fixação da lâmina 52"),
 ("au-processos-lineares", "antif", "padrao", "critério de forma por linha e lacuna no nome", "os outros quatro acidentes da lâmina 52"),
 ("au-acidentes-grupos", "wound", "virion", "critério concreto por linha antes do nome", "os dois grupos de acidentes ósseos das lâminas 50 a 52"),
 ("au-hormonios-osso", "wound", "virion", "critério concreto por linha antes do nome", "os hormônios do osso pela célula que os libera"),
 ("au-orbita", "sinus", "contexto", "universo em negrito e o nome que se decora", "os sete ossos da órbita, do material preparatório"),
 ("au-apendicular", "sinus", "contexto", "universo em negrito e o nome que se decora", "o que o esqueleto apendicular tem além dos membros"),
 ("au-cingulos", "meso", "lista", "duas linhas com uma palavra destacada cada", "os ossos de cada cíngulo"),
 ("au-coluna", "nervos", "repetido", "números em série num só card", "as três regiões móveis da coluna, com sacro e cóccix no verso"),
 ("au-cranio-numeros", "autoim", "oposicao", "dois lados com o critério visível e números no mesmo índice", "neurocrânio e viscerocrânio pelo número de ossos"),
 ("au-hioide", "sinus", "decora", "fato situado em que o atributo torna a resposta única", "a particularidade do hioide"),
 ("au-radio-tibia", "forame", "oposicao", "dois ossos com a posição de cada um", "rádio e tíbia no mesmo índice, com os pares no verso"),
 ("au-carpo", "meso", "lista", "duas linhas opostas com uma palavra destacada", "as duas fileiras do carpo, com a lista inteira"),
 ("au-falanges", "jejuno", "decora", "número curto que dá o vizinho de graça", "duas falanges no polegar e no hálux, três nos demais"),
 ("au-tarso", "ima", "lista", "lista da fonte com parte visível", "os sete ossos do tarso"),
 ("au-crista-neural", "forame", "oposicao", "dois grupos com o critério de cada um visível", "os ossos de cada origem embrionária da lâmina 14, com a figura do crânio colorido"),
 ("au-clavicula", "sinus", "decora", "estrutura em negrito com o atributo que a distingue na lacuna", "a clavícula como exceção entre os ossos longos, ponto do gabarito da P3"),
]
linhas = ["# Revisão dos autorais — 2026-uc02-anatomia-02-ossos", "", "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL, Parte D), com o Anti que ele evita.", ""]
DIV = {"au-morfologia", "au-tipos-exemplos", "au-localizacao", "au-processos-articulares", "au-processos-fixacao", "au-processos-lineares", "au-carpo", "au-coluna"}
C = [x2 for x in C for x2 in ([(x[0] + "-a",) + x[1:], (x[0] + "-b",) + x[1:]] if x[0] in DIV else [x])]
for k, m, a, sem, ada in C:
    t, nid, tr = M[m]; an, at = A[a]
    linhas.append(f'- {k} — par: §{t} — tipo: {t} — MODELO {nid} — ANTI {an} — modelo: "{tr}" — anti: "{at}" — semelhança: {sem} — adaptação: {ada}')
(H / "REVISAO-AUTORAIS.md").write_text("\n".join(linhas) + "\n"); print(len(C), "autorais")
