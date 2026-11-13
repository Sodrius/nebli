# Especificação — Compartimentos intracelulares II (UC01 P1, Biologia Celular; 33 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"rpe-sinal-n-terminal": {"Text": "formatação tirada de dentro da lacuna para a lacuna ficar curta (gate 7); texto igual", "Extra": "crédito e formatação de imagem retirados de baixo da figura (MODELOS C5); conteúdo igual"}, "via-secretora": {"Extra": "erro do AnKing corrigido: RE → Golgi é transporte anterógrado (COPII), não retrógrado (lâminas 4 e 22; resumo de veterano p48)"}, "ser-esteroides": {"Extra": "crédito da imagem retirado de baixo da figura (C5); conteúdo igual"}, "copii": {"Extra": "figura AnKing de 423 px fixos e crédito retirados (gate 8, C5)"}, "copi": {"Extra": "crédito retirado (C5); conteúdo igual"}, "clatrina-golgi": {"Extra": "crédito retirado (C5); conteúdo igual"}, "clatrina-endocitose": {"Extra": "crédito retirado (C5); conteúdo igual"}, "endossomo": {"Extra": "crédito retirado (C5); conteúdo igual"}, "via-secretora": {"Extra": "acrescentada a figura da lâmina 4 da aula"}, "rer-secretoras": {"Extra": "acrescentada a micrografia de ribossomos no RE (lâmina 8)"}}
STRIP_IMG = {"copii": ["5b65ce5cdde85dd33312df16b06e552d.webp"]}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bc16-20261112a"
SHORT = "u1bc16"
LESSON = "2026-uc01-biologia-celular-16-compartimentos-intracelulares-ii"
DECK = "NEBLI::UC01::P1::Biologia Celular::16 Compartimentos intracelulares II"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
_FIGS = [4, 7, 8, 10, 13, 14, 15, 16, 20, 21, 22, 24, 26, 27, 28, 30]
MEDIA = {f"bc16-s{n}.png": f"img/bc16-s{n}.png" for n in _FIGS}
IMG = lambda n: f'<img src="bc16-s{n}.png" style="width:100%;max-width:700px;height:auto">'
import json as _json
_R14 = HERE.parent / "deck-aula-uc01-bc14-compartimentos-i-2026-11-12" / "receipt.json"
N14 = {x["key"]: x["nid"] for x in _json.loads(_R14.read_text())["notes"]} if _R14.exists() else {}
BUSCA = ("Palavra-chave (12/11/2026) em AnKing e Referências Externas, 18 consultas (busca/anking.txt: RER, SER, SRP, signal peptide, translocon, Golgi, COPI/COPII, clathrin/adaptin, "
         "SNARE/Rab, endocytosis, receptor-mediated, LDL receptor, exocytosis/secretion, lysosome, autophagy, phagocytosis/pinocytosis, KDEL, dynamin); "
         "notas NEBLI vivas por palavra (RE, Golgi, clatrina, lisossomo, SRP) e as das aulas 03 e 14 desta UC. ")
EXCLUIDOS = [
 (1468180469796, "SRP leva o complexo ao RE: lacuna longa (nome por extenso com sigla); o organizador srp cobra SRP, receptor e translocador"),
 (1468180482606, "SRP como ribonucleoproteína abundante: 1468180469796 já cobra a SRP com a ligação ao RE"),
 (1468101769990, "N-glicosilação no RER: modificação (aula 18)"),
 (1468180496024, "O-glicosilação no Golgi: modificação (aula 18)"),
 (1468180498878, "fosfotransferase da manose: endereçamento lisossomal (aula 18)"),
 (1468180509631, "manose-6-fosfato: endereçamento lisossomal (aula 18)"),
 (1468101772387, "corpúsculos de Nissl: histologia do neurônio, não dada"),
 (1468250370572, "pré-colágeno no RER: colágeno não é dado na aula"),
 (1461984713642, "tireoglobulina no RER e Golgi: exemplo não dado"),
 (1462122572408, "pré-pró-insulina: exemplo de outra UC; a clivagem do sinal entra pela nota NEBLI 1792240365568"),
 (1473527940967, "pré-pró-hormônio no RE: repete srp/proteina-soluvel"),
 (1553961921675, "Golgi modifica e distribui (MCAT) com duas lacunas genéricas: o autoral golgi cobra cis/trans"),
 (1553961943550, "modelo de cisternas estáticas (MCAT): não dado"),
 (1553963567798, "lisossomos como centros de demolição (MCAT): rótulo vago; o autoral lisossomo cobra pH e hidrolases"),
 (1468101790635, "RER abundante em células caliciformes e plasmócitos: já instalado como nota NEBLI 1791629590597, associada"),
 (1701200962819, "endocitose e transcitose (Histology): parágrafo longo; as notas NEBLI da aula 03 cobrem"),
]
FORA_DO_RECORTE = []
A_ = "A-bc16"
LAC_ = ("busquei em AnKing e Referências Externas por palavra (18 termos: RER/SER, SRP, peptídeo-sinal, translocador, Golgi, COPI/COPII, clatrina/adaptina, SNARE/Rab, "
        "endocitose, receptor, LDL, exocitose, lisossomo, autofagia, fagocitose, KDEL, dinamina) e nas notas NEBLI vivas; nenhum card cobra esta relação do item como a aula ensina")

CARDS = [
 # ── B1 endereçamento (lâminas 3–5)
 ak('via-secretora', 1715883702257, 'A-aula', A_, 'citosol → RER → Golgi', 4, "via secretória da lâmina 4", origin='AnKing-MCAT', itens=['L4', 'F42-4'], extra_add=IMG(4)),
 # ── B2 RE (lâminas 7–8)
 au('re-liso-rugoso', ORG('<b>Endoplasmic reticulum</b>:<br><br>- ribosomes on its surface, makes membrane and secreted proteins: {{c1::rough ER}}<br>- no ribosomes, makes lipids, stores Ca2+, detoxifies: {{c1::smooth ER}}'),
    'V-pilar', A_, 'RE rugoso × liso', 7, "lâminas 7–8, apostila e caderno P1 Q30",
    extra='Both are one continuous membrane system, joined to the outer nuclear membrane.<br>In muscle the smooth ER is the sarcoplasmic reticulum, the Ca2+ store.<br><br>' + IMG(7), itens=['L7', 'L8', 'F1-3', 'F10-1'], organizador=True, lacuna=LAC_),
 ak('rer-secretoras', 1468101766794, 'A-aula', A_, 'RER faz proteínas de secreção', 7, "lâmina 7", itens=['L7'], extra_add=IMG(8)),
 ak('ser-esteroides', 1468101797682, 'A-aula', A_, 'REL: esteroides e detoxificação', 7, "lâmina 7 e apostila", itens=['L7', 'F1-3']),
 sh(1791629590597, 'azul', A_, 'RER em plasmócito e caliciforme', 7, "nota NEBLI viva (UC03 Imunologia 49): a proporção RER segue a função (apostila)", itens=['F1-3']),
 # ── B3 importação cotraducional e topologia (lâminas 9–16)
 au('cotraducional', 'Ribosomes from one shared pool become <b>ER-bound</b> only when the protein they are making begins with an {{c1::ER signal sequence}}, so ER import happens during translation',
    'V-pilar', A_, 'importação cotraducional', 10, "lâminas 9–10, apostila e P2 da turma 113",
    extra='A signal added after translation would not work.<br>Mitochondria and peroxisomes, by contrast, import finished proteins.<br><br>' + IMG(10), itens=['L9', 'L10', 'F1-1', 'F38-1'], lacuna=LAC_),
 au('srp', ORG('<b>Co-translational ER import</b>:<br><br>- binds the signal and pauses translation: {{c1::SRP}}<br>- docks the ribosome on the ER membrane: {{c1::SRP receptor}}<br>- channel the chain crosses into the lumen: {{c1::protein translocator}}'),
    'V-pilar', A_, 'SRP, receptor e translocador', 12, "lâminas 11–13, resumo dos veteranos e apostila",
    extra='SRP stands for signal recognition particle, an RNA and protein complex that is released and reused once the ribosome docks.<br><br>' + IMG(13), itens=['L11', 'L12', 'L13', 'F42-2', 'F1-2', 'F64-1'], organizador=True, lacuna=LAC_),
 au('proteina-soluvel', 'In a <b>soluble ER protein</b>, the signal opens the translocator and is then cut off by {{c1::signal peptidase}}, releasing the mature protein into the lumen',
    'A-aula', A_, 'peptidase-sinal', 14, "lâmina 14 e apostila",
    extra='So the mature protein no longer carries its ER signal.<br><br>' + IMG(14), itens=['L14', 'F1-2'], lacuna=LAC_),
 sh(1792240365568, 'rosa', A_, 'peptídeo-sinal da pré-pró-insulina clivado', 14, "nota NEBLI viva (UC03 Bioquímica 10): exemplo de clivagem do peptídeo-sinal (lâmina 14)", itens=['L14']),
 au('transmembrana-passagem', 'In a <b>single-pass</b> membrane protein, a hydrophobic {{c1::stop-transfer}} sequence halts translocation and stays in the bilayer as an α-helix',
    'A-aula', A_, 'parada de transferência', 15, "lâmina 15 e resumo dos veteranos",
    extra='Its N-terminus ends in the ER lumen and its C-terminus in the cytosol.<br><br>' + IMG(15), itens=['L15', 'F42-3'], lacuna=LAC_),
 au('multipasse', '<b>Multipass</b> membrane proteins cross the ER membrane several times because internal {{c1::start-transfer}} and stop-transfer sequences alternate along the chain',
    'A-aula', A_, 'múltiplas passagens', 16, "lâmina 16 e apostila",
    extra='The orientation set in the ER membrane is kept all the way to the plasma membrane.<br><br>' + IMG(16), itens=['L16', 'F1-4'], lacuna=LAC_),
 au('mrna-receptor', 'The mRNA for a <b>membrane receptor</b> is processed in the nucleus, exported to the cytosol and translated on ribosomes bound to the {{c1::rough ER}}',
    'V-prova', A_, 'mRNA de receptor traduzido no RER', 9, "prova P1 2024 Q3, caderno P1 e P1 2021 Q1",
    extra='Only the protein goes on to the plasma membrane, never the ribosome.<br>Free ribosomes would leave the protein in the cytosol.', itens=['F13-1', 'F12-1'], lacuna=LAC_, duplicacao_ok="ganho: o caminho do mRNA do receptor (prova), não a classificação RE rugoso × liso"),
 # ── B4 Golgi e secreção (lâminas 20–24)
 au('re-golgi-vesiculas', 'Once in the <b>ER</b>, a protein never returns to the cytosol: it reaches the Golgi, which is not continuous with the ER, only inside {{c1::transport vesicles}}',
    'A-aula', A_, 'RE → Golgi por vesículas', 20, "lâmina 20, resumo dos veteranos e P2 da turma 113",
    extra='ER vesicles first fuse into a vesicular tubular cluster near the Golgi.<br><br>' + IMG(20), itens=['L20', 'F42-1', 'F24-1', 'L25'], lacuna=LAC_),
 au('golgi', 'The <b>Golgi apparatus</b> receives ER vesicles at its {{c1::cis}} face, modifies proteins cisterna by cisterna and ships them from its {{c1::trans}} face',
    'V-pilar', A_, 'Golgi cis × trans', 21, "lâminas 21–22, resumo dos veteranos e apostila",
    extra='From the trans network, cargo goes to the plasma membrane, lysosomes or secretory vesicles.<br>It usually sits near the nucleus.<br><br>' + IMG(22), itens=['L21', 'L22', 'F42-7', 'F1-5'], lacuna=LAC_),
 sh(1794524872887, 'verde', A_, 'exocitose constitutiva × regulada', 24, "nota NEBLI viva (03 Membrana plasmática) que diz a secreção da lâmina 24", itens=['L24', 'F42-7', 'LV2']),
 sh(1792240365918, 'rosa', A_, 'pró-insulina em grânulos do Golgi', 24, "nota NEBLI viva (UC03 Bioquímica 10): exemplo de secreção regulada", itens=['L24']),
 # ── B5 vesículas (lâminas 25–28)
 au('capa-vesicula', ORG('<b>Coated vesicle</b> budding:<br><br>- links the cargo receptors to the coat: {{c1::adaptin}}<br>- polymerizes into a cage that curves the membrane: {{c1::clathrin}}'),
    'V-pilar', A_, 'adaptina e clatrina', 26, "lâminas 25–27, banco q-0095, resumo dos veteranos e Alberts",
    extra='The coat is shed right after budding, so the vesicle can dock and fuse.<br><br>' + IMG(26), itens=['L26', 'L27', 'L25', 'Q0095', 'F42-5', 'LV1'], organizador=True, lacuna=LAC_),
 ak('copii', 1468180554504, 'A-aula', A_, 'COPII: RE → Golgi', 26, "capas das vesículas (provas P1 2021/2024 e apostila)", itens=['F12-2', 'F1-6']),
 ak('copi', 1468180547712, 'A-aula', A_, 'COPI: Golgi → RE', 26, "capas das vesículas (provas P1 2021/2024 e apostila)", itens=['F12-2', 'F1-6']),
 ak('clatrina-golgi', 1468180562100, 'A-aula', A_, 'clatrina: trans-Golgi → lisossomo', 26, "capas das vesículas (provas e apostila)", itens=['F12-2', 'F1-6']),
 ak('clatrina-endocitose', 1468180570221, 'A-aula', A_, 'clatrina: membrana → endossomo', 28, "endocitose mediada por receptor (lâmina 28, banco q-0095)", itens=['L28', 'Q0095', 'F1-6']),
 au('rab-snare', 'A <b>transport vesicle</b> docks on the right membrane because {{c1::Rab}} proteins and tethers recognize it, and pairing of its {{c2::v-SNARE}} with the target t-SNARE drives fusion',
    'A-aula', A_, 'Rab e SNARE', 27, "provas P1 2021/2024, resumo dos veteranos e Alberts",
    extra='Vesicles carry cargo both in their lumen and in their membrane.', itens=['F42-6', 'F12-2', 'LV1'], lacuna=LAC_),
 sh(1794524866586, 'azul', A_, 'face citosólica preservada nas vesículas', 27, "nota NEBLI viva (03 Membrana plasmática): topologia mantida do RE à membrana", itens=['F1-4']),
 sh(1794524872589, 'verde', A_, 'LDL por endocitose com clatrina', 28, "nota NEBLI viva (03 Membrana plasmática) que diz a endocitose mediada por receptor da lâmina 28", itens=['L28', 'Q0095']),
 au('endossomo-ph', 'In the <b>early endosome</b>, the mildly {{c1::acidic}} pH frees the ligand from its receptor, so the receptor returns to the surface and the ligand goes on to the lysosome',
    'V-prova', A_, 'endossomo separa ligante e receptor', 28, "lâmina 28, apostila e Alberts",
    extra='Receptor-mediated endocytosis brings in LDL cholesterol, iron and vitamin B12.<br><br>' + IMG(28), itens=['L28', 'F1-7', 'LV3'], lacuna=LAC_),
 ak('endossomo', 1468180522245, 'A-aula', A_, 'endossomo como centro de triagem', 28, "lâmina 28 e resumo dos veteranos", itens=['L28', 'F42-4', 'LV3']),
 # ── B6 lisossomos (lâminas 30–31)
 au('lisossomo-rotas', ORG('<b>Routes to the lysosome</b>:<br><br>- material taken up from outside, via endosomes: {{c1::endocytosis}}<br>- large particles engulfed by phagocytes: {{c1::phagocytosis}}<br>- the cell\'s own worn-out organelles: {{c1::autophagy}}'),
    'V-pilar', A_, 'três rotas ao lisossomo', 30, "lâmina 30 e resumo dos veteranos",
    extra='Only specialized cells such as macrophages phagocytose, while all cells take up fluid by pinocytosis.<br><br>' + IMG(30), itens=['L30', 'F42-4', 'F42-8'], organizador=True, lacuna=LAC_),
 sh(1794524872287, 'azul', A_, 'fagocitose', 30, "nota NEBLI viva (03 Membrana plasmática) que diz a fagocitose da lâmina 30", itens=['F42-8']),
 sh(1794524871997, 'azul', A_, 'pinocitose', 30, "nota NEBLI viva (03 Membrana plasmática) que diz a pinocitose", itens=['F42-8']),
 au('lisossomo', '<b>Lysosomes</b> keep an acidic pH of about 4.5 to 5, so their {{c1::acid hydrolases}} digest macromolecules inside but stay inactive if they leak into the neutral cytosol',
    'V-pilar', A_, 'lisossomo ácido com hidrolases', 31, "lâmina 31 e apostila",
    extra='An H+ pump in the lysosomal membrane keeps the lumen acidic.<br>Digested building blocks are released for reuse.', itens=['L31', 'F1-8'], lacuna=LAC_),
 au("re-transicao", "<b>Vesicles</b> that carry new proteins forward to the Golgi bud from specialized ER exit sites called {{c1::transitional ER}}<br><br>", "R-detalhe", A_, "RE de transição", 7, "falta apontada pelo revisor único", extra="They fuse into the vesicular tubular cluster next to the Golgi.<br><br><img src=\"bc16-s7.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L7', 'F1-3'], lacuna=LAC_),
 au("ca-ip3", "The <b>ER</b> stores Ca2+ and releases it into the cytosol through ligand-gated channels activated by {{c1::IP3}}<br><br>", "R-detalhe", A_, "Ca2+ do RE por IP3", 7, "falta apontada pelo revisor único", extra="These IP3 receptors sit in the ER membrane. In muscle the same store is the sarcoplasmic reticulum.<br>IP3 is inositol 1,4,5-trisphosphate, a second messenger made at the plasma membrane.", itens=['F10-1'], lacuna=LAC_),
]
# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05/07, 13/11): achados de auditoria-completude.json; seções AnKing do tema lidas inteiras (busca/secoes: Cell_trafficking, Plasma_Membranes, Endoplasmic, Golgi) antes de autoral.
RPE_ = "revisão pós-entrega: " + LAC_ + ". Seções AnKing de 13/11 (First Aid Cell trafficking, Rough/Smooth ER, Bootcamp Cell Trafficking, OME Plasma Membranes, Sketchy ER/Golgi) lidas inteiras: nenhum card diz esta relação."
CARDS += [
 ak('rpe-sinal-n-terminal', 1468180458898, 'A-aula', A_, 'sinal do RE: N-terminal hidrofóbico', 5, "lâmina 5; apostila 1.3; resumo de veterano p45", itens=['L5']),
 au('rpe-srp-retoma', '<b>SRP</b> pauses translation <u>until the ribosome docks at the ER</u>, so the chain enters the translocator as it is made and is never finished in the {{c1::cytosol}}', 'A-aula', A_, 'pausa e retomada da tradução', 13, "lâminas 11-13; resumo de veterano p46; roteiro Q4", extra='Translation resumes once the ribosome is docked, and SRP is released and reused.<br>The chain enters the lumen as it is made, still unfolded.', itens=['L13', 'F42-2'], lacuna=RPE_),
 au('rpe-re-membrana', 'The <b>ER</b> is enclosed by a single membrane that is continuous with the <u>outer nuclear membrane</u>, so its lumen opens into the {{c1::perinuclear space}}', 'A-aula', A_, 'RE de membrana única', 7, "lâmina 7; apostila 2.1; P1 2024 Q4 (afirmativa falsa: membrana dupla)", extra='The nuclear envelope has two membranes, the ER only one.<br>Because the lumen is shared, a protein can move anywhere in the ER until it exits to the Golgi.', itens=['L7'], lacuna=RPE_),
 au('rpe-stop-transfer', 'After an <b>ER signal</b> starts import, a protein with no {{c1::stop-transfer}} sequence passes whole into the lumen and becomes soluble', 'A-aula', A_, 'solúvel × transmembrana', 14, "lâminas 14-16; apostila 2.2; resumo de veterano p45-46", extra='With a hydrophobic stop-transfer segment, the translocator releases the chain sideways into the bilayer, where it stays as an α-helix.', itens=['L14', 'L15', 'F42-3'], lacuna=RPE_),
 au('rpe-uma-passagem', ORG('<b>Single-pass membrane protein</b>, two signals:<br><br>- N-terminal, opens the translocator: {{c1::start-transfer}}<br>- later, halts the chain in the bilayer: {{c1::stop-transfer}}'), 'A-aula', A_, 'proteína de uma passagem', 15, "lâmina 15; apostila 2.2; resumo de veterano p46", extra='Signal peptidase usually cuts off the start signal.<br>The stop signal stays as the single transmembrane α-helix.', itens=['L15', 'F42-3'], lacuna=RPE_),
 au('rpe-trans-destinos', ORG('<b>Trans-Golgi network</b> destinations:<br><br>- by default, without a signal: {{c1::plasma membrane}}<br>- through endosomes: {{c1::lysosomes}}<br>- stored until a signal: {{c1::secretory vesicles}}'), 'A-aula', A_, 'três destinos da rede trans', 21, "lâminas 21-22; Alberts p. 549", extra='Cargo is sorted at the trans face, the exit of the Golgi, by signals in the protein itself.<br>With no signal it takes the default route.', itens=['L21', 'L22', 'F42-7'], lacuna=RPE_, organizador=True),
 au('rpe-constitutiva', '<b>Constitutive exocytosis</b> is the default route from the trans-Golgi to the plasma membrane and runs in {{c1::all cells}}', 'A-aula', A_, 'constitutiva × regulada: quem faz', 22, "lâmina 22; resumo de veterano p49; Alberts p. 549", extra='Regulated exocytosis happens only in specialized secretory cells, which store vesicles until a signal arrives.<br>Constitutive fusion also replaces plasma membrane lipids and proteins.', itens=['L22', 'LV2'], lacuna=RPE_),
 ak('rpe-pro-hormonio', 1473609524821, 'A-aula', A_, 'pró-hormônio clivado no Golgi e estocado', 22, "secreção regulada da lâmina 22", itens=['L22']),
 au('rpe-vias', ORG('Direction of <b>membrane traffic</b>:<br><br>- ER → Golgi → plasma membrane, outward: {{c1::secretory}} pathway<br>- plasma membrane → endosomes, inward: {{c1::endocytic}} pathway'), 'A-aula', A_, 'via secretória × endocítica', 25, "resumo de veterano p47; Alberts Conceitos essenciais", extra='Both pathways can end in the lysosome, through endosomes.<br>Endosomes receive from the Golgi and from the cell surface.', itens=['L25', 'F42-4'], lacuna=RPE_),
 au('rpe-carga-vesicula', 'A <b>transport vesicle</b> carries soluble proteins in its lumen and membrane proteins and lipids in its {{c1::own membrane}}', 'A-aula', A_, 'carga no lúmen e na membrana', 25, "lâmina 25; P1 2021 2n e P1 2024 Q4", extra='On fusion the lumen contents are released on the other side, while the vesicle membrane merges with the target membrane.', itens=['L25', 'F12-2'], lacuna=RPE_),
 au('rpe-transporte-vesicular', ORG('<b>Vesicular transport</b>, in order:<br><br>- coat and cargo receptors curve the membrane around the cargo: {{c1::budding}}<br>- the coat comes off, then Rab proteins and tethers recognize the target: {{c1::docking}}<br>- SNAREs pair and pull the two bilayers together: {{c1::fusion}}'), 'A-aula', A_, 'transporte vesicular em etapas', 26, "lâminas 25-27; roteiro Q5; resumo de veterano p47-48", extra='Cargo receptors and adaptin gather the cargo before budding.<br>The coat must come off before docking, or Rab and SNARE proteins cannot match the vesicle to its target.', itens=['L26', 'L27', 'LV1'], lacuna=RPE_, organizador=True),
 au('rpe-perde-capa', 'A <b>coated vesicle</b> must shed its coat before it can {{c1::dock and fuse}} with the target membrane', 'A-aula', A_, 'por que a vesícula perde a capa', 26, "lâminas 26-27; resumo de veterano p47; Alberts p. 548", extra='The coat drives budding and gathers cargo receptors, but it would block contact between vesicle and target.<br>Once it is gone, Rab and SNARE proteins match the vesicle to its target.', itens=['L26', 'F42-5'], lacuna=RPE_),
 au('rpe-rme-etapas', ORG('<b>Receptor-mediated endocytosis</b>, in order:<br><br>- receptor and ligand cluster in a clathrin-lined dent: {{c1::coated pit}}<br>- the vesicle pinches off, sheds its coat and fuses with the: {{c1::endosome}}<br>- acid pH frees the ligand, which goes on to the: {{c1::lysosome}}<br>- the receptor returns to the surface for another round: {{c1::recycling}}'), 'A-aula', A_, 'endocitose mediada por receptor em etapas', 28, "lâmina 28; apostila 3.3; resumo de veterano p50", extra='For LDL, the lysosome frees cholesterol from its esters.<br>Recycling lets one receptor serve many rounds.', itens=['L28', 'F1-7'], lacuna=RPE_, organizador=True),
]
from nebli.spec_lib import _call as _ac_rpe
_vs = _ac_rpe("notesInfo", notes=[1715883702257])[0]["fields"]["Extra"]["value"]
for _c in CARDS:
    if _c["key"] == "via-secretora" and "retrograde processing" in _vs:
        _c["extra"] = _vs.replace("retrograde processing", "anterograde transport")

CORRECOES = {"re-liso-rugoso": ["<div data-nebli-organizacao=\"true\"><b>Endoplasmic reticulum</b>:<br><br>- ribosomes on its surface, makes membrane and secreted proteins: {{c1::rough ER}}<br>- no ribosomes, makes lipids, stores Ca2+, carbohydrate metabolism, detoxifies: {{c1::smooth ER}}</div>", "Both are one continuous system with a single membrane and a single lumen, joined to the outer nuclear membrane.<br>In muscle the smooth ER is the sarcoplasmic reticulum, the Ca2+ store.<br><br><img src=\"bc16-s7.png\" style=\"width:100%;max-width:700px;height:auto\">"], "mrna-receptor": ["The mRNA for a <b>membrane receptor</b> is processed in the nucleus, exported to the cytosol and translated on ribosomes bound to the {{c1::rough ER}}", "Only the protein reaches the plasma membrane, never the ribosome.<br>Free ribosomes would leave it in the cytosol, and no protein is translated inside vesicles."], "cotraducional": ["Ribosomes from one shared pool become <b>ER-bound</b> only when the protein they are making begins with an {{c1::ER signal sequence}}, so ER import is {{c2::co-translational}}", "Mitochondria and peroxisomes import finished proteins, which is post-translational.<br>A signal added after translation would not work.<br><br><img src=\"bc16-s10.png\" style=\"width:100%;max-width:700px;height:auto\">"], "transmembrana-passagem": ["In a <b>single-pass</b> membrane protein, a hydrophobic segment that leaves the translocator sideways and stays in the bilayer as an α-helix is the {{c1::stop-transfer}} sequence", "It anchors the chain, so the N-terminus ends in the ER lumen and the C-terminus in the cytosol.<br><br><img src=\"bc16-s15.png\" style=\"width:100%;max-width:700px;height:auto\">"], "multipasse": ["<b>Multipass</b> membrane proteins cross the ER membrane several times because each internal {{c1::start-transfer}} signal is followed by a stop-transfer signal", "The internal signal is not cleaved and works as the first anchor.<br>The orientation set in the ER membrane is kept all the way to the plasma membrane.<br><br><img src=\"bc16-s16.png\" style=\"width:100%;max-width:700px;height:auto\">"], "re-golgi-vesiculas": ["The <b>ER</b> membrane is not continuous with the Golgi membrane, so proteins travel between them only in {{c1::transport vesicles}}", "A protein that entered the ER never returns to the cytosol and moves on in vesicles.<br>ER vesicles first fuse into a vesicular tubular cluster near the Golgi.<br><br><img src=\"bc16-s20.png\" style=\"width:100%;max-width:700px;height:auto\">"], "golgi": ["The <b>Golgi apparatus</b> receives ER vesicles at its {{c1::cis}} face, modifies proteins cisterna by cisterna and ships them from its {{c1::trans}} face", "Cargo crosses cis, medial and trans cisternae, each with its own enzymes.<br>From the trans network it goes to the plasma membrane, lysosomes or secretory vesicles.<br>The Golgi usually sits near the nucleus.<br><br><img src=\"bc16-s22.png\" style=\"width:100%;max-width:700px;height:auto\">"], "capa-vesicula": ["<div data-nebli-organizacao=\"true\"><b>Coated vesicle</b> budding:<br><br>- links the cargo receptors to the coat: {{c1::adaptin}}<br>- polymerizes into a cage that curves the membrane: {{c1::clathrin}}</div>", "Clathrin does not bind the cargo and is not a receptor.<br>Adaptin does the linking.<br>The coat is shed right after budding, so the vesicle can dock and fuse.<br><br><img src=\"bc16-s26.png\" style=\"width:100%;max-width:700px;height:auto\">"], "rab-snare": ["A <b>transport vesicle</b> fuses only with the right membrane: {{c1::Rab}} proteins and tethers recognize the target, and complementary {{c2::SNARE}} proteins on both membranes pair up and drive fusion", "The v-SNARE is on the vesicle and the t-SNARE on the target membrane.<br>Vesicles carry cargo both in their lumen and in their membrane."], "endossomo-ph": ["In the <b>early endosome</b>, the mildly acidic pH of about {{c1::6}} frees the ligand from its receptor, so the receptor returns to the surface and the ligand goes on to the lysosome", "Receptor-mediated endocytosis brings in LDL cholesterol, iron, vitamin B12 and opioids.<br><br><img src=\"bc16-s28.png\" style=\"width:100%;max-width:700px;height:auto\">"], "lisossomo-rotas": ["<div data-nebli-organizacao=\"true\"><b>Routes to the lysosome</b>:<br><br>- fluid and receptor-bound material from the surface, through endosomes: {{c1::endocytosis}}<br>- bacteria and debris caught by macrophage pseudopods: {{c1::phagocytosis}}<br>- the cell's own worn-out organelles: {{c1::autophagy}}</div>", "Each route ends when a late endosome, phagosome or autophagosome fuses with a lysosome.<br>Only specialized cells such as macrophages phagocytose, while all cells pinocytose.<br><br><img src=\"bc16-s30.png\" style=\"width:100%;max-width:700px;height:auto\">"], "lisossomo": ["<b>Lysosomes</b> digest macromolecules with hydrolytic enzymes that work only at an acidic pH of about {{c1::4.5 to 5}}, so they stay inactive if they leak into the neutral cytosol", "An H+ pump in the lysosomal membrane keeps the lumen acidic.<br>Digested building blocks are released for reuse."]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True
for _k, _l, _its, _alvo in (('tres-vias', 3, ['L3'], 'três vias (aula 14)'), ('sequencia-sinal', 5, ['L5', 'L4'], 'sequência-sinal (aula 14)'), ('ribossomo-livre', 9, ['L9'], 'ribossomo livre × ligado (aula 14)')):
    if _k in N14:
        CARDS.append(sh(N14[_k], 'verde' if _k != 'ribossomo-livre' else 'azul', A_, _alvo, _l, "nota NEBLI viva da aula 14 desta UC, que já diz o item", itens=_its))
ESCOPO_ = {"objetivo": "importação cotraducional ao RE e topologia das proteínas, RE liso × rugoso, Golgi, vesículas com capa, endocitose mediada por receptor e lisossomo",
          "centrais": [["via secretória", "mrna-receptor", "re-liso-rugoso", "cotraducional", "srp", "proteina-soluvel", "golgi", "capa-vesicula", "rab-snare", "endossomo-ph", "lisossomo-rotas", "lisossomo"]],
          "exemplos": ["sh-1792240365568", "sh-1792240365918", "sh-1791629590597"],
          "outras_aulas": ["modificações no RE e Golgi, manose-6-fosfato (18 Compartimentos III)", "sequência-sinal e três vias (14, associadas)", "exocitose, LDL, pino/fagocitose (03, associadas)", "IP3 e Ca2+ (24 Sinalização)"]}

for _c in CARDS:  # organizador: conjunto no mesmo índice (gate de indução, v8+)
    if _c.get('organizador'):
        _c['text'] = _re.sub(r'\{\{c\d+::', '{{c1::', _c['text'])
finalizar(CARDS, HERE, BUSCA)

from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
    _novo = _novo.replace("{{c1::very-long-chain fatty acids (VLCFA)}}", "{{c1::very-long-chain fatty acids}} (VLCFA)")
    _novo = _re.sub(r"\{\{c1::(Microfilaments|Intermediate filaments|Microtubules) \((e\.g\.,[^)]*)\)\}\}", lambda m: "{{c1::" + m.group(1) + "}} (" + m.group(2) + ")", _novo)
    if _novo != _t:
        _c = _srcs[_n["noteId"]]
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna e exemplos (e.g.) postos fora dela para a lacuna ficar curta (gate 7); texto igual"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"})

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"transmembrana-passagem": "ganho: a proteína de uma passagem e o sinal de parada que a ancora, não o caso solúvel de rpe-stop-transfer", "rpe-stop-transfer": "ganho: o critério solúvel × transmembrana (lâmina 14), não a proteína de uma passagem", "rpe-rme-etapas": "ganho: a sequência inteira da lâmina 28, não a proteína da capa nem o pH isolados", "rpe-transporte-vesicular": "ganho: a ordem das quatro etapas, não cada proteína isolada", "rpe-perde-capa": "ganho: o porquê de perder a capa", "clatrina-endocitose": "ganho: cópias AnKing irmãs de rotas diferentes (membrana → endossomo × trans-Golgi → lisossomo), como a apostila e a prova pedem"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = ESCOPO_
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
