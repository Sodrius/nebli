"""Revê os mesmos pontos em irmãos e nos cards diretamente relacionados."""
import sqlite3
from publicar import folder, ready_path, read, write

updates = read(folder / "textos-refino.json")
db = sqlite3.connect(ready_path)
def edit(cid, body, *refs):
    updates[str(cid)] = {"texto": body.strip(), "fontes": [{"titulo": title, "url": url} for title, url in refs]}

two_hits = ("Knudson · Estudo original do retinoblastoma", "https://pubmed.ncbi.nlm.nih.gov/5279523/")
alberts = ("Alberts et al. · Bases moleculares do câncer", "https://www.ncbi.nlm.nih.gov/books/NBK26902/")
tp53 = ("Giacomelli et al. · Variantes de TP53", "https://pubmed.ncbi.nlm.nih.gov/30224644/")
for cid, opening in {
    1795185236202: ("No modelo clássico dos dois golpes, a perda de função é **recessiva no nível celular**. "
                   "Em uma célula com um alelo alterado de **RB1**, a cópia funcional ainda pode produzir Rb e ajudar a controlar a entrada no ciclo."),
    1795185236707: ("**Sim, no modelo clássico**: os **dois alelos** de um supressor como RB1 precisam perder a função "
                   "para que se elimine o efeito supressor daquele gene na célula. Esse padrão explica o retinoblastoma "
                   "e admite exceções quando aplicado a outros genes."),
}.items():
    content = db.execute("select texto from explicacoes where card_id=?", (cid,)).fetchone()[0].split("\n\n")
    content[0] = opening.replace("**Sim, no modelo clássico**:", "**No modelo clássico**,")
    content[1] = content[1].replace("Por isso, nessa célula, o fenótipo tumoral não aparece.",
                                    "Preservar esse freio reduz a chance de transformação por essa via.")
    edit(cid, "\n\n".join(content), alberts, two_hits, tp53)

avastin = ("DailyMed · Bevacizumabe, mecanismo e eventos vasculares", "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=939b5d1f-9fb2-4499-80ef-0607aa6b114e")
angio = ("NCI · Inibidores da angiogênese", "https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/angiogenesis-inhibitors-fact-sheet")
checkpoint = ("NCI · Inibidores de checkpoint", "https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/checkpoint-inhibitors")

edit(1795185243304, """
Inibidores da **angiogênese** interferem com sinais que sustentam a formação de vasos, como o VEGF-A. Bloqueadores de **checkpoint** interferem com sinais inibitórios da resposta imune, como a ligação de PD-L1 a PD-1. Cada classe atua em um elo diferente entre o tumor e o tecido ao redor.

O **VEGF-A** pode ativar receptores no endotélio, favorecendo migração e proliferação de células endoteliais. O bevacizumabe é um anticorpo que se liga a esse ligante e reduz sua disponibilidade. Assim, o bloqueio atua sobre uma via que o tumor pode usar para **expandir seu suprimento vascular**.

Na outra via, **PD-L1** pode se ligar ao PD-1 de um linfócito T e reduzir sua atividade. Bloquear a interação pode favorecer a resposta antitumoral. A correspondência entre alvo e mecanismo ajuda a entender as duas classes. **VEGF elevado ou PD-L1 presente**, isoladamente, não definem o tratamento.

Quando se usa **PD-L1 como biomarcador**, o resultado precisa ser interpretado no contexto do tipo de tumor, do teste e do esquema. Em câncer pulmonar de não pequenas células, por exemplo, a exigência de expressão de PD-L1 depende de como o imunoterápico será usado. Isso distingue duas perguntas: **qual via o medicamento bloqueia** e em quais pacientes o teste ajuda a decidir se o esquema se aplica.
""", angio, checkpoint, ("NCI · Tratamento do câncer pulmonar de não pequenas células", "https://www.cancer.gov/types/lung/hp/non-small-cell-lung-cancer-treatment-pdq"))

edit(1795228407990, """
A formação de **novos vasos** dependente de VEGF-A diminui quando o bevacizumabe neutraliza esse ligante. O anticorpo atua no **espaço extracelular**, onde o VEGF-A precisa estar disponível para ativar seus receptores nas células endoteliais.

O VEGF-A normalmente se liga a **receptores VEGFR** na superfície do endotélio. A ativação desses receptores favorece a sobrevivência, a migração e a proliferação endotelial. Ao se ligar ao VEGF-A, o bevacizumabe reduz a fração de ligante livre e **enfraquece a sinalização** nessa via.

Esse mecanismo limita uma via importante de angiogênese no tumor. O resultado depende de quanto a lesão usa **VEGF-A** para recrutar e manter seu suprimento. Vasos e sinais que já existem no microambiente também continuam a influenciar a **perfusão**.

Outra forma de interromper a mesma via é diminuir a **atividade de cinase do VEGFR**. Um inibidor dessa atividade atua no domínio intracelular do receptor e reduz sua capacidade de transmitir o sinal. O contraste localiza os alvos: o anticorpo atua no **ligante extracelular**, e o inibidor de cinase atua na maquinaria enzimática do receptor.
""", avastin, angio)

edit(1795228408489, """
Os eventos **trombóticos** estão associados ao bevacizumabe. Os alertas descrevem **tromboembolismo arterial e venoso**, categorias definidas pelo tipo de vaso afetado. O medicamento também está associado a hemorragias.

A ação farmacológica começa com a ligação a **VEGF-A**. Esse sinal atua sobre o endotélio, inclusive em tecidos normais. Alterações da parede vascular podem contribuir para o risco, que também depende do **próprio câncer**, das características do paciente e de outros tratamentos. Os ensaios registraram o aumento de determinados eventos sem demonstrar um mecanismo único para todos eles.

No **tromboembolismo arterial**, um vaso que leva sangue a um órgão fica obstruído e pode haver isquemia, como no infarto cerebral. No **venoso**, um trombo pode se formar em uma veia profunda e migrar até as artérias pulmonares. Essa distinção ajuda a interpretar por que a bula registra os dois grupos separadamente.

Em um ensaio em glioblastoma, o grupo que recebeu **bevacizumabe mais quimioterapia** teve mais eventos venosos graves que o grupo que recebeu a quimioterapia sem o anticorpo. O valor desse achado é a **comparação entre grupos** no contexto do estudo. A frequência observada depende da população e do esquema e pode diferir da frequência em outros tumores.
""", avastin)

edit(1795228408490, """
O **sangramento** é um efeito adverso associado ao bevacizumabe. As manifestações incluem episódios leves, como **epistaxe**, e hemorragias graves, que podem ocorrer em diferentes órgãos. O risco depende do contexto, inclusive das características do tumor e dos vasos próximos.

Ao se ligar ao **VEGF-A**, o bevacizumabe reduz a ativação de receptores no endotélio. A mesma via participa da resposta de vasos normais ao dano e da formação de vasos no tecido em reparo. Isso dá um contexto para a associação entre **bloqueio antiangiogênico** e efeitos vasculares, embora um episódio específico possa ter várias causas.

A localização também importa. Em tumores pulmonares, **hemoptise** é a eliminação de sangue pelas vias respiratórias e pode ser uma manifestação relevante. Sangramento nasal leve e hemorragia pulmonar grave aparecem na mesma categoria geral, mas registram **sítios e gravidades diferentes**.

A **cicatrização de uma ferida** depende da chegada de capilares ao tecido de granulação. O bloqueio de VEGF-A durante esse processo pode afetar a reconstrução vascular. Por isso, em dados clínicos e na bula, complicações de **cicatrização** aparecem como um efeito próprio, ao lado do sangramento, e dão mais um exemplo da ação do antiangiogênico em vasos fora do tumor.
""", avastin, angio)

db.close()
write("textos-refino.json", updates)
