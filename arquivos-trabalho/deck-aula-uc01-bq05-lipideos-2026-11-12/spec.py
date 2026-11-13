# Especificação — 05 Estrutura de lipídeos (UC01 P1, Bioquímica; 41 lâminas, Prof. Alexandre Bruni-Cardoso; sem SDR). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {'sh-1794524864019': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524862638': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524862044': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524861713': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524870311': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524860987': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524860392': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524860688': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524859601': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1791729321012': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524863342': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524862938': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794507375315': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'sh-1794524861393': {'Extra': 'nota NEBLI viva de outra aula; esta corrida não a altera', 'Text': 'nota NEBLI viva de outra aula; esta corrida não a altera'}, 'ester': {'Extra': 'crédito da foto (Wikimedia) tirado de baixo da imagem e largura responsiva (MEMORY §5); figura igual'}, 'colesterol-precursor': {'Extra': 'figura de 326 px fixos ilegível no celular e crédito embaixo retirados (MEMORY §5); linha da lâmina 38 no lugar'}, 'cerebrosideo': {'Extra': 'quebra de linha final removida pela limpeza do build; conteúdo igual'}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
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

finalizar(CARDS, HERE, BUSCA)
_FIXT = {'cerebrosideo': '<div>A <b>ceramide</b> attached to a <b>sugar</b> (e.g., glucose, galactose) is known as a(n) {{c1::cerebroside}}</div>'}
_FIXT['tay-sachs'] = '<div>The enzyme {{c1::hexosaminidase A}} is <u>deficient</u> in {{c2::Tay-Sachs}} <b>disease</b></div>'
_FIXT.update({'nomenclatura': '<div><div><u>Fatty Acid Nomenclature</u>: </div><br><div><b>C18:2 (9,12)</b> is a(n) {{c1::18}}-carbon fatty acid with {{c1::two}} double bonds </div></div>', 'essenciais': '<div><div>The two <b>fatty acids</b> <i>essential</i> in humans are {{c1::linoleic}} acid (omega-6) and {{c1::linolenic}} acid (omega-3)</div></div>', 'cis-natural': '<div>In <i>naturally</i> occurring <u>fatty acids</u>, <b>double bonds</b> are in the {{c1::cis}} configuration</div>', 'trans-fluidez': '<div>When membrane phospholipids are in the {{c1::trans}} configuration, they cause <u>decreased</u> <b>membrane fluidity</b></div>'})
_MOT2 = {'tay-sachs': 'formatação tirada de dentro das lacunas (MODELOS C1); sentido igual', 'nomenclatura': 'sublinhado tirado de dentro da lacuna (MODELOS C1); sentido igual', 'essenciais': 'pergunta virou frase com lacunas de uma palavra cada (MODELOS B4: lacuna longa); sentido igual', 'cis-natural': 'itálico tirado da lacuna e dica de alternativa “cis or trans” removida (MODELOS C1, B5); sentido igual', 'trans-fluidez': 'itálico tirado da lacuna e dica de alternativa removida (MODELOS C1, B5); sentido igual'}
for _k, _v in _FIXT.items():
    next(c for c in CARDS if c['key'] == _k)['text'] = _v
    REESCRITA_MOTIVOS.setdefault(_k, {})['Text'] = _MOT2.get(_k, 'negrito tirado de dentro da lacuna (MODELOS C1); sentido igual')
_FIXX = {'ester': '<img src="688dbbd7eb18cd48c138052a6df40d54.webp" style="width:100%;max-width:700px;height:auto">', 'colesterol-precursor': 'Cholesterol also supplies membranes, and it is esterified for storage or export.'}
for _k, _v in _FIXX.items():
    next(c for c in CARDS if c['key'] == _k)['extra'] = _v

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"c1-c2": "ganho: aqui é a posição do ácido graxo insaturado no glicerol (C2); na calorimetria é a leitura da curva"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq05-calorimetria.png": "lâmina 13: curvas de absorção de calor de três membranas (C a ~20 °C, A a ~50 °C, B a ~75 °C), transição gel-fluido", "bq05-colesterol.png": "lâmina 37: estrutura do colesterol com núcleo esteroide de 4 anéis (A-D), OH polar e cadeia lateral"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "estrutura de cada classe de lipídio explica sua função: ácidos graxos e empacotamento, TAG como reserva, lipoproteínas, lipídios de membrana, colesterol e agregados", "centrais": [["definição", "definicao"], ["ácidos graxos", "numeracao", "ponto-fusao"], ["TAG", "tag-reserva", "lipoproteinas"], ["membrana", "ceramida"]], "exemplos": ["tay-sachs"], "outras_aulas": ["SDR e surfactante (integração básico-clínica, fora)", "membrana plasmática e fluidez (Biologia Celular 03)", "metabolismo de lipídios e lipoproteínas (UC02)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
