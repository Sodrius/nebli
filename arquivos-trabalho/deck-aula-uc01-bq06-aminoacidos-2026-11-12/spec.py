# Especificação — 06 Química e estrutura de aminoácidos (UC01 P1, Bioquímica; 16 páginas, Prof. Frederico Gueiros). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"rpe-glicina-aquiral": {"Extra": "esquema SVG de 193 px, ilegível no celular, trocado por uma linha de texto (MEMORY §5)"}, "rpe-apolar-interior": {"Extra": "crédito ou link externo tirado pela limpeza do build (MEMORY §5); conteúdo igual"}, "ph-baixo": {"Extra": "link do Khan Academy removido pela limpeza do build (não abre no celular); conteúdo igual"}, "pi-def": {"Extra": "link do Khan Academy removido pela limpeza do build; conteúdo igual"}, "ligacao-peptidica": {"Extra": "link do Khan Academy removido pela limpeza do build; conteúdo igual"}, 'sh-1792240362581': {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794532251861": {"Extra": "nota NEBLI viva de outra aula; esta corrida não a altera", "Text": "nota NEBLI viva de outra aula; esta corrida não a altera"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq06-20261112a"
SHORT = "bq06"
LESSON = "2026-uc01-bioquimica-06-aminoacidos"
DECK = "NEBLI::UC01::P1::Bioquímica::06 Aminoácidos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
MEDIA = {f: f"img/{f}" for f in ("bq06-glicina.png", "bq06-histidina.png", "bq06-eletroforese.png", "bq06-glutamato.png")}
IMG = lambda f: f'<img src="{f}" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (12/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = []  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-bq06"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: amino acid, zwitterion, isoelectric point, histidine, nonpolar/acidic/basic amino acids, L-amino acids, peptide bond, proline, disulfide, glycine, hydroxyproline, carboxyglutamate, selenocysteine, histamine, tyrosine, GABA, electrophoresis, titration) e nos acervos externos, mais 14 consultas por significado com notas NEBLI vivas; nenhum card cobra esta relação do item")

CARDS = [
 # B1 — estrutura, classificação e funções (páginas 1-8)
 au('estrutura-geral', 'In every <b>amino acid</b>, an amino group, a carboxyl group, a hydrogen and a side chain (R) bind to one central carbon, the {{c1::α carbon}}, and only the <u>side chain</u> differs among them', 'V-pilar', A_, 'estrutura geral do aminoácido', 2, "lâminas 1-2; lista q1",
    extra="Proteins are polymers of the 20 amino acids.<br>The R group sets each one's size, polarity and charge.", itens=['L1', 'L2', 'F5-1'], lacuna=LAC_),
 au('classes', ORG('<b>Amino acid class</b> by side chain:<br><br>- Gly, Ala, Val, Leu, Ile, Pro, Met: {{c1::nonpolar aliphatic}}<br>- Phe, Tyr, Trp: {{c1::aromatic}}<br>- Ser, Thr, Cys, Asn, Gln: {{c1::polar uncharged}}<br>- Lys, Arg, His: positive<br>- Asp, Glu: negative'),
    'V-pilar', A_, 'cinco classes pelo grupo R', 3, "lâminas 3-6; lista q1d; provas 2020/2021 (q-0038, q-0146)",
    extra='The classification is arbitrary and uses only the R group.<br>Tyrosine is aromatic here, though its OH also makes it polar.<br>One-letter codes that differ from the initial: Phe F, Tyr Y, Trp W, Lys K, Arg R, Asp D, Glu E, Asn N, Gln Q.', itens=['L3', 'L4', 'L5', 'L6', 'Q0038', 'Q0146', 'F13-1', 'F12-1'], organizador=True, lacuna=LAC_),
 au('met-pro', 'Despite the sulfur in <b>methionine</b> and the ring in <b>proline</b>, both are {{c1::nonpolar}} aliphatic amino acids', 'V-prova', A_, 'Met e Pro são apolares', 4, "lâmina 4; provas 2020 e 2021 (Gln, Met e Pro não formam grupo polar)",
    extra='Glutamine, with its side-chain amide, is polar uncharged, unlike methionine and proline.<br>Sulfur and a ring do not make a side chain polar.', itens=['Q0146', 'Q0038', 'L4'], lacuna=LAC_),
 ak('acidos', 1472426379400, 'A-aula', A_, 'Asp e Glu negativos', 6, "lâmina 6: polares negativos", itens=['L6']),
 ak('basicos', 1472426383267, 'A-aula', A_, 'Lys e Arg positivos', 5, "lâmina 5: polares positivos", itens=['L5']),
 ak('his-carga', 1472426393413, 'A-aula', A_, 'His sem carga em pH 7,4', 5, "lâminas 5 e 10: His positivo na classe, mas pKR 6,0", itens=['L5', 'L10']),
 au('soluveis', 'Even amino acids with a <b>nonpolar</b> side chain dissolve in water, because their α-amino and α-carboxyl groups are {{c1::charged}} at neutral pH', 'A-aula', A_, 'apolares também são solúveis', 6, "lâmina 6 (ATENÇÃO)",
    extra='The R group decides the class, not the solubility of the free amino acid.', itens=['L6'], lacuna=LAC_),
 au('propriedades', ORG('<b>Which amino acid</b><br><br>- smallest side chain, least steric hindrance: {{c1::glycine}}<br>- substituted α-amino group that kinks the chain: {{c1::proline}}<br>- side-chain pKa near 7, buffers and acts in active sites: {{c1::histidine}}<br>- SH that forms disulfide bridges: {{c1::cysteine}}'),
    'A-aula', A_, 'propriedades marcantes de cada aminoácido I', 5, "lista q2 (I, IV, V, VI)",
    extra='Cysteine\'s SH has a pKa of about 8.<br>Proline\'s ring locks its α-amino group.', itens=['F5-2'], organizador=True, lacuna=LAC_),
 au('propriedades2', ORG('<b>Which amino acid:</b><br><br>- small polar side chain with OH, in some active sites: {{c1::serine}}<br>- side chain with sulfur, neutral at every pH: {{c1::methionine}}<br>- side-chain pKa near 12, always positive, binds DNA phosphates: {{c1::arginine}}<br>- amide side chain that hydrolysis turns into aspartate: {{c1::asparagine}}'),
    'A-aula', A_, 'propriedades marcantes de cada aminoácido II', 5, "lista q2 (II, III, VII, VIII)",
    extra='Glutamine likewise becomes glutamate.', itens=['F5-2'], organizador=True, lacuna=LAC_),
 au('L-aminoacidos', '<b>Proteins</b> contain only {{c1::L}}-amino acids, and every standard one except {{c2::glycine}} has an asymmetric α carbon', 'A-aula', A_, 'proteínas usam L-aminoácidos', 7, "lâmina 7",
    extra="Glycine's R is a hydrogen, so its α carbon carries two identical groups and is not chiral.", itens=['L7'], lacuna=LAC_),
 au('incomuns', '<b>Unusual amino acids</b> such as 4-hydroxyproline, 5-hydroxylysine and γ-carboxyglutamate arise by {{c1::post-translational modification}} of standard residues', 'R-detalhe', A_, 'aminoácidos incomuns', 7, "lâmina 7",
    extra='Hydroxylation of proline and lysine needs vitamin C, as in collagen.<br>Desmosine, built from lysines, cross-links elastin.<br>Selenocysteine is the exception, inserted at a UGA codon.', itens=['L7'], lacuna=LAC_),
 ak('histamina', 1472426375356, 'A-aula', A_, 'histamina vem da histidina', 8, "lâmina 8: descarboxilação da His (mediador da inflamação)", itens=['L8']),
 ak('gaba', 1483845072442, 'A-aula', A_, 'GABA vem do glutamato', 8, "lâmina 8: neurotransmissores", itens=['L8']),
 sh(1792240362581, 'azul', A_, 'hormônios aminados vêm da tirosina', 8, "cópia NEBLI viva da AnKing 1461852700804: lâmina 8, tiroxina derivada da Tyr", itens=['L8']),
 # B2 — ionização e curvas (páginas 9-11)
 au('nt-diretos', 'Two <b>amino acids</b> act as neurotransmitters without modification: {{c1::glycine}} and {{c1::glutamate}}', 'A-aula', A_, 'glicina e glutamato neurotransmissores', 8, "lâmina 8",
    extra='GABA derives from glutamate and dopamine from tyrosine.', itens=['L8'], lacuna=LAC_),
 au('zwitterion', 'At <b>neutral pH</b> a free amino acid exists as a {{c1::zwitterion}}, carrying NH3+ and COO- at once with zero net charge', 'V-pilar', A_, 'zwitteríon em pH neutro', 9, "lâmina 9; Lehninger 3.1",
    extra='It behaves as a polyprotic acid: fully protonated in acid, fully deprotonated in base.<br>The uncharged form barely exists in water.', itens=['L9', 'LV3'], lacuna=LAC_),
 au('pka-alfa', 'In every <b>amino acid</b> the α-carboxyl has a pKa near {{c1::2}} and the α-amino near {{c1::9 to 10}}, so at pH 7 both groups are charged', 'V-pilar', A_, 'pKa dos grupos α', 9, "lâmina 10; Lehninger 3.1",
    extra='The carboxyl lost its proton long before pH 7, while the amino keeps it until about pH 9.<br>That is why the zwitterion predominates in the middle of the curve.', itens=['L9', 'L10'], lacuna=LAC_),
 ak('ph-baixo', 1554070331099, 'A-aula', A_, 'pH baixo protona tudo', 9, "lâmina 9: em pH ácido os grupos estão protonados", itens=['L9']),
 au('pka-r', ORG('<b>pKa</b> of ionizable side chains:<br><br>- Asp, Glu: about {{c1::4}}<br>- His: {{c1::6.0}}<br>- Cys: {{c1::8.4}}<br>- Tyr, Lys: about {{c1::10.5}}<br>- Arg: {{c1::12.5}}'),
    'A-aula', A_, 'pKa dos grupos R', 10, "lâmina 10 (tabela de pKas); lista q2",
    extra='α-Carboxyl pKa is about 2 and α-amino about 9 to 10.<br>Inside a protein the R pKa shifts with its surroundings.', itens=['L10', 'F10-1'], organizador=True, lacuna=LAC_),
 au('curva-glicina', 'On the <b>glycine</b> titration curve, the two flat buffering zones center on pKa 2.34 and 9.60, and the steep turning point between them, at pH 5.97, is the {{c1::isoelectric point}}',
    'V-pilar', A_, 'curva da glicina e pI', 10, "lâmina 10; lista q3 (alanina); Lehninger fig. 3-10",
    extra='Charge is +0.5 at the first pKa, 0 at the pI and −0.5 at the second pKa.<br>So glycine buffers well near 2.3 and 9.6, not at 7.4.<br><br>' + IMG('bq06-glicina.png'), itens=['L10b', 'LV1', 'F5-3'], lacuna=LAC_),
 au('tres-estagios', 'A titration curve with <b>three</b> buffering zones, like those of glutamate or histidine, shows that the amino acid has an {{c1::ionizable side chain}}',
    'A-aula', A_, 'curva de três estágios', 11, "lâmina 11; prova 2020 (forma do aspartato na curva)",
    extra='Histidine\'s middle zone sits at pH 6.0, near physiological pH.<br>Each plateau is one group losing its proton, in order of pKa.<br><br>' + IMG('bq06-histidina.png'), itens=['L11', 'Q0147'], lacuna=LAC_),
 # B3 — pI, proteínas e diagnóstico (páginas 12-15)
 au('aspartato', ORG('<b>Aspartate</b> net charge by pH (pKa 1.99, 3.90 and 9.90):<br><br>- pH 1: +1<br>- pH 3: {{c1::0}}<br>- pH 7: {{c1::−1}}<br>- pH 12: {{c1::−2}}'), 'A-aula', A_, 'carga do aspartato por pH', 11, "prova 2020; lista q4; caderno P1",
    extra='pI = (1.99 + 3.90)/2 ≈ 2.95.<br>Three groups titrate: α-COOH, side-chain COOH and α-NH3+.', itens=['F5-4', 'F13-1', 'F12-1'], organizador=True, lacuna=LAC_),
 ak('pi-def', 1554070429016, 'V-pilar', A_, 'pI = pH do zwitteríon', 12, "lâmina 12: pI é o pH de carga líquida zero", itens=['L12']),
 sh(1794532251861, 'azul', A_, 'Hb tampona pela histidina', 12, "nota NEBLI viva (04 pH e tampões): efeito tampão de proteínas (lâmina 12)", itens=['L12', 'F10-1']),
 au('calculo-pi', "An amino acid's <b>pI</b> is the {{c1::average}} of the two pKa values that flank its <u>zero-charge form</u>",
    'V-prova', A_, 'cálculo do pI', 13, "lâmina 13; lista q4; discursivas compostas",
    extra='Glycine: (2.34 + 9.60)/2 = 5.97.<br>Aspartate: (1.99 + 3.90)/2 ≈ 2.95, using the two carboxyls.<br>At its pI an amino acid buffers poorly, far from both pKas.', itens=['L13', 'F5-4', 'F16-1'], lacuna=LAC_),
 au('migracao', 'In <b>electrophoresis</b> at a pH above its pI (isoelectric point), an amino acid or protein is negatively charged and moves toward the {{c1::anode}}',
    'V-prova', A_, 'acima do pI vai para o polo +', 13, "prova 2024 (alanina em pH 9,8); respostas compostas; Lehninger 3.1",
    extra='Below its pI it is positive and moves to the cathode (−).<br>The farther the pH from the pI, the larger the charge.<br>Alanine (pI about 6) at pH 9.8 runs to the + pole.', itens=['LV2', 'F15-1', 'F17-1'], lacuna=LAC_),
 au('pi-proteina', 'A protein\'s <b>pI</b> reflects its balance of acidic (Asp, Glu) and basic (Lys, Arg, His) residues, so a protein rich in Asp and Glu has a {{c1::low}} pI', 'A-aula', A_, 'pI da proteína pela composição', 14, "lâmina 14 (albumina sérica)",
    extra='Serum albumin, with 97 Asp + Glu against 81 Lys + Arg, has a pI near 4.9.<br>Histones, rich in Lys and Arg, have a high pI.', itens=['L14'], lacuna=LAC_),
 au('carga-proteinas', ORG('Charge at <b>blood pH 7.4</b>, set by pH versus pI:<br><br>- albumin, pI 4.9: {{c1::negative}}<br>- hemoglobin, pI 7.1: {{c1::nearly neutral}}<br>- histones, pI 10.8: {{c1::positive}}'), 'A-aula', A_, 'carga de proteínas em pH 7,4', 14, "lâmina 14; lista de proteínas q2",
    extra='Charge follows pH relative to the pI.<br>Positive histones bind the negative phosphates of DNA.', itens=['L14'], organizador=True, lacuna=LAC_),
 au('eletroforese', 'Serum protein <b>electrophoresis</b> separates albumin and the globulins by {{c1::charge}}, so a disease that changes one fraction shows up as an altered band pattern',
    'A-aula', A_, 'eletroforese de proteínas séricas no diagnóstico', 15, "lâmina 15",
    extra='At the alkaline pH of the run, albumin, with the lowest pI, travels farthest toward the + pole.<br>Gamma globulins stay closest to the − pole.<br><br>' + IMG('bq06-eletroforese.png'), itens=['L15'], lacuna=LAC_),
 # B4 — ligação peptídica (página 16)
 ak('ligacao-peptidica', 1554077765117, 'V-pilar', A_, 'carboxila α com amino α', 16, "lâmina 16", itens=['L16']),
 au('residuo', 'A <b>peptide bond</b> forms by condensation of two amino acids, and what remains of each one in the chain is called a {{c1::residue}}', 'A-aula', A_, 'condensação e resíduo', 16, "lâmina 16; lista q5",
    extra='Water is released at each bond.<br>The chain keeps a free α-amino group at the N-terminus and a free α-carboxyl at the C-terminus.', itens=['L16'], lacuna=LAC_),
 au('rigida', 'The <b>peptide bond</b> between the carbonyl carbon and the nitrogen does not rotate because of its partial {{c1::double-bond}} character, so the chain turns only around the bonds of the <u>α carbon</u>', 'A-aula', A_, 'ligação peptídica rígida', 16, "lista q5 (ligações que giram)",
    extra='Resonance with the carbonyl group keeps the six atoms around the bond in one plane.', itens=['F5-5'], lacuna=LAC_),
 au('pi-peptideo', 'In the <b>peptide</b> Ala-Cys-Asp-Val-Cys-Val-Ala with a disulfide between its two Cys, only the terminal α groups and the {{c1::Asp}} side chain ionize, so its pI is about 3.1',
    'V-prova', A_, 'pI de peptídeo', 16, "discursivas compostas (q-0345, q-0340)",
    extra='Both Cys are in a disulfide, so they do not ionize.<br>pI ≈ (2.35 + 3.90)/2 ≈ 3.1 and the net charge at pH 5 is −1.', itens=['Q0345', 'F16-1'], lacuna=LAC_),
 au('glutationa', 'In <b>glutathione</b>, Glu binds Cys through its side-chain {{c1::γ}}-carboxyl, so the bond is not an ordinary α peptide bond', 'A-aula', A_, 'ligação γ-glutamil da glutationa', 16, "discursiva composta (q-0340)",
    extra='Ribosomes make only α peptide bonds.<br>The γ link also makes glutathione resistant to common peptidases.', itens=['Q0340'], lacuna=LAC_),
]

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude + seções inteiras do recurso (busca/secoes-tema.txt)
CARDS += [
 au('rpe-siglas', ORG('<b>Amino acid abbreviations</b> that look alike:<br><br>- asparagine: {{c1::Asn}}<br>- aspartate: {{c1::Asp}}<br>- glutamine: {{c1::Gln}}<br>- glutamate: {{c1::Glu}}'), 'R-detalhe', A_, 'siglas parecidas', 3, "lâmina 3",
    extra='One-letter codes: Asn N, Asp D, Gln Q and Glu E.<br>The amides (Asn, Gln) are polar uncharged, the acids (Asp, Glu) negatively charged.', itens=['L3'], organizador=True, lacuna=LAC_),
 ak('rpe-glicina-aquiral', 1554069225449, 'A-aula', A_, 'glicina não é quiral', 7, "lâmina 7 (seção MCAT UWorld Amino Acids)", itens=['L7']),
 ak('rpe-anfotero', 1554069794495, 'A-aula', A_, 'forma anfótera', 9, "lâmina 9: forma anfótera ou zwitteriônica (seção MCAT Amino Acids)", itens=['L9']),
 au('rpe-meia-ionizacao', 'When the <b>pH equals the pKa</b> of a group, {{c1::half}} of its molecules are ionized, so the titration curve is flattest there', 'V-pilar', A_, 'pH = pKa, metade ionizada', 10, "lâminas 10-11; lista q3 b-e",
    extra='Each flat buffering zone is centered on one pKa and spans about 1 pH unit on each side.<br>In alanine, half of the carboxyls are ionized at pK1 and half of the amino groups at pK2.', itens=['L10'], lacuna=LAC_),
 au('rpe-etapas-titulacao', 'As OH- is added to <b>glycine</b>, the first group to lose its proton is the {{c1::α-carboxyl}}, giving the neutral zwitterion at the pI', 'V-pilar', A_, 'ordem das desprotonações', 10, "lâminas 9-11; resumo de veterano",
    extra='A carboxyl is a stronger acid than an ammonium, so it goes first (pKa 2.34 against 9.60 for the α-NH3+).<br>Each deprotonation gives one flat buffering zone.<br>An ionizable side chain adds a third step.', itens=['L9', 'F10-1'], lacuna=LAC_),
 au('rpe-carga-curva', ORG('<b>Glycine</b> net charge along its titration curve:<br><br>- pH = pK1: {{c1::+0.5}}<br>- pH = pI: {{c1::0}}<br>- pH = pK2: {{c1::−0.5}}<br>- end of the curve: −1'), 'A-aula', A_, 'carga ao longo da curva', 10, "lista q3a",
    extra='Each pK is the midpoint of one deprotonation.<br>The charge falls by one unit per group, from +1 at the start to −1 at the end.<br><br>' + IMG('bq06-glicina.png'), itens=['F5-3'], organizador=True, lacuna=LAC_),
 au('rpe-aspartato-forma', '<b>Aspartate</b> with both carboxyls protonated and the amino group protonated (net +1) predominates only below pH {{c1::2}}', 'A-aula', A_, 'forma do aspartato antes do 1º equivalente', 11, "prova 2020 q6; q-0147; lista q4",
    extra='That is the stretch before the first equivalent of OH-, below pK1 1.99.<br>The net charge is 0 from 1.99 to 3.90, −1 up to 9.90 and −2 above it.<br>The figure shows glutamate, the other acidic amino acid, with the same three stages at 2.19, 4.25 and 9.67.<br><br>' + IMG('bq06-glutamato.png'), itens=['Q0147', 'F5-4'], lacuna=LAC_),
 au('rpe-imidazol', 'A side-chain <b>imidazole ring</b> with a pKa of 6 to 7 gives up or takes back a proton near body pH, so {{c1::histidine}} is the main buffering residue of proteins', 'V-pilar', A_, 'imidazol da His tampona', 12, "lâmina 12; Lehninger 3.1",
    extra='A protonated ring releases H+ when the pH rises.<br>A deprotonated ring takes H+ back when the pH falls.<br>Hemoglobin buffers blood this way.', itens=['L12'], lacuna=LAC_),
 au('rpe-pka-proteina', 'Inside a <b>protein</b>, the pKa of a side chain shifts with the local {{c1::polarity}}, water exclusion and hydrogen bonds around it', 'A-aula', A_, 'pKa muda dentro da proteína', 12, "lâmina 12; resumo de veterano Aula 3",
    extra='Free amino acids barely buffer blood.<br>In a protein the shifted pKa of a side chain, like histidine, can fall near pH 7.4.', itens=['F10-1', 'L12'], lacuna=LAC_),
 au('rpe-pi-tampona-mal', 'An <b>amino acid</b> resists pH changes least at its {{c1::isoelectric point}}', 'A-aula', A_, 'no pI tampona mal', 13, "lâmina 13 (relação entre pI e tamponamento)",
    extra='The pI lies between the two pKas, far from both.<br>Buffering is best within about 1 pH unit of a pKa.<br>Glycine buffers near 2.3 and 9.6, not at its pI of 5.97.', itens=['L13'], lacuna=LAC_),
 au('rpe-pi-basico', 'For a basic amino acid like <b>histidine</b>, the zero-charge form lies between the side-chain pKa and the α-NH3+ pKa, so its pI is about {{c1::7.6}}', 'V-prova', A_, 'pI de aminoácido básico', 13, "lâminas 11 e 13",
    extra='The pI averages those two pKas, (6.0 + 9.17)/2, about 7.6.<br>Acidic amino acids average their two lowest pKas, basic ones their two highest.<br>Lysine gives (9.06 + 10.54)/2, about 9.8.<br><br>' + IMG('bq06-histidina.png'), itens=['L13', 'L11'], lacuna=LAC_),
 au('rpe-alanina-pi', '<b>Alanine</b>, like glycine, has no ionizable side chain, so its pI is about {{c1::6}}', 'A-aula', A_, 'pI da alanina', 13, "prova 2024 q9",
    extra='pI = (2.35 + 9.87)/2, about 6.1.<br>At pH 9.8 alanine is above its pI, so it is negative and runs to the anode (+).', itens=['F15-1'], lacuna=LAC_),
 au('rpe-fracoes', '<b>Serum protein</b> band nearest the anode (+) at the alkaline pH of the run: {{c1::albumin}}', 'R-detalhe', A_, 'ordem das frações séricas', 15, "lâmina 15",
    extra='Albumin has the lowest pI, so it is the most negative at that pH.<br>The order toward the cathode (−) is α1, α2, β and γ globulins.<br>Gamma globulins stay nearest the application point.', itens=['L15'], lacuna=LAC_),
 ak('rpe-apolar-interior', 1554076676784, 'A-aula', A_, 'apolares no interior da proteína', 14, "resumo de veterano Aula 3 (seção MCAT Proteins and Amino Acids)", itens=['F10-1']),
 au('rpe-gsh-pi', 'In <b>glutathione</b>, the glutamate side-chain carboxyl is used in the γ bond, so the zero-charge form lies between the two free carboxyls and its pI is {{c1::2.5}}', 'A-aula', A_, 'pI da glutationa', 16, "prova composta, glutationa b (gabarito oficial 2,5)",
    extra='The two free carboxyls have pKa 2.1 and 2.9, and their average is the pI.<br>The side-chain pKa of 4.0 is not used.<br>The other free groups are the cysteine SH (8.3) and the α-NH3+ (10.4).', itens=['Q0340', 'F16-1'], lacuna=LAC_),
 au('rpe-gsh-eletroforese', ORG('<b>Glutathione</b> (pI 2.5) on an electrophoresis strip:<br><br>- pH 2.5: {{c1::does not move}}<br>- pH 12: moves to the {{c1::anode}}'), 'A-aula', A_, 'eletroforese da glutationa', 16, "prova composta, glutationa c",
    extra='At its pI the net charge is zero, so there is no migration.<br>At pH 4 the charge is −1 and at pH 12 it is −3, so it runs farther at pH 12.', itens=['F16-1', 'F17-1'], organizador=True, lacuna=LAC_),
 au('rpe-hepta-carga', 'At pH 5, above its pI of 3.1, the <b>heptapeptide</b> Ala-Cys-Asp-Val-Cys-Val-Ala with a disulfide has a net charge of {{c1::−1}}', 'A-aula', A_, 'carga do heptapeptídeo em pH 5', 16, "prova composta (q-0345)",
    extra='The charges are +1 from α-NH3+, −1 from the C-terminal COO- and −1 from Asp.<br>Both Cys sit in the disulfide and stay neutral.', itens=['Q0345'], lacuna=LAC_),
 au('rpe-etapas-peptidica', 'A <b>peptide bond</b> forms by condensation, in which a carboxyl and an amino group release {{c1::water}}', 'A-aula', A_, 'etapas da ligação peptídica', 16, "lâmina 16; resumo de veterano",
    extra='In the cell the ribosome catalyzes this step.<br>The new carbon-nitrogen bond is partly double, so it cannot rotate.<br>The chain turns only at the α carbons.', itens=['L16', 'F5-5'], lacuna=LAC_),
]

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): propostas em arquivos-trabalho/revisao-bioquimica-uc01-2026-11-14/bq06.json,
# decisões em aplicado-bq06.json. Retirar = sair do spec (o instalador suspende com NEBLI::retirado::<retirado-motivos.json>).
BQR_ = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
BQR_RETIRAR = {"rpe-etapas-peptidica", "rpe-fracoes", "rpe-meia-ionizacao", "rpe-alanina-pi", "rpe-glicina-aquiral"}
CARDS = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += [
 sh(1794532249760, 'azul', A_, 'pH = pKa: metade ionizada', 10, "nota NEBLI viva (04 pH e tampões, aula dona do pH = pKa): cada zona plana da curva do aminoácido centra num pKa", itens=['L10']),
 ak('bqr-catecolaminas', 1472426367341, 'A-aula', A_, 'Phe e Tyr precursores de catecolaminas', 8, "lâmina 8 (outras funções: dopamina, tiroxina derivada da Tyr)", itens=['L8'],
    extra_add='Dopamine, norepinephrine and epinephrine are catecholamines.<br>Tyrosine also gives the thyroid hormones.'),
 ak('bqr-triptofano', 1472426371617, 'A-aula', A_, 'Trp precursor de serotonina e niacina', 8, "lâmina 8 (aminoácido como precursor de neurotransmissor); AnKing HY1 um pouco além da lâmina (F-20261114-CLAUDE-01)", itens=['L8'],
    fields_override={'Extra': 'Serotonin synthesis from tryptophan needs the cofactor tetrahydrobiopterin (BH<sub>4</sub>).'}),
 ak('bqr-essenciais', 1472426412384, 'A-aula', A_, 'os aminoácidos essenciais', 3, "HY além da lâmina (F-20261114-CLAUDE-01: “pode puxar alguns hy que vão valer a pena”): a aula apresenta os 20 aminoácidos (lâmina 3, lista q1) e os essenciais voltam na dieta e no metabolismo", itens=['L3']),
]
_BQR_EXTRA_ADD = {
 'gaba': 'Glutamate decarboxylase, which needs vitamin B6, removes the α-carboxyl of glutamate.<br>GABA comes from glutamate, not glutamine.',
 'rpe-apolar-interior': 'It is the main force behind the compact fold of a protein: an effect of the water around it, not an attraction between nonpolar groups.',
}
_BQR_EXTRA = {
 'pi-peptideo': "Both Cys are in a disulfide, so they do not ionize.<br>Asp's α-carboxyl (1.99) sits in a peptide bond and does not count.<br>pI ≈ (2.35 + 3.90)/2 ≈ 3.1 and the net charge at pH 5 is −1.",
 'rpe-pka-proteina': 'In a protein the shifted pKa of a side chain, like histidine, can fall near pH 7.4.<br>Typical ranges in proteins: His 6.0 to 7.4, Asp and Glu 4.0 to 5.5, C-terminal COOH 3.5 to 4.0, N-terminal NH3+ 7.6 to 9.0.',
 'pi-def': '<div>The charges cancel out to make a neutral molecule.</div><br>Strictly, the pI is the pH of zero average net charge, where the zwitterion predominates.',
}
_BQR_TEXT = {'nt-diretos': 'Among the <b>amino acids</b>, {{c1::glycine}} and {{c1::glutamate}} act as neurotransmitters without modification'}
for _c in CARDS:
    if _c["key"] in _BQR_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + _BQR_EXTRA_ADD[_c["key"]]
    if _c["key"] in _BQR_EXTRA:
        _c["extra"] = _BQR_EXTRA[_c["key"]]
    if _c["key"] in _BQR_TEXT:
        _c["text"] = _BQR_TEXT[_c["key"]]
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha de abrangência acrescentada ao Extra sem apagar o original"} for k in list(_BQR_EXTRA_ADD) + ['bqr-catecolaminas']})
REESCRITA_MOTIVOS.setdefault('bqr-triptofano', {})['Extra'] = "F-20261113-CLAUDE-09: clínica tirada do Extra (pacientes com deficiência de di-hidrobiopterina redutase); fica só o cofator BH4 da síntese"
REESCRITA_MOTIVOS.setdefault('pi-def', {})['Extra'] = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): nota sobre uma figura que não está na nota tirada; definição estrita do pI (carga líquida média zero, lâmina 12) acrescentada"

finalizar(CARDS, HERE, BUSCA)
next((c for c in CARDS if c['key'] == 'rpe-glicina-aquiral'), {})['extra'] = 'Its side chain is a hydrogen, so the α carbon carries two identical groups.'

_FIX = {'basicos': '<div>The amino acids {{c1::lysine}} and {{c1::arginine}} are <u>positively</u> charged at body pH (<i>basic</i>) </div>', 'acidos': '<div>The amino acids {{c1::aspartate}} and {{c1::glutamate}} are <u>negatively</u> charged at body pH (<i>acidic</i>)</div>', 'gaba': '<div>{{c1::γ-aminobutyric acid}} (GABA) is a <u>neurotransmitter</u> derived from the <b>amino acid</b> {{c2::glutamate}}</div>', 'ph-baixo': 'A {{c2::low}}&nbsp;<b>pH</b> will cause amino acids to be {{c1::fully protonated}}.', 'pi-def': '{{c1::Isoelectric point}} (pI) is the&nbsp;<i>pH</i>&nbsp;at which an amino acid is in {{c2::zwitterion}}&nbsp;form.'}
_FIXM = {'basicos': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'acidos': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'gaba': 'formatação e sigla tiradas de dentro da lacuna (MODELOS C1, B4); sentido igual', 'ph-baixo': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'pi-def': 'sigla tirada de dentro da lacuna e formatação fora (MODELOS B4, C1); sentido igual'}
for _k, _v in _FIX.items():
    next((c for c in CARDS if c['key'] == _k), {})['text'] = _v
    REESCRITA_MOTIVOS.setdefault(_k, {})['Text'] = _FIXM[_k]

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"rpe-imidazol": "ganho: aqui a His tampona pelo imidazol; em histamina ela é precursora", "rpe-pi-tampona-mal": "ganho: aqui o pI é onde o tampão falha; em curva-glicina é o ponto de virada da curva", }  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next((c for c in CARDS if c["key"] == _k), {})["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq06-glutamato.png": "lâmina 11: curva de titulação do glutamato em três estágios (pK1 2,19, pKR 4,25, pK2 9,67) com as formas iônicas", "bq06-glicina.png": "lâmina 10: curva de titulação da glicina com pK1 2,34, pK2 9,60, pI 5,97 e as zonas de tampão", "bq06-histidina.png": "lâmina 11: curva de titulação da histidina em três estágios (pK 1,82, 6,0 e 9,17)", "bq06-eletroforese.png": "lâmina 15: fita de eletroforese de proteínas séricas com albumina perto do polo + e globulinas até o polo −"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "aminoácido: estrutura, classes pelo R, ionização, curvas, pI e ligação peptídica", "centrais": [["estrutura", "estrutura-geral", "classes", "met-pro", "propriedades"], ["ionização", "zwitterion", "pka-alfa", "curva-glicina"], ["pI", "pi-def", "calculo-pi", "rpe-pi-basico", "rpe-etapas-titulacao", "rpe-imidazol", "migracao", "pi-peptideo"], ["peptídica", "ligacao-peptidica"]], "exemplos": ["eletroforese"], "outras_aulas": ["níveis de estrutura e ponte S-S (08 Proteínas I)", "cromatografia (11 Purificação)", "Hb e efeito Bohr (12-13)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# formatação final independente (15/11, gate 12): correções do revisor de formatação (texto, extra); None = não mexe
FMTFINAL = {"nt-diretos": ["Of the protein amino acids, the main <b>excitatory</b> neurotransmitter is {{c1::glutamate}} and a major <b>inhibitory</b> one in the spinal cord is {{c1::glycine}}", "Both act as they are, with no conversion step.<br>GABA derives from glutamate and dopamine from tyrosine."]}  # glicina e glutamato juntos em c1 admitiam aspartato (MODELOS B2)
for _c in CARDS:
    if _c["key"] in FMTFINAL:
        _t, _x = FMTFINAL[_c["key"]]
        if _t: _c["text"] = _t
        if _x is not None: _c["extra"] = _x
