# Especificação — 05 Estrutura de lipídeos (UC01 P1, Bioquímica; 41 lâminas, Prof. Alexandre Bruni-Cardoso; sem SDR). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {'sh-1794524859996': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524864610': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524864019': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524862638': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524862044': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524861713': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524870311': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524860987': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524860392': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524860688': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524859601': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1791729321012': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524863342': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524862938': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794507375315': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524861393': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'ester': {'Extra': 'crédito da foto (Wikimedia) tirado de baixo da imagem e largura responsiva (MEMORY §5); figura igual'}, 'colesterol-precursor': {'Extra': 'figura de 326 px fixos ilegível no celular e crédito embaixo retirados (MEMORY §5); linha da lâmina 38 no lugar'}, 'cerebrosideo': {'Extra': 'quebra de linha final removida pela limpeza do build; conteúdo igual'}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq05-20261112a"
SHORT = "bq05"
LESSON = "2026-uc01-bioquimica-05-estrutura-lipideos"
DECK = "NEBLI::UC01::P1::Bioquímica::05 Estrutura de lipídeos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
MEDIA = {f: f"img/{f}" for f in ("bq05-calorimetria.png", "bq05-colesterol.png")}
IMG = lambda f: f'<img src="{f}" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (12/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = []  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-bq05"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: fatty acid, unsaturated, cis double bond, trans fat, omega-3, triacylglycerol, triglyceride, lipoprotein, chylomicron, phospholipid, sphingolipid, ceramide, sphingomyelin, ganglioside, Tay-Sachs, micelle, lipid bilayer, cholesterol membrane fluidity, amphipathic, hydrophobic effect, liposome, melting point, essential fatty acid, glycolipid, GM1, cholera toxin, ester bonds, HDL, VLDL) e nos acervos externos, mais 16 consultas por significado com notas NEBLI vivas (BC03, Fisio 07, UC08); nenhum card cobra esta relação do item")

CARDS = [
 # B1 — o que é lipídio (lâminas 3-8)
 au('definicao', 'A <b>lipid</b> is defined by its <u>low solubility in water</u> and high solubility in {{c1::organic solvents}}, not by a shared chemical structure', 'V-pilar', A_, 'lipídio se define pela solubilidade', 5, "lâminas 3 e 5; lista q1",
    extra='Typical solvents: methanol and chloroform.<br>Roles: energy store, membranes, enzyme cofactors, electron carriers, hormone precursors and messengers.', itens=['L5', 'L3', 'F3-1'], lacuna=LAC_),
 sh(1794524861393, 'verde', A_, 'efeito hidrofóbico', 6, "nota NEBLI viva (BC03): liberar a água ordenada dirige a agregação (lâminas 6 e 33)", itens=['L6', 'L33']),
 sh(1794507375315, 'azul', A_, 'fosfolipídio anfipático', 7, "nota NEBLI viva: cabeça polar e cauda apolar (lâminas 7 e 24)", itens=['L7', 'L24']),
 au('onde-estao', ORG('<b>Where lipids are found:</b><br><br>- adipose tissue: {{c1::triacylglycerols}}<br>- membranes: {{c1::phospholipids}} and cholesterol<br>- plasma: steroids and free fatty acids'), 'A-aula', A_, 'localização dos lipídios', 8, "lâmina 8",
    extra='Triacylglycerols are neutral storage lipids.<br>Phospholipids are amphiphilic membrane lipids.', itens=['L8', 'L3'], organizador=True, lacuna=LAC_),
 # B2 — ácidos graxos (lâminas 9-16)
 au('numeracao', 'In fatty acid names, <b>Δ</b> positions count from the {{c1::carboxyl}} carbon, while <b>ω</b> (omega) positions count from the {{c1::methyl}} end', 'V-pilar', A_, 'numeração Δ × ω', 10, "lâminas 9, 10 e 14; discursiva (palmítico × linoleico)",
    extra='A fatty acid is a carboxylic acid with a hydrocarbon tail, saturated or not.<br>Linoleic acid, 18:2Δ9,12, is ω-6: counted from the methyl end, its nearest double bond starts at carbon 6.', itens=['L10', 'L9', 'L14', 'F15-1'], lacuna=LAC_),
 ak('nomenclatura', 1475896613407, 'A-aula', A_, '18:2 (9,12) = 18 C, 2 duplas', 10, "lâminas 10-11: notação C:duplas e posições", itens=['L10', 'L11']),
 au('ag-comuns', ORG('<b>Common fatty acids</b> (carbons : double bonds):<br><br>- 16:0: {{c1::palmitic}}<br>- 18:0: stearic<br>- 18:1 Δ9: {{c1::oleic}}<br>- 18:2 Δ9,12 (<b>ω-6</b>): {{c1::linoleic}}<br>- 18:3 Δ9,12,15 (<b>ω-3</b>): {{c1::α-linolenic}}'), 'A-aula', A_, 'ácidos graxos comuns', 11, "lâminas 11 e 14; lista q5; q-0341",
    extra='Saturated chains are straight.<br>Each cis double bond adds a kink.<br>Arachidonic acid is 20:4.', itens=['L11', 'L14', 'Q0341'], organizador=True, lacuna=LAC_),
 au('omega3', '<b>α-Linolenic acid</b>, 18:3Δ9,12,15, has 18 carbons and its last double bond at Δ15, so counted from the methyl end its first double bond is at carbon {{c1::3}}', 'A-aula', A_, 'o que é ômega-3', 14, "lâmina 14; lista q2",
    extra='That makes it an ω-3 (omega-3) fatty acid.<br>Linoleic acid, 18:2Δ9,12, is ω-6 by the same count.<br>Humans cannot make either one, so both come from the diet.', itens=['L14'], lacuna=LAC_),
 ak('essenciais', 1475896598992, 'A-aula', A_, 'linoleico e linolênico são essenciais', 14, "lâmina 14; resumo de veterano (ω-3 e ω-6 vêm da dieta)", itens=['F63-1', 'L14']),
 sh(1794524862938, 'verde', A_, 'cis dobra, insaturado e curto = mais fluido', 12, "nota NEBLI viva (BC03): lâmina 12; provas 2024/2026; lista q13", itens=['L12', 'Q0082', 'Q0331', 'F3-6', 'F14-1', 'F11-1']),
 au('ponto-fusao', 'Straight <b>saturated</b> chains pack tightly, so the longer and more saturated a fatty acid, the higher its {{c1::melting point}}', 'V-prova', A_, 'comprimento e saturação elevam o ponto de fusão', 12, "lâminas 12 e 19; prova 2021 q22-23; lista q3-4",
    extra='Each cis double bond lowers it by loosening van der Waals contacts.<br>At 25 °C beef fat is solid, butter soft and olive oil liquid.', itens=['F10-1', 'Q0331', 'F3-2', 'L19', 'L12'], lacuna=LAC_),
 au('calorimetria', 'In this <b>calorimetry</b> of three membranes, the one whose gel-to-fluid peak comes at the lowest temperature has shorter and more {{c1::unsaturated}} tails<br><br>' + IMG('bq05-calorimetria.png'), 'A-aula', A_, 'leitura da calorimetria', 13, "lâmina 13 (exercício em aula)",
    extra='Each peak marks the gel-to-fluid transition.<br>The lowest peak (about 20 °C) is the most fluid membrane.<br>The highest (about 75 °C) has longer, more saturated tails.', itens=['L13'], lacuna=LAC_),
 sh(1794524863342, 'azul', A_, 'homeoviscose bacteriana', 13, "nota NEBLI viva (BC03): q-0348 e discursiva composta q4", itens=['Q0348']),
 ak('cis-natural', 1475896621858, 'A-aula', A_, 'duplas naturais são cis', 15, "lâmina 15; Lehninger 10.1", itens=['LV2']),
 au('trans', '<b>Trans</b> fatty acids are not made by plants and come mainly from {{c1::partial hydrogenation}} of vegetable oils, which is why they turn up in fried foods and margarine', 'A-aula', A_, 'gordura trans', 15, "lâminas 15, 16 e 22; Lehninger 10.1",
    extra='Their trans double bond keeps the chain straight, so they pack like saturated fats and stiffen membranes.<br>They replace cis fatty acids in membranes and resist degradation.<br>Ruminants make small amounts in the rumen.', itens=['L15', 'L16', 'L22', 'LV2'], lacuna=LAC_),
 ak('trans-fluidez', 1475896627341, 'A-aula', A_, 'trans diminui a fluidez', 15, "lâmina 15: trans substitui insaturados da membrana", itens=['L15']),
 # B3 — triacilgliceróis e lipoproteínas (lâminas 17-22)
 au('armazenamento-membrana', 'Fatty-acid lipids split into <b>neutral</b> storage lipids, the {{c1::triacylglycerols}}, and <b>amphiphilic</b> membrane lipids, the {{c1::glycerophospholipids}} and sphingolipids', 'A-aula', A_, 'armazenamento × membrana', 17, "lâminas 17, 23 e 27",
    extra='Storage lipids sit in adipocyte droplets.<br>Membrane lipids have a polar head and apolar tails.', itens=['L17'], lacuna=LAC_),
 ak('ester', 1475896650810, 'A-aula', A_, 'ligação éster no triacilglicerol', 18, "lâmina 18: 3 ácidos graxos + glicerol", itens=['L18']),
 au('tag-reserva', '<b>Fat</b> stores more energy than glycogen because its carbons are more {{c1::reduced}} and it is stored without {{c1::water}}', 'V-pilar', A_, 'vantagens do TAG como reserva', 18, "lâmina 18; lista q6; Lehninger 10.1",
    extra='1 g of triacylglycerol yields more than twice the energy of 1 g of carbohydrate.<br>Glycogen carries about 2 g of water per gram.<br>Fat under the skin also insulates.', itens=['L18', 'F3-3', 'LV1'], lacuna=LAC_),
 au('lipoproteina-estrutura', 'In a <b>lipoprotein</b>, the hydrophobic <u>core</u> holds {{c1::triacylglycerols}} and {{c1::cholesteryl esters}}, shielded by a surface of phospholipids, cholesterol and apolipoproteins', 'A-aula', A_, 'estrutura da lipoproteína', 20, "lâmina 20; questão de estudo 8",
    extra='Lipids are hydrophobic, so they cross the plasma only wrapped this way.<br>Apolipoproteins are the carrier proteins.', itens=['L20'], lacuna=LAC_),
 au('lipoproteinas', ORG('<b>Lipoproteins</b> by route:<br><br>- dietary fat, intestine → lymph → tissues: {{c1::chylomicron}}<br>- triacylglycerol from liver → tissues: {{c1::VLDL}}<br>- left after triacylglycerol is removed, rich in cholesterol: {{c1::LDL}}<br>- cholesterol from tissues → liver: {{c1::HDL}}'), 'V-pilar', A_, 'lipoproteínas por rota', 21, "lâmina 21",
    extra='VLDL, LDL and HDL are very low, low and high density lipoproteins.<br>Losing triacylglycerol makes the particle denser, so VLDL becomes LDL.', itens=['L21'], organizador=True, lacuna=LAC_),
 sh(1791729321012, 'azul', A_, 'ácido graxo livre na albumina', 20, "nota NEBLI viva: transporte de ácidos graxos livres (Lehninger 10.1)", itens=['LV3']),
 # B4 — lipídios de membrana (lâminas 23-31, 41)
 sh(1794524859601, 'verde', A_, 'classes de lipídios de membrana', 24, "nota NEBLI viva (BC03): fosfolipídios, esteróis, glicolipídios", itens=['L24', 'L39']),
 au('c1-c2', 'In a <b>glycerophospholipid</b>, the <u>kinked, unsaturated</u> fatty acid is usually attached to carbon {{c1::2}} of glycerol', 'R-detalhe', A_, 'C1 saturado, C2 insaturado', 25, "lâmina 25",
    extra='Carbon 1 usually carries a saturated chain of 16 to 18 carbons.<br>Carbon 2 carries an unsaturated one of 18 to 20 carbons.<br>That kinked tail keeps most membrane phospholipids fluid.', itens=['L25'], lacuna=LAC_),
 au('acido-fosfatidico', 'All <b>glycerophospholipids</b> derive from {{c1::phosphatidic acid}}, and each takes its name from the <u>alcohol</u> esterified to the phosphate: choline, serine, ethanolamine, glycerol or inositol', 'A-aula', A_, 'cabeças dos glicerofosfolipídios', 26, "lâmina 26; lista q7; Lehninger 10.2",
    extra='Choline gives phosphatidylcholine, serine gives phosphatidylserine.<br>Cardiolipin joins two phosphatidic acids through one glycerol.', itens=['L26', 'LV4', 'F3-4'], lacuna=LAC_),
 sh(1794524860688, 'azul', A_, 'fosfatidilcolina é o mais abundante', 26, "nota NEBLI viva (BC03): lâmina 26", itens=['L26']),
 au('ceramida', 'In <b>sphingolipids</b>, sphingosine replaces glycerol, and a fatty acid joined to its amino group by an amide bond forms {{c1::ceramide}}', 'V-pilar', A_, 'esfingosina + AG = ceramida', 28, "lâmina 28; lista q7",
    extra='Ceramide is the parent of all sphingolipids, which are broken down in lysosomes.<br>Sphingomyelin, ceramide with phosphocholine, is abundant in the myelin sheath.', itens=['L28', 'F3-4', 'L29'], lacuna=LAC_),
 sh(1794524860392, 'azul', A_, 'esfingomielina = ceramida + fosfocolina', 29, "nota NEBLI viva (BC03): lâmina 29", itens=['L29']),
 ak('cerebrosideo', 1476154217912, 'A-aula', A_, 'ceramida + açúcar = cerebrosídeo', 29, "lâmina 29: glicoesfingolipídios", itens=['L29']),
 sh(1794524860987, 'azul', A_, 'gangliosídeo', 29, "nota NEBLI viva (BC03): lâminas 29 e 31", itens=['L29']),
 sh(1794524870311, 'azul', A_, 'grupos ABO são oligossacarídeos', 30, "nota NEBLI viva (BC03): lâmina 30", itens=['L30']),
 ak('tay-sachs', 1476154248876, 'A-aula', A_, 'Tay-Sachs: falta hexosaminidase A', 31, "lâmina 31", itens=['L31']),
 au('glicolipidio-receptor', '<b>Glycolipids</b> on the outer face of the membrane carry sugar chains that bind bacterial toxins, as cholera toxin binds the ganglioside {{c1::GM1}}', 'A-aula', A_, 'glicolipídio como receptor de bactéria', 41, "lâmina 41 e correlação clínica da lista; Lehninger 10.2",
    extra='GM1 is a ganglioside, a glycolipid with sialic acid.<br>Their sugar chains face outward and act as recognition sites for adhesins and toxins.', itens=['L41', 'F3-8', 'LV5'], lacuna=LAC_),
 # B5 — agregados, membrana e colesterol (lâminas 32-38)
 sh(1794524861713, 'verde', A_, 'uma cauda = micela, duas caudas = bicamada', 32, "nota NEBLI viva (BC03): lâminas 32 e 34; q-0342", itens=['L32', 'L34', 'Q0342', 'F16-1', 'L39']),
 sh(1794524862044, 'azul', A_, 'bicamada fecha e se ressela', 34, "nota NEBLI viva (BC03): vesícula autosselante (lâmina 34)", itens=['L34']),
 au('lipossomo', 'A closed <b>bilayer</b> vesicle made in the lab, a {{c1::liposome}}, can carry drugs, enzymes or nucleic acids into cells', 'A-aula', A_, 'lipossomo como veículo', 34, "lâmina 34; q-0342 (nanopartícula da vacina de mRNA)",
    extra='It holds water inside, unlike a micelle.<br>The lipid nanoparticle of mRNA vaccines is liposome-like and uses DSPC (distearoylphosphatidylcholine), a two-tailed lipid.', itens=['L34', 'Q0342', 'F3-6'], lacuna=LAC_),
 sh(1794524862638, 'azul', A_, 'mosaico fluido', 35, "nota NEBLI viva (BC03): figura da lâmina 35", itens=['L35']),
 au('colesterol', '<b>Cholesterol</b> is a sterol with four fused rings, three of six carbons and one of {{c1::five}}, and a single polar OH that makes it amphipathic', 'A-aula', A_, 'estrutura do colesterol', 37, "lâminas 36-37; q-0149 (reconhecer a molécula)",
    extra='Only animals make it, mainly in the liver.<br>It is 5 to 35% of membrane lipids.<br>Its rings are not broken down for energy.<br><br>' + IMG('bq05-colesterol.png'), itens=['L37', 'L36', 'Q0149', 'F10-1'], lacuna=LAC_),
 sh(1794524864019, 'verde', A_, 'colesterol tampão de fluidez', 37, "nota NEBLI viva (BC03): lâmina 37; q-0149 e q-0082", itens=['L37', 'Q0149', 'Q0082']),
 ak('colesterol-precursor', 1475982717457, 'A-aula', A_, 'precursor de ácidos biliares, esteroides e vitamina D', 38, "lâmina 38; lista q9", itens=['L38', 'F3-5']),
 ak('colesterol-ester', 1475966480122, 'A-aula', A_, 'éster de colesterol para estocar', 38, "lâmina 38: esterificado para estocagem ou exportação", itens=['L38']),
]

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude + seções inteiras do recurso (busca/secoes-tema.txt)
CARDS += [
 au('rpe-funcoes', 'Besides energy storage and membranes, <b>lipids</b> act as enzyme cofactors, {{c1::electron carriers}}, hormone precursors and {{c1::intracellular messengers}}', 'A-aula', A_, 'funções dos lipídios', 5, "lâmina 5",
    extra='Steroid hormones come from cholesterol.<br>Messengers carry signals inside the cell.', itens=['L5'], lacuna=LAC_),
 au('rpe-hidrofobico', 'Dissolving a <b>nonpolar molecule</b> in water forces the water into an ordered cage, so its {{c1::entropy}} falls and ΔG turns positive', 'V-pilar', A_, 'termodinâmica do efeito hidrofóbico', 6, "lâminas 6 e 33; resumo Liao",
    extra='Joining the nonpolar molecules frees part of that water.<br>The water gains entropy, so clustering is favorable.<br>There is no attraction between the nonpolar molecules themselves.', itens=['L6', 'L33'], lacuna=LAC_),
 ak('rpe-ag-livre', 1554266343042, 'A-aula', A_, 'ácido graxo livre não esterificado no sangue', 8, "lâmina 8: plasma com ácidos graxos livres (seção MCAT Kaplan Lipids)", itens=['L8']),
 au('rpe-ag-def', 'A <b>fatty acid</b> is a {{c1::carboxylic acid}} with a long hydrocarbon tail, saturated when the tail has no double bond', 'V-pilar', A_, 'definição de ácido graxo', 9, "lâmina 9; lista q2 e q5",
    extra='The carboxyl is the polar head and the chain the nonpolar tail.<br>At pH 7 the carboxyl is ionized.', itens=['L9'], lacuna=LAC_),
 au('rpe-cadeia-longa', 'Adding carbons to a fatty acid tail makes it more {{c1::hydrophobic}}, because the <b>hydrocarbon chain</b> grows while the single carboxyl head stays the same', 'A-aula', A_, 'cadeia longa mais hidrofóbica', 9, "lista q3-q4; Lehninger 10.1",
    extra='Lauric acid (12:0) dissolves far less in water than glucose.<br>Longer chains also pack more tightly and raise the melting point.', itens=['F3-2'], lacuna=LAC_),
 au('rpe-omega3-efeito', 'Dietary <b>omega-3</b> fatty acids lower low-density lipoprotein (LDL), raise high-density lipoprotein (HDL) and reduce {{c1::inflammation}}', 'A-aula', A_, 'efeito do ômega-3', 14, "lâmina 14; questão de estudo 6",
    extra='Humans cannot make α-linolenic acid, so it must come from the diet.<br>Fish oil and leafy vegetables are rich sources.', itens=['L14'], lacuna=LAC_),
 au('rpe-trans-efeito', 'Dietary <b>trans</b> fatty acids raise low-density lipoprotein (LDL) cholesterol and lower {{c1::high-density lipoprotein}} (HDL) cholesterol', 'A-aula', A_, 'efeito da gordura trans', 15, "lâminas 15 e 22; Lehninger 10.1",
    extra='They also raise blood triacylglycerols.<br>The straight trans chain packs like a saturated one.', itens=['L15', 'L22'], lacuna=LAC_),
 au('rpe-hidrogenacao', 'Partial <b>hydrogenation</b> turns many cis double bonds of vegetable oil into single bonds, so margarine is {{c1::solid}} at room temperature', 'A-aula', A_, 'hidrogenação parcial', 15, "lâmina 22; Lehninger 10.1",
    extra='Saturated chains pack tightly and raise the melting point.<br>Some cis bonds flip to trans instead, which makes trans fat.', itens=['L22', 'LV2'], lacuna=LAC_),
 au('rpe-manteiga', ORG('<b>Butter</b> versus margarine, the main dietary drawback:<br><br>- butter: saturated fat and {{c1::cholesterol}}<br>- partially hydrogenated margarine: {{c1::trans}} fatty acids'), 'A-aula', A_, 'manteiga × margarina', 22, "lâmina 22 (debate)",
    extra='Butter is animal fat, so it carries cholesterol.<br>Vegetable margarine has no cholesterol but may contain trans fat.', itens=['L22'], organizador=True, lacuna=LAC_),
 ak('rpe-tag-reserva', 1554265570354, 'A-aula', A_, 'TAG é a forma de reserva', 17, "lâminas 17-18 (seção MCAT Kaplan Lipids)", itens=['L17', 'L18']),
 ak('rpe-tag-apolar', 1475896642626, 'A-aula', A_, 'TAG é apolar', 18, "lâmina 18: neutro, sem água de solvatação (seção First Aid Fatty acid basics)", itens=['L18']),
 au('rpe-tag-def', 'A <b>triacylglycerol</b> is glycerol with three fatty acids attached by ester bonds, so it has no {{c1::polar head}} and is neutral', 'A-aula', A_, 'TAG sem cabeça polar', 18, "lâmina 18; lista q6",
    extra='Mixed triacylglycerols carry different fatty acids on each carbon.<br>Without a polar head it gathers into oil droplets, not bilayers.', itens=['L18', 'F3-3'], lacuna=LAC_),
 au('rpe-gorduras-25', ORG('<b>Natural fats</b> at room temperature by fatty acid content:<br><br>- olive oil, liquid: mostly {{c1::unsaturated}} 16- and 18-carbon chains<br>- butter, soft solid: a mix with many short chains<br>- beef fat, hard solid: mostly {{c1::saturated}} long chains'), 'A-aula', A_, 'gorduras naturais a 25 °C', 19, "lâmina 19",
    extra='Each cis double bond lowers the melting point.<br>More long saturated chains raise it.', itens=['L19'], organizador=True, lacuna=LAC_),
 au('rpe-fosfato-carga', 'The phosphate in a <b>phospholipid head</b> is {{c1::negatively}} charged at neutral pH, so phospholipids give the membrane surface charge', 'A-aula', A_, 'fosfato dá carga à membrana', 24, "lâmina 24; Lehninger 10.2",
    extra='The head alcohol adds its own charge.<br>Phosphatidylcholine is net neutral at pH 7.', itens=['L24'], lacuna=LAC_),
 sh(1794524864610, 'azul', A_, 'folhetos com composição diferente', 24, "nota NEBLI viva (BC03): assimetria dos folhetos (resumo de veterano)", itens=['L24']),
 sh(1794524859996, 'azul', A_, 'glicerofosfolipídio tem glicerol', 25, "nota NEBLI viva (BC03, cópia MCAT): lâmina 25", itens=['L25', 'F3-4']),
 ak('rpe-gpl-tag', 1556476401025, 'A-aula', A_, 'glicerofosfolipídio = TAG com fosfato no lugar de um AG', 26, "lâmina 26; lista q7 (seção MCAT Kaplan Lipids)", itens=['L26', 'F3-4']),
 au('rpe-fosfodiester', 'In a <b>glycerophospholipid</b>, fatty acids join carbons 1 and 2 of glycerol by ester bonds, and the polar head joins carbon 3 through a {{c1::phosphodiester}} bond', 'A-aula', A_, 'ligações do glicerofosfolipídio', 26, "lâmina 26; Lehninger 10.2; lista q7",
    extra='Phosphatidic acid is the parent and carries only phosphate.<br>The head alcohol joins the phosphate and names the lipid.', itens=['L26', 'LV4'], lacuna=LAC_),
 au('rpe-cardiolipina', '<b>Cardiolipin</b> is built from two phosphatidic acids that share one {{c1::glycerol}}, so it carries four fatty acid tails', 'R-detalhe', A_, 'cardiolipina', 26, "lâmina 26",
    extra='It is a glycerophospholipid, so every tail joins by an ester bond.', itens=['L26'], lacuna=LAC_),
 ak('rpe-esfingosina', 1554250414297, 'A-aula', A_, 'esfingolipídio tem esfingosina', 28, "lâmina 28 (seção MCAT Kaplan Lipids)", itens=['L28']),
 ak('rpe-glicoesfingo', 1554251037722, 'A-aula', A_, 'glicoesfingolipídio = esfingosina + AG + açúcar', 29, "lâmina 29 (seção MCAT Kaplan Lipids)", itens=['L29']),
 au('rpe-grupos', 'The sugars of <b>glycosphingolipids</b> on the red cell surface define the {{c1::blood groups}}', 'A-aula', A_, 'glicoesfingolipídios e grupos sanguíneos', 30, "lâmina 30",
    extra='Type A ends in N-acetylgalactosamine and type B in galactose.', itens=['L30'], lacuna=LAC_),
 au('rpe-tay-acumulo', 'In <b>Tay-Sachs</b> disease, the lack of hexosaminidase A lets {{c1::gangliosides}} build up inside lysosomes, mainly in the brain', 'A-aula', A_, 'o que acumula em Tay-Sachs', 31, "lâmina 31",
    extra='Lysosomes normally break sphingolipids down into their parts.<br>Some gangliosides also build up in the spleen.', itens=['L31'], lacuna=LAC_),
 au('rpe-ionizavel', 'In vaccine lipid nanoparticles, an <b>ionizable lipid</b> is positive at acidic pH, so it binds the negative {{c1::mRNA}}, and becomes neutral at blood pH 7.4', 'A-aula', A_, 'lipídio ionizável da nanopartícula', 34, "prova composta (q-0342b)",
    extra='In the acidic endosome it turns positive again and disrupts the endosome membrane.<br>That releases the messenger RNA into the cytosol.', itens=['Q0342'], lacuna=LAC_),
 au('rpe-agua-formas', ORG('<b>In water</b>, by shape:<br><br>- free fatty acid, one tail: {{c1::micelle}}<br>- phospholipid, two tails and a polar head: {{c1::bilayer}}<br>- triacylglycerol, no polar head: {{c1::oil droplet}}'), 'V-pilar', A_, 'por que fosfolipídio faz membrana', 34, "questão de estudo 3; lista q14; q-0082",
    extra='Only the phospholipid shape fits a closed membrane.<br>The one-tailed fatty acid is cone shaped and the triacylglycerol is too apolar to face water.', itens=['L39', 'F3-6', 'Q0082'], organizador=True, lacuna=LAC_),
 au('rpe-colesterol-c3', '<b>Cholesterol</b> has a single polar hydroxyl on {{c1::carbon 3}}, while its four rigid rings give the membrane volume and rigidity', 'A-aula', A_, 'OH no C3 do colesterol', 37, "resumo de veterano P1; lâmina 37",
    extra='The hydroxyl is what makes it amphipathic.<br>It sits beside the phospholipid heads.', itens=['L37'], lacuna=LAC_),
 au('rpe-colesterol-zonas', '<b>Cholesterol</b> clusters in patches of the membrane, and these cholesterol-rich zones are {{c1::less permeable}}', 'A-aula', A_, 'zonas ricas em colesterol', 37, "lâmina 37; q-0082 (alternativa D)",
    extra='So cholesterol is not spread evenly through the membrane.<br>It makes up 5 to 35% of membrane lipids, depending on the membrane.', itens=['L37', 'L36', 'Q0082'], lacuna=LAC_),
 au('rpe-colesterol-energia', 'Humans cannot break down the four-ring core of <b>cholesterol</b>, so it supplies no {{c1::energy}}, unlike fatty acids', 'A-aula', A_, 'colesterol não dá energia', 38, "prova 2021 q24; resumo Liao",
    extra='It is used for membranes and as the precursor of bile salts, steroid hormones and vitamin D.', itens=['F10-1', 'L38'], lacuna=LAC_),
 au('rpe-adesinas', 'Bacterial <b>adhesins</b> are surface molecules that bind the sugar chains of host {{c1::glycolipids}}, letting the bacterium attach', 'A-aula', A_, 'adesinas e glicolipídios', 41, "lâmina 41; correlação da lista",
    extra='Cholera toxin binds the ganglioside GM1 on intestinal cells in the same way.', itens=['L41', 'F3-8'], lacuna=LAC_),
]

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): propostas em arquivos-trabalho/revisao-bioquimica-uc01-2026-11-14/bq05.json,
# decisões em aplicado-bq05.json. Retirar = sair do spec (o instalador suspende com NEBLI::retirado::<retirado-motivos.json>).
BQR_ = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
BQR_RETIRAR = {"rpe-tag-def", "rpe-omega3-efeito", "omega3", "rpe-grupos", "rpe-cardiolipina", "cerebrosideo", "rpe-tag-reserva", "rpe-funcoes",
               "tay-sachs", "rpe-tay-acumulo"}  # os dois de Tay-Sachs já estão suspensos no Anki (clinica-uc01, F-09): o spec passa a refletir isso
CARDS = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += [
 au('bqr-org-esfingo', ORGD('<b>Sphingolipids</b>, by the group attached to ceramide:<br><br>- phosphocholine: {{c1::sphingomyelin}}<br>- a single sugar (glucose or galactose): {{c1::cerebroside}}<br>- an oligosaccharide with sialic acid: {{c1::ganglioside}}'),
    'A-aula', A_, 'tipos de esfingolipídio pelo grupo ligado à ceramida', 29, "lâminas 28-29; resumo de veterano P1, Lipídios §5 (esfingomielinas, cerebrosídios, gangliosídios pela porção polar)",
    extra='Ceramide is sphingosine with a fatty acid joined by an amide bond.<br>Sphingomyelin carries phosphate, so it is also a phospholipid, abundant in myelin.<br>Cerebrosides and gangliosides are glycolipids.',
    itens=['L29', 'L28', 'LV5'], organizador=True, lacuna=BQR_),
 ak('bqr-saponificacao', 1554266766185, 'A-aula', A_, 'saponificação = hidrólise alcalina do TAG', 18, "resumo de veterano P1, Lipídios §3: hidrólise em meio alcalino com base forte dá sais de ácidos graxos (sabões); liga a ligação éster do TAG à micela", origin='AnKing-MCAT', itens=['L18'],
    text='{{c1::Saponification}} is the {{c2::ester hydrolysis}} of <u>triacylglycerols</u> using a {{c3::strong base}} such as NaOH or KOH.',
    extra_add='It releases glycerol and fatty acid salts (soaps), which are one-tailed and form micelles in water.'),
]
_BQR_EXTRA_ADD = {'rpe-tag-apolar': 'With no polar head, triacylglycerols gather into oil droplets, not bilayers.'}
_BQR_EXTRA = {
 'lipoproteinas': 'VLDL, LDL and HDL are very low, low and high density lipoproteins.<br>Losing triacylglycerol makes the particle denser, so VLDL becomes LDL.<br>The more lipid relative to protein, the lower the density: chylomicrons are the lightest and HDL the densest.',
 'colesterol': 'Only animals make it, mainly in the liver.<br>It is 5 to 35% of membrane lipids.<br>Plants make other sterols (phytosterols) instead of cholesterol.<br><br>' + IMG('bq05-colesterol.png'),
 'rpe-agua-formas': 'Only the phospholipid shape fits a closed membrane.<br>The one-tailed fatty acid is cone shaped and the triacylglycerol is too apolar to face water.<br>Soaps are one-tailed too, which is why they form micelles and dissolve grease.',
}
for _c in CARDS:
    if _c["key"] in _BQR_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + _BQR_EXTRA_ADD[_c["key"]]
    if _c["key"] in _BQR_EXTRA:
        _c["extra"] = _BQR_EXTRA[_c["key"]]
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha de abrangência acrescentada ao Extra sem apagar o original"} for k in list(_BQR_EXTRA_ADD) + ['bqr-saponificacao']})
REESCRITA_MOTIVOS['bqr-saponificacao']['Text'] = "lacuna longa “strong base like NaOH or KOH” reduzida a “strong base” e triacylglycerols visível como contexto (MODELOS B4); sentido igual"

finalizar(CARDS, HERE, BUSCA)

_RPE_T = {'rpe-tag-reserva': '{{c1::Triacylglycerols}} are the {{c2::storage}} form of <b>fatty acids</b>.', 'rpe-gpl-tag': '{{c1::Glycerophospholipids}} are the same as {{c2::triacylglycerols}}&nbsp;except that one fatty acid is replaced with a {{c3::phosphate}} group.', 'rpe-tag-apolar': '<b>Triglycerides</b> hide the polar groups of glycerol and fatty acids in ester bonds, so they are {{c1::nonpolar}}'}
_RPE_E = {'rpe-esfingosina': 'Many sphingolipids are also phospholipids, joined to their head by a phosphodiester bond.', 'rpe-glicoesfingo': 'Example: a cerebroside, which carries one sugar.', 'rpe-gpl-tag': 'The phosphate head makes it amphipathic, unlike the neutral triacylglycerol.', 'rpe-ag-livre': 'Free fatty acids travel bound to albumin.'}
_RPE_M = {'rpe-tag-reserva': {'Text': 'formatação tirada de dentro da lacuna (MODELOS C1); sentido igual', 'Extra': 'limpeza do build (crédito/link); conteúdo igual'}, 'rpe-gpl-tag': {'Text': 'lacuna longa reduzida a “phosphate” (MODELOS B4); sentido igual', 'Extra': 'figura com crédito embaixo trocada por uma linha de texto (MEMORY §5)'}, 'rpe-tag-apolar': {'Text': 'pergunta “polar or non-polar?” (alternativa na frente) virou frase com o porquê (MODELOS B3, B5); sentido igual'}, 'rpe-esfingosina': {'Extra': 'figura de largura fixa (421 px) e lista longa trocadas por uma linha da própria nota (MEMORY §5)'}, 'rpe-glicoesfingo': {'Extra': 'figura de 206 px, ilegível no celular, e crédito retirados; ficou o exemplo do cerebrosídeo (MEMORY §5)'}, 'rpe-ag-livre': {'Extra': 'figura com crédito embaixo trocada por uma linha de texto (MEMORY §5)'}}
for _k, _v in _RPE_T.items():
    next((c for c in CARDS if c['key'] == _k), {})['text'] = _v
for _k, _v in _RPE_E.items():
    next((c for c in CARDS if c['key'] == _k), {})['extra'] = _v
for _k, _v in _RPE_M.items():
    REESCRITA_MOTIVOS.setdefault(_k, {}).update(_v)
_FIXT = {'cerebrosideo': '<div>A <b>ceramide</b> attached to a <b>sugar</b> (e.g., glucose, galactose) is known as a(n) {{c1::cerebroside}}</div>'}
_FIXT['tay-sachs'] = '<div>The enzyme {{c1::hexosaminidase A}} is <u>deficient</u> in {{c2::Tay-Sachs}} <b>disease</b></div>'
_FIXT.update({'nomenclatura': '<div><div><u>Fatty Acid Nomenclature</u>: </div><br><div><b>C18:2 (9,12)</b> is a(n) {{c1::18}}-carbon fatty acid with {{c1::two}} double bonds </div></div>', 'essenciais': '<div><div>The two <b>fatty acids</b> <i>essential</i> in humans are {{c1::linoleic}} acid (omega-6) and {{c1::linolenic}} acid (omega-3)</div></div>', 'cis-natural': '<div>In <i>naturally</i> occurring <u>fatty acids</u>, <b>double bonds</b> are in the {{c1::cis}} configuration</div>', 'trans-fluidez': '<div>When membrane phospholipids are in the {{c1::trans}} configuration, they cause <u>decreased</u> <b>membrane fluidity</b></div>'})
_MOT2 = {'tay-sachs': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'nomenclatura': 'sublinhado tirado de dentro da lacuna (MODELOS C1); sentido igual', 'essenciais': 'pergunta virou frase com lacunas de uma palavra cada (MODELOS B4: lacuna longa); sentido igual', 'cis-natural': 'itálico tirado da lacuna e dica de alternativa “cis or trans” removida (MODELOS C1, B5); sentido igual', 'trans-fluidez': 'itálico tirado da lacuna e dica de alternativa removida (MODELOS C1, B5); sentido igual'}
for _k, _v in _FIXT.items():
    next((c for c in CARDS if c['key'] == _k), {})['text'] = _v
    REESCRITA_MOTIVOS.setdefault(_k, {})['Text'] = _MOT2.get(_k, 'negrito tirado de dentro da lacuna (MODELOS C1); sentido igual')
_FIXX = {'ester': '<img src="688dbbd7eb18cd48c138052a6df40d54.webp" style="width:100%;max-width:700px;height:auto">', 'colesterol-precursor': 'Cholesterol also supplies membranes, and it is esterified for storage or export.'}
for _k, _v in _FIXX.items():
    next((c for c in CARDS if c['key'] == _k), {})['extra'] = _v

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"c1-c2": "ganho: aqui é a posição do ácido graxo insaturado no glicerol (C2); na calorimetria é a leitura da curva"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next((c for c in CARDS if c["key"] == _k), {})["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq05-calorimetria.png": "lâmina 13: curvas de absorção de calor de três membranas (C a ~20 °C, A a ~50 °C, B a ~75 °C), transição gel-fluido", "bq05-colesterol.png": "lâmina 37: estrutura do colesterol com núcleo esteroide de 4 anéis (A-D), OH polar e cadeia lateral"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "estrutura de cada classe de lipídio explica sua função: ácidos graxos e empacotamento, TAG como reserva, lipoproteínas, lipídios de membrana, colesterol e agregados", "centrais": [["definição", "definicao", "rpe-hidrofobico", "rpe-ag-def"], ["ácidos graxos", "numeracao", "ponto-fusao"], ["TAG", "tag-reserva", "lipoproteinas"], ["membrana", "ceramida", "rpe-agua-formas"]], "exemplos": [], "outras_aulas": ["SDR e surfactante (integração básico-clínica, fora)", "membrana plasmática e fluidez (Biologia Celular 03)", "metabolismo de lipídios e lipoproteínas (UC02)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
