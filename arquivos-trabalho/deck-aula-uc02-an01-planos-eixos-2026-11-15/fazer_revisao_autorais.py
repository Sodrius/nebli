"""Gera REVISAO-AUTORAIS.md: cada autoral com o Modelo elogiado do seu tipo (MODELOS-AUTORAL, Parte D) e o Anti que evita."""
import pathlib
H = pathlib.Path(__file__).parent
M = {  # (tipo, nid, trecho literal do MODELOS-AUTORAL)
 "antif": ("T4", 1792065031181, "Antifungals by target: / - bind ergosterol: {{c1::polyenes}} / - block ergosterol synthesis: {{c1::azoles}}"),
 "wound": ("T4", 1793875228525, "Wound healing phases by time and event: / - platelet plug and fibrin: {{c1::hemostasis}}"),
 "meso": ("T4", 1792659588301, "Mesentery of the stomach: / - <b>ventral</b> mesogastrium gives the {{c1::lesser omentum}}"),
 "forame": ("T3", 1792697136054, "O forame {{c1::intervertebral}}, lateral, dá saída ao nervo espinal; o forame {{c2::vertebral}}, central, aloja a medula"),
 "autoim": ("T3", 1792166970014, "Autoimmune diseases come from {{c1::adaptive}} immunity, and autoinflammatory diseases from {{c1::innate}} immunity"),
 "jejuno": ("T5", 1790972069911, "The jejunum makes up the proximal {{c1::two-fifths}} of the small intestine beyond the duodenum"),
 "ima": ("T5", 1790981524153, "The three branches of the inferior mesenteric artery are the left colic, the {{c1::sigmoid}} and the superior rectal arteries"),
 "sinus": ("T5", 1792659604802, "Hepatic sinusoids are {{c1::discontinuous}} capillaries, allowing plasma macromolecules to reach hepatocytes."),
 "bile": ("T2", 1792713403703, "Ducto {{c1::hepático comum}} + ducto {{c1::cístico}} → Ducto colédoco"),
 "hifa": ("T1", 1791575691218, "Hyphae grow by elongating at their {{c1::tips}}, and a hyphal fragment can start a new colony"),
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
C = [  # chave, modelo, anti, semelhança, adaptação
 ("au-anatomia-etimologia", "jejuno", "decora", "fato situado que dá outro de graça no mesmo card (o corte e o método da dissecação)", "em vez de fração do intestino, a lacuna fica no sentido do radical e no método, com a etimologia visível antes"),
 ("au-formas-1", "antif", "virion", "título que nomeia o eixo e uma linha por item com o critério concreto antes da lacuna", "o critério de cada linha é o que aquela forma de estudo observa, definição da própria lâmina"),
 ("au-sistemas-agrupados", "meso", "lista", "duas linhas com uma palavra de negrito cada, a que separa uma da outra, e a lacuna no nome", "as linhas são os dois agrupamentos de sistemas da lâmina 9, com o primeiro sistema visível para situar"),
 ("au-formas-2", "antif", "virion", "organizador em pé com o critério visível e a lacuna no nome da forma de estudo", "segundo grupo das formas de estudo, o ligado à prática médica, para não passar de quatro lacunas"),
 ("au-exame-fisico", "wound", "padrao", "uma linha por item com o ato concreto antes da lacuna, dois índices", "o critério é o gesto do examinador, e a lacuna é a técnica"),
 ("au-termo-descritivo", "antif", "padrao", "eixo no título e uma linha por item, lacuna curta de uma palavra", "aqui o item visível é o exemplo (o músculo) e a lacuna é o critério do nome, que é o que a lâmina ensina"),
 ("au-eponimo", "forame", "sigla", "dois termos que se opõem na mesma frase, cada um com seu critério visível", "o contraste é entre o termo com nome de pessoa e o termo oficial; a categoria vai na primeira lacuna"),
 ("au-abreviacao", "sinus", "decora", "estrutura da frase: universo em negrito, regra no meio, exemplo que confirma", "a lacuna é a regra de formação do plural, com o exemplo visível depois"),
 ("au-posicao", "ima", "oposicao", "lista situada em que parte dos itens fica visível e a lacuna cai no que se decora", "os critérios da posição anatômica: o que fica visível é o geral (em pé) e as lacunas são palmas e pés"),
 ("au-polegar", "hifa", "oposicao", "causa curta visível levando ao nome que se decora", "as duas direções ficam no mesmo índice, para nenhuma sair por oposição à outra"),
 ("au-normal", "sinus", "decora", "definição com o termo em negrito e o atributo que o define na lacuna", "duas lacunas curtas: o critério (maioria) e sua natureza (estatístico)"),
 ("au-conceitos", "wound", "virion", "uma linha por item com o critério concreto antes da lacuna, dois índices", "o critério é o efeito sobre a função, que é o que separa os três conceitos na lâmina"),
 ("au-fatores", "antif", "lista", "organizador com exemplo concreto por linha e lacuna no nome do fator", "a lista da lâmina vai inteira (cinco fatores), em três índices para não acumular lacunas"),
 ("au-veias-variam", "autoim", "oposicao", "dois extremos na mesma frase, no mesmo índice", "o critério comum é o grau de variação; as duas estruturas ficam ocultas juntas"),
 ("au-biotipo-altura", "wound", "padrao", "uma linha por item com o critério observável antes do nome", "os dois extremos no mesmo índice e o intermediário em outro"),
 ("au-biotipo-composicao", "wound", "padrao", "uma linha por item com o critério observável antes do nome", "critérios tirados do texto da lâmina 26 (ossatura, músculo, gordura)"),
 ("au-principios", "antif", "virion", "título com o eixo, critério concreto por linha e lacuna no nome", "os quatro princípios da lâmina, dois por índice"),
 ("au-estratos", "bile", "hemostasia", "sequência espacial em ordem, com as etapas visíveis entre as lacunas", "em vez do trajeto da bile, as camadas da pele ao osso; as duas camadas do meio são as lacunas"),
 ("au-delimitacao", "ima", "repetido", "conjunto enumerado com parte visível e lacuna no que falta", "a primeira lacuna é o número de planos e a segunda o par que completa a lista"),
 ("au-intermediarias", "sinus", "contexto", "definição em que o critério visível leva a um único nome", "o critério são as duas direções, e a lacuna é o termo composto"),
 ("au-planos", "meso", "padrao", "linhas opostas com um fragmento em negrito por linha e a lacuna no nome", "três linhas, uma por plano, com o que cada plano separa em negrito"),
 ("au-sagital", "forame", "oposicao", "dois termos próximos separados pelo critério visível de cada um", "o critério é a posição em relação ao plano mediano (paralelo; perto dele)"),
 ("au-axial", "sinus", "sigla", "termo em negrito e o nome que se decora na lacuna, no fim", "sinônimo radiológico do plano transverso"),
 ("au-cortes", "wound", "virion", "uma linha por item com o critério antes da lacuna", "o critério é a relação com o eixo longitudinal da parte"),
 ("au-mao-pe", "jejuno", "repetido", "fato situado com número curto na lacuna", "dois números no mesmo índice (mão e pé), com o verso dizendo a consequência para o corte do pé"),
 ("au-caudal-rostral", "forame", "oposicao", "dois termos com o critério de cada um visível", "cada termo fica visível e a lacuna é a referência anatômica para onde ele aponta"),
 ("au-proximal", "sinus", "contexto", "termo em negrito no contexto do membro e lacuna no critério", "a lacuna é a referência (raiz do membro), não o termo oposto"),
 ("au-palmar-plantar", "forame", "repetido", "duas faces opostas, cada uma situada no seu segmento", "mão e pé na mesma frase, com lacunas em índices diferentes para uma não entregar a outra"),
 ("au-eixos", "antif", "virion", "eixo no título, critério de uma palavra por linha e lacuna no nome", "o critério é a dimensão que o eixo mede, como na lâmina 37"),
 ("au-intermedio-medio", "antif", "padrao", "organizador que resolve dois termos que se confundem pelo critério de uso", "quatro critérios da lâmina e do roteiro, dois por termo"),
 ("au-camadas-perna", "sinus", "contexto", "estrutura em negrito situada entre vizinhos visíveis", "o exemplo da lâmina 39, com as duas camadas vizinhas ditas para o termo do meio ser único"),
 ("au-serie", "ima", "decora", "trio enumerado com os extremos visíveis e a lacuna no do meio", "o trio de nomes vale para dois exemplos da lâmina 40"),
 ("au-medio-torax", "sinus", "contexto", "estrutura em negrito situada entre vizinhos visíveis", "o exemplo da lâmina 42, no eixo ântero-posterior"),
 ("au-lateralidade", "antif", "virion", "título com o eixo, critério concreto por linha e lacuna no nome", "quatro termos da lâmina 44, pares no mesmo índice"),
 ("au-partes", "ima", "lista", "conjunto enumerado com parte visível", "as quatro partes do tronco; as outras quatro vão no verso para a lista ficar completa"),
 ("au-regioes-mi", "antif", "padrao", "uma linha por item, critério visível e lacuna no nome", "o critério é o nome comum do segmento e a lacuna o nome anatômico da região"),
 ("au-cav-funcao", "ima", "decora", "lista curta com parte visível e lacuna no item a decorar", "funções e limites das cavidades, da lâmina 48"),
 ("au-dorsal-conteudo", "forame", "repetido", "dois compartimentos, cada um com o seu conteúdo", "as duas partes da cavidade dorsal no mesmo índice"),
 ("au-dorsal-ventral", "hifa", "oposicao", "causa visível (o que divide) levando ao nome", "a lacuna é o músculo que torna a cavidade ventral descontínua, e a segunda o compartimento de baixo"),
 ("au-toracica", "antif", "virion", "critério concreto por linha (o conteúdo) e lacuna no nome da parte", "três partes da cavidade torácica pelo que contêm"),
 ("au-caixa", "ima", "lista", "componentes enumerados com parte visível", "os componentes da caixa torácica da lâmina 54"),
 ("au-abd-limites", "sinus", "contexto", "universo em negrito e limite na lacuna", "a lacuna é o limite que a alternativa errada da prova omite"),
 ("au-pelvica-conteudo", "ima", "lista", "conteúdo enumerado com parte visível", "o conteúdo da cavidade pélvica; o da abdominal vai no verso"),
 ("au-pelve-limite", "sinus", "contexto", "universo em negrito e nome que se decora no fim", "o limite inferior da cavidade pélvica"),
 ("au-abdominopelvica", "sinus", "contexto", "universo em negrito e nome que se decora no fim", "a lacuna é a estrutura que marca o limite virtual, pedida no roteiro"),
 ("au-subdisciplinas", "ima", "decora", "conjunto enumerado com parte visível e lacunas nos itens que se decoram", "os ramos ligados à anatomia macroscópica da lâmina 4"),
 ("au-pelve-sexo", "autoim", "oposicao", "dois lados com o critério de cada um visível e as respostas no mesmo índice", "o critério são o ângulo subpúbico e a forma da abertura superior, da figura da lâmina 22"),
 ("au-corte-pe", "hifa", "decora", "causa visível levando ao nome", "a causa é o eixo longitudinal do pé ser horizontal, e a lacuna é o plano do corte"),
 ("au-planos-cortes", "forame", "oposicao", "dois grupos com o critério de cada um visível", "os planos ficam visíveis e a lacuna é o tipo de corte que os dois verticais produzem"),
 ("au-diafragma-niveis", "wound", "lista", "uma linha por item com o critério antes da lacuna", "as três passagens com o que atravessa cada uma e o nível vertebral na lacuna"),
]
linhas = ["# Revisão dos autorais — 2026-uc02-anatomia-01-planos-eixos", "",
          "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL, Parte D), com o Anti que ele evita.", ""]
DIV = {"au-formas-1", "au-termo-descritivo", "au-fatores", "au-principios", "au-planos", "au-intermedio-medio", "au-lateralidade", "au-regioes-mi"}
C = [x2 for x in C for x2 in ([(x[0] + "-a",) + x[1:], (x[0] + "-b",) + x[1:]] if x[0] in DIV else [x])]
for k, m, a, sem, ada in C:
    t, nid, tr = M[m]; an, at = A[a]
    linhas.append(f'- {k} — par: §{t} — tipo: {t} — MODELO {nid} — ANTI {an} — modelo: "{tr}" — anti: "{at}" — semelhança: {sem} — adaptação: {ada}')
(H / "REVISAO-AUTORAIS.md").write_text("\n".join(linhas) + "\n")
print(len(C), "autorais")
