# Planejamento (lista v3) da UC03 P4 · Radiologia 84 Princípios da radioterapia (Prof. Eduardo Weltman). Gera lista.json.
# Fontes: 137 lâminas (F1), transcrição da videoaula por Whisper local (F87), compilado UC3 p. 582-583 (F22),
# P4 2019 2.12 (F55), P4 2024 1.9 (F56), Robbins cap. 9 p. 431-434 (F86, págs. 452-455 do PDF).
import json
from pathlib import Path

RUN = Path(__file__).parent
I = []


def it(id, fonte, ref, bloco, tipo, saber, porque="", arquivo=None, paginas=None, elementos=None, fora="", nao_lista=""):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "tipo": tipo, "saber": saber, "porque": porque, "fora": fora}
    if arquivo:
        d["arquivo"] = arquivo
    if paginas:
        d["paginas"] = paginas
    if elementos:
        d["elementos"] = elementos
    if nao_lista:
        d["nao_lista"] = nao_lista
    I.append(d)


L = lambda n, *a, **k: it(f"L{n}", "lamina", str(n), *a, **k)
TR = "F87"
T = lambda id, pags, *a, **k: it(id, "transcricao", f"transcrição p. {pags[0]}", *a, arquivo=TR, paginas=pags, **k)
LV = lambda id, pag, *a, **k: it(id, "livro", f"Robbins p. {pag - 21} (PDF {pag})", *a, arquivo="F86", paginas=[pag], **k)
RS = lambda id, pag, *a, **k: it(id, "resumo", f"Compilado UC3 p. {pag}", *a, arquivo="F22", paginas=[pag], **k)
PV = lambda id, arq, pag, ref, *a, **k: it(id, "prova", ref, *a, arquivo=arq, paginas=[pag], **k)
SEM = "lâmina de transição/ilustração sem conteúdo novo"

# ---------------- B1 O que é radioterapia e radiobiologia (L1-L11)
L(1, "B1", "T5", "Capa: Princípios de Radioterapia (Eduardo Weltman, FMUSP/HIAE)", fora="capa: título e autor, sem conteúdo")
L(2, "B1", "T5", "Sumário: radiobiologia, técnicas de radioterapia, conclusões", fora="sumário; os três blocos viram os blocos do deck")
L(3, "B1", "T5", "Sumário repetido", fora="repete L2")
L(4, "B1", "T5", "Sumário da radiobiologia: radiobiologia, radiações ionizantes na matéria viva, radiossensibilidade, radiocurabilidade", fora="sumário; cada tópico é um bloco")
L(5, "B1", "T5", "Sumário repetido", fora="repete L4")
L(6, "B1", "T5", "Piada do raio laser do Flash Gordon", fora="ilustração sem conteúdo (L7 dá a definição)")
L(7, "B1", "T1", "Radioterapia é o tratamento que usa radiações ionizantes, que arrancam elétrons dos átomos da matéria viva",
  "o efeito terapêutico vem da ionização das moléculas da célula, não de calor nem de luz")
L(8, "B1", "T5", "Radiobiologia estuda os mecanismos de interação das radiações ionizantes com a matéria viva (está para a radioterapia como a bioquímica para a farmacologia)",
  "entender a ação molecular e celular é o que permite prever o efeito biológico da dose")
L(9, "B1", "T1", "A radiação ionizante age por ionização das moléculas, sem efeito térmico: o dano é químico (arquitetura molecular alterada), não aquecimento",
  "a energia depositada numa dose terapêutica é pequena demais para aquecer o tecido, mas basta para ionizar moléculas e quebrar ligações")
L(10, "B1", "T5", "Frase de Marie Curie: nada é para ser temido, só entendido", fora="citação sem conteúdo")
L(11, "B1", "T5", "Sumário da radiobiologia repetido", fora="repete L4")

# ---------------- B2 Radiações ionizantes na matéria viva: curva de sobrevida e teoria dos alvos (L12-L29)
L(12, "B2", "T6", "Curva de sobrevida (Puck & Marcus 1956, células HeLa): fração de sobrevida (colônias que ainda crescem) × dose em escala semilog tem fase de ombro e fase exponencial",
  "no ombro a célula ainda repara o dano subletal, por isso pequenos aumentos de dose matam pouco; vencido o ombro, cada dose mata uma fração constante (reta no semilog)")
L(13, "B2", "T4", "Possíveis alvos da radiação na célula: membrana e receptores de morte, mitocôndrias, mecanismos citoplasmáticos (esfingomielinases/ceramidas, SAPK/JNK, PI3K) e núcleo/DNA; morte = apoptose + necrose",
  "qualquer molécula pode ser ionizada, mas só lesões em estruturas que disparam morte ou impedem divisão matam a célula",
  elementos=["mitochondria", "death receptors", "cytoplasmic signaling (ceramide)", "nuclear DNA"])
L(14, "B2", "T1", "O DNA nuclear é o principal alvo da radiação",
  "é uma molécula única e insubstituível por célula; uma lesão grave nele impede a divisão, enquanto proteínas e organelas lesadas são repostas")
L(15, "B2", "T3", "O dano ao DNA ocorre por ação direta e por ação indireta",
  "a radiação pode ionizar o próprio DNA ou ionizar outra molécula vizinha cujo produto reativo chega ao DNA")
L(16, "B2", "T3", "Ao longo do feixe há ionizações isoladas (esparsas, multi-target: muitas são necessárias para um efeito) e ionizações densas (single hit: um só evento basta)",
  "a energia se deposita em padrões diferentes no trajeto; o evento denso quebra as duas fitas de uma vez, os esparsos precisam se somar")
L(17, "B2", "T5", "Multi-target + single hit coexistem no feixe", fora="repete L16")
L(18, "B2", "T5", "Multi-target com ação direta e indireta", fora="repete L15/L16")
L(19, "B2", "T1", "Ação direta: a radiação atinge a própria molécula de DNA e altera sua estrutura",
  "a ionização acontece no próprio DNA, sem intermediário")
L(20, "B2", "T1", "Ação indireta: a radiação ioniza a água (molécula mais abundante da célula) e gera radicais livres que lesam o DNA; é a via mais frequente",
  "como a célula é sobretudo água, a maior parte das ionizações cai nela e produz radicais (•OH) que difundem até o DNA")
L(21, "B2", "T5", "Esquema da ação indireta com elétrons e íons", fora="repete L20")
L(22, "B2", "T5", "Esquema da ação direta + indireta", fora="repete L19/L20")
L(23, "B2", "T1", "As ionizações esparsas somadas causam dano ao DNA, que enzimas de reparo podem consertar (as mesmas que corrigem erros da mitose)",
  "o dano do multi-target é pequeno e reparável; por isso ele só mata se não for reparado a tempo")
L(24, "B2", "T1", "O oxigênio fixa o dano ao DNA causado pela radiação: muito eletrofílico, reage com o radical no DNA e torna a lesão permanente antes do reparo",
  "sem O2 o radical no DNA pode ser restaurado; com O2 forma-se um peróxido que as enzimas não revertem, então o dano vira definitivo")
L(25, "B2", "T5", "Single hit com ação direta + indireta", fora="repete L16")
L(26, "B2", "T1", "No single hit, a ionização densa destrói muito DNA de uma vez, com ou sem fixação pelo oxigênio",
  "a lesão densa já é grande e irreparável por si; por isso depende pouco do O2")
L(27, "B2", "T5", "Resultado do single hit (DNA fragmentado)", fora="repete L26")
L(28, "B2", "T4", "Consequências da alteração do DNA pela inativação de genes: gene fundamental → perda da clonogenicidade (morte antes da 7ª mitose); pouco importante → alteração de função; sem importância → nada (50.000 genes, ~10% funcionantes); p53 → carcinogênese",
  "o efeito depende de qual gene foi atingido: só a perda de gene essencial mata, e a célula pode ainda se dividir algumas vezes antes de morrer; a perda do guardião p53 deixa a célula viver com mutações",
  elementos=["essential gene: loss of clonogenicity", "minor gene: altered function", "nonfunctional gene: no effect", "p53: carcinogenesis"])
L(29, "B2", "T4", "Resumo: alvo é o DNA nuclear; ação direta e indireta; single hit e multitarget; efeito biológico pela inativação de genes",
  "o resumo amarra alvo → modo de ação → padrão de ionização → consequência",
  elementos=["nuclear DNA target", "direct and indirect action", "single hit and multitarget", "gene inactivation"])

# ---------------- B3 Radiossensibilidade celular (L30-L37)
L(30, "B3", "T5", "Sumário (radiossensibilidade)", fora="repete L4")
L(31, "B3", "T5", "Radiossensibilidade é propriedade de todas as células vivas, de vírus a mamíferos: acima de certa dose nenhuma célula sobrevive",
  "toda célula tem DNA que a radiação lesa; o que muda é a dose necessária")
L(32, "B3", "T4", "Fatores da radiossensibilidade celular: indivíduo, tecido de origem, oxigenação, índice mitótico, fase do ciclo celular",
  "cada fator muda quanto dano a célula sofre (O2, ciclo) ou quanto ela repara/expõe (indivíduo, proliferação, linhagem)",
  elementos=["individual", "tissue of origin", "oxygenation", "mitotic index", "cell cycle phase"])
L(33, "B3", "T6", "Parâmetros da curva de sobrevida: n (número de extrapolação), Dq (dose limiar, largura do ombro), D0 (inclinação da parte exponencial); a radiossensibilidade de cada linhagem se mede pelo tamanho do ombro e pela inclinação",
  "ombro largo = muito reparo de dano subletal; D0 pequeno = reta íngreme = célula sensível")
L(34, "B3", "T6", "Tecido de origem: cada linhagem tem curva própria; tumor de tecido sensível é sensível (linfoma) e de tecido resistente é resistente (osteossarcoma); melanoma sobre alça intestinal: perfura o intestino antes de matar o melanoma",
  "o tumor herda a radiossensibilidade do tecido de origem; se o tecido normal vizinho é mais sensível que o tumor, ele é lesado antes")
L(35, "B3", "T6", "Oxigenação: a radiossensibilidade sobe com a pressão parcial de O2 e satura acima de ~20-30 mmHg; célula bem oxigenada é ~2,7× mais sensível que a totalmente hipóxica (razão de aumento pelo oxigênio)",
  "o O2 fixa o dano do DNA (L24); o tumor hipóxico escapa porque o dano é reparado")
L(36, "B3", "T6", "Índice mitótico e fase do ciclo: células que se dividem mais são mais sensíveis; G2/M é a fase mais sensível e o final de S a mais resistente",
  "na mitose o DNA está condensado sem tempo de reparar; no fim de S há cromátide-irmã para recombinação homóloga e muita enzima de reparo")
L(37, "B3", "T4", "Resumo: a radiossensibilidade depende do indivíduo, linhagem celular, oxigenação, índice mitótico e fase do ciclo; propriedade de todos os tecidos",
  "resume os cinco fatores", elementos=["individual", "cell lineage", "oxygenation", "mitotic index", "cell cycle phase"])

# ---------------- B4 Radiocurabilidade tumoral e efeito terapêutico (L38-L51)
L(38, "B4", "T5", "Sumário (radiocurabilidade)", fora="repete L4")
L(39, "B4", "T3", "Radiocurabilidade é propriedade dos tumores (chance de destruir até a última célula clonogênica); radiossensibilidade é propriedade de toda célula",
  "um tumor pode ser sensível e ainda assim incurável se for grande ou estiver colado a tecido crítico")
L(40, "B4", "T4", "Fatores da radiocurabilidade tumoral: radiossensibilidade tumoral, volume tumoral (número de células), percentual de células clonogênicas, relações com tecidos normais, possibilidades técnicas",
  "curar exige matar todas as células clonogênicas sem lesar o tecido normal além do tolerável",
  elementos=["radiosensitivity", "tumor volume", "clonogenic fraction", "normal tissue relations", "technical possibilities"])
L(41, "B4", "T1", "Volume tumoral: a morte celular é exponencial (cada dose mata uma fração); 10^12 células = 1 kg e 10^9 = 1 g; cair 10 logs deixa 10^2 células (recidiva > 90%) no tumor de 1 kg e 10^-1 célula (controle > 90%) no de 1 g",
  "como a dose mata uma fração e não um número fixo, o mesmo tratamento deixa sobreviventes proporcionais ao tamanho inicial; por isso diagnóstico precoce e abordagem multidisciplinar aumentam a cura")
L(42, "B4", "T1", "Percentual de células clonogênicas: só elas precisam morrer; 10% de 10^12 = 10^11 × 0,01% de 10^12 = 10^8 (melanoma é quase todo célula tumoral; Hodgkin tem poucas células malignas no meio de estroma)",
  "o estroma, a fibrose e o infiltrado não precisam ser mortos e involuem depois; o alvo real é o número de clonogênicas")
L(43, "B4", "T3", "Radiossensibilidade × radiocurabilidade: tecidos normais e neoplasia se misturam; um tumor radiossensível pode não ser radiocurável",
  "a curabilidade depende também do volume, das clonogênicas e do tecido normal ao redor")
L(44, "B4", "T1", "Relação tumor × tecidos normais: tumor de cabeça e pescoço infiltrando a medula precisaria de 70-80 Gy, mas a mielite transversa começa a partir de ~50 Gy; só com radioterapia não se cura sem deixar o paciente tetraplégico",
  "o limite da dose é o tecido normal mais sensível no campo, não o tumor")
L(45, "B4", "T3", "Efeitos agudos: lesão dos tecidos normais de renovação rápida durante/logo após o tratamento; hoje são paliáveis",
  "tecidos que se dividem muito (mucosa, pele, medula) perdem as células que repõem o epitélio logo depois da irradiação")
L(46, "B4", "T3", "Efeitos tardios (sequelas): meses a anos depois, permanentes; são o que mais se teme e entram no balanço risco × benefício",
  "vêm da lesão vascular e da perda de células de tecidos que se renovam devagar, substituídas por fibrose, e não se revertem")
L(47, "B4", "T5", "Primum non nocere (Hipócrates): o tratamento não pode ser mais nocivo que a doença",
  "princípio que justifica limitar a dose pelo tecido normal")
L(48, "B4", "T5", "Tolerância dos tecidos normais (Emami): TD 5/5 = dose com 5% de sequela em 5 anos e TD 50/5 = 50%; ex.: encéfalo 1/3 60 → 75 Gy (necrose), nervo óptico 50 → 65 Gy (cegueira), medula 47-50 Gy (mielite), cristalino 10 → 18 Gy (catarata); com fracionamento de 1,8-2,5 Gy/dia",
  "o risco de sequela sobe rápido entre 5% e 50% com pouca dose a mais; e quanto menor o volume irradiado, maior a dose tolerada")
L(49, "B4", "T3", "Efeito terapêutico = balanço entre lesão tumoral e lesão do tecido normal",
  "a mesma dose atinge os dois; ganha-se quando o tumor sofre mais que o tecido normal")
L(50, "B4", "T4", "Resumo da radiocurabilidade: depende da radiossensibilidade, volume, % de clonogênicas, relação com tecidos normais; efeito terapêutico = destruição tumoral × efeitos colaterais/sequelas",
  "resume os fatores", elementos=["radiosensitivity", "tumor volume", "clonogenic fraction", "normal tissue relations"])
L(51, "B4", "T4", "O efeito terapêutico depende do volume a tratar (diagnóstico precoce, abordagem multidisciplinar), da relação tumor × tecidos e das possibilidades técnicas",
  "menos células para matar e mais precisão para poupar o normal aumentam a margem",
  elementos=["tumor volume (early diagnosis, multidisciplinary)", "tumor-normal tissue relation", "technical possibilities"])

# ---------------- B5 Técnicas: teleterapia (L52-L117)
L(52, "B5", "T5", "Sumário (técnicas)", fora="repete L2")
L(53, "B5", "T4", "Três formas de radioterapia: teleterapia, braquiterapia e fontes não seladas (estas da medicina nuclear, ex.: iodo radioativo na tireoide)",
  "a diferença é onde está a fonte: fora do corpo, encostada/dentro do tumor, ou dissolvida e captada pelo próprio tecido",
  elementos=["teletherapy", "brachytherapy", "unsealed sources"])
L(54, "B5", "T5", "Teleterapia e braquiterapia (âmbito da radio-oncologia)", fora="repete L53")
L(55, "B5", "T5", "Destaque teleterapia", fora="repete L53")
L(56, "B5", "T5", "Röntgen descobriu os raios X em 1895; a teleterapia começou em 1897 (sarcoma de pele controlado com raios X)",
  "sem anestesia nem antibiótico, quase tudo se tratava com a radiação recém-descoberta")
L(57, "B5", "T3", "Teleterapia: fonte a ≥ 20 cm do tumor, irradiação de fora para dentro, tratamentos locais, regionais e de grandes volumes",
  "a fonte afastada cobre áreas grandes e profundas, mas o feixe atravessa tecido normal no caminho")
L(58, "B5", "T5", "Radioterapia convencional em lesões superficiais: carcinoma basocelular e hemangioma", fora="repete T15a e T15b (a fala dá o princípio dos dois exemplos)")
L(59, "B5", "T5", "Evolução dos aparelhos: 1897, 1951 (cobalto), 1953 (acelerador)", fora="repete T15a")
L(60, "B5", "T6", "Curvas de dose em profundidade: quanto maior a energia do feixe (raios X de baixa voltagem → cobalto → acelerador de 4 a 25 MV), mais fundo fica o máximo de dose e menor a dose na pele", fora="repete T15a (a fala dá os números da curva)")
L(61, "B5", "T5", "Evolução: dose-eritema (1895), dosimetria precisa e planejamento 2D (1955), informática nos anos 70", fora="linha do tempo; o princípio vai em L65")
L(62, "B5", "T1", "Década de 70: a TC trouxe anatomia precisa e a densidade eletrônica dos tecidos para o cálculo de dose; anos 80 planejamento 3D, radioterapia conformacional e radiocirurgia; anos 90 IMRT",
  "a TC mostra o alvo e permite calcular a dose em cada tecido, base do planejamento 3D")
L(63, "B5", "T1", "Século 21: IGRT (localização em tempo real, reprodutibilidade do posicionamento, radioterapia adaptativa) e radiocirurgia extracraniana",
  "ver o alvo no momento de cada aplicação permite margens menores e alta precisão em todo o corpo")
L(64, "B5", "T5", "Ilustração 'em resumo'", fora="ilustração sem conteúdo")
L(65, "B5", "T4", "Evolução técnica: arcaica (dose-eritema, sem planejamento, campos diretos) → convencional (dosimetria aproximada, planejamento pelos limites ósseos, campos paralelos coplanares) → conformacional (dosimetria milimétrica, planejamento sobre estruturas, não coplanar, modulação de intensidade, radiocirurgia)",
  "cada passo troca o referencial de planejamento (pele → osso → o próprio tumor), estreitando o volume de tecido normal irradiado",
  elementos=["archaic: dose-erythema", "conventional: bony landmarks", "conformal: target structures"])
L(66, "B5", "T6", "Radioterapia convencional no pulmão: o PTV recebe a dose, mas volume cardíaco e pulmonar são tratados sem necessidade",
  "campos paralelos planejados por limites ósseos não se moldam ao alvo")
L(67, "B5", "T6", "Par de campos oblíquos e TC de controle com fibrose pulmonar no campo irradiado", fora="repete L66 (consequência ilustrada)")
L(68, "B5", "T6", "Radioterapia conformada com IMRT: distribuição de dose ajustada ao PTV, poupando coração e pulmão",
  "a modulação do feixe molda a isodose ao contorno do alvo")
L(69, "B5", "T2", "Planejamento começa pela TC de planejamento, com o paciente na posição de tratamento",
  "a dose é calculada sobre a anatomia exata da posição em que o paciente será tratado")
L(70, "B5", "T5", "TC espiral com cortes de 3-5 mm e marcas de referência", fora="repete L69")
L(71, "B5", "T5", "No planejamento 3D desenham-se na TC o GTV (tumor visível, primário e linfonodos) e os órgãos normais; o PTV acrescenta margem para incerteza de posição",
  "com alvo e órgãos contornados o sistema calcula quanto cada um recebe e prevê resposta e efeito colateral")
L(72, "B5", "T1", "Fusão de imagens TC + RM melhora a definição do alvo",
  "a RM mostra melhor o tumor em partes moles; a TC dá a geometria e a densidade para o cálculo")
L(73, "B5", "T1", "Volume-alvo biológico (BTV): PET e RM funcionais mostram hipóxia, carga tumoral e proliferação dentro do GTV para escalar dose onde o tumor é mais resistente",
  "subvolumes hipóxicos ou mais proliferativos são radiorresistentes e pedem mais dose")
L(74, "B5", "T5", "Teleterapia convencional: campo único de alta energia", fora="repete T19b")
L(75, "B5", "T5", "Campos paralelos e opostos; três campos", fora="repete T19b")
L(76, "B5", "T5", "TC espiral com cortes de 2,5 mm para radiocirurgia", fora="repete L69")
L(77, "B5", "T4", "Radioterapia estereotáxica: tratamento fracionado, localização estereotáxica, imobilização realocável (máscara), campos não coplanares, alta precisão",
  "a máscara reposiciona a cabeça no mesmo ponto a cada sessão, permitindo fracionar com precisão de radiocirurgia",
  elementos=["fractionated", "stereotactic localization", "relocatable immobilization", "non-coplanar fields"])
L(78, "B5", "T5", "Reconstrução 3D das estruturas no planejamento", fora="repete L62")
L(79, "B5", "T5", "Múltiplos campos não coplanares e DRR", fora="repete L77")
L(80, "B5", "T1", "IMRT: radioterapia com modulação da intensidade do feixe",
  "variar a intensidade dentro de cada feixe permite moldar a dose a alvos côncavos e poupar órgãos vizinhos")
L(81, "B5", "T1", "No acelerador linear, o colimador de múltiplas folhas (MLC) modula a intensidade do feixe na IMRT",
  "as lâminas se movem durante a irradiação, bloqueando partes do feixe e criando intensidades diferentes")
L(82, "B5", "T5", "IMRT: feixe modulado, curvas de isodose, reconstrução 3D", fora="repete L80/L81")
L(83, "B5", "T5", "Doses de restrição em cabeça e pescoço (formulário do serviço)", fora="ficha de serviço; o princípio de tolerância vem em L48")
L(84, "B5", "T5", "Isodoses com IMRT em cabeça e pescoço", fora="repete L68")
L(85, "B5", "T1", "VMAT: modulação volumétrica da intensidade em arco, com o gantry girando durante a irradiação",
  "irradiar enquanto gira dá a conformação da IMRT em menos tempo")
L(86, "B5", "T5", "Radiocirurgia (Leksell, 1951): radioterapia dirigida por estereotaxia a um volume intracraniano pequeno, em sessão única com dose elevada",
  "concentrar toda a dose num alvo pequeno, localizado com precisão milimétrica, poupa o cérebro ao redor")
L(87, "B5", "T4", "Radiocirurgia: lesões intracranianas < 4 cm, dose única e elevada, localização estereotáxica, alta precisão",
  "dose ablativa só é segura se o volume é pequeno e o alvo é atingido com precisão",
  elementos=["intracranial lesion smaller than 4 cm", "single high dose", "stereotactic localization", "high precision"])
L(88, "B5", "T4", "Aparelhos de radiocirurgia: Gamma Knife, aceleradores lineares, aceleradores de partículas, Cyberknife, tomoterapia",
  "várias máquinas fazem o mesmo princípio de dose ablativa precisa", elementos=["Gamma Knife", "linear accelerators", "particle accelerators", "CyberKnife"])
L(89, "B5", "T5", "Cyberknife e tomoterapia", fora="repete L88")
L(90, "B5", "T5", "Metástase cerebral de melanoma que não respondeu à radioterapia cerebral total convencional e regrediu com radiocirurgia", fora="exemplo do princípio de L91 (melanoma radiorresistente)")
L(91, "B5", "T1", "Por que radiocirurgia: dose ablativa destrói o alvo e supera o ombro da curva de sobrevida dos tumores radiorresistentes; imagem e tecnologia melhores delineiam e localizam o alvo e protegem o normal",
  "tumor radiorresistente tem ombro largo (muito reparo); uma dose única alta passa do ombro, onde o fracionamento perderia efeito")
L(92, "B5", "T1", "Na radiocirurgia, acima de ~10 Gy por fração a lesão vascular soma-se ao efeito citotóxico e mata mais do que o modelo linear-quadrático prevê",
  "doses altas lesam o endotélio, a perfusão do tumor cai e as células morrem também por isquemia")
L(93, "B5", "T5", "Caso de melanoma em ipilimumabe que regrediu fora do campo após 28,5 Gy em 3 frações (efeito abscopal)", fora="exemplo do efeito abscopal de L94")
L(94, "B5", "T1", "Radiocirurgia ativa o sistema imune: a morte tumoral expõe antígenos e pode causar regressão de lesões fora do campo (efeito abscopal)",
  "células tumorais mortas liberam antígenos e sinais de perigo que ativam linfócitos T contra o tumor em todo o corpo")
L(95, "B5", "T3", "Radiocirurgia em 2020: dirigida por estereotaxia, volume intra ou extracraniano pequeno, em uma a oito sessões com dose ablativa",
  "o conceito de 1951 (intracraniano, sessão única) ampliou-se com a IGRT para o corpo todo e poucas frações")
L(96, "B5", "T5", "Localização imprecisa → sequelas além do aceitável", fora="ilustra o princípio de L97/L115")
L(97, "B5", "T1", "IGRT: radioterapia guiada por imagem, que localiza o alvo no momento da aplicação",
  "corrigir o posicionamento antes de cada fração evita errar o alvo e lesar o normal")
L(98, "B5", "T5", "IGRT com Portal Vision (radiografias ortogonais) corrige o posicionamento", fora="repete L97 (aparelhos)")
L(99, "B5", "T5", "IGRT com ExacTrac (radiografias oblíquas): correção milimétrica, precisão de 0,4 mm", fora="repete L97")
L(100, "B5", "T5", "ExacTrac: dois tubos de raios X, precisão 0,4 mm", fora="repete L99")
L(101, "B5", "T5", "ExacTrac: raio X sobreposto ao DRR da TC", fora="repete L99")
L(102, "B5", "T5", "IGRT com Cyberknife: correção contínua do posicionamento", fora="repete L97")
L(103, "B5", "T1", "IGRT com CBCT (TC no acelerador): corrige o posicionamento e avalia mudanças anatômicas do paciente e do tumor e a posição dos órgãos internos",
  "uma TC no momento do tratamento mostra partes moles, não só osso, então detecta o tumor e órgãos que mudaram")
L(104, "B5", "T5", "CBCT + VMAT: precisão e rapidez (lâmina sem imagem)", fora="lâmina vazia no PDF")
L(105, "B5", "T5", "Fusão axial e coronal do CBCT", fora="repete L103")
L(106, "B5", "T1", "Em cabeça e pescoço, após ~24 Gy o tumor e o paciente encolhem e as relações anatômicas mudam",
  "o tumor responde e o paciente emagrece, então os órgãos entram na região de alta dose planejada")
L(107, "B5", "T5", "Fusão de imagens mostrando a mudança anatômica", fora="repete L106")
L(108, "B5", "T1", "Radioterapia adaptativa: replanejar quando a anatomia muda durante o tratamento, porque a distribuição de dose muda",
  "o plano original foi calculado na anatomia inicial; se ela muda, o normal pode receber dose alta")
L(109, "B5", "T5", "IMRT em próstata", fora="exemplo de IMRT; repete L68")
L(110, "B5", "T5", "Restrições de dose em próstata (reto, bexiga, intestino, cabeça femoral)", fora="ficha de serviço; princípio em L48")
L(111, "B5", "T1", "Movimentação interna interfrações: reto e bexiga mudam de volume entre as sessões e deslocam a próstata",
  "o enchimento variável muda a posição do alvo de um dia para o outro, por isso se verifica a cada fração")
L(112, "B5", "T5", "Bexiga com volumes diferentes entre frações", fora="repete L111")
L(113, "B5", "T1", "Movimentação intrafração: o tumor de pulmão se move com a respiração durante a aplicação",
  "o alvo se desloca enquanto o feixe está ligado")
L(114, "B5", "T1", "IGRT com gating: sincroniza o feixe com a respiração, ligando só quando o alvo está na posição planejada",
  "irradiar só numa fase do ciclo respiratório permite margem menor no tumor que se move")
L(115, "B5", "T5", "Localização precisa → cura com o mínimo de sequelas", "a precisão deixa reduzir margem e dose no normal")
L(116, "B5", "T5", "'This machine has no brain'", fora="ilustração; o princípio (clínica é soberana) em L128")
L(117, "B5", "T3", "Resumo das técnicas de teleterapia: campos convencionais (paralelo-oposto, quatro campos) × radiocirurgia (dose única, fração elevada, volumes pequenos, estereotaxia) × IMRT (isodoses adaptadas, proteção de órgãos, escalonamento de dose, volumes > 30 cc)",
  "volume pequeno e preciso aceita dose ablativa; volume grande pede modulação para poupar o normal e subir a dose")

# ---------------- B6 Braquiterapia (L118-L127)
L(118, "B6", "T5", "Destaque braquiterapia", fora="repete L53")
L(119, "B6", "T5", "Marie Curie e o rádio (1898): braquicurieterapia no início do século XX", "a braquiterapia nasceu com as fontes radioativas naturais")
L(120, "B6", "T3", "Braquiterapia: fonte a < 20 cm do tumor, irradiação de dentro para fora (contato, intersticial, intracavitária), tratamentos localizados/focais, temporária ou definitiva",
  "a dose cai muito rápido com a distância da fonte, então dá dose alta no tumor e pouca no tecido ao redor")
L(121, "B6", "T1", "Braquiterapia de carga postergada (afterloading) robotizada: a fonte só entra no aplicador por controle remoto, com a equipe fora da sala",
  "posiciona-se o aplicador vazio e só depois a máquina leva a fonte, poupando a equipe da exposição")
L(122, "B6", "T5", "Braquiterapia intracavitária (aplicador no útero/vagina)", fora="exemplo de modalidade; organizado em L127")
L(123, "B6", "T5", "Braquiterapia de próstata intersticial definitiva: sementes de I-125 guiadas por US", fora="exemplo; organizado em L127")
L(124, "B6", "T5", "Implante de sementes na próstata", fora="repete L123")
L(125, "B6", "T5", "Braquiterapia oftálmica de contato temporária (placa no melanoma de coroide)", fora="exemplo; organizado em L127")
L(126, "B6", "T5", "Braquiterapia intersticial temporária em cabeça e pescoço", fora="exemplo; organizado em L127")
L(127, "B6", "T4", "Técnicas de braquiterapia: intracavitária temporária, intersticial temporária, contato temporária, intersticial definitiva (sementes)",
  "a fonte pode ficar numa cavidade, dentro do tecido ou encostada, e ser retirada ou ficar para sempre (sementes de meia-vida curta)",
  elementos=["intracavitary", "interstitial", "contact", "permanent seeds"])

# ---------------- B7 Conclusões (L128-L137)
L(128, "B7", "T5", "Cuidado com a tecnologia: a clínica é soberana", "a tecnologia executa; a indicação é clínica")
L(129, "B7", "T5", "Sumário (conclusões)", fora="repete L2")
L(130, "B7", "T5", "Conclusão: radiações ionizantes na matéria viva", fora="repete L29")
L(131, "B7", "T5", "Conclusão: radiossensibilidade", fora="repete L37")
L(132, "B7", "T5", "Conclusão: radiocurabilidade", fora="repete L50")
L(133, "B7", "T5", "Conclusão: efeito terapêutico", fora="repete L51")
L(134, "B7", "T4", "Radioterapia do século XXI: possibilidades técnicas, planejamentos elaborados, precisão, reprodutibilidade, índice terapêutico elevado, cura sem sequelas importantes",
  "precisão e reprodutibilidade elevam o índice terapêutico: mais dose no tumor, menos sequela",
  elementos=["precision", "reproducibility", "high therapeutic index", "cure without major sequelae"])
L(135, "B7", "T2", "Fluxo da radioterapia: diagnóstico clínico → histopatológico → estadiamento → abordagem multidisciplinar → protocolo de tratamento → planejamento",
  "a radioterapia só se planeja depois de saber o que é, quanto se estendeu e qual o papel dela no conjunto",
  elementos=["clinical diagnosis", "histopathology", "staging", "multidisciplinary approach", "protocol", "planning"])
L(136, "B7", "T5", "Abordagem multidisciplinar (ilustração)", fora="repete L135")
L(137, "B7", "T5", "Agradecimento", fora="encerramento")

EXTRA = RUN / "planejar_extra.py"
if EXTRA.exists():
    exec(EXTRA.read_text())
