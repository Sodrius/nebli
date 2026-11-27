"""Refina os exemplos sorteados e duas imprecisões farmacológicas da leitura final."""
from publicar import write

changes = {}
def edit(cid, body, *refs):
    changes[str(cid)] = {"texto": body.strip(), "fontes": [{"titulo": title, "url": url} for title, url in refs]}

edit(1795185236456, """
No modelo dos **dois golpes** de Knudson, o retinoblastoma se desenvolve quando uma célula da retina perde a função das **duas cópias de RB1**. Quando uma cópia já foi alterada, a outra ainda pode produzir a proteína Rb e ajudar a controlar a entrada da célula na fase S.

Na forma **hereditária**, uma alteração já está presente na linhagem germinativa. Uma célula da retina precisa sofrer apenas mais um evento que inative a cópia funcional. Na forma **esporádica**, as duas alterações precisam ocorrer na mesma linhagem celular ao longo da vida. A diferença ajuda a explicar o aparecimento mais precoce e a maior frequência de múltiplos focos ou acometimento dos dois olhos nos casos hereditários.

O segundo golpe pode ocorrer por **perda do alelo funcional**, por exemplo, quando uma deleção remove a região cromossômica que o contém. A comparação é especialmente clara para **RB1**. Em outros supressores o efeito pode ser diferente. Algumas variantes de **TP53** produzem uma proteína mutante que interfere com a atividade da proteína normal, um efeito dominante-negativo.

Knudson propôs a hipótese em 1971 a partir da **idade ao diagnóstico** e do número de tumores em **48 casos**, além de dados publicados. Ele usou uma distribuição de Poisson para descrever quantos focos poderiam surgir se o evento adicional fosse raro e independente em cada célula suscetível. O mesmo modelo admitia que portadores de uma alteração germinativa tivessem **nenhum, um ou vários focos**, mesmo compartilhando a predisposição.
""", ("Knudson · Estudo original do retinoblastoma", "https://pubmed.ncbi.nlm.nih.gov/5279523/"),
     ("Alberts et al. · Bases moleculares do câncer", "https://www.ncbi.nlm.nih.gov/books/NBK26902/"),
     ("Giacomelli et al. · Variantes de TP53", "https://pubmed.ncbi.nlm.nih.gov/30224644/"))

edit(1794420137031, """
Os **linfonodos regionais de drenagem** são os que recebem a linfa do território onde se formou um carcinoma. Quando a disseminação começa pelos linfáticos, essa anatomia dá uma pista sobre os **primeiros linfonodos** que podem ser atingidos. Na mama, a axila é uma via importante de drenagem.

- **Entrada.** Células do carcinoma invadem o tecido ao redor e podem alcançar capilares linfáticos.
- **Chegada.** A linfa passa por **vasos aferentes** que desembocam no seio subcapsular do linfonodo.
- **Implante.** Algumas células tumorais retidas conseguem sobreviver e proliferar, formando um **depósito metastático**.

A palavra **regional** identifica os linfonodos em relação ao sítio primário. No sistema TNM, **N** descreve o envolvimento linfonodal regional, com critérios que variam conforme o tipo de câncer. No câncer de mama, por exemplo, uma metástase axilar ipsilateral e uma metástase no fígado entram em partes diferentes do estadiamento.

O **linfonodo sentinela** é o primeiro que recebe a drenagem de uma região tumoral. Pode haver mais de um quando a linfa sai por rotas paralelas. O mapeamento usa um traçador para seguir a drenagem e localizar os primeiros linfonodos a examinar. A coloração ou a captação do traçador indica **por onde a linfa passou**. A presença de células tumorais é avaliada no exame anatomopatológico.
""", ("NCI · Biópsia do linfonodo sentinela", "https://www.cancer.gov/about-cancer/diagnosis-staging/staging/sentinel-node-biopsy-fact-sheet"),
     ("NCI · Câncer metastático", "https://www.cancer.gov/types/metastatic-cancer"))

edit(1795228408235, """
A **necrose central** é a morte de tecido no interior do tumor. Em alguns tumores pulmonares tratados com um esquema que inclui bevacizumabe, essa região pode evoluir para uma **cavidade** visível na tomografia. A imagem mostra a mudança na estrutura do tumor, e a interpretação depende do contexto do tratamento.

O **bevacizumabe** se liga ao VEGF-A e reduz o sinal que esse fator envia ao endotélio. Se a perfusão de uma região já vulnerável se torna insuficiente, células tumorais podem morrer. No pulmão, quando uma região de necrose **se comunica com uma via aérea**, parte do material pode ser eliminada e dar lugar a uma cavidade com ar.

A imagem associada foi obtida após o **tratamento combinado** com bevacizumabe, carboplatina e paclitaxel. A inibição da angiogênese pode contribuir para a alteração, e os citotóxicos também atuam sobre o tumor. Uma imagem após o esquema combinado, por si só, **não separa a contribuição** de cada medicamento.

Em uma série de tomografias de pacientes com câncer de pulmão de não pequenas células, pesquisadores observaram que algumas **cavidades voltaram a se preencher** com tecido ao longo do acompanhamento. Esse preenchimento ajuda a entender uma limitação da medida do diâmetro externo: uma lesão pode manter tamanho parecido enquanto a **proporção de tecido sólido** muda dentro dela.
""", ("Nishino et al. · Cavitação tumoral após bevacizumabe", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3392782/"),
     ("NCI · Inibidores da angiogênese", "https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/angiogenesis-inhibitors-fact-sheet"))

edit(1795239236336, """
Os **inibidores da fosfodiesterase tipo 5 (PDE5)** aumentam o efeito vasodilatador dos nitratos. Os nitratos aumentam a produção de **GMP cíclico**, e o inibidor diminui sua degradação. Quando as duas ações se somam, pode haver queda acentuada da pressão arterial.

A via começa com o **óxido nítrico**, que ativa a guanilato ciclase solúvel do músculo liso vascular. A enzima produz GMP cíclico, que favorece o relaxamento. A **PDE5** normalmente encerra parte desse sinal ao degradar o GMP cíclico. O bloqueio reduz esse freio enquanto houver fármaco ativo.

A duração da interação **varia entre os fármacos** da classe. O tadalafil persiste por mais tempo que o sildenafil. Por isso, o intervalo de 24 horas que aparece em resumos para alguns fármacos não serve como regra para todos os inibidores da PDE5.

Um estudo controlado em voluntários avaliou a queda de pressão após nitroglicerina em vários intervalos depois de **tadalafil**. A interação ainda era detectável nas primeiras 24 horas e deixou de ser detectável na avaliação de **48 horas** naquele estudo. Essa diferença entre tempos de exposição é a razão para a bula tratar tadalafil separadamente e restringir a eventual consideração de nitrato a circunstâncias excepcionais sob monitoramento médico.
""", ("DailyMed · Tadalafil e interação com nitratos, §§5.1 e 12.2", "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=bcd8f8ab-81a2-4891-83db-24a0b0e25895"))

gabapentin = ("DailyMed · Gabapentina, §§12.1–12.3", "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=97935fd9-1d4a-43b6-a5d9-de994591187b")
edit(1795239248659, """
O **Ca²⁺** é o íon que passa pelos canais associados ao alvo da gabapentina. A gabapentina se liga à **subunidade auxiliar α₂δ** dos canais de cálcio ativados por voltagem. Essa subunidade ajuda a regular o canal, enquanto o poro por onde passa Ca²⁺ é formado por outra parte da proteína.

Em uma terminação pré-sináptica, o potencial de ação despolariza a membrana. A abertura dos canais aumenta o **Ca²⁺ intracelular**, que favorece a fusão de vesículas e a liberação de neurotransmissores. Por isso, proteínas que mudam a disponibilidade ou o funcionamento desses canais podem alterar a transmissão sináptica.

A descrição mais precisa do efeito molecular é a **ligação a α₂δ**. A ligação foi demonstrada *in vitro*. O caminho completo entre esse efeito e o benefício antiepiléptico ainda não está estabelecido. Distinguir a subunidade auxiliar do **poro** evita confundir esse mecanismo com a obstrução direta da passagem de Ca²⁺.

O nome gabapentina lembra o **GABA**, e as duas moléculas são estruturalmente relacionadas. Mesmo assim, os ensaios farmacológicos não demonstram o aumento direto de ligação do GABA a seus receptores como mecanismo da gabapentina. O exemplo mostra por que a **semelhança química** ajuda a formular hipóteses sobre um fármaco, mas o alvo se identifica pela interação que pode ser medida.
""", gabapentin)
edit(1795239248660, """
A **gabapentina** é um antiepiléptico usado em crises focais. Seu alvo molecular conhecido é a **subunidade auxiliar α₂δ** de canais de Ca²⁺ ativados por voltagem. Essa ligação foi demonstrada em estudos *in vitro*, embora a relação completa entre a interação e o efeito antiepiléptico ainda não esteja estabelecida.

Os canais de Ca²⁺ ajudam a converter uma **despolarização pré-sináptica** em liberação de transmissores. Quando o Ca²⁺ entra, aciona a fusão de vesículas com a membrana. A subunidade α₂δ pode influenciar a disponibilidade e o funcionamento desses canais. O **poro** é formado por uma subunidade diferente, de modo que ligação a α₂δ e bloqueio direto do poro são mecanismos distintos.

A **gabapentina** e o **GABA** têm estruturas relacionadas. Estudos de ligação e função, porém, apontam para **α₂δ** como alvo demonstrado. A estrutura química sozinha não permite deduzir que o fármaco seja agonista de um receptor de GABA.

A **biodisponibilidade oral** da gabapentina diminui à medida que a dose aumenta. Em termos práticos de farmacocinética, a quantidade que alcança a circulação pode até aumentar, mas **menos que proporcionalmente** ao aumento da dose. Essa propriedade ajuda a separar uma característica da absorção, que determina a exposição, de uma característica farmacodinâmica, que descreve a interação com o alvo.
""", gabapentin)
write("textos-refino.json", changes)
