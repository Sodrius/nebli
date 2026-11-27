"""E6/E7 — revisão do plano materializado (antes de instalar). Rodar DEPOIS de fechar_e5.py (que regenera mapa e compreensão).
Grava compreensao-aula.json › fidelidade (bloco a bloco, uma relação por item de aprender, cards conferidos) e
mapa-de-profundidade.json › revisao (passo explicado com os cards, perguntas-teste, releitura da transcrição).
Lido em 09/11 contra revisao-despejo-plano.txt (texto e Extra de cada card) e as quatro transcrições."""
from pathlib import Path
import json, re

R = Path(__file__).parent
P = json.loads((R / "plan.json").read_text())
C = json.loads((R / "compreensao-aula.json").read_text())
M = json.loads((R / "mapa-de-profundidade.json").read_text())
KEYS = {e["key"]: e for e in P["entries"]} | {f"sh-{k}": v for k, v in P["compartilhados"].items()}
UNID = {k: int(re.search(r"\d+", str(e.get("evid", "0"))).group()) for k, e in KEYS.items()}

# (cards, julgamento) por item de aprender, na ordem dos blocos de compreensao-aula.json
REL = {
 0: [(["sh-1792588686960", "sh-1793889229447"], "Critério do continente ósseo dá SNC; o organizador do SNP recupera nervos, gânglios e terminações juntos."),
     (["sh-1792588686968", "sh-1792697125350"], "Conjunto do encéfalo e a distinção encéfalo × cérebro (telencéfalo + diencéfalo), que o professor insiste em separar."),
     (["sh-1792588686971"], "Ordem rostrocaudal mesencéfalo → ponte → bulbo num único organizador.")],
 1: [(["sh-1792697126920", "sh-1792244862143"], "Limite superior no forame magno; o Extra traz a articulação atlantoccipital da fala."),
     (["sh-1792697127429"], "Crescimento igual até o 4º mês e depois desigual: o porquê da medula curta."),
     (["sh-1792697127282"], "Término em L1/L2 (Machado) — a aula diz L2; o card aceita a faixa sem contradizer."),
     (["sh-1792697127781"], "Consequência prática: abaixo de L2 só cauda equina.")],
 2: [(["sh-1792697127930"], "Forma achatada anteroposteriormente."),
     (["sh-1792697128479", "sh-1792572870673", "sh-1793889229455"], "Intumescência cervical ligada ao membro superior, com identificação Kenhub."),
     (["sh-1792697128127", "sh-1793889229456", "sh-1792697128479"], "Intumescência lombossacral ligada ao membro inferior."),
     (["sh-1792697128479", "sh-1792697128629"], "O porquê (raízes grossas para os membros) e o organizador dos plexos mostra que a parede torácica tem nervos intercostais, sem plexo."),
     (["sh-1792697127282", "cone-filamento", "id-filamento-terminal", "sh-1792572870670"], "Cone medular e filamento terminal (pia-máter) recuperados por texto e identificação.")],
 3: [(["sh-1792329455442", "sh-1792329455695"], "Cinzenta central e branca periférica em dois cards irmãos."),
     (["sh-1793889229451", "sh-1792329455442"], "Composição: branca = axônios mielinizados; cinzenta = corpos (Extra)."),
     (["sh-1792697129730"], "Corno no corte = coluna na extensão, o vocabulário que o professor fixa."),
     (["sh-1792328914296", "sh-1792697130730", "sh-1792697130528"], "Corno lateral T1–L2 e função simpática.")],
 4: [(["sh-1792697131506", "sh-1792697131149"], "Fissura anterior mais profunda orienta o corte."),
     (["sh-1792697131706", "sh-1792697131903", "sh-1792697132103"], "Os três sulcos longitudinais identificados (Kenhub, nomes do Machado)."),
     (["sh-1792697132505", "sh-1792697132305"], "Sulco intermédio posterior restrito à medula cervical e torácica alta (Machado; a fala diz cervical)."),
     (["sh-1792697132656", "sh-1792697132916"], "Funículo anterior pelos sulcos que o limitam."),
     (["sh-1792697132656"], "Funículo lateral entre os sulcos laterais, no organizador."),
     (["sh-1792697132656", "sh-1792697133128"], "Funículo posterior pelos sulcos que o limitam."),
     (["sh-1792697133330", "sh-1792572870641", "sh-1792572870640"], "Grácil medial e cuneiforme lateral no funículo posterior cervical.")],
 5: [(["sh-1792697134942"], "Pseudounipolar com corpo no gânglio e ramo central pelo sulco lateral posterior."),
     (["sh-1792697136054", "sh-1792697135706", "sh-1792697126505"], "Forame intervertebral × vertebral, confusão que o professor corrige na fala."),
     (["sh-1792265021996", "sh-1792572870665", "sh-1792697134528"], "Gânglio espinal com corpos sensitivos, na raiz posterior."),
     (["sh-1792697133929", "sh-1793966747228"], "Entrada da raiz sensitiva pelo sulco lateral posterior."),
     (["sh-1792697133727", "sh-1792588686958", "sh-1792697134127"], "Saída motora do corno anterior (e lateral) pelo sulco lateral anterior."),
     (["sh-1792697135096", "sh-1793889229408"], "Arco reflexo: a mão sai do fogo antes da dor percebida; interneurônio integra."),
     (["sh-1792697135505", "sh-1792588686964"], "Nervo espinal misto pela união das raízes aferente e eferente.")],
 6: [(["sh-1792588686955", "sh-1792329941889"], "31 pares e a contagem por região."),
     (["sh-1792697136205"], "8 nervos cervicais para 7 vértebras."),
     (["sh-1792697136205", "sh-1792328909716"], "C1 entre atlas e occipital; C1–C7 acima da vértebra."),
     (["sh-1792697136408", "sh-1792697136604"], "C8 abaixo de C7 e, de T1 para baixo, abaixo da vértebra."),
     (["sh-1792697126655"], "Laminectomia como via posterior de acesso à medula.")],
 7: [(["sh-1792697137127", "sh-1792697127626", "sh-1792572870671"], "Raízes oblíquas e cauda equina abaixo do fim da medula."),
     (["sh-1792697127781", "puncao-l3-l5"], "Agulha abaixo de L2 só encontra raízes móveis; AnKing dá o nível usual L3–L5."),
     (["sh-1792697136754"], "Convenção +2 de C3 a T10, como ensinada."),
     (["sh-1792697136972"], "T11–T12 lombares, L1 sacrais, L2 coccígeo (conferido na transcrição T1 min 91–92)."),
     (["sh-1792697136754"], "A regra +2 é a ferramenta para a fratura (Extra: T5 ameaça T7).")],
 8: [(["espaco-epidural", "id-espaco-epidural"], "Espaço epidural entre osso e dura, com gordura."),
     (["espaco-subaracnoideo", "id-espaco-subaracnoideo", "puncao-aracnoide"], "Subaracnóideo com líquor; a agulha atravessa até a aracnoide."),
     (["saco-dural-s2"], "Saco dural até S2; entre L2 e S2 só cauda equina e filamento."),
     (["raqui-x-epidural"], "Contraste raqui × peridural pelo espaço onde para a agulha."),
     (["arterias-espinais", "espinal-anterior-territorio", "id-arteria-espinal-anterior"], "Espinal anterior e posteriores, origem vertebral e reforço radicular; território anterior."),
     (["sh-1792697128629"], "Plexos cervical, braquial e lombossacral no organizador de destinos."),
     (["sh-1792265021996", "sh-1792588686967"], "Gânglio sensitivo (raiz posterior) × gânglio autônomo (relé da via eferente visceral).")],
 10: [(["sh-1792696993158", "sh-1792572870658", "sh-1792696996582"], "Limites do tronco e posição à frente do cerebelo."),
      (["sh-1792697321676"], "Só I e II não saem do tronco, logo dez saem."),
      (["sh-1792696993857", "sh-1792696993352"], "Bulbo do forame magno ao sulco bulbopontino.")],
 11: [(["sh-1792696994405", "sh-1792696994059", "sh-1792696994258"], "Pirâmides ao lado da fissura, feitas pelo corticoespinal."),
      (["sh-1792244862578", "sh-1792329760618", "sh-1792572870654"], "Decussação no bulbo caudal explica o lado do déficit."),
      (["sh-1792696995582", "sh-1792572870655", "sh-1792696995021", "sh-1792696995232"], "Oliva entre os sulcos laterais, continuação do funículo lateral."),
      (["sh-1792696996284", "sh-1792588686978", "sh-1792572870642", "sh-1792696996079", "sh-1792696995880"], "Fascículos continuam e terminam nos tubérculos."),
      (["sh-1792696996431"], "Afastamento em V pela abertura do IV ventrículo."),
      (["sh-1792697000282", "sh-1792572870645"], "Pedúnculo cerebelar inferior liga bulbo e cerebelo.")],
 12: [(["sh-1792696998756", "sh-1792572870633"], "Sulco basilar aloja a basilar, formada pelas vertebrais."),
      (["sh-1792696998973", "sh-1792572870646"], "Estrias transversas convergem no pedúnculo cerebelar médio."),
      (["sh-1792696997355", "sh-1792696997556"], "IV ventrículo entre aqueduto e canal central."),
      (["abertura-lateral-luschka", "sh-1792696997757", "sh-1792696997953", "abertura-mediana-magendie"], "Recessos e aberturas laterais (e a mediana) levam o líquor ao subaracnóideo."),
      (["sh-1792696998455", "plexo-corioide-producao", "sh-1792696998307"], "Tela corioide = epêndima + pia, e o plexo produz líquor."),
      (["sh-1792696996782", "id-coliculo-facial", "coliculo-facial-origem", "id-trigono-vago", "sh-1792696997047"], "Assoalho: relevos marcam núcleos; colículo facial e trígonos identificados.")],
 13: [(["sh-1792588686973", "sh-1792572870635", "sh-1792697323579"], "Fossa interpeduncular e saída do oculomotor."),
      (["sh-1792697000282", "sh-1792572870647"], "Pedúnculos cerebelares por segmento."),
      (["sh-1792696999879"], "Cerebral ≠ cerebelar."),
      (["sh-1792588686981"], "Aqueduto separa teto e tegmento."),
      (["sh-1792697000580", "substancia-negra", "sh-1792697001032", "sh-1792697000781"], "Tegmento e base separados pela substância negra (melanina)."),
      (["sh-1792697001530", "coliculo-superior-olhar", "coliculo-inferior-auditivo", "sh-1792697001679"], "Colículos superiores (visão) e inferiores (audição)."),
      (["sh-1792341123161", "origem-aparente-org"], "Troclear na face dorsal do mesencéfalo, abaixo dos colículos inferiores (Extra).")],
 14: [(["sh-1792697321526"], "Tipos sensitivo/motor/misto com exemplo de cada."),
      (["sh-1792341123161"], "Único nervo da face posterior."),
      (["sh-1792697321676"], "I e II saem do telencéfalo e do diencéfalo.")],
 15: [(["sh-1792339386764", "olfatorio-fratura", "sh-1792572870680", "sh-1792697322029", "sh-1792697322230"], "Olfatório pela lâmina crivosa; fratura → perda do olfato."),
      (["sh-1792588686995", "sh-1792697322628", "sh-1792697322429", "sh-1792697322826", "sh-1792697323082"], "Óptico: visão, canal óptico, quiasma."),
      (["sh-1792697323579", "sh-1792341128809", "oculomotor-lesao", "oculomotor-pupila", "sh-1792572870637"], "Oculomotor: saída, fissura, lesão e pupila."),
      (["sh-1792341123161", "troclear-obliquo", "troclear-escada", "sh-1792341128809", "sh-1792572870636"], "Troclear: face posterior, oblíquo superior, tróclea, escada."),
      (["sh-1792697324079", "sh-1792697324279", "abducente-lesao", "sh-1792697323927"], "Abducente: mais medial do sulco, reto lateral, lesão."),
      (["sh-1792341128809", "olho-musculos-org", "sh-1792697323429"], "III, IV e VI pela fissura orbital superior e o músculo de cada um.")],
 16: [(["sh-1792697324829", "trigeminal-pseudounipolar", "sh-1792697326126", "sh-1792697324479", "sh-1792572870683"], "Trigêmeo: sai da ponte junto ao PCM, sensitivo da face e motor da mastigação."),
      (["sh-1792697325178", "sh-1792572870684", "sh-1792697325378", "sh-1792697325779", "sh-1792697325578", "sh-1792697325980"], "V1/V2/V3 e suas saídas do crânio."),
      (["sh-1792697326126"], "Só V3 é misto (motor da mastigação); os músculos ficam para a anatomia da cabeça."),
      (["sh-1792697326995", "sh-1792572870685", "facial-lesao-inferior", "sh-1792697326627"], "Facial: mímica pelo AnKing da lesão, gustação no organizador da língua, meato interno e estilomastóideo."),
      (["sh-1792697327554", "sh-1792697326995", "id-meato-acustico-interno", "sh-1792697327353"], "VIII: audição e equilíbrio, não sai do crânio."),
      (["sh-1792697324079", "origem-aparente-org"], "VI é o mais medial do sulco bulbopontino; o organizador agrupa VI–VIII no sulco (a ordem medial→lateral segue a numeração).")],
 17: [(["sh-1792696995730", "origem-aparente-org"], "IX, X e XI pelo sulco lateral posterior."),
      (["sh-1792588686999", "sh-1792572870686"], "Forame jugular."),
      (["sh-1792697327853", "lingua-org", "sh-1792244853869"], "Glossofaríngeo: orofaringe e gustação do terço posterior (no organizador)."),
      (["sh-1792697328203", "sh-1792697328407", "vago-uvula", "sh-1792244855343"], "Vago: território visceral, bainha carótica, úvula na lesão."),
      (["sh-1792697328803", "acessorio-trapezio", "sh-1792697328606"], "Acessório: ECM e trapézio."),
      (["sh-1792696995730", "sh-1792343754853", "sh-1792697329429", "hipoglosso-lesao", "sh-1792244861794", "sh-1792697329074"], "Hipoglosso: sulco lateral anterior, canal próprio, língua.")],
 18: [(["sh-1793889229450", "sh-1792696996582"], "Cerebelo atrás do tronco, parede posterior do IV ventrículo."),
      (["sh-1792697439601", "sh-1792572870692"], "Tenda de dura-máter."),
      (["sh-1792697439955", "sh-1792572870690"], "Vérmis e hemisférios."),
      (["sh-1792697440153", "sh-1792697440304"], "Folhas, sulcos, fissuras e lóbulos."),
      (["sh-1792588687020", "sh-1792697440505", "sh-1792697440914", "sh-1792697440703"], "Flóculo junto ao PCM; tonsila junto ao bulbo."),
      (["sh-1792697441128", "bulbo-respiracao"], "Herniação tonsilar comprime o bulbo e a respiração.")],
 19: [(["sh-1792697439755", "sh-1792572870693", "sh-1792697441328"], "Córtex por fora, branca e núcleos por dentro."),
      (["sh-1792697441528", "sh-1792572870697", "sh-1792572870695", "sh-1792572870696", "sh-1792572870694"], "Quatro núcleos centrais, o denteado maior e lateral."),
      (["sh-1792588687019", "id-camada-purkinje"], "Três camadas do córtex cerebelar."),
      (["purkinje-alcool", "purkinje-saida", "sh-1792697442230"], "Purkinje é a saída do córtex e sofre com o álcool → ataxia."),
      (["sh-1792697443254", "hemisferios-planejamento", "sh-1792697443853", "sh-1792697444056", "sh-1792697444204"], "Arqui/paleo/neocerebelo e suas funções."),
      (["fissuras-lobos", "sh-1792697443655", "sh-1792697443456"], "Fissuras prima e posterolateral delimitam os lobos."),
      (["funcoes-cerebelo", "sh-1792697443853", "sh-1792697444056"], "Coordenação, equilíbrio, tônus e aprendizado motor.")],
}

NOTA = {
 0: "Bate com a introdução que o professor repete em toda aula: continente ósseo, encéfalo ≠ cérebro e ordem do tronco. Sem exemplo no lugar do princípio.",
 1: "Limites e crescimento desigual na ordem da fala (forame magno → 4º mês → L2 → punção). A punção entra como consequência, não como carro-chefe.",
 2: "Forma, intumescências e cone seguem T1 min 24–40; identificações Kenhub apoiam as relações de texto.",
 3: "H central, composição e corno = coluna; corno lateral só T1–L2 com papel simpático, como na monitoria.",
 4: "Sulcos → funículos → fascículos, na ordem do quadro do professor; organizador dos funículos agora com índice único.",
 5: "Nervo espinal construído do neurônio pseudounipolar ao arco reflexo e ao nervo misto, como na fala.",
 6: "Contagem e regra de emergência (C1 acima, C8, T1 abaixo) e laminectomia como comentário do professor.",
 7: "Cauda equina e convenção vértebra-segmento (+2, T11–T12, L1, L2) conferidas linha a linha na transcrição.",
 8: "Bloco da monitoria: espaços, saco dural, anestesias, artérias espinais, plexos e gânglios; nada de síndromes vasculares (aula 04).",
 9: "Repetição nas peças: as estruturas mostradas já têm card nos blocos 2–8; nenhum card novo nasce desta revisão.",
 10: "Posição e limites do tronco (forame magno aos pedúnculos, à frente do cerebelo) e do bulbo até o sulco bulbopontino; dez dos doze nervos cranianos saem do tronco, só I e II não.",
 11: "Três vistas do bulbo: pirâmides/decussação, olivas e sulcos, fascículos e tubérculos, PCI.",
 12: "Ponte e IV ventrículo com sulco basilar, PCM, comunicações, aberturas, plexo corioide e assoalho com seus relevos.",
 13: "Mesencéfalo e pedúnculos: fossa interpeduncular, teto/tegmento/base, substância negra, colículos e troclear.",
 14: "O que distingue os nervos cranianos (tipos, troclear posterior, I e II fora do tronco) antes de nervo a nervo.",
 15: "I, II, III, IV, VI com saída, forame, função e uma associação clínica clássica por nervo (≤ 7% de clínica).",
 16: "V, VII e VIII com saídas do crânio, funções e a sequência do sulco bulbopontino.",
 17: "Nervos bulbares: sulco de saída, forame, função; uma associação clínica por nervo (úvula, trapézio, língua).",
 18: "Cerebelo externo e tonsila; herniação explica a respiração no bulbo, na ordem da fala do T4.",
 19: "Estrutura interna, camadas, Purkinje, divisões filogenéticas e funções, encerrando a aula.",
}

blocos = C["blocos"]
fid = []
for i, b in enumerate(blocos):
    lam = b["laminas"]
    do_bloco = sorted(k for k, u in UNID.items() if lam[0] <= u <= lam[1])
    rels = []
    for j, ap in enumerate(b.get("aprender") or []):
        if b.get("papel") == "repeticao":
            break
        cards, jul = REL[i][j]
        falta = [c for c in cards if c not in KEYS]
        assert not falta, (i, j, falta)
        rels.append({"aprender": ap, "cards": cards, "estado": "recuperavel", "julgamento": jul})
    conf = sorted(set(do_bloco) | {c for r in rels for c in r["cards"]})
    fid.append({"laminas": lam, "bate": True, "nota": NOTA[i], "cards_conferidos": conf, "relacoes": rels})
todos = {c for f in fid for c in f["cards_conferidos"]}
assert todos == set(KEYS), sorted(set(KEYS) - todos)
C["fidelidade"] = {"blocos": fid, "conclusao": (
    "Deck relido na ordem das 62 unidades do percurso (aula sem lâminas): cada bloco tem as relações que o professor ensina "
    "recuperáveis em cards do plano, nenhum exemplo clínico virou carro-chefe (uma associação por nervo, depois do princípio), "
    "e os conteúdos que a aula só cita (síndromes vasculares do tronco, núcleos dos nervos cranianos, vias) ficam para as aulas 04 e o deck-prova. "
    "Revisão de 09/11 retirou seis notas redundantes e corrigiu vazamentos apontados pelos revisores independentes.")}
(R / "compreensao-aula.json").write_text(json.dumps(C, ensure_ascii=False, indent=1))

# ---------- revisão com raciocínio ----------
EXP = {
 0: ("O sistema nervoso divide-se pelo continente ósseo: o que está no crânio e no canal vertebral é SNC; o resto (nervos, gânglios, terminações) é SNP. "
     "O encéfalo é o conjunto dentro do crânio — cérebro, cerebelo e tronco — e cérebro é só telencéfalo mais diencéfalo. O tronco vai de cima para baixo: mesencéfalo, ponte, bulbo. "
     "Os cards cobram o conjunto inteiro de cada divisão, sem a lista solta.", ["sh-1792588686960", "sh-1793889229447", "sh-1792588686968", "sh-1792697125350", "sh-1792588686971"]),
 1: ("A medula começa no forame magno, onde o atlas se articula com o occipital; acima está o bulbo. Até o 4º mês coluna e medula crescem juntas, depois a coluna cresce mais, "
     "por isso a medula adulta termina em L1/L2 e os segmentos não coincidem com as vértebras. A consequência que o professor tira: a punção abaixo de L2 não encontra medula. "
     "Os cards ligam limite, mecanismo e consequência.", ["sh-1792697126920", "sh-1792697127429", "sh-1792697127282", "sh-1792697127781"]),
 2: ("A medula é cilíndrica e achatada no sentido anteroposterior; incha onde entram e saem as raízes grossas dos membros: intumescência cervical (plexo braquial) e lombossacral (plexo lombossacral). "
     "A torácica não incha porque seus nervos são intercostais, sem plexo. Embaixo afila no cone medular, continuado pelo filamento terminal de pia-máter que ancora a medula.",
     ["sh-1792697128479", "sh-1793889229455", "sh-1793889229456", "cone-filamento", "sh-1792697128629"]),
 3: ("No corte a cinzenta forma um H central de corpos celulares e a branca fica na periferia, com axônios mielinizados. O que no corte se chama corno, ao longo da medula é coluna. "
     "O corno lateral aparece só de T1 a L2 e guarda neurônios simpáticos; com intumescências e corno lateral se reconhece o nível do corte.",
     ["sh-1792329455442", "sh-1792329455695", "sh-1793889229451", "sh-1792697129730", "sh-1792328914296", "sh-1792697130730"]),
 4: ("A superfície tem a fissura mediana anterior (profunda, por isso fissura), o sulco mediano posterior e os sulcos laterais anterior e posterior. Esses sulcos limitam os funículos: "
     "anterior, lateral e posterior. Na cervical o sulco intermédio posterior divide o funículo posterior em fascículo grácil, medial, e cuneiforme, lateral.",
     ["sh-1792697131506", "sh-1792697131903", "sh-1792697132656", "sh-1792697132505", "sh-1792697133330"]),
 5: ("O neurônio sensitivo é pseudounipolar com corpo no gânglio espinal, fora do SNC, na raiz posterior; o ramo central entra pelo sulco lateral posterior. "
     "A eferência sai do corno anterior pelo sulco lateral anterior. As raízes se unem no forame intervertebral num nervo misto. O arco reflexo responde pela medula antes da dor ser percebida.",
     ["sh-1792697134942", "sh-1792265021996", "sh-1792697133929", "sh-1792697133727", "sh-1792697135505", "sh-1792697135096", "sh-1792697136054"]),
 6: ("São 31 pares: 8 cervicais, 12 torácicos, 5 lombares, 5 sacrais, 1 coccígeo. Há 8 cervicais para 7 vértebras porque C1 sai entre o atlas e o occipital; C1–C7 saem acima da vértebra, "
     "C8 abaixo de C7 e, de T1 em diante, cada nervo sai abaixo da sua vértebra. A laminectomia retira as lâminas para chegar à medula por trás.",
     ["sh-1792588686955", "sh-1792697136205", "sh-1792328909716", "sh-1792697136408", "sh-1792697136604", "sh-1792697126655"]),
 7: ("Como a medula é curta, as raízes descem oblíquas até seus forames e, abaixo de L2, formam a cauda equina, móvel no líquor: a agulha da punção (L3–L5) não lesa medula. "
     "A convenção vértebra-segmento é +2 de C3 a T10; T11–T12 cobrem os segmentos lombares, L1 os sacrais e L2 o coccígeo — por isso uma fratura lesa um segmento de número diferente.",
     ["sh-1792697137127", "sh-1792697127626", "puncao-l3-l5", "sh-1792697136754", "sh-1792697136972"]),
 8: ("Entre osso e dura fica o espaço epidural, com gordura; entre aracnoide e pia, o subaracnóideo, com líquor, que vai até S2. A raquianestesia põe o fármaco no subaracnóideo, "
     "a peridural para antes da dura. A medula é irrigada pela espinal anterior (dois terços anteriores) e pelas posteriores, ramos das vertebrais reforçados pelas radiculares. "
     "Os ramos anteriores formam plexos; gânglio sensitivo e gânglio autônomo são ambos corpos fora do SNC.",
     ["espaco-epidural", "espaco-subaracnoideo", "saco-dural-s2", "raqui-x-epidural", "arterias-espinais", "espinal-anterior-territorio", "sh-1792588686967"]),
 10: ("O tronco vai do forame magno aos pedúnculos cerebrais, à frente do cerebelo, e dele saem dez dos doze nervos cranianos (só o olfatório e o óptico não). "
      "O bulbo vai do forame magno ao sulco bulbopontino; no tronco os corpos formam núcleos e as fibras, fascículos. O professor usa esse mapa para orientar as três vistas do bulbo que vêm a seguir.",
      ["sh-1792696993158", "sh-1792697321676", "sh-1792696993857"]),
 11: ("Na vista anterior do bulbo, as pirâmides ladeiam a fissura e são feitas pelo trato corticoespinal, que cruza na decussação caudal — por isso o déficit acima dela é contralateral. "
      "Lateralmente fica a oliva, entre os sulcos laterais; do anterior sai o XII, do posterior IX, X e XI. Atrás, os fascículos grácil e cuneiforme terminam nos tubérculos e se afastam em V pela abertura do IV ventrículo.",
      ["sh-1792696994405", "sh-1792244862578", "sh-1792696995582", "sh-1792696995730", "sh-1792696996284", "sh-1792696996431"]),
 12: ("A ponte tem o sulco basilar, onde corre a basilar formada pelas vertebrais, e estrias transversas que convergem no pedúnculo cerebelar médio. "
      "Atrás fica o IV ventrículo, entre o aqueduto e o canal central; o líquor sai pelas aberturas laterais (Luschka) e mediana (Magendie) para o subaracnóideo. "
      "O plexo corioide, de epêndima e pia, produz líquor; o assoalho tem os relevos dos núcleos: colículo facial, trígonos do hipoglosso e do vago.",
      ["sh-1792696998756", "sh-1792696998973", "sh-1792696997355", "abertura-lateral-luschka", "sh-1792696998455", "coliculo-facial-origem"]),
 13: ("O mesencéfalo tem os pedúnculos cerebrais com a fossa interpeduncular entre eles, de onde sai o oculomotor. O aqueduto separa o teto, com os colículos (superior visual, inferior auditivo), "
      "do pedúnculo, que a substância negra divide em tegmento e base. Os pedúnculos cerebelares — superior, médio e inferior — ligam o cerebelo a mesencéfalo, ponte e bulbo e não se confundem com o cerebral.",
      ["sh-1792588686973", "sh-1792588686981", "sh-1792697000580", "sh-1792697001530", "sh-1792697000282", "sh-1792696999879"]),
 14: ("Os cranianos não seguem o padrão raiz dorsal/ventral dos espinais: há sensitivos, motores e mistos. O troclear é o único que sai pela face posterior; I e II não saem do tronco. "
      "Os doze nomes, em ordem, e a origem aparente por segmento (mesencéfalo, ponte, sulco bulbopontino, bulbo) organizam o resto da aula, nervo a nervo.",
      ["sh-1792697321526", "sh-1792341123161", "sh-1792697321676", "nc-nomes-1-6", "nc-nomes-7-12", "origem-aparente-org"]),
 15: ("O olfatório atravessa a lâmina crivosa (fratura → anosmia); o óptico passa pelo canal óptico até o quiasma. Os três motores do olho entram pela fissura orbital superior: "
      "oculomotor (maioria dos músculos e pupila; lesão: olho para baixo e para fora com ptose), troclear (oblíquo superior; descer escadas) e abducente (reto lateral; olho desviado medialmente).",
      ["olfatorio-fratura", "sh-1792697322628", "sh-1792341128809", "oculomotor-lesao", "troclear-obliquo", "abducente-lesao", "olho-musculos-org"]),
 16: ("O trigêmeo sai da ponte junto ao pedúnculo cerebelar médio, com gânglio de neurônios pseudounipolares; V1 sai pela fissura orbital superior, V2 pelo redondo, V3 pelo oval, e só V3 é misto (mastigação). "
      "O facial faz mímica e gustação dos 2/3 anteriores, entra no meato acústico interno e sai pelo estilomastóideo; o VIII entra com ele e não sai do crânio.",
      ["sh-1792697324829", "trigeminal-pseudounipolar", "sh-1792697325178", "sh-1792697326126", "sh-1792697326995"]),
 17: ("IX, X e XI saem do sulco lateral posterior e do crânio pelo forame jugular; o XII sai do sulco lateral anterior e pelo canal do hipoglosso. "
      "O glossofaríngeo cuida da orofaringe e da gustação do terço posterior, o vago das vísceras (úvula desvia para o lado são), o acessório do ECM e do trapézio, o hipoglosso da língua (desvia para o lado lesado).",
      ["sh-1792696995730", "sh-1792588686999", "sh-1792697327853", "vago-uvula", "acessorio-trapezio", "hipoglosso-lesao", "lingua-org"]),
 18: ("O cerebelo fica atrás do tronco, na fossa posterior, sob a tenda de dura-máter, e forma a parede posterior do IV ventrículo. Tem vérmis e hemisférios, folhas e fissuras que formam lóbulos, "
      "flóculo junto ao pedúnculo médio e tonsila junto ao bulbo — se a tonsila hernia pelo forame magno comprime o bulbo e a respiração.",
      ["sh-1793889229450", "sh-1792697439601", "sh-1792697439955", "sh-1792697440304", "sh-1792697440914", "sh-1792697441128", "bulbo-respiracao"]),
 19: ("Por dentro, córtex cinzento, substância branca e quatro núcleos centrais (denteado o maior). O córtex tem camadas molecular, de Purkinje e granulosa; a Purkinje é a única saída e sofre com o álcool, dando ataxia. "
      "Filogeneticamente: arquicerebelo (equilíbrio), paleocerebelo (tônus e postura) e neocerebelo (movimento fino e planejamento), separados pelas fissuras posterolateral e prima.",
      ["sh-1792697439755", "sh-1792697441528", "sh-1792588687019", "purkinje-alcool", "sh-1792697443254", "fissuras-lobos", "funcoes-cerebelo"]),
}
PT = [
 ("Encéfalo e cérebro são a mesma coisa?", "Não: encéfalo = cérebro + cerebelo + tronco; cérebro = telencéfalo + diencéfalo.", ["sh-1792588686968", "sh-1792697125350"]),
 ("O que define SNC e SNP?", "Estar dentro do crânio/canal vertebral; fora: nervos, gânglios, terminações.", ["sh-1792588686960", "sh-1793889229447"]),
 ("Por que a medula adulta termina em L2?", "A coluna cresce mais que a medula depois do 4º mês.", ["sh-1792697127429", "sh-1792697127282"]),
 ("Onde começa a medula?", "No forame magno, abaixo do bulbo.", ["sh-1792697126920"]),
 ("Por que há intumescências?", "Raízes grossas para os membros (plexos braquial e lombossacral).", ["sh-1792697128479", "sh-1793889229455"]),
 ("O que ancora a medula embaixo?", "O filamento terminal, de pia-máter.", ["cone-filamento"]),
 ("Como reconhecer um corte torácico?", "Corno lateral presente, corno anterior pequeno.", ["sh-1792697137532", "sh-1792328914296"]),
 ("Onde ficam os neurônios simpáticos da medula?", "No corno lateral, T1–L2.", ["sh-1792697130730", "sh-1792328914296"]),
 ("Que sulcos limitam o funículo lateral?", "Os sulcos lateral anterior e lateral posterior.", ["sh-1792697132656"]),
 ("Onde aparece o fascículo cuneiforme?", "Só acima de T6, lateral ao grácil.", ["sh-1792697133330"]),
 ("Por onde entra a raiz sensitiva?", "Sulco lateral posterior.", ["sh-1792697133929"]),
 ("Por que a mão sai do fogo antes da dor?", "O arco reflexo fecha na medula.", ["sh-1792697135096"]),
 ("Quantos nervos cervicais e por quê?", "8, porque C1 sai entre atlas e occipital.", ["sh-1792697136205", "sh-1792588686955"]),
 ("Abaixo de qual vértebra sai T5?", "Abaixo de T5 (de T1 em diante, abaixo).", ["sh-1792697136604"]),
 ("Fratura de T5 lesa qual segmento?", "T7 (+2).", ["sh-1792697136754"]),
 ("Por que a punção não lesa a cauda equina?", "As raízes são móveis no líquor abaixo de L2.", ["sh-1792697127781", "puncao-l3-l5"]),
 ("Onde vai o anestésico na raqui?", "Espaço subaracnóideo.", ["raqui-x-epidural", "espaco-subaracnoideo"]),
 ("Que território a espinal anterior irriga?", "Os dois terços anteriores da medula.", ["espinal-anterior-territorio"]),
 ("Quantos nervos cranianos saem do tronco?", "Dez (I e II não).", ["sh-1792697321676"]),
 ("Quais os limites do bulbo?", "Forame magno e sulco bulbopontino.", ["sh-1792696993857"]),
 ("Por que a lesão acima da decussação dá déficit contralateral?", "O corticoespinal cruza nas pirâmides do bulbo caudal.", ["sh-1792244862578", "sh-1792329760618"]),
 ("O que fica entre os sulcos laterais do bulbo?", "A oliva, continuação do funículo lateral.", ["sh-1792696995582"]),
 ("Por onde o líquor sai do IV ventrículo?", "Aberturas laterais (Luschka) e mediana (Magendie).", ["abertura-lateral-luschka", "abertura-mediana-magendie"]),
 ("O que forma o colículo facial?", "Fibras do facial contornando o núcleo do abducente.", ["coliculo-facial-origem"]),
 ("O que separa teto e tegmento?", "O aqueduto cerebral.", ["sh-1792588686981"]),
 ("Qual pedúnculo cerebelar liga a ponte?", "O médio.", ["sh-1792697000282", "sh-1792696998973"]),
 ("Qual nervo sai pela face posterior do tronco?", "Troclear.", ["sh-1792341123161"]),
 ("Os nervos cranianos são todos mistos?", "Não: óptico sensitivo, hipoglosso motor, trigêmeo misto.", ["sh-1792697321526"]),
 ("Quais nervos passam pela fissura orbital superior?", "III, IV, V1 e VI.", ["sh-1792341128809", "olho-musculos-org"]),
 ("Como fica o olho na lesão do III?", "Para baixo e para fora, com ptose.", ["oculomotor-lesao"]),
 ("Por onde saem V2 e V3?", "Forame redondo e forame oval.", ["sh-1792697325178"]),
 ("Que nervo craniano não sai do crânio?", "O vestibulococlear.", ["sh-1792697326995", "sh-1792697327554"]),
 ("Para onde desvia a língua na lesão do XII?", "Para o lado lesado.", ["hipoglosso-lesao"]),
 ("Por onde saem IX, X e XI?", "Forame jugular.", ["sh-1792588686999"]),
 ("Por que a herniação tonsilar mata?", "Comprime o bulbo e os centros respiratórios.", ["sh-1792697441128", "bulbo-respiracao"]),
 ("Qual o maior núcleo do cerebelo?", "Denteado.", ["sh-1792697441528"]),
 ("Por que o álcool dá ataxia de marcha?", "Lesa as células de Purkinje do vérmis anterior.", ["purkinje-alcool"]),
 ("O que o arquicerebelo controla?", "Equilíbrio (lobo floculonodular).", ["sh-1792697443254", "sh-1792697443853"]),
 ("Qual fissura separa o lobo floculonodular?", "A posterolateral.", ["fissuras-lobos", "sh-1792697443655"]),
 ("Que gânglio é relé da via eferente visceral?", "O gânglio autônomo.", ["sh-1792588686967"]),
]
for _, _, ks in PT:
    assert all(k in KEYS for k in ks), ks
for i, (txt, ks) in EXP.items():
    assert len(txt) >= 300, (i, len(txt)); assert all(k in KEYS for k in ks), (i, [k for k in ks if k not in KEYS])
nomes = [p.get("passo", p.get("nome")) for p in M["passos"]]
ordem = [i for i, b in enumerate(blocos) if b.get("papel") != "repeticao"]
M["revisao"] = {
 "momento": "E6/E7 em 09/11, revisão do plano materializado (texto, Extra e figura de cada card) antes de instalar; confirmação no Anki vivo na janela final de escrita.",
 "passos": [{"passo": nomes[n], "explicacao_com_os_cards": EXP[i][0], "cards_usados": EXP[i][1]} for n, i in enumerate(ordem)],
 "perguntas_teste": [{"pergunta": q, "resposta": a, "cards": ks} for q, a, ks in PT],
 "releitura_da_transcricao": (
  "Relidas as quatro transcrições (T1 medula, T2 tronco, T3 nervos cranianos, T4 cerebelo) contra o deck. Conferido: convenção vértebra-segmento "
  "(a fala diz C3–T10 +2; o card antigo dizia C2, corrigido para C3), L2 → coccígeo (T1 min 92), troclear abaixo dos colículos inferiores, herniação tonsilar e respiração na fala do T4. "
  "Acrescentado: artéria basilar no sulco basilar (nota da reserva) e gânglio autônomo × sensitivo (organizador da AN01), que faltavam. "
  "Retirado: seis notas que repetiam organizadores.")}
(R / "mapa-de-profundidade.json").write_text(json.dumps(M, ensure_ascii=False, indent=1))
print("fidelidade", len(fid), "blocos;", sum(len(f["relacoes"]) for f in fid), "relações;", len(todos), "cards conferidos;", len(PT), "perguntas-teste")
