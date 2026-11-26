# Especificação — Inervação do sistema digestório (UC08 P2, Anatomia, Profa. Patrícia Castelucci; 25 páginas, 2 lâminas cada).
# Pedido de Davi 26/11: "roda o deck de inervação do estômago completo, card e decks de qualidade. imagens kenhub + imagens da aula.
# cobre tudo bem, quero compreender profundamente. ordem: kenhub, anking, autoral. garante qualidade na formatação dos kenhub".
# Ordem = páginas do slide; dentro de cada página: Kenhub (IO da Referência, IO da UC07 puxado, IO da peça da aula) → AnKing → autoral.
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1])); _sys.path.insert(0, str(HERE))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {
 "sh-1792588686961": {"Text": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)", "Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1790999268605": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1790999268731": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1790999832528": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1790979864785": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1790979864034": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1790999269356": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1790999268857": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1794828442076": {"Text": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1794828445426": {"Text": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)", "Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "sh-1791023256746": {"Text": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)", "Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, ajustado à aula de origem (tradução, crédito de imagem retirado ou Extra encurtado)"},
 "ak1479351947244": {"Text": "dica de alternativas 'long/short' e sublinhado dentro das lacunas retirados (MODELOS-AUTORAL B5: sem alternativas; C1: sem destaque dentro da lacuna); o fato e o índice único ficam", "Extra": "crédito de imagem retirado do fim do Extra; a figura fica"},
 "ak1479351943301": {"Text": "dica de alternativas 'long/short' e sublinhado dentro das lacunas retirados (B5, C1); o fato e o índice único ficam", "Extra": "crédito de imagem retirado e HTML sem fechamento (<i><span>) que sobrava depois dele removido; a figura fica"},
 "ak1480875922836": {"Text": "negrito retirado de dentro da lacuna (C1: o nome a lembrar sem destaque dentro do cloze; o negrito fica em nucleus); o fato não muda"},
 "ak1496767587979": {"Text": "negrito retirado de dentro das lacunas (C1); o sublinhado de Sensory/Motor e o negrito do nervo ficam fora do cloze; texto e índices iguais"},
 "ak1578931163024": {"Extra": "figura retirada: trazia crédito embutido e diagnóstico/fármacos que a aula não dá (revisor 26/11); a explicação do mecanismo fica"},
}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc08-an14-20261126a"
SHORT = "an14"
LESSON = "2026-uc08-anatomia-14-inervacao-digestorio"
DECK = "NEBLI::UC08::P2::Anatomia::Inervação do sistema digestório"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 26/11/2026"
MEDIA = {f"nebli-uc08-an14-{k}.png": f"img/nebli-uc08-an14-{k}.png" for k in
         ("p09-esplancnicos", "p15-ganglios-prevertebrais", "p17-estomago-duodeno", "p19-jejuno-ileo", "p20-reto-plexos", "p21-colo-reto")}
BUSCA = ("Três caminhos (26/11): Kenhub da Referência Externa e Kenhub já migrado na UC07 por estrutura do slide, roteiro e P2 2021; "
         "seções do AnKing (FirstAid GI Anatomy Autonomic_Regulation, Layers_of_Gut_Wall, Innervation, Pectinate_line; Sketchy Physiology ANS) "
         "e palavra-chave em AnKing e Referências Externas (busca/anking.txt, busca/anking2.txt: vagal, splanchnic, celiac, hypogastric, "
         "myenteric, pelvic splanchnic, pudendal, vagotomy, gastroparesis, Cajal, enteric glia); cópias NEBLI vivas de an01, an02, bt03, "
         "fi Motilidade I/II, Secreção gástrica, BC10 e UC07 Sistemas neurovegetativos associadas em vez de repetidas. "
         "Índice semântico desatualizado (Osler), não reindexado para não pesar no Anki de Davi. ")
EXCLUIDOS = [
 (1482021603417, "Auerbach na muscular externa: repete a posição do mioentérico já associada (1790999268605) e o IO do Kenhub"),
 (1482021594676, "Meissner na submucosa: repete a posição do submucoso já associada (1790999268731)"),
 (1479351989406, "'todo pré-ganglionar simpático pode fazer sinapse na cadeia': o ponto da aula é o contrário (esplâncnico atravessa sem sinapse), já no card T5-L2"),
 (1479351986466, "toracolombar: a cópia da UC07 em português (1792447783666) diz o mesmo e é associada"),
 (1479351974903, "craniossacral: a cópia da UC07 (1792447781790) diz o mesmo e é associada"),
 (1480640523392, "vago para vísceras toracoabdominais: a cópia da UC07 (1792447807068) diz o mesmo e é associada"),
 (1520717525589, "pélvicos e NC III, VII, IX, X: repete os cards de origem craniossacral"),
 (1482021615074, "vago e esplâncnicos pélvicos: a cópia viva 1790999838429 repete os cards de intestino anterior/médio/posterior associados; fica fora para não duplicar"),
 (1587265446677, "lesão cirúrgica do vago causa gastroparesia: a mesma condição já tem o AnKing da gastroparesia vagal e o autoral da vagotomia"),
 (1482276076924, "úlcera duodenal perfurada com dor no ombro pelo frênico: clínica fora da aula"),
 (1461634726476, "senna e bisacodil estimulam o SNE: fármaco, UC19"),
 (1486771354809, "hemorroida interna e esplâncnicos pélvicos: clínica da aula an02 (associada lá); aqui o autoral da linha pectínea cobra a inervação"),
 (1486771382893, "hemorroida externa e pudendo: clínica da aula an02; a inervação somática abaixo da linha entra pelo autoral e pelo IO do pudendo"),
 (1482886567135, "Hirschsprung: a aula não cita; vive em BC10 (embriologia)"),
 (1792571968912, "Kenhub 'Tronco simpático direito': a identificação do tronco já vem pelo IO da UC07 associado (1792447787638)"),
 (1792591018193, "Kenhub 'Nervo esplâncnico torácico maior direito': o IO da UC07 do esplâncnico maior é puxado (1792447794337); evita duas identificações"),
 (1792591018191, "Kenhub 'Gânglios celíacos' da Referência: o IO da UC07 (1792447800436) já é estudado e é associado"),
 (1792591018192, "Kenhub 'Gânglio mesentérico superior' da Referência: o IO da UC07 (1792343106400) é puxado"),
 (1792591018261, "Kenhub 'Nervos pélvicos esplâncnicos' da Referência: o IO da UC07 (1792447808337) é puxado"),
 (1792591018199, "Kenhub 'Ramo celíaco do tronco vagal anterior': o slide e o Moore dão o ramo celíaco do posterior, já puxado"),
]
ESTRUTURAS_FORA = {
 "Aorta": "vaso de referência da aula an07; aqui só situa os gânglios e o plexo hipogástrico superior",
 "Aorta abdominal": "vaso de referência da aula an07; aparece no IO de cadáver do plexo hipogástrico superior como contexto",
 "Atlas": "falso positivo: 'Atlas de Anatomia' na bibliografia, não a vértebra",
 "Canal anal": "órgão da aula an02; aqui só a inervação dos esfíncteres e da linha pectínea",
 "Células gliais": "coberto pelo autoral da glia entérica; o IO do Kenhub é de glia do SNC, outra estrutura",
 "Coluna vertebral": "referência de posição (gânglios pré-vertebrais na frente da coluna); estrutura da UC02",
 "Diafragma": "estrutura de outra aula; o card dos esplâncnicos cobra a passagem pelo pilar do diafragma",
 "Ducto pancreático": "órgão da aula an11; o autoral do SNE nos ductos cobra a inervação",
 "Duodeno": "órgão da aula an01; a inervação do duodeno está no organizador e nos cards do estômago",
 "Esôfago": "órgão da aula an01; a inervação (plexo esofágico) tem cards próprios",
 "Estômago": "órgão da aula an01; aqui só a inervação do estômago",
 "Fígado": "órgão da aula an11; o ramo hepático do vago é o que a aula cobra",
 "Gânglio mesentérico superior": "coberto pelo IO do Kenhub já migrado na UC07 (1792343106400), associado e puxado para este deck",
 "Intestino delgado": "órgão da aula an01; a inervação tem cards próprios",
 "Intestino grosso": "órgão da aula an02; a inervação tem cards próprios",
 "Jejuno": "órgão da aula an01; a inervação do jejuno tem cards próprios",
 "Mucosa": "camada da parede, aula de histologia bt03",
 "Músculo liso": "tecido da UC02 Histologia; aqui só o esfíncter interno liso",
 "Neurônios": "termo geral; os neurônios do SNE entram pelos cards do circuito e dos plexos",
 "Pâncreas": "órgão da aula an11",
 "Plexo hipogástrico inferior esquerdo": "lado de uma estrutura já identificada pelo IO do plexo hipogástrico inferior e pelo IO de cadáver",
 "Sistema nervoso simpático": "coberto pelo IO do Kenhub já estudado na UC07 (1792447778463), associado na lâmina 8",
 "Sistema nervoso parassimpático": "coberto pelo IO do Kenhub já estudado na UC07 (1792447780588), associado na lâmina 8",
 "Tronco simpático": "coberto pelo IO do Kenhub já estudado na UC07 (1792447787638), associado",
 "Tronco vagal anterior": "coberto pelo IO do Kenhub já migrado na UC07 (1792343132798), associado e puxado, e pelo IO de cadáver da lâmina 16",
}
EXCLUIDOS += [(1558884398589, "AnatoKing do esfíncter pilórico (ação e inervação simpática): estrutura da aula an01; a inervação do piloro entra pelo card da vagotomia"), (1562615287233, "AnatoKing de identificação do gânglio celíaco: a identificação já vem pelo IO do Kenhub (UC07) associado")]
FORA_DO_RECORTE = ["Fisiologia da secreção gástrica e pancreática pelo vago: Secreção gástrica e Função hepatobiliar (associados só onde explicam a vagotomia)",
                   "Doença de Hirschsprung e origem na crista neural: BC10",
                   "Hemorroidas e drenagem venosa/linfática do canal anal: an02",
                   "Receptores adrenérgicos e colinérgicos: UC07/UC19",
                   "Gânglios aorticorrenais e plexos renal/hepático/esplênico: o Moore cita, a aula não"]

V, A, Rr = "V-pilar", "A-aula", "R-detalhe"
SNE, DOE, SNA, ESO, EST, CAS, DEL, RET, ANA = ("B1-sne", "B2-doencas-sne", "B3-sna", "B4-esofago", "B5-estomago", "B5c-caso", "B6-delgado", "B7-reto", "B8-canal-anal")
COR = {V: "verde", A: "azul", Rr: "rosa"}
TOP, BOT = (40, 86, 520, 350), (40, 426, 520, 706)
BOT16 = (40, 426, 520, 694)
TOP16 = (40, 110, 520, 346)


def io(key, nome_en, lines, cod, bloco, pagina, clip, motivo, itens, remarks="", **kw):
    return dict(**kw, key=key, kind="slideio", page=pagina, clip=clip, half="top" if clip[1] < 400 else "bottom", tag=f"p{pagina:02d}{'t' if clip[1] < 400 else 'b'}",
                lines=list(lines), name=nome_en, remarks=remarks, aponta="estrutura", flags={1: {V: 3, A: 4, Rr: 5}[cod]}, bloco=bloco, alvo=nome_en,
                evid=f"Slide {pagina}", motivo=cod + ": " + motivo, title_size=12.5, itens=list(itens))


def fig(src, w=820):
    return f'<br><br><img src="{src}" style="width:100%;max-width:{w}px;height:auto">'


CARDS = [
 # ---------- B1 · Sistema nervoso entérico (páginas 2-6) ----------
 sh(1792588686961, "azul", SNE, "divisões do SNA: simpático, parassimpático, entérico", 2, "lâmina 2 (inervação das vísceras): três vias que chegam ao intestino", itens=["L2b", "L2a"]),
 kh("kh-plexo-mioenterico", 1792603707200, V, SNE, "plexo mioentérico", 3, "lâmina 3, P2 2021 q10 e BioCel P1: o plexo a identificar", itens=["L3a", "L5a", "P2-10", "P1TA-15", "P1TB-15"],
    kh_com="Coordinates <b>peristalsis</b> of the circular and longitudinal layers"),
 kh("kh-plexo-submucoso", 1792624062584, V, SNE, "plexo submucoso", 3, "lâmina 3 e pergunta 9: o outro plexo do SNE", itens=["L3a", "L5b", "PO-q9"],
    kh_com="Regulates mucosal <b>secretion</b> and local blood flow"),
 sh(1790999268481, "verde", SNE, "SNE funciona sem inervação extrínseca", 3, "Moore p. 833 e pergunta 8: o SNE dirige o tubo sozinho; o SNA modula", itens=["L2b", "L5c", "M833", "PO-q8"]),
 au("au-sne-ductos", "O <b>sistema nervoso entérico</b> não fica só na parede do tubo: plexos menores seguem também pela parede do ducto {{c1::pancreático}} e das vias biliares",
    Rr, SNE, "SNE no ducto pancreático e biliar", 3, "lâmina 3 enumera as duas localizações do SNE",
    extra="That is why bile and pancreatic duct motility also has local reflex control<br>The ducts derive from the same foregut endoderm, colonized by neural crest", itens=["L3a"],
    lacuna="busquei enteric nervous system pancreatic duct/biliary no AnKing e no Kenhub: nenhum card diz que o SNE se estende aos ductos"),
 au("au-fibras-acompanham-vasos", "As fibras <b>extrínsecas</b> chegam ao intestino pelo mesentério <u>ao longo das artérias</u>, como nervos {{c1::perivasculares}}, e só então se distribuem aos plexos da parede",
    A, SNE, "fibras extrínsecas pelos vasos", 3, "lâmina 3 (Furness): nervos paravasculares e perivasculares entrando pelo mesentério",
    extra="This is why the innervation of each gut segment follows the artery that supplies it", itens=["L3b"],
    lacuna="busquei perivascular nerves/mesentery nerves no AnKing e no Kenhub: nenhum card mostra a via de entrada das fibras extrínsecas"),
 sh(1790999268605, "verde", SNE, "posição do mioentérico entre camadas musculares", 4, "lâmina 5, P2 2021 q10 e BioCel P1 TA/TB: a posição define o plexo", itens=["L4b", "L5a", "P2-10", "P1TA-15", "P1TB-15"]),
 sh(1790999268731, "azul", SNE, "posição do submucoso", 4, "lâmina 4: esquema da parede com o submucoso na tela submucosa", itens=["L4b"]),
 sh(1790999832528, "rosa", SNE, "células intersticiais de Cajal", 4, "lâmina 4: o esquema da parede legenda as células intersticiais de Cajal", itens=["L4b"]),
 au("au-submucoso-onde", "O <b>plexo submucoso</b> é escasso no esôfago e no estômago e bem desenvolvido no {{c1::intestino delgado}}, onde comanda <u>secreção e absorção</u> da mucosa",
    A, SNE, "distribuição do submucoso", 4, "lâminas 4-5 e Moore p. 832: o submucoso é contínuo a partir do delgado; pergunta 9 pede as diferenças",
    extra="The myenteric plexus, which runs the muscle coat, is continuous from esophagus to anus<br>Submucosal ganglia and neurons are also smaller", itens=["L4a", "L5b", "M832c", "PO-q9"],
    lacuna="busquei submucosal plexus small intestine/esophagus no AnKing: os cards dão função e posição, nenhum diz onde ele é escasso e por quê"),
 sh(1790979864785, "verde", SNE, "mioentérico controla motilidade", 5, "Moore p. 832 e perguntas 8-9: função do mioentérico", itens=["L5a", "M832c", "PO-q8", "PO-q9"]),
 sh(1790979864034, "verde", SNE, "submucoso controla secreção e fluxo", 5, "Moore p. 832 e perguntas 8-9: função do submucoso", itens=["L5b", "M832c", "PO-q8", "PO-q9"]),
 sh(1794828463476, "azul", SNE, "gânglios entéricos têm sensitivos e interneurônios", 5, "lâmina 5 (circuito com IPANs, interneurônios e motores)", itens=["L5c", "PO-q9"]),
 sh(1790999269356, "azul", SNE, "reflexo vago-vagal", 5, "apostila guia p. 21: reflexos longos vago-vagais × curtos intramurais", itens=["AG-21"]),
 sh(1790999268857, "azul", SNE, "sinapse das fibras extrínsecas nos plexos", 5, "Moore p. 832: os neurônios dos plexos servem de pós-ganglionares e recebem simpático", itens=["M832d"]),
 au("au-reflexo-curto", "No <b>reflexo curto</b> do SNE, a distensão é detectada por neurônios {{c1::sensitivos intrínsecos}} da parede, que ativam interneurônios e neurônios motores <u>sem passar pelo SNC</u>",
    A, SNE, "IPAN no arco reflexo local", 5, "lâmina 5 (IPANs, interneurônios, motores) e apostila/monitoria p. 21 (reflexo curto intramural)",
    extra="IPANs are intrinsic primary afferent neurons<br>Interneurons carry the signal oral to anal, so the bowel keeps peristalsis even when disconnected from the CNS", itens=["L5c", "AG-21", "MO-21"],
    lacuna="busquei intrinsic primary afferent neurons/IPAN/peristaltic reflex no AnKing e externos: nenhum card nomeia o neurônio sensitivo do arco local"),
 au("au-glia-enterica", "Semelhantes a <b>astrócitos</b>, as células da {{c1::glia entérica}} sustentam os neurônios dos plexos e ajudam a manter a <u>barreira da mucosa</u>",
    A, SNE, "glia entérica", 6, "lâmina 6 (enteric glial cells: mucosa, intraganglionar, intramuscular)",
    extra="They supply neurotransmitter precursors and respond to neurotransmitters<br>Moore: they resemble brain astroglia more than Schwann cells", itens=["L6a"],
    lacuna="busquei enteric glia no AnKing, Histology e Kenhub: nenhum card"),
 au("au-microbiota-sne", "Ácidos graxos de <b>cadeia curta</b> produzidos pela {{c1::microbiota}} ativam receptores de ácidos graxos livres (FFAR) em <u>neurônios aferentes intrínsecos</u> e na glia, modulando o SNE",
    Rr, SNE, "microbiota modula o SNE", 6, "lâmina 6 (microbiota, IPANs/GPR, glia)",
    extra="GPR41 and GPR43 are free fatty acid receptors<br>The microbiota is also needed to keep the mucosal enteric glia", itens=["L6b"],
    lacuna="busquei short chain fatty acids enteric neurons/FFAR no AnKing: os cards falam de AGCC como combustível do colonócito, nenhum liga ao SNE"),
 # ---------- B2 · Doenças que afetam o SNE (página 7) ----------
 sh(1790972065961, "azul", DOE, "Chagas destrói o plexo mioentérico", 7, "lâmina 7: Chagas com colomegalia é a doença do SNE da aula (uma associação)", itens=["L7b"]),
 au("au-dii-sne", "Nas <b>doenças inflamatórias intestinais</b> (Crohn e retocolite), a inflamação crônica lesa neurônios e células da {{c1::glia}} entérica, o que altera a motilidade",
    Rr, DOE, "DII afeta o SNE", 7, "lâmina 7: DII afeta o SNE e a glia entérica (pesquisa da professora)",
    extra="Ulcerative colitis stays in the mucosa of the large bowel, starting at the rectum", itens=["L7a"],
    lacuna="busquei inflammatory bowel disease enteric neurons/glia no AnKing: os cards de DII são clínicos, nenhum liga a doença ao SNE"),
 # ---------- B3 · SNA: simpático e parassimpático (páginas 8-13) ----------
 sh(1792447778463, "azul", SNA, "sistema nervoso simpático (IO)", 8, "lâmina 8 (Netter): divisão simpática do SNA na figura", itens=["L8a", "PO-q2"]),
 sh(1792447780588, "azul", SNA, "sistema nervoso parassimpático (IO)", 8, "lâmina 8 (Netter): divisão parassimpática do SNA na figura", itens=["L8a", "PO-q1"]),
 sh(1792447783666, "azul", SNA, "origem toracolombar do simpático", 8, "lâmina 8: simpático toracolombar", itens=["L8a", "L9a"]),
 sh(1792447781790, "azul", SNA, "origem craniossacral do parassimpático", 8, "lâmina 8 e pergunta 1", itens=["L8a", "PO-q1"]),
 sh(1794828442076, "rosa", SNA, "duas fibras até o alvo", 8, "lâmina 8 (Dangelo): fibra pré e pós-ganglionar", itens=["L8b"]),
 ak("ak1479351947244", 1479351947244, A, SNA, "simpático: pré curta, pós longa", 8, "lâmina 8: o gânglio simpático fica longe do órgão", itens=["L8b"],
    text="<b>Sympathetic</b> neurons have {{c1::short}} <b>pre-ganglionic</b> and {{c1::long}} <b>post-ganglionic</b> neurons"),
 ak("ak1479351943301", 1479351943301, A, SNA, "parassimpático: pré longa, pós curta", 8, "lâmina 8 e Moore p. 831: o gânglio parassimpático fica na parede", itens=["L8b", "M832d"],
    text="<b>Parasympathetic</b> neurons have {{c1::long}} <b>pre-ganglionic</b> and {{c1::short}} <b>post-ganglionic</b> neurons"),
 sh(1792447787638, "azul", SNA, "tronco simpático", 9, "lâmina 9, roteiro 11-12: estrutura a identificar", itens=["L9a", "R1"]),
 sh(1792447794337, "verde", SNA, "nervo esplâncnico maior", 9, "lâmina 9, roteiro 11-12 e P2 2021 q8: estrutura a identificar", itens=["L9b", "P2-8", "R1"]),
 sh(1792447795512, "azul", SNA, "nervo esplâncnico menor", 9, "lâmina 9 e objetivos: identificar o esplâncnico menor", itens=["L9b", "L2a"]),
 sh(1792447798002, "rosa", SNA, "nervos esplâncnicos lombares", 9, "Moore p. 768 e pergunta 2: simpático do intestino posterior", itens=["PO-q2", "M768"]),
 sh(1794828445426, "verde", SNA, "pré-ganglionares atravessam a cadeia até o pré-vertebral", 9, "lâmina 9 e Moore p. 828: o esplâncnico passa pelo tronco sem sinapse", itens=["L9b", "M828", "PO-q2"]),
 sh(1795667023771, "verde", SNA, "esplâncnico de cada nível e seu gânglio", 9, "Moore p. 831: maior → celíaco, menor → mesentérico superior, imo → aorticorrenal", itens=["M831a", "L9b"]),
 au("au-esplancnico-preganglionar", "Como as fibras do <b>nervo esplâncnico maior</b> <u>atravessam o tronco simpático sem fazer sinapse</u>, ele chega ao gânglio celíaco levando fibras {{c1::pré-ganglionares}}",
    V, SNA, "esplâncnico é pré-ganglionar", 9, "lâmina 9 (descem do tórax, atravessam o diafragma e terminam nos pré-vertebrais) e Moore p. 828",
    extra="The synapse happens only in the prevertebral ganglion, close to the gut<br>Postganglionic fibers then ride the periarterial plexuses" + fig("khatlas-3048-en.jpg"), itens=["L9b", "M828", "PO-q2"],
    lacuna="busquei splanchnic preganglionic no AnKing: há o card T5-L2 que passa a cadeia (associado), nenhum diz que o esplâncnico é feito de fibras pré-ganglionares"),
 au("au-esplancnico-diafragma", "Do tórax ao abdome, os <b>nervos esplâncnicos</b> maior e menor descem sobre os corpos vertebrais e atravessam o {{c1::pilar do diafragma}} para chegar aos gânglios pré-vertebrais",
    A, SNA, "esplâncnicos atravessam o diafragma", 9, "lâmina 9 (atravessam o m. diafragma) e Moore p. 831 (perfuram o pilar correspondente)",
    extra="That is why they are seen in the thorax, beside the vertebral bodies, in the cadaver photos" + fig("nebli-uc08-an14-p09-esplancnicos.png"), itens=["L9b", "M831a", "L10a"],
    lacuna="busquei splanchnic nerves diaphragm crus no AnKing e no Kenhub: nenhum card dá a passagem pelo diafragma"),
 io("io-esplancnico-maior-cadaver", "Greater splanchnic nerve", ["n. Esplâncnico maior", "(simpático)"], V, SNA, 10, TOP,
    "foto de cadáver da professora (lâmina 10): a prova prática e a P2 2021 q8 mostram essa peça", itens=["L10a", "P2-8", "R1"],
    remarks="Formed by roots from the T5–T9 sympathetic ganglia"),
 io("io-esplancnico-menor-cadaver", "Lesser splanchnic nerve", ["n. Esplâncnico menor", "(simpático)"], A, SNA, 10, TOP,
    "a mesma foto de cadáver: esplâncnico menor, mais baixo", itens=["L10a"], remarks="Arises lower, from the T10–T11 ganglia"),
 io("io-ganglio-simpatico-cadaver", "Sympathetic trunk ganglion", ["Gânglio simpático"], A, SNA, 10, TOP,
    "a mesma foto: gânglio do tronco simpático de onde o esplâncnico nasce (lâminas 10-11)", itens=["L10a", "L11a", "R1"],
    remarks="Paravertebral ganglion, beside the vertebral body"),
 sh(1792244800668, "azul", SNA, "nervo vago", 11, "lâmina 11 e roteiro 10: n. vago a identificar", itens=["L11b", "R1"]),
 sh(1792447807068, "azul", SNA, "vago leva o parassimpático ao abdome", 11, "lâmina 11 e pergunta 1", itens=["L11b", "PO-q1"]),
 ak("ak1480875922836", 1480875922836, Rr, SNA, "núcleo dorsal do vago", 11, "lâmina 11: o vago é o parassimpático do tubo; o núcleo dorsal é a origem dessas fibras", itens=["L11b"],
    text="The {{c1::dorsal vagal}} <b>nucleus</b> <i>sends</i> <u>parasympathetic fibers</u> to the heart, lungs, and upper GI tract"),
 kh("kh-vago-direito", 1792571968976, A, SNA, "nervo vago direito", 12, "lâmina 12 e roteiro 10: ramo direito do vago a identificar", itens=["L12a", "R1"],
    kh_com="Runs behind the right <b>lung root</b> onto the esophagus"),
 kh("kh-vago-esquerdo", 1792571968977, A, SNA, "nervo vago esquerdo", 12, "lâmina 12 e roteiro 10: ramo esquerdo do vago a identificar", itens=["L12a", "R1"],
    kh_com="Crosses the <b>aortic arch</b> before reaching the esophagus"),
 kh("kh-frenico", 1792571969099, Rr, SNA, "nervo frênico", 12, "lâmina 12: o frênico aparece ao lado do vago e é o vizinho que confunde", itens=["L12a"],
    kh_com="Motor nerve of the <b>diaphragm</b>, from C3 to C5"),
 sh(1794520545076, "verde", SNA, "parassimpático estimula motilidade e secreção", 13, "lâmina 13 (funções) e pergunta 1", itens=["L13a", "PO-q1"]),
 au("au-simpatico-tubo", "No tubo digestório, o <b>simpático</b> inibe a peristalse e, nos vasos da parede, causa {{c1::vasoconstrição}}, desviando sangue para músculos e coração na luta ou fuga",
    A, SNA, "efeito do simpático no tubo", 13, "lâmina 13 (simpática: inervam vasos sanguíneos, inibem a peristalse) e Moore p. 831",
    extra="Parasympathetic activity restores peristalsis and secretion afterwards", itens=["L13a", "M831b", "PO-q2"],
    lacuna="busquei sympathetic GI motility vasoconstriction no AnKing: os cards são de receptores e circulação esplâncnica, nenhum dá o efeito duplo no tubo"),
 # ---------- B4 · Esôfago (página 14) ----------
 kh("kh-plexo-esofagico", 1792571969361, A, ESO, "plexo esofágico", 14, "lâmina 14 e pergunta 3: a inervação do esôfago é o plexo esofágico", itens=["L14a", "L12b", "M720", "PO-q3"],
    text="A rede de fibras dos dois <b>vagos</b> que envolve o <u>esôfago torácico</u> é o {{c1::plexo esofágico}}.",
    extra="Esophageal plexus<br>Sympathetic fibers join it, and below it the vagal fibers regroup into the anterior and posterior trunks" + fig("khatlas-349-en.jpg")),
 kh("kh-plexo-gastrico-anterior", 1792571968980, Rr, ESO, "plexo gástrico anterior", 14, "lâmina 14 (Prometheus): plexo gástrico anterior na vista anterior", itens=["L14b"],
    kh_com="Network on the <b>front wall</b> of the stomach near the lesser curvature"),
 kh("kh-laringeo-recorrente", 1792571968978, Rr, ESO, "nervo laríngeo recorrente direito", 14, "lâmina 14 (Prometheus): ramo do vago no topo do esôfago", itens=["L14b"],
    kh_com="Hooks under the <b>subclavian artery</b> to reach the larynx"),
 sh(1792659587805, "verde", ESO, "vago esquerdo anterior, direito posterior", 14, "lâmina 14: vago direito dá o ramo posterior, o esquerdo o anterior; Moore p. 731", itens=["L14a", "M731"]),
 au("au-esofago-simpatico", "O <b>simpático</b> chega à parte abdominal do esôfago pelos plexos ao redor das artérias gástrica {{c1::esquerda}} e frênica inferior",
    Rr, ESO, "simpático do esôfago", 14, "lâmina 14 (plexo esofágico: parassimpático + simpático) e Moore p. 720",
    extra="It comes from the greater splanchnic nerves, like the stomach's", itens=["M720", "L14a", "PO-q3"],
    lacuna="busquei esophagus sympathetic innervation no AnKing e no Kenhub: nenhum card"),
 # ---------- B5 · Gânglios pré-vertebrais; estômago e duodeno (páginas 15-17) ----------
 sh(1792447799212, "azul", EST, "gânglios pré-vertebrais", 15, "lâmina 15: gânglios pré-vertebrais abdominais na frente da coluna", itens=["L15a", "PO-q10"]),
 sh(1792447800436, "verde", EST, "gânglios celíacos", 15, "lâminas 15-17: o gânglio simpático do estômago", itens=["L15a", "L15b", "M832a"]),
 sh(1792343106400, "azul", EST, "gânglio mesentérico superior", 15, "lâminas 15, 18-19: gânglio do delgado e colo ascendente", itens=["L15a", "L18b"]),
 sh(1792447803187, "azul", EST, "gânglio mesentérico inferior", 15, "lâminas 15 e 21: gânglio do colo descendente e reto", itens=["L15a", "L21a"]),
 sh(1792343132798, "verde", EST, "tronco vagal anterior", 15, "lâmina 15 e P2 2021 (2ª versão) q8: estrutura a identificar", itens=["L15b", "M731", "P2b-8"]),
 au("au-ganglio-raiz-arteria", "Cada <b>gânglio pré-vertebral</b> fica na origem da artéria de mesmo nome, e suas fibras pós-ganglionares chegam às vísceras pelos plexos {{c1::periarteriais}}",
    V, EST, "gânglio na raiz da artéria", 15, "lâmina 15 (gânglios na frente da coluna), lâmina 19 (acompanha o trajeto dos vasos) e Moore p. 831",
    extra="Celiac ganglion at the celiac trunk, superior mesenteric at the SMA, inferior mesenteric at the IMA<br>So nerves and arteries reach each gut segment together" + fig("khatlas-609-en.jpg"),
    itens=["L15a", "M831b", "L19a", "L3b", "PO-q10"],
    lacuna="busquei prevertebral ganglia artery/periarterial plexus no AnKing e no Kenhub: nenhum card"),
 au("au-org-simpatico-segmento", ORG("<b>Gânglio simpático</b> de cada segmento:<br><br>- estômago e duodeno: {{c1::celíaco}}<br>- jejuno, íleo e colo ascendente: {{c1::mesentérico superior}}<br>- colo descendente e reto: {{c1::mesentérico inferior}}"),
    V, EST, "gânglio simpático por segmento", 15, "lâminas 15-21 descrevem órgão a órgão; P2 2021 cobra estômago, jejuno/íleo e intestino grosso",
    extra="Each ganglion sits at the root of the artery that supplies the same segment" + fig("nebli-uc08-an14-p15-ganglios-prevertebrais.png"),
    itens=["L17a", "L18b", "L19a", "L21a", "P2-8a", "P2b-8a", "P2b-9a", "PO-q4", "PO-q5", "PO-q6", "PO-q10", "L2a"],
    lacuna="busquei sympathetic ganglia foregut/midgut/hindgut no AnKing: os cards dão os nervos esplâncnicos por região, nenhum dá o gânglio de cada órgão"),
 io("io-tronco-vagal-posterior", "Posterior vagal trunk", [], V, EST, 16, TOP16,
    "lâmina 16 (Netter): o Kenhub não tem o tronco vagal posterior; a figura da aula é a única", itens=["L16a", "M732b", "PO-q4"],
    remarks="Mostly from the right vagus; larger than the anterior trunk", rects=[(205, 115, 260, 143)]),
 io("io-ramo-anterior-vago-cadaver", "Anterior vagal trunk", ["Ramo anterior", "n. vago"], A, EST, 16, BOT16,
    "foto de cadáver da professora (lâmina 16): roteiro 10 e P2 2021 q8 identificam o ramo anterior na peça", itens=["L16b", "P2b-8", "R1"],
    remarks="Descends on the lesser curvature, between liver and stomach"),
 sh(1792343139600, "azul", EST, "ramos gástricos anteriores", 16, "Moore p. 732: o tronco anterior segue a curvatura menor como ramos gástricos anteriores", itens=["M732a"]),
 sh(1792343140774, "azul", EST, "ramos celíacos do tronco vagal posterior", 16, "Moore p. 732/832: o posterior dá a raiz parassimpática do plexo celíaco", itens=["M732b", "M832a"]),
 kh("kh-ramo-hepatico", 1792591018709, A, EST, "ramo hepático do tronco vagal anterior", 16, "Moore p. 732: o tronco anterior dá ramos hepáticos pelo ligamento hepatoduodenal", itens=["M732a"],
    text="O ramo do <b>tronco vagal anterior</b> que segue pelo <u>omento menor</u> até o fígado e as vias biliares é o {{c1::ramo hepático}}.",
    extra="Hepatic branch of anterior vagal trunk<br>Cutting the trunk itself (truncal vagotomy) also denervates liver and biliary tree" + fig("khatlas-738-en.jpg")),
 kh("kh-ramo-pilorico", 1792591018710, A, EST, "ramo pilórico do tronco vagal anterior", 16, "Moore p. 757: a vagotomia seletiva poupa os ramos do piloro; caso da lâmina 17", itens=["M732a", "M757a"],
    text="O ramo do <b>tronco vagal anterior</b> que leva o estímulo motor ao <u>piloro</u> é o {{c1::ramo pilórico}}.",
    extra="Pyloric branch of anterior vagal trunk<br>Sparing it keeps the pylorus opening after a selective vagotomy"),
 au("au-estomago-vago-curvatura", "No <b>estômago</b>, os troncos vagais anterior e posterior descem ao longo da curvatura {{c1::menor}} e dela distribuem os ramos gástricos às duas faces",
    V, EST, "troncos vagais na curvatura menor", 16, "lâminas 15-16 (troncos vagais no estômago) e Moore p. 732",
    extra="The anterior trunk supplies the anterior wall, the posterior trunk the posterior wall<br>Both enter through the esophageal hiatus", itens=["M732a", "M732b", "L16a", "L15b", "PO-q11", "M730"],
    lacuna="busquei vagal trunk lesser curvature/gastric branches no AnKing: nenhum card (o AnKing não tem cards de tronco vagal)"),
 au("au-estomago-simpatico", "O <b>simpático do estômago</b> sai dos segmentos T6 a T9, chega ao plexo celíaco pelo nervo esplâncnico {{c1::maior}} e segue até a parede pelas artérias gástricas e gastromentais",
    V, EST, "via simpática do estômago", 17, "lâmina 17 (porção simpática: esplâncnicos, gânglio celíaco), P2 2021 q8a e Moore p. 732",
    extra="Pain from the stomach travels back along the same path, so it is felt in the epigastrium (T6 to T9)" + fig("nebli-uc08-an14-p17-estomago-duodeno.png"),
    itens=["M732c", "L17a", "P2-8a", "PO-q4", "PO-q11", "L15b"],
    lacuna="busquei stomach sympathetic T6-T9 greater splanchnic no AnKing: os cards dão os esplâncnicos por região do intestino, nenhum o trajeto do estômago"),
 au("au-plexo-celiaco-raizes", "O <b>plexo celíaco</b> é misto: recebe os nervos esplâncnicos maior e menor como raízes simpáticas e um ramo do tronco vagal {{c1::posterior}} como raiz parassimpática",
    A, EST, "raízes do plexo celíaco", 17, "Moore p. 832 e lâmina 17 (gânglio celíaco com as duas porções)",
    extra="Vagal fibers only pass through the plexus; they synapse later, in the gut wall", itens=["M832a", "L17a", "PO-q10"],
    lacuna="busquei celiac plexus roots/vagal no AnKing e no Kenhub: nenhum card"),
 sh(1791023256746, "azul", CAS, "parassimpático estimula a célula parietal", 17, "Moore p. 757: a vagotomia reduz o ácido porque o vago controla a célula parietal", itens=["M757a", "L13a"]),
 au("au-vagotomia-piloroplastia", "Depois de uma <b>vagotomia troncular</b>, o antro perde o estímulo motor vagal e o piloro não se abre bem, por isso se associa uma {{c1::piloroplastia}}",
    A, CAS, "vagotomia com piloroplastia", 17, "lâmina 17 (caso da úlcera perfurada: sutura, vagotomia troncular e piloroplastia) e Moore p. 757",
    extra="Cutting the trunks lowers acid secretion, which the vagus drives in parietal cells<br>Selective vagotomies spare the pyloric branches to keep emptying", itens=["L17b", "M757a"],
    lacuna="busquei vagotomy/pyloroplasty no AnKing: zero cards"),
 au("au-dor-gastrica-simpatico", "A <b>dor de úlcera gástrica</b> volta à medula pelas fibras aferentes que acompanham o {{c1::simpático}}, por isso persiste depois de uma vagotomia completa",
    A, CAS, "dor gástrica segue o simpático", 17, "Moore p. 757 e p. 834 (dor visceral segue as fibras simpáticas; estômago T6–T9)",
    extra="Vagal afferents carry unconscious reflex information, such as fullness and nausea", itens=["M757b", "M834"],
    lacuna="busquei visceral pain stomach sympathetic afferents/vagotomy no AnKing: há o card do retorno pela raiz dorsal (associado), nenhum explica a persistência após vagotomia"),
 sh(1795667025796, "rosa", CAS, "dor visceral volta pela raiz dorsal", 17, "Moore p. 834: dor visceral pelo esplâncnico até a raiz posterior", itens=["M834"]),
 # ---------- B6 · Jejuno, íleo, colo ascendente; parassimpático sacral (páginas 18-19) ----------
 ak("ak1578931163024", 1578931163024, A, CAS, "gastroparesia por disfunção vagal", 18, "lâmina 18 (gastroparesia, Netter): uma associação por condição", itens=["L18a"]),
 kh("kh-plexo-mesenterico-superior", 1792591018197, A, DEL, "plexo mesentérico superior", 19, "lâmina 19 e P2 2021 q8a: a inervação do delgado acompanha a AMS", itens=["L19a", "M740", "P2b-8a"],
    kh_com="Carries nerve fibers along the <b>superior mesenteric artery</b> branches"),
 sh(1795667042472, "azul", DEL, "vago no intestino anterior e médio", 19, "pergunta 5-6: parassimpático do intestino médio", itens=["PO-q5", "PO-q6"]),
 sh(1795667043321, "azul", DEL, "esplâncnicos maior e menor no intestino anterior e médio", 19, "lâmina 19 e P2 2021 q8a: simpático do jejuno e íleo", itens=["P2b-8a", "L19a"]),
 au("au-tronco-posterior-delgado", "O <b>tronco vagal posterior</b>, pelo seu ramo ao plexo celíaco, leva o parassimpático pelos ramos da artéria mesentérica superior até o jejuno, o íleo e o colo {{c1::ascendente}}",
    A, DEL, "tronco vagal posterior no intestino médio", 19, "lâmina 19 (porção parassimpática: tronco vagal posterior) e Moore p. 740",
    extra="The preganglionic fibers synapse in the myenteric and submucosal plexuses of the wall" + fig("nebli-uc08-an14-p19-jejuno-ileo.png"), itens=["L19a", "M740", "PO-q5", "P2b-9a"],
    lacuna="busquei posterior vagal trunk small intestine no AnKing e no Kenhub: o Kenhub identifica os ramos celíacos, nenhum card dá até onde eles chegam"),
 sh(1795667042846, "azul", DEL, "esplâncnicos pélvicos no intestino posterior", 19, "lâmina 19 (parassimpático lombossacral)", itens=["L19b", "PO-q6"]),
 sh(1795667024571, "verde", DEL, "esplâncnico pélvico é a exceção parassimpática", 19, "Moore p. 831: os pélvicos vêm de S2-S4 e não passam pelo tronco simpático", itens=["L19b", "M831c"]),
 sh(1792447808337, "verde", DEL, "nervos esplâncnicos pélvicos", 19, "lâminas 19 e 21: estrutura que leva o parassimpático sacral", itens=["L19b", "L21a"]),
 au("au-flexura-esquerda", "O parassimpático do <b>vago</b> acompanha o intestino até a flexura {{c1::esquerda}} do colo; do colo descendente ao reto, ele vem dos nervos esplâncnicos pélvicos",
    V, DEL, "limite vago × pélvicos", 19, "Moore p. 768 e p. 831, pergunta 6 e P2 2021 q9a (intestino grosso em duas partes)",
    extra="Same border as midgut and hindgut, and as the SMA and IMA territories" + fig("khatlas-424-en.jpg"), itens=["M768", "M831c", "P2b-9a", "PO-q6", "PO-q1", "L19b"],
    lacuna="busquei splenic flexure parasympathetic/vagus no AnKing: os cards dizem intestino médio × posterior, nenhum dá o marco anatômico"),
 # ---------- B7 · Colo descendente e reto; plexos hipogástricos (páginas 20-22) ----------
 kh("kh-plexo-hipogastrico-superior", 1792591018259, V, RET, "plexo hipogástrico superior", 20, "lâminas 15, 20-22, roteiro 10 e P2 2021 q9: estrutura a identificar", itens=["L20a", "P2-9", "R1", "L15a"],
    kh_com="Divides into the <b>hypogastric nerves</b> that descend into the pelvis"),
 kh("kh-nervo-hipogastrico", 1792601429070, Rr, RET, "nervo hipogástrico", 20, "Moore p. 832: o nervo que une o plexo superior ao inferior", itens=["M832b"],
    kh_com="Carries sympathetic fibers down beside the <b>rectum</b>"),
 kh("kh-plexo-hipogastrico-inferior", 1792591018260, V, RET, "plexo hipogástrico inferior", 20, "lâminas 20-21 e P2 2021 q9 (2ª versão): estrutura a identificar", itens=["L20a", "P2b-9", "L21a"],
    kh_com="Sends autonomic fibers to the <b>rectum</b>, bladder and genital organs"),
 au("au-hipogastrico-superior-posicao", "O <b>plexo hipogástrico superior</b> continua o plexo aórtico abdominal à frente da {{c1::bifurcação}} da aorta, abaixo da origem da artéria mesentérica inferior",
    A, RET, "posição do plexo hipogástrico superior", 20, "lâmina 22 (cadáver: aorta, AMI, plexo hipogástrico superior), Moore p. 832 e P2 2021 q9",
    extra="From there it carries sympathetic fibers to the pelvic viscera" + fig("nebli-uc08-an14-p20-reto-plexos.png"), itens=["L20a", "L22a", "M832b", "P2-9"],
    lacuna="busquei superior hypogastric plexus no AnKing: zero cards"),
 kh("kh-plexo-retal-inferior", 1792601429078, Rr, RET, "plexo retal inferior", 21, "lâmina 21 (plexos retais saindo do hipogástrico inferior)", itens=["L21a", "L21b"],
    kh_com="Extension of the pelvic plexus into the <b>rectal wall</b>"),
 io("io-hipogastrico-inferior-cadaver", "Inferior hypogastric plexus", ["Plexo hipogástrico", "inferior", "(plexos retais)"], A, RET, 21, BOT,
    "foto de cadáver do McMinn (lâmina 21): o plexo na peça, lateral ao reto", itens=["L21b"], remarks="Lies beside the rectum and gives the rectal plexuses"),
 sh(1795667044296, "azul", RET, "hipogástrico inferior inerva as vísceras pélvicas", 21, "lâmina 21 e Moore p. 832", itens=["M832b", "L21a"]),
 sh(1795667043697, "azul", RET, "esplâncnicos lombares no intestino posterior", 21, "Moore p. 923: o simpático do reto vem dos esplâncnicos lombares", itens=["M923", "L21a"]),
 au("au-hipogastrico-inferior-misto", "O <b>plexo hipogástrico inferior</b> é misto porque recebe o simpático pelos nervos {{c1::hipogástricos}} e o parassimpático pelos nervos esplâncnicos pélvicos",
    V, RET, "por que o hipogástrico inferior é misto", 21, "lâmina 21 (fibras simpáticas e parassimpáticas), Moore p. 832/923, P2 2021 q9a e pergunta 7",
    extra="From it the rectal plexus reaches the rectum and the internal anal sphincter" + fig("nebli-uc08-an14-p21-colo-reto.png"), itens=["L21a", "M832b", "P2-9a", "M923", "PO-q7"],
    lacuna="busquei inferior hypogastric plexus mixed/pelvic plexus no AnKing: há o card de que ele inerva as vísceras pélvicas (associado), nenhum diz de onde vêm as duas partes"),
 io("io-hipogastrico-superior-cadaver", "Superior hypogastric plexus", ["Plexo hipogástrico", "Superior –"], V, RET, 22, TOP,
    "foto de cadáver da professora (lâmina 22) e roteiro 10: o plexo na peça, sobre a aorta", itens=["L22a", "R1", "P2-9"], remarks="Lies on the aorta just below the inferior mesenteric artery"),
 # ---------- B8 · Canal anal: esfíncteres e pudendo (páginas 22-23) ----------
 sh(1794828603375, "azul", ANA, "esfíncter externo do ânus", 22, "lâminas 22-23: o músculo estriado inervado pelo pudendo", itens=["L22b", "L23a"]),
 sh(1794828603125, "azul", ANA, "esfíncter interno do ânus", 22, "lâminas 22-23: o músculo liso de inervação autônoma", itens=["L22b", "L23b"]),
 kh("kh-puborretal", 1792601428868, A, ANA, "músculo puborretal", 22, "lâminas 22-23: o puborretal é estriado, parte do levantador do ânus", itens=["L22b", "L23a"],
    kh_com="Slings the anorectal junction forward, keeping the <b>anorectal angle</b>"),
 kh("kh-nervo-pudendo", 1792571968601, V, ANA, "nervo pudendo", 23, "lâmina 23 e pergunta 7: o nervo do esfíncter externo", itens=["L23a", "PO-q7"],
    kh_com="Leaves the pelvis around the <b>ischial spine</b> into the pudendal canal"),
 kh("kh-nervo-retal-inferior", 1792591018258, A, ANA, "nervo retal inferior", 23, "lâmina 23 (nervos retais inferiores) e Moore p. 986 (nervos anais inferiores)", itens=["L23a", "M986"],
    kh_com="Supplies the external sphincter and the <b>anal skin</b> below the pectinate line"),
 ak("ak1496767587979", 1496767587979, A, ANA, "nervo pudendo: raízes, sensibilidade e esfíncteres", 23, "lâmina 23: o pudendo (S2-S4) inerva o esfíncter externo", itens=["L23a", "PO-q7"],
    text="The {{c1::pudendal}} <b>nerve</b> ({{c2::S2-S4::nerve roots}}) provides:<br><br>- <u>Sensory</u> innervation to the {{c3::perineum and genitalia::2}}<br>- <u>Motor</u> innervation to the {{c4::external urethral}} and {{c4::anal sphincters}}"),
 au("au-esfincter-interno-simpatico", "Nos <b>esfíncteres de músculo liso</b>, como o esfíncter interno do ânus, o {{c1::simpático}} mantém o tônus e o parassimpático o relaxa, ao contrário do resto do tubo",
    A, ANA, "papéis invertidos no esfíncter", 23, "lâmina 23 (esfíncter interno, m. liso) e Moore p. 833/986",
    extra="Rectal distension relaxes it by reflex; the external sphincter, voluntary, holds until defecation" + fig("khatlas-510-en.jpg"), itens=["L23b", "M833", "M986", "L22b"],
    lacuna="busquei internal anal sphincter sympathetic tone no AnKing: zero cards"),
 au("au-linha-pectinea-sensibilidade", "Acima da <b>linha pectínea</b> o canal anal tem inervação visceral e só percebe {{c1::distensão}}; abaixo dela, o nervo pudendo dá dor, tato e temperatura",
    V, ANA, "sensibilidade acima e abaixo da linha pectínea", 23, "P1 TA q7a (a resposta do aluno inverteu as inervações), Moore p. 986 e pergunta 7",
    extra="Above the line fibers come from the inferior hypogastric plexus; below, from the inferior rectal (anal) nerves" + fig("nebli-uc08-an14-p23-pudendo.png"),
    itens=["P1TA-7a", "M986", "PO-q7"],
    lacuna="busquei pectinate line innervation no AnKing: os cards são de hemorroida (an02), nenhum dá o que se sente em cada lado"),
]

import correcoes_revisor as _cr
CARDS = _cr.aplicar(CARDS, au, ORG, V, A, Rr, (SNE, SNA, DEL, RET))
for _k, _m in (("kh-nervo-retal-inferior", "figura do Kenhub com a seta apontando para fora do nervo destacado (revisor único 26/11); o pudendo e o AnKing cobrem o ramo"), ("kh-ramo-pilorico", "cloze com a raiz da resposta na frente (piloro → pilórico); o fato vai para o verso do card da vagotomia (revisor 26/11)"), ("ak1480875922836", "núcleo dorsal do vago é neuroanatomia da UC07, fora do foco da aula (revisor 26/11)")):
    EXCLUIDOS.append(({"kh-nervo-retal-inferior": 1792591018258, "kh-ramo-pilorico": 1792591018710, "ak1480875922836": 1480875922836}[_k], _m))
for _c in CARDS:  # gate 7: cada autoral carrega a busca que provou a lacuna
    if _c["kind"] == "autoral":
        _c["busca"] = BUSCA + _c["lacuna"]

finalizar([c for c in CARDS if c["kind"] != "slideio"], HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {
 "ak1479351943301": "ganho: as duas notas do AnKing são o par simpático × parassimpático; mesma resposta (curta/longa) em ordem oposta é justamente o contraste da lâmina 8",
 "au-flexura-esquerda": "ganho: 'esquerda' aqui é a flexura do colo (limite vago × pélvicos); no card do esôfago é a artéria gástrica esquerda, outro fato",
 "au-esfincter-interno-simpatico": "ganho: aqui o simpático mantém o tônus do esfíncter liso; no card da úlcera ele conduz a dor, dois papéis diferentes",
 "au-hipogastrico-inferior-misto": "ganho: cobra a origem do parassimpático do plexo misto; o organizador cobra o segmento que ele inerva",
 "au-org-parassimpatico-segmento": "ganho: organizador por órgão, pedido pela P2 2021 e pelas perguntas 4-6; os avulsos explicam cada via",
 "au-aferentes-reto": "ganho: o parassimpático como via de dor do reto, diferente dos cards em que ele é motor",
 "au-tronco-posterior-delgado": "ganho: aqui o tronco posterior é cobrado pelo intestino médio que ele inerva; no card do plexo celíaco, como raiz parassimpática do plexo",
 "au-frenico-vago-raiz": "ganho: par anterior × posterior na raiz do pulmão, sem outro card com a mesma relação",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "nebli-uc08-an14-p09-esplancnicos.png": "lâmina 9 (Netter): tronco simpático torácico com os esplâncnicos maior e menor descendo até o diafragma",
 "nebli-uc08-an14-p15-ganglios-prevertebrais.png": "lâmina 15 (Netter): gânglio celíaco, mesentéricos superior e inferior e plexos hipogástricos rotulados na parede posterior",
 "nebli-uc08-an14-p17-estomago-duodeno.png": "lâmina 17: esquema do estômago com esplâncnico maior, gânglio celíaco e ramos vagais anterior e posterior",
 "nebli-uc08-an14-p19-jejuno-ileo.png": "lâmina 19: esquema do jejuno, íleo e colo ascendente com tronco vagal posterior e gânglio mesentérico superior",
 "nebli-uc08-an14-p20-reto-plexos.png": "lâmina 20 (Netter): pelve com plexo hipogástrico superior e plexos inferiores direito e esquerdo",
 "nebli-uc08-an14-p21-colo-reto.png": "lâmina 21: esquema do colo descendente e reto com gânglio mesentérico inferior, plexos hipogástricos e esplâncnicos pélvicos",
 "khatlas-2290-en.jpg": "Kenhub atlas: mediastino lateral esquerdo, frênico anterior e vago posterior ao hilo",
 "khref-8a427752347f427e0a2a-back.jpg": "Kenhub: esplâncnico maior chegando ao gânglio celíaco",
 "khref-100c2da8a3a43c9fb69d-back.jpg": "Kenhub: esfíncter anal interno destacado",
 "nebli-uc08-an14-atlas-autonomo.jpg": "painel autonômico do atlas Kenhub (recorte do khatlas-3048)",
 "khref-fc04a55fca6c78b57f69-back.jpg": "Kenhub: flexura cólica esquerda nomeada",
 "khref-ff170492472515a02532-back.jpg": "Kenhub: linha pectínea nomeada",
 "khatlas-3048-en.jpg": "Kenhub atlas (lâmina 8-9 como referência): fibra pré-ganglionar até o gânglio autônomo e fibra pós-ganglionar até a víscera",
 "khatlas-609-en.jpg": "Kenhub atlas (lâmina 15): inervação do delgado com troncos vagais, esplâncnicos, gânglios celíaco e mesentérico superior e plexos periarteriais",
 "khatlas-349-en.jpg": "Kenhub atlas (lâmina 14): nervos do esôfago com vagos, plexo esofágico, tronco vagal anterior e plexo gástrico anterior",
 "khatlas-738-en.jpg": "Kenhub atlas (lâmina 16): trajeto e ramos do vago, com ramo hepático do tronco anterior e ramos celíacos do posterior",
 "khatlas-424-en.jpg": "Kenhub atlas (lâmina 19): intestino grosso inteiro com as flexuras do colo, para situar a flexura esquerda",
 "khatlas-510-en.jpg": "Kenhub atlas (lâmina 23): reto e canal anal em corte coronal com esfíncteres interno e externo e linha pectínea",
}
REVISAO = {}
ESCOPO = {"objetivo": "Inervação intrínseca (SNE) e extrínseca (simpático pelos esplâncnicos e gânglios pré-vertebrais, parassimpático pelo vago e esplâncnicos pélvicos) de cada segmento do tubo digestório",
          "centrais": [["sistema nervoso entérico", "au-org-plexos-sne", "kh-plexo-mioenterico", "kh-plexo-submucoso", "au-reflexo-curto", "au-submucoso-onde"],
                       ["simpático: esplâncnicos e gânglios", "au-esplancnico-preganglionar", "au-ganglio-raiz-arteria", "au-org-simpatico-segmento"],
                       ["parassimpático: vagos e pélvicos", "au-org-parassimpatico-segmento", "kh-plexo-esofagico", "au-flexura-esquerda", "au-tronco-posterior-delgado"],
                       ["estômago", "au-estomago-vago-curvatura", "au-estomago-simpatico", "au-plexo-celiaco-raizes", "io-tronco-vagal-posterior"],
                       ["identificação na peça e na prova", "io-esplancnico-maior-cadaver", "kh-plexo-hipogastrico-superior", "kh-plexo-hipogastrico-inferior", "io-hipogastrico-superior-cadaver", "io-tronco-vagal-posterior", "kh-plexo-mioenterico", "kh-plexo-submucoso", "kh-nervo-pudendo"],
                       ["reto e canal anal", "au-hipogastrico-inferior-misto", "au-esfincter-interno-simpatico", "au-linha-pectinea-sensibilidade"]],
          "exemplos": ["úlcera perfurada com vagotomia troncular", "gastroparesia", "doenças do SNE (Chagas, DII)"],
          "outras_aulas": ["secreção gástrica pelo vago (Fisiologia)", "Hirschsprung (BC10)", "hemorroidas (an02)"]}

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
