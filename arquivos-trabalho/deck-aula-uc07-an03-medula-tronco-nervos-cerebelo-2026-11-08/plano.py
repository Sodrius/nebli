"""Planejamento E3 da aula 03 (UC07 Anatomia): itens do mapa → chaves de card, na ordem do percurso (unidades 1–62).
ID = identificação visual (Kenhub primeiro); demais chaves = relação/fato/organizador. Fonte concreta é decidida na E4.
Gera mapa-de-profundidade.json, inventario (SLIDES), motivacoes.json e escopo.json por gerar_e3.py."""

T1, T2, T3, T4, MON, MAC = "T1 Jacomo", "T2 tronco", "T3 nervos cranianos", "T4 cerebelo", "Monitoria 2", "Machado"

# (unidade, id_item, tipo, o_que (capacidade/relação), fonte, termos, [chaves])
ITENS = [
 # ---------- MEDULA ----------
 (1, "u01-snc-snp", "organizar", "Dizer o que é SNC (dentro do crânio e do canal vertebral) e SNP (nervos, gânglios, terminações) pelo critério de continente ósseo", f"{T1} min 01-05; apostila Aula2 cap1", ["canal vertebral"], ["snc-criterio", "snp-componentes"]),
 (1, "u01-encefalo", "distinguir", "Distinguir encéfalo (cérebro+cerebelo+tronco) de cérebro (telencéfalo+diencéfalo)", f"{T1} min 06-08", ["encéfalo", "cérebro"], ["encefalo-partes", "cerebro-partes"]),
 (1, "u01-tronco", "decorar", "Ordenar mesencéfalo, ponte e bulbo de superior para inferior", f"{T1} min 07-08", ["mesencéfalo"], ["tronco-partes"]),
 (2, "u02-limite-sup", "decorar", "Situar o limite superior da medula no forame magno, onde o atlas se articula com o occipital", f"{T1} min 12-15; Machado cap4 §1", ["forame magno"], ["limite-superior", "id-forame-magno"]),
 (3, "u03-crescimento", "explicar", "Explicar por que a medula adulta termina em L2: até o 4º mês coluna e medula do mesmo tamanho, depois a coluna cresce mais", f"{T1} min 15-23; Machado cap4 §4", ["quarto mês"], ["crescimento-desigual", "limite-inferior-l2"]),
 (4, "u04-puncao", "e-se", "Prever onde a agulha da punção pode entrar sem lesar a medula (abaixo de L2)", f"{T1} min 23 e 87", ["L2"], ["puncao-abaixo-l2"]),
 (5, "u05-forma", "decorar", "Descrever a medula como cilíndrica achatada anteroposteriormente", f"{T1} min 24-26", ["achatada"], ["forma-achatada"]),
 (6, "u06-intumescencias", "explicar", "Ligar intumescência cervical ao plexo braquial e lombossacral ao plexo lombossacral, pela inervação dos membros", f"{T1} min 26-33; Machado cap4 §2", ["intumescência"], ["intumescencias-plexos", "sh-intumescencia-cervical", "sh-intumescencia-lombossacral"]),
 (6, "u06-toracica", "e-se", "Prever por que a região torácica não tem intumescência nem plexo", f"{T1} min 32-33", ["torácica"], ["intumescencias-plexos"]),
 (7, "u07-cone", "decorar", "Reconhecer o cone medular e o filamento terminal que o continua", f"{T1} min 33; Machado cap4 §1; {MON} p4", ["cone medular"], ["id-cone-medular", "id-filamento-terminal", "cone-filamento"]),
 (8, "u08-h", "distinguir", "Distinguir substância cinzenta central em H (corpos, axônios amielínicos) de branca periférica (axônios mielínicos)", f"{T1} min 34-39", ["H medular"], ["sh-cinzenta-centro", "sh-branca-periferia", "mielina-cor"]),
 (9, "u09-cornos", "distinguir", "Distinguir corno (no corte) de coluna (na extensão)", f"{T1} min 39-40; Machado cap4 §2", ["coluna"], ["corno-coluna", "sh-cornos-organizador", "sh-id-corno-anterior", "sh-id-corno-posterior"]),
 (10, "u10-corno-lateral", "decorar", "Situar o corno lateral só na medula torácica e lombar alta (T1–L2) e ligá-lo ao SNA", f"{T1} min 40-41; apostila p17; {MON} p3", ["corno lateral"], ["corno-lateral-nivel", "id-corno-lateral"]),
 (11, "u11-fissura", "distinguir", "Distinguir a fissura mediana anterior (mais profunda) do sulco mediano posterior para orientar o corte", f"{T1} min 42-45, 99", ["fissura mediana anterior"], ["fissura-anterior-orienta", "id-fissura-mediana-anterior", "id-sulco-mediano-posterior"]),
 (11, "u11-sulcos-lat", "decorar", "Reconhecer os sulcos laterais anterior e posterior em toda a medula", f"{T1} min 44-45", ["sulco lateral"], ["id-sulco-lateral-anterior", "id-sulco-lateral-posterior"]),
 (12, "u12-intermedio", "decorar", "Situar o sulco intermédio posterior só na medula cervical", f"{T1} min 45-47", ["intermédio"], ["intermedio-cervical", "id-sulco-intermedio-posterior"]),
 (13, "u13-funiculos", "organizar", "Delimitar funículos anterior, lateral e posterior pelos sulcos", f"{T1} min 47-50; Machado cap4 §2", ["funículo"], ["funiculos-limites", "id-funiculo-anterior", "id-funiculo-lateral", "id-funiculo-posterior"]),
 (14, "u14-fasciculos", "distinguir", "Distinguir fascículo grácil (medial) de cuneiforme (lateral), só na cervical, separados pelo sulco intermédio posterior", f"{T1} min 50-55", ["grácil"], ["fasciculos-cervical", "id-fasciculo-gracil", "id-fasciculo-cuneiforme"]),
 (15, "u15-pseudo", "decorar", "Reconhecer o neurônio sensitivo como pseudounipolar (axônio periférico, corpo, axônio central)", f"{T1} min 56-58, 62", ["pseudounipolar"], ["pseudounipolar-sensitivo"]),
 (16, "u16-forame-iv", "distinguir", "Distinguir forame intervertebral (saída do nervo) de forame vertebral (contém a medula)", f"{T1} min 60-61; apostila p16", ["forame intervertebral"], ["forame-intervertebral", "id-forame-intervertebral"]),
 (16, "u16-aferencia", "explicar", "Percorrer a via aferente: receptor → gânglio espinal (fora do SNC) → raiz posterior → sulco lateral posterior → corno posterior", f"{T1} min 58-64", ["gânglio espinal"], ["via-aferente", "sh-ganglio-espinal", "sh-id-ganglio-espinal", "sh-id-raiz-posterior"]),
 (17, "u17-eferencia", "explicar", "Percorrer a via eferente: corno anterior → sulco lateral anterior → raiz anterior → músculo", f"{T1} min 64-66", ["corno anterior"], ["via-eferente", "sh-id-raiz-anterior"]),
 (17, "u17-reflexo", "e-se", "Explicar o arco reflexo simples da queimadura: resposta motora na medula antes da consciência", f"{T1} min 65-66", ["arco reflexo"], ["reflexo-antes-consciencia", "sh-interneuronios"]),
 (18, "u18-nervo-misto", "explicar", "Explicar o nervo espinal como misto pela união da raiz posterior sensitiva e anterior motora (filamentos radiculares nos sulcos laterais)", f"{T1} min 66-69; apostila p18", ["filamentos radiculares"], ["sh-raizes-organizador", "id-filamentos-radiculares", "nervo-espinal-misto"]),
 (19, "u19-31pares", "organizar", "Contar os 31 pares por região: 8 C, 12 T, 5 L, 5 S, 1 Co", f"{T1} min 69-72", ["31"], ["pares-espinais"]),
 (20, "u20-emergencia", "explicar", "Explicar 8 nervos cervicais com 7 vértebras: C1 acima do atlas, C1–C7 acima, C8 abaixo de C7, os demais abaixo da vértebra de mesmo número", f"{T1} min 72-81", ["C8"], ["c1-acima-atlas", "c8-abaixo-c7", "toracicos-abaixo"]),
 (20, "u20-laminectomia", "decorar", "Saber o que é laminectomia: retirada da lâmina vertebral para acessar a medula por trás", f"{T1} min 74-76, 94", ["laminectomia"], ["laminectomia"]),
 (21, "u21-cauda", "explicar", "Explicar a cauda equina: raízes alongadas e oblíquas abaixo do fim da medula porque o forame desceu com a coluna", f"{T1} min 81-88; Machado cap4 §4", ["cauda equina"], ["cauda-equina-origem", "id-cauda-equina"]),
 (22, "u22-puncao-segura", "e-se", "Prever por que a punção abaixo de L2 não lesa as raízes: são móveis", f"{T1} min 87-88; apostila p18", ["móveis"], ["cauda-equina-movel"]),
 (23, "u23-vertebromedular", "e-se", "Dado um nível vertebral, dizer o segmento medular (C3–T10 +2; T11–T12 lombares; L1 sacrais; L2 coccígeo)", f"{T1} min 88-93; Machado cap4 §4", ["+2"], ["regra-mais-dois", "t11-t12-lombares", "l1-sacrais", "fratura-segmento"]),
 (24, "u24-espacos", "distinguir", "Distinguir espaço epidural (gordura e plexo venoso) de subaracnóideo (líquor) na medula", f"{MON} p4; Machado cap4 §6", ["epidural"], ["espacos-meningeos", "id-espaco-epidural", "id-espaco-subaracnoideo"]),
 (24, "u24-saco-dural", "e-se", "Explicar por que a punção entre L2 e S2 colhe líquor sem medula: saco dural vai até S2", f"Machado cap4 §5.1, §7.1", ["S2"], ["saco-dural-s2"]),
 (24, "u24-anestesias", "distinguir", "Distinguir raquianestesia (espaço subaracnóideo) de anestesia epidural (espaço epidural)", f"Machado cap4 §7.2; {T1} min 23", ["raquianestesia"], ["raqui-x-epidural"]),
 (25, "u25-arterias", "decorar", "Reconhecer artéria espinal anterior e espinais posteriores, reforçadas por radiculares", f"{MON} p5", ["espinal anterior"], ["arterias-espinais", "id-arteria-espinal-anterior", "id-arteria-espinal-posterior"]),
 (25, "u25-veias", "e-se", "Explicar a disseminação de metástase pelo plexo venoso vertebral interno sem válvulas", f"{MON} p5; Machado cap4 nota 2", ["plexo venoso"], ["plexo-venoso-vertebral"]),
 (26, "u26-plexo", "organizar", "Definir plexo e situar cervical, braquial e lombossacral; gânglio sensitivo × autonômico; lesão medular alta × baixa", f"{MON} p3, p5-6", ["plexo"], ["plexo-definicao", "sh-plexos-destino", "lesao-alta-baixa"]),
 # ---------- TRONCO ----------
 (28, "u28-tronco", "decorar", "Situar o tronco do forame magno aos pedúnculos cerebrais, à frente do cerebelo", f"{T2} min 00-03", ["pedúnculos cerebrais"], ["tronco-limites", "sh-tronco-ordem", "sh-id-tronco"]),
 (29, "u29-nc", "decorar", "Saber que 10 dos 12 nervos cranianos saem do tronco", f"{T2} min 04; {T3} min 02", ["10"], ["tronco-dez-nervos"]),
 (30, "u30-bulbo", "decorar", "Delimitar o bulbo (medula oblonga): forame magno ao sulco bulbopontino", f"{T2} min 04-06", ["sulco bulbopontino"], ["bulbo-limites", "id-sulco-bulbopontino", "sh-id-bulbo"]),
 (31, "u31-piramides", "explicar", "Ligar as pirâmides ao trato corticoespinal e sua decussação ao déficit motor contralateral", f"{T2} min 06-09; Machado cap5 §2", ["decussação"], ["sh-id-piramide", "piramide-corticoespinal", "sh-decussacao", "id-decussacao-piramides", "decussacao-contralateral"]),
 (32, "u32-oliva", "decorar", "Reconhecer a oliva entre os sulcos laterais anterior e posterior (núcleo olivar inferior)", f"{T2} min 09-11", ["oliva"], ["id-oliva", "oliva-nucleo"]),
 (33, "u33-posterior", "explicar", "Explicar a face posterior: fascículos e tubérculos grácil/cuneiforme afastam-se em V pelo IV ventrículo e continuam no pedúnculo cerebelar inferior", f"{T2} min 11-16; Machado cap5 §2", ["tubérculo"], ["id-tuberculo-gracil", "id-tuberculo-cuneiforme", "fasciculos-v-pci"]),
 (34, "u34-ponte", "decorar", "Ligar o sulco basilar à artéria basilar e as estrias transversas ao pedúnculo cerebelar médio", f"{T2} min 17-19; Machado cap5 §3", ["sulco basilar"], ["sulco-basilar-arteria", "id-sulco-basilar", "sh-id-ponte"]),
 (35, "u35-quarto", "explicar", "Situar o IV ventrículo entre tronco e cerebelo e suas comunicações: aqueduto acima, canal central abaixo, aberturas para o espaço subaracnóideo", f"{T2} min 19-21; Machado cap5 §4.1", ["aqueduto"], ["quarto-ventriculo-comunicacoes", "id-quarto-ventriculo", "aberturas-quarto"]),
 (35, "u35-plexo-corioide", "decorar", "Saber que o plexo corioide (epêndima + pia-máter) produz o líquor", f"{T2} min 21-22; Machado cap5 §4.3", ["plexo corioide"], ["plexo-corioide"]),
 (36, "u36-assoalho", "decorar", "Reconhecer no assoalho do IV ventrículo o colículo facial (facial contornando núcleo do abducente) e os trígonos do hipoglosso e do vago", f"{MON} p6; Machado cap5 §4.2", ["colículo facial"], ["id-coliculo-facial", "coliculo-facial-origem", "id-trigono-hipoglosso", "id-trigono-vago"]),
 (37, "u37-fossa", "decorar", "Reconhecer pedúnculos cerebrais e fossa interpeduncular, de onde sai o oculomotor", f"{T2} min 22-24; Machado cap5 §5.2", ["fossa interpeduncular"], ["id-pedunculo-cerebral", "id-fossa-interpeduncular", "sh-id-mesencefalo"]),
 (38, "u38-pedunculos", "organizar", "Relacionar cada pedúnculo cerebelar ao seu segmento: superior–mesencéfalo, médio–ponte, inferior–bulbo; e distingui-lo do pedúnculo cerebral", f"{T2} min 15-23", ["pedúnculo cerebelar"], ["pedunculos-cerebelares", "id-pedunculo-cerebelar-superior", "id-pedunculo-cerebelar-medio", "id-pedunculo-cerebelar-inferior", "cerebral-x-cerebelar"]),
 (39, "u39-corte", "explicar", "No corte do mesencéfalo, separar teto (atrás do aqueduto) e pedúnculo cerebral (à frente), este em tegmento e base pela substância negra", f"{T2} min 24-25; Machado cap5 §5; apostila p22", ["tegmento"], ["mesencefalo-corte", "sh-id-corte-mesencefalo", "substancia-negra"]),
 (40, "u40-coliculos", "distinguir", "Distinguir colículo superior (via óptica) de inferior (via auditiva) e situar a saída do troclear abaixo dos inferiores", f"{T2} min 25-26; apostila p22; Machado cap5 §5.1", ["colículo"], ["coliculos-vias", "id-coliculo-superior", "id-coliculo-inferior"]),
 # ---------- NERVOS CRANIANOS ----------
 (41, "u41-craniano-espinal", "distinguir", "Distinguir nervo craniano (sensitivo, motor ou misto, sem duas raízes) de espinal (sempre misto)", f"{T3} min 00-01; {MON} p7", ["misto"], ["craniano-x-espinal"]),
 (42, "u42-excecoes", "decorar", "Saber as exceções: troclear é o único que sai da face posterior; I e II não saem do tronco", f"{T3} min 01-02, 08-09", ["troclear"], ["troclear-posterior", "i-ii-fora-tronco", "sh-12-pares"]),
 (43, "u43-olfatorio", "decorar", "Olfatório: telencéfalo, lâmina crivosa do etmoide, olfação; fratura → anosmia", f"{T3} min 04-05; base do encéfalo p4", ["lâmina crivosa"], ["olfatorio", "id-nervo-olfatorio"]),
 (44, "u44-optico", "decorar", "Óptico: diencéfalo, canal óptico, visão, quiasma", f"{T3} min 05-06", ["canal óptico"], ["optico", "id-nervo-optico"]),
 (45, "u45-oculomotor", "decorar", "Oculomotor: sulco medial do pedúnculo, fissura orbital superior, músculos extrínsecos (exceto reto lateral e oblíquo superior)", f"{T3} min 06-08; Machado cap11 §3.3", ["oculomotor"], ["oculomotor", "id-nervo-oculomotor"]),
 (46, "u46-troclear", "decorar", "Troclear: face posterior do mesencéfalo, fissura orbital superior, oblíquo superior", f"{T3} min 08-09", ["troclear"], ["troclear", "id-nervo-troclear"]),
 (47, "u47-abducente", "decorar", "Abducente: sulco bulbopontino (o mais medial), fissura orbital superior, reto lateral; III-IV-VI movem o olho", f"{T3} min 09-10", ["abducente"], ["abducente", "id-nervo-abducente", "olho-tres-nervos"]),
 (48, "u48-trigemeo", "organizar", "Trigêmeo: sai da ponte junto ao pedúnculo cerebelar médio; ramos e saídas (V1 FOS, V2 forame redondo, V3 forame oval); só V3 motor da mastigação", f"{T3} min 10-13; Machado cap11 §3.4", ["forame oval"], ["trigemeo-origem", "id-nervo-trigemeo", "trigemeo-ramos-forames", "v3-mastigacao"]),
 (49, "u49-facial", "decorar", "Facial: sulco bulbopontino, forame estilomastóideo, mímica e gustação dos 2/3 anteriores", f"{T3} min 13-14; Machado cap11 §3.5", ["estilomastóideo"], ["facial", "id-nervo-facial"]),
 (50, "u50-vestibulococlear", "decorar", "Vestibulococlear: sulco bulbopontino lateral, audição e equilíbrio, único que não sai do crânio; ordem VI-VII-VIII", f"{T3} min 14-15; Machado cap5 §3", ["meato acústico interno"], ["vestibulococlear", "id-nervo-vestibulococlear", "bulbopontino-ordem"]),
 (51, "u51-glosso", "decorar", "Glossofaríngeo: sulco lateral posterior, forame jugular, orofaringe e gustação do terço posterior", f"{T3} min 15-17; Machado cap11 §3.7", ["glossofaríngeo"], ["glossofaringeo", "id-nervo-glossofaringeo"]),
 (52, "u52-vago", "decorar", "Vago: sulco lateral posterior, forame jugular, faringe, laringe e vísceras; na bainha carótica entre carótida comum e jugular interna", f"{T3} min 17-18; Machado cap11 §3.8", ["bainha carótica"], ["vago", "id-nervo-vago", "vago-bainha"]),
 (53, "u53-acessorio", "decorar", "Acessório: forame jugular; esternocleidomastóideo e trapézio", f"{T3} min 18-19; Machado cap11 §3.9", ["trapézio"], ["acessorio", "id-nervo-acessorio", "forame-jugular-trio"]),
 (54, "u54-hipoglosso", "decorar", "Hipoglosso: sulco lateral anterior (entre pirâmide e oliva), canal do hipoglosso, músculos da língua", f"{T3} min 19-20; Machado cap11 §3.10", ["canal do hipoglosso"], ["hipoglosso", "id-nervo-hipoglosso", "hipoglosso-lesao"]),
 # ---------- CEREBELO ----------
 (55, "u55-posicao", "decorar", "Situar o cerebelo atrás do tronco, na fossa cerebelar, como parede posterior do IV ventrículo, separado do cérebro pela tenda", f"{T4} min 00-02; Machado cap5 B1", ["tenda do cerebelo"], ["cerebelo-posicao", "id-tenda-cerebelo", "sh-id-cerebelo"]),
 (56, "u56-vermis", "organizar", "Reconhecer dois hemisférios e vérmis; folhas, sulcos e fissuras delimitando lóbulos", f"{T4} min 02-04", ["vérmis"], ["vermis-hemisferios", "id-vermis", "id-hemisferio-cerebelar", "folhas-fissuras"]),
 (57, "u57-floculo-tonsila", "decorar", "Situar o flóculo junto ao pedúnculo cerebelar médio e a tonsila sobre o bulbo", f"{T4} min 04; Machado cap5 B3", ["tonsila"], ["id-floculo", "id-tonsila-cerebelar", "tonsila-bulbo"]),
 (58, "u58-herniacao", "e-se", "Prever a herniação da tonsila no forame magno: compressão do bulbo e dos centros respiratórios", f"{T4} min 01-05; Machado cap5 B3", ["herniação"], ["herniacao-tonsila"]),
 (59, "u59-nucleos", "organizar", "Recuperar córtex cinzento e corpo medular branco, e os quatro núcleos centrais (denteado o maior)", f"{T4} min 05-06; Machado cap5 B2", ["denteado"], ["cerebelo-cortex-medula", "nucleos-cerebelares", "id-nucleo-denteado", "id-nucleo-fastigial", "id-nucleo-emboliforme", "id-nucleo-globoso"]),
 (60, "u60-camadas", "organizar", "Ordenar as camadas do córtex cerebelar (molecular, Purkinje, granular) e ligar Purkinje ao álcool e à ataxia", f"{T4} min 07-09", ["Purkinje"], ["camadas-cerebelo", "purkinje-alcool", "id-camada-purkinje"]),
 (61, "u61-filogenese", "organizar", "Relacionar arquicerebelo (nódulo/flóculo, equilíbrio), paleocerebelo (vérmis) e neocerebelo (hemisférios, movimentos finos)", f"{T4} min 10-11; {MON} p10", ["arquicerebelo"], ["divisao-filogenetica", "id-nodulo"]),
 (62, "u62-fissuras", "distinguir", "Distinguir fissura posterolateral (separa lobo flóculo-nodular) de fissura prima (lobos anterior e posterior); funções do cerebelo", f"{MON} p9-10; Machado cap5 B4", ["fissura prima"], ["fissuras-lobos", "id-fissura-prima", "funcoes-cerebelo"]),
]

# unidades que não recebem card próprio
REPETICAO = {27: "Demonstração das peças: as estruturas mostradas recebem seu card de identificação nos blocos 2–23."}

# alvos regionais que a AN01 destinou a esta aula (F-20261105-CODEX-07) e o que esta aula faz com eles
DESTINO_AN01 = {
 "Núcleos dos nervos cranianos (III, VI, XII e demais)": "fora: a aula 03 não ensina núcleos (transcrições T2/T3, apostila e monitorias só mencionam que o assoalho os contém); entra o marco de superfície (colículo facial, trígonos) — núcleos ficam para o deck-prova decidir com Davi.",
 "Colículos superior/inferior": "agora: id-coliculo-superior, id-coliculo-inferior, coliculos-vias",
 "Pedúnculos, tegmento, oliva inferior": "agora: id-pedunculo-*, mesencefalo-corte, id-oliva",
 "Marcos ventrais/dorsais e dois níveis mesencefálicos": "agora: marcos do bulbo/ponte/mesencéfalo; os cortes globais já estão na AN01 (sh)",
}
