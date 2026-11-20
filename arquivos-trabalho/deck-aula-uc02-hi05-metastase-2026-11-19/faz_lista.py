# Gera lista.json (versão 2) da aula UC02 Histologia 05 Interação epitélio-conjuntivo: metástase.
# A aula não tem lâminas: a única fonte da aula é o resumo da fala (Metástase.pdf, 6 páginas), tratado como "lâminas" 1–6.
import json
from pathlib import Path

R = Path(__file__).parent
itens = []


def it(id, fonte, ref, bloco, tipo, saber, porque="", arquivo=None, fora="", paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "tipo": tipo, "saber": saber, "porque": porque, "fora": fora}
    if arquivo:
        d["arquivo"] = arquivo
    if paginas:
        d["paginas"] = paginas
    itens.append(d)


def L(id, n, b, t, s, q="", fora=""):
    it(id, "lamina", str(n), b, t, s, q, fora=fora)


blocos = [
    {"id": "B1", "laminas": [1, 1], "papel": "principio", "titulo": "Resposta adaptativa, hiperplasia e neoplasia"},
    {"id": "B2", "laminas": [2, 2], "papel": "principio", "titulo": "Benigna × maligna, metástase, carcinoma e membrana basal"},
    {"id": "B3", "laminas": [3, 3], "papel": "principio", "titulo": "Câncer como doença genética: tempo, heterogeneidade e seleção clonal"},
    {"id": "B4", "laminas": [3, 4], "papel": "principio", "titulo": "Cascata metastática, anoikis e vias de disseminação"},
    {"id": "B5", "laminas": [4, 5], "papel": "principio", "titulo": "Invasão: membrana basal, metaloproteinases do estroma, EMT e caderinas"},
    {"id": "B6", "laminas": [5, 6], "papel": "principio", "titulo": "Macrófagos, angiogênese, circulação e nicho pré-metastático"},
]

# página 1 da fala
L("L1a", 1, "B1", "T1", "Envelhecer mais aumenta a chance de acumular alterações biológicas; com a transição epidemiológica o câncer ganha peso crescente na mortalidade",
  fora="motivação epidemiológica da abertura da fala, sem fato de histologia a cobrar; a ideia de acúmulo ao longo do tempo entra em L3c")
L("L1b", 1, "B1", "T2", "Resposta adaptativa: um estímulo (hormonal, inflamatório, lesão) aumenta a proliferação; quando o estímulo cessa, o tecido volta ao basal",
  "O controle da proliferação e a morte celular programada continuam funcionando e desfazem o excesso quando o sinal some")
L("L1c", 1, "B1", "T3", "Cicatrização é reparo, muitas vezes com fibrose (substituição por conjuntivo), e não neoplasia: tem sinal de início e de fim",
  "O que separa reparo de neoplasia é a dependência do estímulo: o reparo para quando a lesão fecha")
L("L1d", 1, "B1", "T1", "Neoplasia = neo (novo) + plasia (formação): aumento autônomo e persistente do número de células de um tecido",
  "O nome diz que é tecido novo que se forma por conta própria, não por demanda")
L("L1e", 1, "B1", "T2", "Critério da neoplasia: mesmo cessando o estímulo, o número de células continua aumentando ou se mantém aumentado",
  "Alterações genéticas e epigenéticas mudam os freios e aceleradores do ciclo celular e a susceptibilidade à apoptose, então a proliferação deixa de depender do estímulo")
L("L1f", 1, "B1", "T3", "Hiperplasia: aumento do número de células dependente de estímulo, em princípio reversível; quando passa a ser sustentado por alteração genética (autonomia), vira neoplasia",
  "A autonomia genética é o que transforma um aumento reversível em persistente")
# página 2
L("L2a", 2, "B2", "T3", "Neoplasia benigna cresce limitada ao local, sem invasão destrutiva; maligna (câncer) invade o tecido e pode dar metástase",
  "Invasão e metástase, não o tamanho, definem câncer na prática")
L("L2b", 2, "B2", "T1", "Metástase: meta (além, distância) + stasis (parada, estabelecimento): células tumorais que se estabelecem longe do sítio primário",
  "O nome descreve o que a célula faz: para e se instala longe da origem")
L("L2c", 2, "B2", "T2", "Nas leucemias o tecido de origem (sangue e medula) já é sistêmico, por isso o raciocínio de metástase é diferente",
  "Célula que já circula não precisa invadir nem intravasar para chegar longe")
L("L2d", 2, "B2", "T3", "No cólon: epitélio com muitas células justapostas e pouca matriz; membrana basal separando; conjuntivo com menos células, mais matriz e os vasos sanguíneos e linfáticos",
  "Os vasos ficam no conjuntivo, então a célula epitelial só chega a eles depois de atravessar a membrana basal")
L("L2e", 2, "B2", "T2", "Carcinoma (câncer epitelial) invade quando as células perdem a organização, atravessam a membrana basal e entram no conjuntivo; invasão é marco de malignidade",
  "Atravessar a membrana basal coloca a célula junto aos vasos do conjuntivo, de onde pode metastatizar")
L("L2f", 2, "B2", "T1", "H&E: hematoxilina cora o que é ácido (núcleo, DNA, RNA) de escuro; eosina cora o que é básico ou proteico (citoplasma, matriz) de rosa; mostra arquitetura e sinais de invasão",
  "Corante básico se liga a ácidos nucleicos, corante ácido a proteínas")
# página 3
L("L3a", 3, "B3", "T1", "Câncer associa-se a mutações, translocações, inversões e mudanças epigenéticas (organização e expressão do genoma)",
  "São alterações herdadas pelas células-filhas, por isso a proliferação anormal se perpetua no clone")
L("L3b", 3, "B3", "T1", "A maioria dos cânceres não é hereditária: os hereditários são cerca de 5 a 10%",
  "A maior parte das alterações é adquirida nas células somáticas ao longo da vida")
L("L3c", 3, "B3", "T2", "Da primeira alteração ao câncer clinicamente detectável podem passar décadas em adultos: acúmulo de alterações e seleção de clones",
  "Uma alteração só não basta; o clone precisa acumular várias, e cada uma é selecionada ao longo do tempo")
L("L3d", 3, "B3", "T2", "Heterogeneidade tumoral: regiões do tumor têm mutações diferentes; a metástase pode vir de um subclone e não ter a alteração-alvo do primário",
  "Por isso o tratamento dirigido ao alvo do primário pode falhar na metástase e surgem resistência e a necessidade de medicina de precisão")
L("L3e", 3, "B3", "T3", "Forças que selecionam clones: intrínseca, reparo de DNA ineficiente (mais mutações, mais diversidade); extrínseca, o sistema imune (vigilância), que declina com a idade",
  "Reparo pior gera mais variantes; o imune elimina as aberrantes, e a exaustão dele deixa escapar o clone, base da imunoterapia")
L("L3f", 3, "B4", "T4", "Cascata metastática: crescer no tecido de origem, invadir o conjuntivo e alcançar vasos, intravasar, sobreviver na circulação, extravasar, colonizar o novo microambiente",
  "Cada etapa é uma barreira; a célula precisa vencer todas, por isso a maioria das células que se soltam não forma metástase")
# página 4
L("L4a", 4, "B4", "T2", "Anoikis: morte por desalojamento, quando a célula perde contato com seu nicho ou matriz; para metastatizar a célula tumoral precisa resistir à anoikis",
  "Célula epitelial normal depende do sinal de adesão para sobreviver; sem ele, longe da origem, morre")
L("L4b", 4, "B4", "T2", "Bloquear metástase ainda é difícil porque há mais de um mecanismo de invasão (migração coletiva e individual); bloqueado um, o tumor escapa pelo outro",
  "Vias redundantes deixam rota de fuga quando só uma é bloqueada")
L("L4c", 4, "B4", "T2", "HPV: a integração do genoma viral na célula hospedeira, com os genes E6 e E7, desregula o ciclo celular; o que se espalha é a célula transformada, não o vírus",
  "Célula com o vírus integrado não produz partícula viral, então dissemina por metástase e não por infecção")
L("L4d", 4, "B4", "T2", "Carcinomas disseminam predominantemente pela via linfática; por isso os linfonodos são centrais no estadiamento e retirados na cirurgia",
  "A célula de carcinoma no sangue é rara; o linfático do conjuntivo é a rota mais comum")
L("L4e", 4, "B5", "T2", "No epitélio as células ficam contidas acima da lâmina basal; a invasão começa quando ela deixa de ser contínua e as células emitem projeções, atravessam e entram no conjuntivo (microinvasão)",
  "A lâmina basal é a barreira física entre a célula epitelial e os vasos do conjuntivo")
# página 5
L("L5a", 5, "B5", "T2", "Metaloproteinases (MMPs) degradam a matriz extracelular: enzimas dependentes de metal, com especificidade para componentes da matriz",
  "Degradar a matriz e a lâmina basal abre o caminho físico da invasão")
L("L5b", 5, "B5", "T2", "Quem produz as MMPs no câncer muitas vezes não é a célula tumoral: a estromelisina-3 (MMP-11) aparece nos fibroblastos do estroma ao redor do tumor",
  "A célula tumoral convence o estroma a trabalhar por ela, com gradiente: o estroma mais perto reage mais")
L("L5c", 5, "B5", "T2", "Câncer é doença do microambiente: o estroma (fibroblastos, macrófagos, endotélio e vasos, matriz, células imunes) participa, e é alvo terapêutico mais estável geneticamente que o tumor",
  "O estroma não acumula as mutações do tumor, então um alvo nele muda menos")
L("L5d", 5, "B5", "T2", "Transição epitélio-mesênquima (EMT): para sobreviver e migrar no conjuntivo, a célula tumoral passa a parecer célula mesenquimal",
  "Perder a adesão epitelial e ganhar mobilidade de mesenquimal permite andar pela matriz do conjuntivo")
L("L5e", 5, "B5", "T2", "Plasticidade: no sítio metastático pode haver reversão por transição mesênquima-epitélio (MET), reorganizando a arquitetura epitelial no órgão-alvo",
  "Para colonizar e proliferar, a célula volta ao fenótipo epitelial")
L("L5f", 5, "B5", "T1", "Epitélio depende de junções aderentes, mediadas por caderinas em interação homotípica",
  "Caderina liga caderina igual na célula vizinha, por isso mantém o epitélio unido")
L("L5g", 5, "B5", "T2", "Quando as junções aderentes se perdem, a β-catenina deixa de ficar presa na membrana, vai ao núcleo e ativa transcrição ligada a migração e invasão; WNT estabiliza a β-catenina",
  "A mesma proteína que ancora a caderina vira sinal nuclear quando a adesão se desfaz")
L("L5h", 5, "B6", "T2", "Diálogo bidirecional: a célula tumoral recruta e ativa macrófagos, e eles secretam fatores que estimulam migração e intravasão",
  "Os macrófagos do estroma ajudam a célula a entrar no vaso")
# página 6
L("L6a", 6, "B6", "T1", "Angiogênese tumoral: o tumor induz vasos novos; fatores VEGF (principal), FGF e PDGF",
  "Um tumor que cresce precisa de suprimento e de vaso para disseminar")
L("L6b", 6, "B6", "T2", "Vascularização intratumoral anômala: aumenta pressão intersticial e estresse sólido e piora a entrega de oxigênio, fármacos e células imunes",
  "Vasos desorganizados perfundem mal, o que atrapalha o tratamento")
L("L6c", 6, "B6", "T1", "A maior parte das células tumorais circulantes morre em 24 a 48 horas",
  "Estresse mecânico, ataque imune e anoikis na circulação matam as isoladas")
L("L6d", 6, "B6", "T2", "Células tumorais em grupos (clusters) revestidos por plaquetas têm mais chance de metástase: as plaquetas protegem contra leucócitos e favorecem adesão e extravasamento",
  "O revestimento de plaquetas esconde a célula do imune e a ajuda a aderir ao endotélio")
L("L6e", 6, "B6", "T2", "Nicho pré-metastático: antes da chegada, o tumor primário envia sinais sistêmicos (vesículas extracelulares) que recrutam células mieloides da medula ao órgão-alvo, e elas remodelam a matriz",
  "O solo é preparado antes da semente chegar; com células marcadas, as da medula chegam antes das tumorais")
L("L6f", 6, "B6", "T2", "Biópsia líquida: procurar vestígios tumorais (DNA, RNA, fragmentos) no sangue, saliva ou urina, porque a célula tumoral íntegra circulante é rara",
  "Fragmentos de ácido nucleico tumoral são mais abundantes que células inteiras")
L("L6g", 6, "B6", "T1", "Fronteiras de pesquisa: imagens e análise de dados para detecção precoce e estratégias para bloquear o nicho pré-metastático",
  fora="perspectiva de pesquisa sem fato fixo; o nicho pré-metastático em si entra em L6e e a biópsia líquida em L6f")
L("L6h", 6, "B6", "T1", "Tecidos e tumores não são assépticos: podem ter microbiota (bactérias, fungos, vírus) que pode interferir com a progressão tumoral",
  fora="perspectiva de pesquisa citada como camada nova, sem mecanismo estabelecido na aula; o vírus (HPV) entra em L4c")

# prova P2 (mesma questão na composta e na de histologia)
PQ = [
    ("a", "INCORRETA da prova: as células do carcinoma não são as únicas a produzir metaloproteinases; o estroma (fibroblastos) também produz e muitas vezes é a principal fonte", "B5", "T2", "A célula tumoral induz o estroma a degradar a matriz por ela"),
    ("b", "Correta na prova: células epiteliais normais frequentemente não sobrevivem nem proliferam em contato direto com a matriz extracelular do conjuntivo", "B4", "T2", "O sinal de sobrevivência vem da lâmina basal certa; fora dela entra a anoikis"),
    ("c", "Correta na prova: a célula reconhece o tecido em que está em parte pela sinalização deflagrada pela ocupação das integrinas, receptores de moléculas da matriz", "B5", "T2", "A integrina ocupada informa à célula em que matriz ela está"),
    ("d", "Correta na prova: para sobreviver à distância do tecido de origem, a célula cancerosa precisa resistir à anoikis", "B4", "T2", "Sem resistência à morte por desalojamento, a célula morre no conjuntivo, na circulação ou no órgão-alvo"),
]
for x, s, b, t, q in PQ:
    it(f"F8p5{x}", "prova", f"P2 composta online turma 108, p. 5, alternativa {x}", b, t, s, q, arquivo="F8", paginas=[5])
it("F9p6", "prova", "P2 histologia 2023, p. 6 (mesma questão de invasão local; gabarito: alternativa B, a das MMPs)", "B5", "T2",
   "Gabarito da P2 2023: a alternativa incorreta é a de que só as células do carcinoma produzem metaloproteinases", "Confirma que o estroma é fonte de MMP", arquivo="F9", paginas=[6])

# livro
J = {
    81: ("B1", "T1", "Junqueira: neoplasia é massa de tecido por proliferação descontrolada; benignas crescem devagar e ficam localizadas; malignas crescem rápido e se espalham, gerando metástases; câncer = neoplasia maligna; tumor maligno epitelial mostra mais mitoses e núcleos de tamanho e forma variados", "As mitoses e o pleomorfismo nuclear mostram a proliferação sem controle"),
    106: ("B2", "T1", "Junqueira: carcinoma é tumor maligno epitelial, sarcoma é do conjuntivo, adenocarcinoma é de epitélio glandular (o mais comum em adultos); após os 45 anos a maioria é epitelial; queratinas na imunocitoquímica ajudam a diagnosticar carcinoma indiferenciado", "A queratina denuncia a origem epitelial mesmo quando a morfologia não mostra"),
    87: ("B2", "T1", "Junqueira: lâmina basal tem colágeno IV, laminina, entactina e proteoglicano (perlecan) e se prende ao conjuntivo por fibrilas de colágeno VII; promove adesão, filtra, dá polaridade, regula proliferação e serve de caminho para migração", "É a matriz que o carcinoma precisa degradar para invadir"),
    130: ("B5", "T2", "Junqueira: integrinas são receptores de matriz (colágeno, fibronectina, laminina), de ligação de baixa afinidade dependente de Ca2+ ou Mg2+, que se ligam e soltam e se prendem à actina por talina, vinculina e paxilina", "Ligar e soltar deixa a célula explorar o ambiente sem perder contato, e o sinal passa nos dois sentidos"),
}
for p, (b, t, s, q) in J.items():
    it(f"F38p{p}", "livro", f"Junqueira, pdf {p}", b, t, s, q, arquivo="F38", paginas=[p])

lista = {
    "versao": 2,
    "revisao_feedback": 1,
    "o_que_a_aula_ensina": "Como uma proliferação deixa de ser adaptativa e vira neoplasia; o que define câncer (invasão e metástase); como um carcinoma atravessa a membrana basal e invade o conjuntivo; o câncer como doença genética com heterogeneidade e seleção clonal; a cascata metastática com anoikis, metaloproteinases do estroma, EMT e MET, caderinas e β-catenina, macrófagos, angiogênese, plaquetas e o nicho pré-metastático.",
    "onde_se_encaixa": "Aula 6 da P1 de Histologia da UC02: aplica epitélio, membrana basal e conjuntivo (aulas 01 e 02) ao câncer; base para patologia geral e oncologia.",
    "o_que_lembrar": "Hiperplasia depende do estímulo, neoplasia não; maligna invade e dá metástase; carcinoma invade ao atravessar a membrana basal; cascata em seis etapas; anoikis; MMPs muitas vezes do estroma (MMP-11 em fibroblastos); EMT e MET; perda de caderina libera β-catenina; VEGF; plaquetas protegem as células circulantes; via linfática nos carcinomas; nicho pré-metastático.",
    "clinica_e_tema": True,
    "motivo_clinica": "A aula inteira é sobre câncer e metástase; os cards cobram o mecanismo celular e tecidual (membrana basal, matriz, adesão), sem estadiamento nem conduta.",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": {},
    "paginas_sem_conteudo": {},
    "trechos": {"F8": "5", "F9": "6", "F38": "81,87,106,130"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
