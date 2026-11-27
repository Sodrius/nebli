"""Percurso da aula 03 (14/10/2026), sem lâminas no Drive (Davi 08/11: "se não tem slide mas tem transcrição segue").
Cada unidade faz o papel de uma lâmina: ordem = fala do professor (T1 medula, T2 tronco, T3 nervos cranianos, T4 cerebelo);
unidades marcadas MON vêm da Monitoria Neuroanato 2 (roteiro desta aula), inseridas no ponto em que ela as coloca.
Gera fontes/slides.txt e percurso-aula.md."""
from pathlib import Path

HERE = Path(__file__).parent
T1, T2, T3, T4 = "T1 medula (Jacomo)", "T2 tronco", "T3 nervos cranianos", "T4 cerebelo"
U = [
 # ---------------- MEDULA ESPINAL (T1, Prof. Alfredo Jacomo, 104 min, lousa) ----------------
 (T1, "00-09", "Divisão anatômica do sistema nervoso",
  "Critério: SNC é o que está dentro da cavidade craniana e do canal vertebral; SNP é o que está fora (nervos, gânglios, terminações nervosas). Encéfalo (na cavidade craniana) = cérebro + cerebelo + tronco encefálico; medula espinal no canal vertebral. Tronco = mesencéfalo, ponte, bulbo (superior→inferior). Cérebro = telencéfalo (maior) + diencéfalo. Encéfalo não é sinônimo de cérebro. As aulas seguem esta divisão."),
 (T1, "12-15", "Limite superior da medula: forame magno",
  "A medula começa no forame magno do occipital, onde o atlas (C1) se articula com o occipital (articulação atlanto-occipital); acima está o bulbo."),
 (T1, "15-23", "Limite inferior e crescimento desigual",
  "Até o 4º mês de vida intrauterina coluna e medula têm o mesmo tamanho; depois a coluna cresce mais. As regiões da medula mantêm os nomes (cervical, torácica, lombar, sacral, coccígea), mas deixam de coincidir com as vértebras; no adulto a medula termina na altura de L2."),
 (T1, "23", "Por que a agulha entra abaixo de L2",
  "Na raquianestesia/punção, a agulha é introduzida abaixo de L2 porque abaixo de L2 não há mais medula."),
 (T1, "24-26", "Forma da medula",
  "Cilíndrica, achatada no sentido anteroposterior (corte ovoide); o calibre não é uniforme."),
 (T1, "26-33", "Intumescências cervical e lombossacral e por que existem",
  "Duas dilatações: intumescência cervical e lombossacral (alguns autores: lombar). Existem porque ali entram e saem as grossas raízes que inervam os membros: plexo braquial (membro superior) na cervical e plexo lombossacral (membro inferior); a região cervical também forma o plexo cervical (pescoço). A torácica não forma plexos (nervos para parede torácica e abdominal). Apostila/monitoria: cervical C5–T1, lombar L2–S3."),
 (T1, "33", "Cone medular",
  "A extremidade inferior afila-se em ponta de seta: cone medular. Machado/monitoria: continua com o filamento terminal (pia-máter)."),
 (T1, "34-39", "Estrutura geral: substância cinzenta em H e branca",
  "Em corte transversal (axial): H medular de substância cinzenta (corpos celulares e axônios sem mielina) por dentro; substância branca (axônios mielínicos) por fora. Canal central no centro (Machado)."),
 (T1, "39-40", "Cornos anterior e posterior; corno × coluna",
  "A substância cinzenta tem cornos posterior e anterior; no corte chama-se corno, na extensão longitudinal chama-se coluna."),
 (T1, "40-41", "Corno lateral só na torácica e lombar alta",
  "Corno (coluna) lateral existe apenas na medula torácica e lombar alta (L1–L2); não existe na cervical, lombar baixa, sacral, coccígea. Apostila/monitoria: relacionado ao SNA (simpático, T1–L2)."),
 (T1, "42-46", "Sulcos e fissura da superfície",
  "Fissura mediana anterior (mais profunda, por isso fissura), sulco mediano posterior, sulcos laterais anteriores e laterais posteriores, em toda a extensão."),
 (T1, "45-47", "Sulco intermédio posterior só na cervical",
  "Somente na região cervical há o sulco intermédio posterior, entre o mediano posterior e o lateral posterior."),
 (T1, "47-50", "Funículos: limites pelos sulcos",
  "A substância branca divide-se em funículo anterior (fissura mediana anterior/sulcos laterais anteriores), lateral (entre sulco lateral anterior e lateral posterior) e posterior (sulco lateral posterior ao mediano posterior). Fibras sobem e descem por eles (vias = outra aula)."),
 (T1, "50-55", "Fascículos grácil e cuneiforme na cervical",
  "Na região cervical o funículo posterior é dividido pelo sulco intermédio posterior em fascículo grácil (medial) e fascículo cuneiforme (lateral)."),
 (T1, "56-58", "Neurônio pseudounipolar sensitivo",
  "O neurônio sensitivo é pseudounipolar: corpo celular com axônio periférico e axônio central. (O professor chama o motor de 'unipolar'; o motoneurônio é multipolar — divergência registrada.)"),
 (T1, "58-63", "Via aferente: receptor, forame intervertebral, gânglio sensitivo",
  "Terminação/receptor capta (dor, calor, corte) → axônio periférico → entra pelo forame intervertebral (conjugado), formado pela sobreposição de duas vértebras (≠ forame vertebral) → corpos no gânglio espinal (sensitivo), fora do SNC → axônio central entra pelo sulco lateral posterior no corno posterior. Fibra aferente = sensitiva."),
 (T1, "63-66", "Via eferente e arco reflexo simples",
  "Do corno anterior sai o neurônio eferente (motor) pelo sulco lateral anterior e forame intervertebral até o músculo. Arco reflexo simples: ao queimar a mão, a resposta motora volta pela medula antes da consciência; depois a informação sobe ao encéfalo e se toma consciência."),
 (T1, "66-69", "Nervo espinal: misto e pareado",
  "Fora do forame, fibras sensitivas e motoras ficam juntas num revestimento: nervo espinal (misto). Filamentos radiculares → raiz posterior (dorsal, sensitiva, com gânglio) e raiz anterior (ventral, motora) → nervo espinal (apostila/Machado). Sempre pareados."),
 (T1, "69-72", "31 pares de nervos espinais",
  "31 pares: 8 cervicais, 12 torácicos, 5 lombares, 5 sacrais, 1 coccígeo; há 8 nervos cervicais mas 7 vértebras cervicais."),
 (T1, "72-81", "Emergência: cervicais acima, demais abaixo da vértebra",
  "Vista por laminectomia (retirada da lâmina; ficam os pedículos). C1 sai acima de C1 (entre occipital e atlas); C2–C7 acima da vértebra de mesmo número; C8 sai abaixo de C7 (acima de T1); a partir de T1 cada nervo sai abaixo da vértebra correspondente. 'Isso se pergunta sempre em prova.'"),
 (T1, "81-88", "Raízes oblíquas e cauda equina",
  "Como o forame intervertebral desce com a coluna, as raízes se alongam e ficam oblíquas; abaixo de L2 o canal contém só raízes: cauda equina (região sem medula, cheia de fibras)."),
 (T1, "87-88", "Punção abaixo de L2: cauda equina é móvel",
  "Abaixo de L2 só há cauda equina; as raízes são móveis e se afastam da agulha, sem lesão."),
 (T1, "88-93", "Topografia vértebro-medular: convenção do +2",
  "Fratura vertebral em T5 não lesa o segmento medular T5. Convenção ensinada: C1–C2 coincidem; de C3 a T10 soma-se 2 (C3→C5, T1→T3, T9→T11, T10→T12); T11–T12 vértebras → segmentos lombares; L1 → sacrais; L2 → coccígeo. Machado: C2–T10 +2 sobre o processo espinhoso; monitoria usa faixas +1/+2/+3 (divergência registrada)."),
 ("MON p4-5 + Machado cap4 §5-7", "MON", "Meninges e espaços da medula",
  "Dura-máter, aracnoide e pia-máter; espaços epidural (gordura, plexo venoso), subdural e subaracnóideo (líquor). Saco dural termina em S2; entre L2 e S2 o espaço subaracnóideo tem só filamento terminal e cauda equina (punção lombar). Raquianestesia no espaço subaracnóideo × anestesia epidural."),
 ("MON p5 (Kenhub)", "MON", "Irrigação e drenagem da medula",
  "Artéria espinal anterior e artérias espinais posteriores percorrem a medula, reforçadas por artérias radiculares/medulares segmentares; drenagem por veias espinais e plexos venosos vertebrais (Machado: plexo venoso vertebral interno sem válvulas)."),
 ("MON p5-6", "MON", "Plexos, nervos e gânglios",
  "Plexo = rede de ramos nervosos interconectados (espinal ou autônomo). Nervo = feixe de fibras + tecido conjuntivo + vasos; fibras aferentes (SNP→SNC) e eferentes (SNC→SNP). Gânglio = corpos neuronais fora do SNC: sensitivos ou autonômicos (simpáticos/parassimpáticos). Corte alto da medula → tetraplegia (risco de morte); mais baixo → paraplegia."),
 (T1, "94-104", "Peças: laminectomia, cone, cauda equina, cortes",
  "Demonstração: medula do forame magno a L2 por laminectomia, intumescências (com plexo braquial na cervical e lombossacral na lombar), cone medular, cauda equina, gânglio espinal posterior, corte cervical com fissura, cornos, funículos e fascículos grácil/cuneiforme; corte torácico com corno lateral."),
 # ---------------- TRONCO ENCEFÁLICO (T2) ----------------
 (T2, "00-04", "Tronco encefálico: posição e partes",
  "Do forame magno aos pedúnculos cerebrais; bulbo (caudal), ponte (intermédia), mesencéfalo (cranial). A face posterior é coberta pelo cerebelo e abriga o IV ventrículo. Pedúnculo cerebral ≠ pedúnculo cerebelar."),
 (T2, "04-05", "Tronco: 10 dos 12 nervos cranianos e passagem",
  "O tronco é a sede de saída de 10 dos 12 nervos cranianos e ponto de passagem entre diencéfalo/telencéfalo e medula."),
 (T2, "04-06", "Bulbo: limites",
  "Bulbo = medula oblonga; do plano do forame magno ao sulco bulbopontino."),
 (T2, "06-09", "Bulbo anterior: fissura, pirâmides e decussação",
  "Fissura mediana anterior; de cada lado as pirâmides (trato corticoespinal: áreas motoras do cérebro → neurônios motores da medula); abaixo, a decussação das pirâmides oblitera a fissura; por isso lesão motora alta à direita afeta o lado esquerdo."),
 (T2, "09-11", "Bulbo: sulcos laterais e olivas",
  "Sulcos laterais anterior e posterior; entre eles, lateralmente às pirâmides, as olivas (núcleo olivar inferior, Machado). Dos sulcos saem nervos cranianos."),
 (T2, "11-16", "Bulbo posterior: fascículos, IV ventrículo e pedúnculo cerebelar inferior",
  "Sulco mediano posterior, fascículos grácil e cuneiforme (continuação da medula, separados pelo sulco intermédio posterior), tubérculos grácil e cuneiforme (apostila/Machado). A abertura do IV ventrículo afasta os fascículos em V, que continuam como pedúnculo cerebelar inferior (bulbo→cerebelo)."),
 (T2, "17-19", "Ponte anterior: sulco basilar e pedúnculo cerebelar médio",
  "Sulco basilar aloja a artéria basilar (união das vertebrais); estrias transversas convergem no pedúnculo cerebelar médio (ponte→cerebelo); sulco bulbopontino com saída de nervos cranianos."),
 (T2, "19-22", "IV ventrículo: comunicações, recessos e plexo corioide",
  "Continua cranialmente com o aqueduto cerebral (→ III ventrículo) e caudalmente com o canal central do bulbo/medula; recessos laterais com aberturas laterais (e abertura mediana) para o espaço subaracnóideo (Machado; o professor diz 'dutos de Luschka'); assoalho com núcleos de nervos cranianos; tela/plexo corioide = epêndima + pia-máter produz líquor."),
 ("MON p6 (Kenhub) + Machado cap5 §4.2", "MON", "Assoalho do IV ventrículo: marcos",
  "Assoalho losângico (ponte + porção aberta do bulbo): eminência medial, colículo facial (fibras do facial contornando o núcleo do abducente), trígonos do hipoglosso e do vago, área vestibular, sulco limitante."),
 (T2, "22-24", "Mesencéfalo anterior: pedúnculos cerebrais e fossa interpeduncular",
  "Pedúnculos cerebrais com a fossa interpeduncular entre eles; o oculomotor sai do sulco medial do pedúnculo; pedúnculo cerebelar superior liga o mesencéfalo ao cerebelo."),
 (T2, "23", "Três pedúnculos cerebelares",
  "Inferior: bulbo; médio: ponte; superior: mesencéfalo."),
 (T2, "24-25", "Mesencéfalo em corte: teto, tegmento e base",
  "O aqueduto cerebral separa o teto (posterior) do pedúnculo cerebral (anterior); o pedúnculo divide-se em tegmento (dorsal) e base (ventral), separados pela substância negra (neurônios com melanina); sulcos medial e lateral marcam o limite na superfície."),
 (T2, "25-26", "Teto: colículos e saída do troclear",
  "Colículos superiores (via óptica, ligados ao corpo geniculado lateral) e inferiores (via auditiva, ao geniculado medial); o troclear sai abaixo dos colículos inferiores, na face posterior."),
 # ---------------- NERVOS CRANIANOS (T3) ----------------
 (T3, "00-01", "Nervos cranianos × espinais",
  "Nervo craniano sai de estruturas cranianas; não tem raiz dorsal sensitiva e ventral motora: pode ser só sensitivo, só motor ou misto. Interessa: de onde sai do SNC, por onde sai do crânio e a função (tabela)."),
 (T3, "01-02", "Exceções: troclear posterior; I e II fora do tronco",
  "Quase todos saem da face anterior; o troclear é o único que sai da face posterior. Quase todos saem do tronco, exceto I (telencéfalo) e II (diencéfalo)."),
 (T3, "04-05", "I Olfatório",
  "Telencéfalo; atravessa a lâmina crivosa do etmoide; olfação (sensitiva especial). Base do encéfalo prática: fratura da lâmina crivosa → anosmia."),
 (T3, "05-06", "II Óptico",
  "Diencéfalo; canal óptico; visão; une-se ao do lado oposto no quiasma óptico."),
 (T3, "06-08", "III Oculomotor",
  "Sulco medial do pedúnculo cerebral (fossa interpeduncular); fissura orbital superior; músculos extrínsecos do olho (Machado: todos menos reto lateral e oblíquo superior; também esfíncter da pupila e ciliar)."),
 (T3, "08-09", "IV Troclear",
  "Face posterior do mesencéfalo, abaixo dos colículos inferiores; fissura orbital superior; músculo extrínseco (oblíquo superior, Machado)."),
 (T3, "09-10", "VI Abducente e o grupo III-IV-VI",
  "Sulco bulbopontino, o mais medial; fissura orbital superior; reto lateral. III, IV e VI: os três nervos da motricidade do olho."),
 (T3, "10-13", "V Trigêmeo",
  "Sai da ponte junto ao pedúnculo cerebelar médio; o mais espesso; três ramos: oftálmico (fissura orbital superior), maxilar (forame redondo), mandibular (forame oval); V1 e V2 sensitivos (face, globo ocular); V3 misto: sensibilidade dos dentes inferiores e motricidade da mastigação (masseter, temporal, pterigóideos)."),
 (T3, "13-14", "VII Facial",
  "Sulco bulbopontino; sai pelo forame estilomastóideo; músculos da mímica e gustação (2/3 anteriores da língua, Machado; nervo intermédio)."),
 (T3, "14-15", "VIII Vestibulococlear e o sulco bulbopontino",
  "Sulco bulbopontino (lateral, junto ao flóculo); audição e equilíbrio; único que não sai do crânio (meato acústico interno). No sulco: VI, VII, VIII de medial para lateral."),
 (T3, "15-17", "IX Glossofaríngeo",
  "Sulco lateral posterior do bulbo; forame jugular; motricidade e sensibilidade da orofaringe, gustação do terço posterior da língua."),
 (T3, "17-18", "X Vago",
  "Sulco lateral posterior do bulbo; forame jugular; faringe, laringe, brônquios, coração e tubo digestivo; antigo pneumogástrico; no pescoço na bainha carótica entre carótida comum e jugular interna."),
 (T3, "18-19", "XI Acessório",
  "Sulco lateral posterior (raiz craniana) e raiz espinhal; forame jugular (IX, X, XI juntos); só motor: esternocleidomastóideo e trapézio. Monitoria: hoje considerado apenas espinhal (divergência)."),
 (T3, "19-20", "XII Hipoglosso",
  "Sulco lateral anterior do bulbo (entre pirâmide e oliva); canal do hipoglosso; músculos da língua."),
 # ---------------- CEREBELO (T4) ----------------
 (T4, "00-02", "Cerebelo: posição e tenda",
  "Posterior ao tronco, na fossa cerebelar do occipital; forma a parede posterior do IV ventrículo; a tenda do cerebelo (prega de dura-máter) o separa do cérebro."),
 (T4, "02-04", "Hemisférios, vérmis e folhas",
  "Dois hemisférios cerebelares unidos pelo vérmis; folhas cerebelares separadas por sulcos e fissuras, que delimitam lóbulos."),
 (T4, "04", "Flóculo e tonsila",
  "Flóculo junto ao pedúnculo cerebelar médio; tonsila (amígdala) na face inferior, em contato com o bulbo."),
 (T4, "01-05", "Herniação da tonsila no forame magno",
  "Aumento de pressão acima da tenda (trauma, tumor) empurra a tonsila contra o bulbo e o forame magno, comprimindo centros respiratórios → parada respiratória."),
 (T4, "05-06", "Córtex, corpo medular e núcleos centrais",
  "Neurônios no córtex (substância cinzenta) e substância branca no interior (corpo medular); núcleos centrais na substância branca: denteado (o maior), emboliforme, globoso e fastigial."),
 (T4, "07-09", "Camadas do córtex cerebelar e Purkinje",
  "Molecular (externa), de células de Purkinje (intermediária, a mais importante) e granular (interna). Purkinje é muito sensível ao álcool etílico: intoxicação aguda e lesão crônica → ataxia cerebelar. Fibras musgosas e trepadeiras chegam ao córtex (fisiologia)."),
 (T4, "10-11", "Divisão filogenética",
  "Arquicerebelo (nódulo, com o flóculo: equilíbrio/posição), paleocerebelo (vérmis: coordenação grosseira dos membros), neocerebelo (hemisférios/cortical: movimentos finos; funções cognitivas)."),
 ("MON p9-10 + Machado cap5 B", "MON", "Lobos e fissuras; funções",
  "Fissura posterolateral separa o lobo flóculo-nodular (equilíbrio); fissura prima separa lobos anterior e posterior. Funções: coordenação dos movimentos voluntários, tônus, equilíbrio e postura, aprendizado motor; algumas cognitivas."),
]


def main():
    linhas, md = [], ["# Percurso da aula 03 — Medula, plexos, nervos, tronco encefálico, nervos cranianos e cerebelo (14/10/2026)",
                      "", "Sem lâminas no Drive; cada unidade abaixo faz papel de lâmina (número = posição). Fonte: transcrição (minutos) ou monitoria/Machado.", ""]
    bloco = None
    for i, (src, mins, titulo, texto) in enumerate(U, 1):
        b = src.split()[0] if src.startswith("T") else bloco
        if src.startswith("T") and src != bloco:
            md += ["", f"## {src}", ""]
            bloco = src
        linhas.append(f"===== página {i} =====\n{titulo}\n[{src} {('min ' + mins) if mins != 'MON' else ''}]\n{texto}\n")
        md.append(f"{i}. **{titulo}** ({src}{', min ' + mins if mins != 'MON' else ''}) — {texto}")
    (HERE / "fontes" / "slides.txt").write_text("\n".join(linhas), encoding="utf-8")
    (HERE / "percurso-aula.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(len(U), "unidades")


if __name__ == "__main__":
    main()
