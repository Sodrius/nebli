# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20
_MOT = ("Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); "
        "quando há extra_add, uma linha da aula acrescentada sem apagar o original")
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bm21-20261112a"
SHORT = "bm21"
LESSON = "2026-uc01-biologia-molecular-21-replicacao"
DECK = "NEBLI::UC01::P3::Biologia Molecular::21 Replicação"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
MEDIA = {f"bm21-s{n}.png": f"img/bm21-s{n}.png" for n in (6, 8, 9, 19, 25, 26, 28, 29)}
IMG = lambda n: f'<img src="bm21-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (12/11/2026): seções de recurso do AnKing (busca/secoes: B&B DNA_Replication, Bootcamp DNA replication, FirstAid 06_DNA_replication); "
         "palavra-chave em AnKing e Referências Externas (busca/anking.txt); significado em todos os acervos, inclusive NEBLI vivo (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1467771862566, "'DNA/RNA polymerase always read 3'→5'': confunde leitura do molde com sentido de síntese; a aula ensina síntese 5'→3'"),
 (1467771886505, "RNase H e FEN-1: remoção de primer em eucariotos não foi dada"),
 (1467771924957, "progeria: clínica fora da aula"),
 (1554350930247, "primers (MCAT): três índices e lacuna longa; primase e primer já cobertos"),
 (1554351096018, "Okazaki (MCAT): coberto pela associada 1791743744809"),
 (1509287387245, "topoisomerase II quebra dupla: tipo de topoisomerase não dado além de I e II nomeadas"),
]
FORA_DO_RECORTE = []
A_ = "A-bm21"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: semiconservative, Meselson, Okazaki, leading/lagging strand, primase, helicase, single-stranded binding, topoisomerase, gyrase, DNA ligase, "
        "DNA polymerase I/III, proofread, exonuclease, sliding clamp, processivity, origin of replication, replication fork, telomerase, telomere, RNA primer, bidirectional, Kornberg, eukaryotic DNA polymerase), "
        "nas seções B&B/Bootcamp/FirstAid de replicação, nos acervos externos e no NEBLI vivo por significado; nenhum card cobra esta relação do item")

CARDS = [
 # B1 princípios
 sh(1794532890937, 'azul', A_, 'fluxo da informação: replicação', 1, "lâmina 1 (NEBLI UC01 20)", itens=['L1']),
 sh(1791730465533, 'verde', A_, 'replicação semiconservativa', 4, "lâmina 4; Alberts cap. 5 (NEBLI UC03 34)", itens=['L4', 'BL1', 'T1']),
 au('meselson', 'In the <b>Meselson-Stahl</b> experiment, DNA from bacteria moved from 15N to 14N medium gave a single band of {{c1::hybrid}} density after one generation, ruling out conservative replication', 'V-pilar', A_, 'Meselson-Stahl', 4, "exercício 1; resumo P3 p18",
    extra='After two generations, half the DNA was hybrid and half light.<br>Conservative replication would have given one heavy and one light band after the first generation.', itens=['X1'], lacuna=LAC_),
 sh(1791730466033, 'verde', A_, 'replicação bidirecional', 5, "lâminas 5 e 6 (NEBLI UC03 34)", itens=['L5', 'L6']),
 sh(1791743744809, 'verde', A_, 'fita líder contínua × tardia em Okazaki', 5, "lâminas 5 e 9 (NEBLI UC03 34)", itens=['L5', 'L9']),
 au('bidirecional-figura', 'Labeling a replicating <b>E. coli chromosome</b> shows both ends of the bubble growing from oriC, so its two forks move in {{c1::opposite}} directions', 'A-aula', A_, 'figura bidirecional', 6, "lâmina 6",
    extra='Unidirectional replication would make the label grow from only one end.<br><br>' + IMG(6), itens=['L6'], lacuna=LAC_),
 au('quimio', 'Drugs that block <b>DNA replication</b> hit tumor cells harder than most normal cells because tumor cells {{c1::divide}} more often', 'R-detalhe', A_, 'por que quimioterapia atinge células que se dividem', 5, "exercício 9",
    extra='Every division requires copying the whole genome, so blocking replication stops fast-growing tissues first.', itens=['X9'], lacuna=LAC_),
 # B2 síntese 5'→3'
 sh(1794532894537, 'verde', A_, 'cadeia cresce no 3\', sai PPi', 8, "lâminas 7, 8 e 13 (NEBLI UC01 20)", itens=['L7', 'L8', 'L13']),
 au('ppi-irreversivel', 'Hydrolysis of the pyrophosphate released at each <b>nucleotide addition</b> makes DNA synthesis {{c1::irreversible}}', 'A-aula', A_, 'PPi hidrolisado torna irreversível', 8, "lâminas 8 e 13; resumo P3 p21",
    extra='The incoming dNTP pairs with the template base, and its innermost phosphate joins the 3\'-OH of the chain.<br><br>' + IMG(8), itens=['R9', 'L8', 'L13', 'L14', 'BL2'], lacuna=LAC_),
 au('por-que-5-3', 'DNA grows only <b>5\'→3\'</b> because the energy for each addition comes from the incoming dNTP, so after proofreading removes a wrong base the chain end can still be {{c1::extended}}', 'A-aula', A_, 'revisão explica o sentido 5\'→3\'', 9, "resumo P3 p21; Alberts cap. 5",
    extra='If DNA grew 3\'→5\', the energy would sit on the chain end, and removing a mismatched nucleotide would leave a dead end.<br>That is why one strand must be made in Okazaki fragments.', itens=['R8', 'BL3'], lacuna=LAC_),
 au('forquilha-figura', 'At the <b>replication fork</b>, the lagging strand is made in short pieces that run away from the fork and must later be joined by {{c1::DNA ligase}}', 'A-aula', A_, 'figura da forquilha', 9, "lâmina 9",
    extra='The leading strand grows continuously toward the fork.<br><br>' + IMG(9), itens=['L9'], lacuna=LAC_, duplicacao_ok="ganho: card de leitura da figura da forquilha; a associada 1791730467210 só nomeia a enzima"),
 # B3 Pol I
 au('kornberg', '<b>Arthur Kornberg</b> discovered DNA polymerase I in 1957, the first enzyme shown to {{c1::copy a template}}', 'R-detalhe', A_, 'Kornberg e a Pol I', 10, "lâmina 10",
    extra='It is a single chain of 103 kD that works in replication and in repair.', itens=['L10', 'L13'], lacuna=LAC_),
 au('velocidades', ORG('<b>Polymerization speed</b> in E. coli:<br><br>- DNA polymerase I: about {{c1::100}} nucleotides per second<br>- DNA polymerase III: about {{c1::1,000}} nucleotides per second'), 'R-detalhe', A_, 'velocidades Pol I × Pol III', 11, "lâminas 11 e 22",
    extra='Pol III is the replicase; Pol I does short jobs such as filling gaps.', itens=['L11', 'L22'], organizador=True, lacuna=LAC_),
 sh(1792695024015, 'azul', A_, 'DNA pol precisa de primer', 12, "lâmina 12; q-0304 (NEBLI UC03 58)", itens=['L12', 'Q0304b', 'Q0304c']),
 au('pol1-requisitos', '<b>DNA polymerase I</b> needs the four dNTPs, a template, a primer with a free 3\'-OH and the metal cofactor {{c1::Mg2+}}', 'A-aula', A_, 'requisitos da Pol I', 12, "lâminas 12 e 13",
    extra='Reaction: (DNA)n + dNTP gives (DNA)n+1 + pyrophosphate.', itens=['L12', 'L13'], lacuna=LAC_),
 sh(1791730467458, 'azul', A_, 'Pol I tem exo 3\'→5\' e 5\'→3\'', 15, "lâmina 15 (NEBLI UC03 34)", itens=['L15']),
 ak('pol1-primer', 1522425325857, 'A-aula', A_, 'exo 5\'→3\' tira o primer', 16, "lâminas 16 e 24", itens=['L16', 'L24']),
 au('dimeros-timina', 'Besides removing RNA primers, the <b>5\'→3\' exonuclease</b> of DNA polymerase I removes {{c1::thymine dimers}} formed by UV light', 'A-aula', A_, 'exo 5\'→3\' e dímeros de timina', 16, "lâminas 16 e 18; Exercícios 3 q2",
    extra='So polA1 bacteria, which lack this Pol I function, are more sensitive to UV.<br>It can cut at the terminal bond or several nucleotides inside.', itens=['L16', 'L18', 'X10'], lacuna=LAC_),
 au('dominios', '<b>DNA polymerase I</b> mutants can lose polymerase activity yet keep a normal 5\'→3\' exonuclease, because each activity sits in a separate {{c1::domain}}', 'A-aula', A_, 'atividades em domínios separados', 16, "Exercícios 2 q4; lâmina 16",
    extra='The exonuclease active site is distinct from the polymerase site.', itens=['X4', 'L16'], lacuna=LAC_),
 au('revisao-pol1', 'When <b>DNA polymerase I</b> adds a mismatched base, the 3\' end shuttles to a separate {{c1::exonuclease}} site, the base is removed and synthesis resumes, without the enzyme releasing the DNA', 'V-pilar', A_, 'revisão 3\'→5\' sem soltar o DNA', 17, "lâminas 17, 19 e 20; resumo P3 p21",
    extra='This 3\'→5\' proofreading raises replication fidelity.<br><br>' + IMG(19), itens=['L17', 'L19', 'L20', 'L16'], lacuna=LAC_),
 # B4 Pol III
 sh(1791730467085, 'verde', A_, 'Pol III alonga', 21, "lâminas 21 e 24 (NEBLI UC03 34)", itens=['L21', 'L24']),
 sh(1791730467335, 'azul', A_, 'Pol III revisa 3\'→5\'', 21, "Exercícios 2 q4 (NEBLI UC03 34)", itens=['X4']),
 sh(1791730467586, 'rosa', A_, 'Pol II no reparo', 21, "Exercícios 2 q2 (NEBLI UC03 34)", itens=['X2']),
 au('polimerases', ORG('<b>Bacterial DNA polymerases</b> by job:<br><br>- makes most of the new DNA: {{c1::Pol III}}<br>- removes RNA primers and fills the gaps: {{c1::Pol I}}<br>- repairs damaged templates: {{c1::Pol II}}'), 'V-pilar', A_, 'Pol I × II × III', 21, "lâmina 21; Exercícios 2 q2",
    extra='Pol III never lets go of the template until it is copied.<br>All three need a template and a primer; Pol III has about 10 subunits (~900 kDa), Pol I is a single chain.', itens=['L21', 'X2'], organizador=True, lacuna=LAC_,
    duplicacao_ok="ganho: organizador que a q2 da lista cobra; as associadas da UC03 trazem cada polimerase isolada"),
 au('grampo', 'The <b>β sliding clamp</b> is a ring that encircles the DNA and keeps DNA polymerase III on the template, making it highly {{c1::processive}}', 'V-pilar', A_, 'grampo deslizante e processividade', 22, "lâminas 22 e 28; resumo P3 p22",
    extra='A clamp loader uses ATP to close the ring around the DNA.<br>Its 35 Å hole lets the duplex slide and turn during replication.<br><br>' + IMG(28), itens=['L22', 'L28', 'R7'], lacuna=LAC_),
 # B5 enzimas
 au('enzimas', ORG('<b>E. coli replication enzymes</b>:<br><br>- separates the two strands: {{c1::helicase}}<br>- keeps single strands from re-pairing: {{c1::SSB}}<br>- lays down RNA primers: {{c1::primase}}<br>- relieves supercoiling ahead of the fork: {{c2::gyrase}}<br>- seals the nicks between fragments: {{c2::ligase}}'), 'V-pilar', A_, 'componentes da replicação', 24, "lâminas 3 e 24; q-0398",
    extra='SSB = single-stranded DNA-binding proteins.<br>Gyrase is the bacterial topoisomerase II.', itens=['L3', 'L24', 'Q0398', 'AP1'], organizador=True,
    organizacao_preferencia_davi="MODELOS-AUTORAL C4: conjunto maior se divide em grupos c1/c2 que a aula reconhece (1793199677933, 1792753605841)", lacuna=LAC_,
    duplicacao_ok="ganho: organizador da q-0398 (componentes e função); as associadas da UC03 trazem cada enzima isolada"),
 sh(1791730465911, 'azul', A_, 'origem de replicação', 23, "lâmina 23 (NEBLI UC03 34)", itens=['L23']),
 sh(1791730466461, 'azul', A_, 'oriC rica em A–T', 23, "lâmina 23; resumo P3 p18 (NEBLI UC03 34)", itens=['L23', 'R2']),
 sh(1791730466710, 'verde', A_, 'helicase', 23, "lâminas 23 e 26 (NEBLI UC03 34)", itens=['L23', 'L26']),
 sh(1791730466835, 'azul', A_, 'SSB', 26, "lâmina 26; resumo P3 p19 (NEBLI UC03 34)", itens=['L26', 'R4']),
 sh(1791730466961, 'verde', A_, 'primase', 24, "lâmina 24; resumo P3 p19 e p22 (NEBLI UC03 34)", itens=['L24', 'R5']),
 sh(1791730467210, 'verde', A_, 'ligase une Okazaki', 24, "lâmina 24 (NEBLI UC03 34)", itens=['L24']),
 sh(1791730463633, 'azul', A_, 'topoisomerase', 25, "lâminas 24 e 25; Exercícios 2 q5 (NEBLI UC03 34)", itens=['L24', 'L25', 'X5']),
 sh(1791730463761, 'azul', A_, 'girase = topo II', 24, "lâmina 24 (NEBLI UC03 34)", itens=['L24']),
 au('superenrolamento', 'Unwinding the helix at the <b>replication fork</b> overwinds the DNA ahead of it, building {{c1::supercoils}} that topoisomerases relieve', 'A-aula', A_, 'superenrolamento à frente', 25, "lâmina 25; Exercícios 2 q5",
    extra='Topoisomerases cut and rejoin the DNA so the twist can be released.<br><br>' + IMG(25), itens=['L25', 'X5'], lacuna=LAC_),
 au('bolha', 'At an <b>origin</b>, an initiator protein opens the DNA, helicase and SSB widen it, primase lays primers, and the bubble grows as {{c1::two forks}}', 'A-aula', A_, 'início na origem', 26, "lâminas 26 e 27",
    extra='Each fork has a 3\' primer end for DNA polymerase to extend.<br><br>' + IMG(26), itens=['L26', 'L27'], lacuna=LAC_),
 au('okazaki-juntar', ORG('<b>Joining Okazaki fragments</b>, in order:<br><br>- RNA primer removed and replaced by DNA: {{c1::DNA polymerase I}}<br>- remaining nick sealed: {{c1::DNA ligase}}'), 'A-aula', A_, 'como os fragmentos são unidos', 24, "lâmina 24; resumo P3 p22; Exercícios 2 q3",
    extra='Pol I extends the free 3\'-OH of the next fragment while its 5\'→3\' exonuclease removes the primer ahead.', itens=['R6', 'X3', 'L24'], organizador=True, lacuna=LAC_,
    duplicacao_ok="ganho: a sequência das duas etapas; as associadas trazem cada enzima isolada"),
 au('ligase-amp', 'To seal a nick, <b>DNA ligase</b> is first charged with AMP taken from {{c1::NAD+}} in E. coli, or from ATP in eukaryotes', 'A-aula', A_, 'mecanismo da ligase', 29, "lâmina 29",
    extra='The AMP is passed to the 5\'-phosphate of the nick, which then joins the 3\'-OH by a phosphodiester bond.<br><br>' + IMG(29), itens=['L29'], lacuna=LAC_),
 # B6 eucariotos
 au('euk-origens', 'In <b>eukaryotes</b>, DNA is replicated during the {{c1::S}} phase, from {{c2::many}} origins, one every 3 to 300 kb along each linear chromosome', 'V-pilar', A_, 'eucariotos: fase S, várias origens', 30, "lâmina 30; Exercícios 2 q6; resumo P3 p18",
    extra='', itens=['L30', 'X6'], organizador=True, lacuna=LAC_),
 au('euk-polimerases', 'In eukaryotes, nuclear DNA is copied mainly by DNA polymerases α, δ and ε, while <b>mitochondrial DNA</b> is copied by DNA polymerase {{c1::γ}}', 'R-detalhe', A_, 'polimerases eucarióticas', 30, "lâmina 30; resumo P3 p19",
    extra='α starts each fragment with its primase, δ makes the lagging strand and ε the leading strand.<br>β works in repair.', itens=['R3', 'L30'], lacuna=LAC_),
 sh(1792240993017, 'azul', A_, 'telomerase adiciona TTAGGG', 30, "Exercícios 2 q7 (NEBLI UC03 13)", itens=['X7']),
 sh(1792240993367, 'azul', A_, 'telomerase = transcriptase reversa', 30, "Exercícios 2 q7 (NEBLI UC03 13)", itens=['X7']),
 sh(1792240993866, 'azul', A_, 'tumores expressam telomerase', 30, "Exercícios 2 q8 (NEBLI UC03 13)", itens=['X8']),
 ak('rnapol-primer', 1467771928859, 'A-aula', A_, 'RNA pol não precisa de primer', 12, "q-0304 b", itens=['Q0304b', 'Q0304c']),
 ak('rnapol-revisao', 1467771934972, 'A-aula', A_, 'RNA pol sem revisão', 17, "q-0304 b", itens=['Q0304b']),
]
REESCRITA_MOTIVOS = {**{c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"}, **{k: {"Extra": _MOT} for k in ("pol1-primer", "rnapol-revisao")}, "rnapol-primer": {"Extra": _MOT, "Text": "negrito tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual"}}

CARDS += [
 au('gap-5', "At a single-strand gap in DNA, the end with a free phosphate is a {{c1::5'}} end; <b>DNA polymerase I</b> fills the gap from the 3'-OH of the other side", 'A-aula', A_, 'lacuna de fita simples', 16, "Exercícios 2 q3", extra='DNA ligase then seals the last nick.<br>With only polymerase and dNTPs in vitro, the nick stays and two fragments remain.', itens=['X3'], lacuna=LAC_),
 au('fase-s', '<b>DNA replication</b> in eukaryotes happens in the {{c1::S}} phase of the cell cycle', 'A-aula', A_, 'fase S', 30, "resumo P3 p18", extra='After S phase the cell has doubled its DNA (4n) and enters G2 to prepare for mitosis.', itens=['R1'], lacuna=LAC_),
 au('helicase-atp', '<b>Helicase</b> breaks the hydrogen bonds between the two strands using energy from {{c1::ATP}} hydrolysis', 'A-aula', A_, 'helicase usa ATP', 26, "resumo P3 p19 e p22", extra='SSB proteins then bind the single strands cooperatively so they cannot re-pair.', itens=['R4'], lacuna=LAC_),
 au('primase-rna', 'DNA polymerase cannot start a chain, so <b>primase</b>, a type of RNA polymerase, builds a primer of about {{c1::10}} nucleotides', 'A-aula', A_, 'primase é RNA polimerase', 24, "resumo P3 p19 e p22", extra="The primer supplies the free 3'-OH.<br>Primase has no proofreading, so primers are later replaced by DNA.", itens=['R5'], lacuna=LAC_),
]
CORRECOES = {"bidirecional-figura": ["Labeling a replicating <b>E. coli chromosome</b> shows the label growing from oriC at both ends of the bubble, so replication is {{c1::bidirectional}}", "oriC is the E. coli origin of replication.<br>Two forks move in opposite directions from oriC.<br>Unidirectional replication would label only one end.<br><br><img src=\"bm21-s6.png\" style=\"width:100%;max-width:700px;height:auto\">"], "ppi-irreversivel": ["Hydrolysis of the pyrophosphate released at each <b>nucleotide addition</b> makes DNA synthesis {{c1::irreversible}}", "The chain's 3'-OH attacks the innermost phosphate of the incoming dNTP, which pairs with the template base.<br>Splitting PPi into two phosphates pulls the reaction forward.<br><br><img src=\"bm21-s8.png\" style=\"width:100%;max-width:700px;height:auto\">"], "por-que-5-3": ["DNA grows only <b>5'→3'</b> because the energy for each addition comes from the {{c1::incoming dNTP}}, so the chain end can still be extended after proofreading removes a wrong base", "dNTP = deoxynucleoside triphosphate.<br>If DNA grew 3'→5', the energy would sit on the chain end, and removing a mismatched nucleotide would leave a dead end.<br>That is why one strand must be made in Okazaki fragments."], "forquilha-figura": ["At the <b>replication fork</b>, the lagging strand is made in short pieces that run away from the fork, called {{c1::Okazaki}} fragments, which are joined later", "The leading strand grows continuously toward the fork, so replication is semidiscontinuous.<br>One dimeric polymerase makes both strands.<br><br><img src=\"bm21-s9.png\" style=\"width:100%;max-width:700px;height:auto\">"], "kornberg": ["<b>DNA polymerase I</b>, discovered in 1957 by {{c1::Arthur Kornberg}}, was the first enzyme shown to copy a template", "It is a single chain of 103 kD that works in replication and in repair."], "dominios": ["Some <b>DNA polymerase I</b> mutants lose polymerase activity but keep a normal {{c1::5'→3'}} exonuclease, because the two activities sit in separate domains", "The 5'→3' exonuclease has its own domain, so losing the polymerase does not remove it.<br>The 3'→5' proofreading site lies next to the polymerase site."], "enzimas": ["<div data-nebli-organizacao=\"true\"><b>E. coli replication enzymes</b>:<br><br>- separates the two strands: {{c1::helicase}}<br>- keeps single strands from re-pairing: {{c1::SSB}}<br>- lays down RNA primers: {{c1::primase}}<br>- relieves supercoiling by cutting DNA ahead of the fork: {{c2::topoisomerase}}<br>- seals the nicks between fragments: {{c2::ligase}}</div>", "SSB = single-stranded DNA-binding proteins.<br>In bacteria, topoisomerase II is called gyrase."], "euk-origens": ["<div data-nebli-organizacao=\"true\"><b>Replication origins</b> per chromosome:<br><br>- circular E. coli: {{c1::one}} (oriC)<br>- linear eukaryotic: {{c1::many}}, one every 3 to 300 kb</div>", "A human cell copies 3 billion base pairs, so many bubbles work at once and later merge.<br>Eukaryotic chromosomes also carry histones, which slow the process."], "euk-polimerases": ["In eukaryotes, nuclear DNA is copied mainly by DNA polymerases α, δ and ε, while <b>mitochondrial DNA</b> is copied by DNA polymerase {{c1::γ}}", "α starts each fragment with its primase, δ makes the lagging strand and ε the leading strand.<br>β works in repair; the slide lists α, β, γ, δ and leaves out ε."]}
for _c in CARDS:
    if _c["key"] in CORRECOES:
        _c["text"], _c["extra"] = CORRECOES[_c["key"]]
        _c["cores"] = {}

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude independente
RPE_ = "revisão pós-entrega: " + LAC_ + ". Busca de 13/11 por significado em todos os acervos (rpe-*) e seções B&B/Bootcamp/FirstAid/OME/Sketchy de replicação: nenhum card diz esta relação."
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
# topoisomerase II deixa de ser excluída: a auditoria pede distinguir I × II (lâmina 3; Exercícios 2 q5)
EXCLUIDOS[:] = [e for e in EXCLUIDOS if e[0] != 1509287387245]
CARDS += [
 au('rpe-lider', "The new strand whose template runs <b>3'→5'</b> in the direction the <b>fork moves</b> is the {{c1::leading}} strand", 'V-pilar', A_, 'por que uma fita é líder', 9, "lâminas 5 e 9; Exercícios 2 q2; resumo P3 p19 e p22; apostila Pio p12",
    extra="It grows 5'→3' along with the fork, so one primer at the start is enough.<br>The other template forces a new primer for every Okazaki fragment.<br><br>" + IMG(9), itens=['L9', 'L5', 'BL3'], lacuna=RPE_),
 au('rpe-alca', "On the <b>lagging strand</b>, the template folds into a {{c1::loop}} so that one <b>dimeric DNA polymerase III</b> copies both strands while moving with the fork", 'A-aula', A_, 'alça da fita tardia', 9, "lâmina 9 (figura b) e lâmina 28; apostila Pio p12",
    extra="The loop lets both catalytic cores read their templates in the same physical direction.<br>When a fragment ends, the loop is released and a new one forms nearer the fork.<br><br>" + IMG(28), itens=['L9', 'L28'], lacuna=RPE_),
 au('rpe-nick', "In vitro, with only <b>DNA polymerase I</b> and dNTPs, a single-strand gap is filled but the last {{c1::nick}} stays open, so the strand remains in two pieces", 'A-aula', A_, 'sem ligase o nick fica', 16, "Exercícios 2 q3 (item c); lâminas 12 e 24",
    extra="Polymerase only adds to a 3'-OH and cannot join two existing chain ends.<br>Closing that last phosphodiester bond needs DNA ligase.", itens=['X3', 'L24'], lacuna=RPE_),
 au('rpe-telo-fim', "On a <b>linear chromosome</b>, once the last RNA primer of the lagging strand is removed there is no upstream {{c1::3'-OH}} for DNA polymerase to extend, so the end <b>shortens</b> each round", 'V-pilar', A_, 'problema da extremidade', 30, "Exercícios 2 q7; apostila Pio p15; resumo P3 p22",
    extra="Telomeres are TTAGGG repeats at the ends that absorb this loss.<br>Circular bacterial chromosomes have no ends, so they never face this problem.", itens=['X7', 'L30'], lacuna=RPE_),
 au('rpe-meselson2', "In the <b>Meselson-Stahl</b> experiment, after <b>two generations</b> in 14N medium half the DNA was hybrid and half light, which ruled out {{c1::dispersive}} replication", 'A-aula', A_, 'Meselson-Stahl 2ª geração', 4, "Exercícios 2 q1; lâmina 4; resumo P3 p18",
    extra="Dispersive copying would give one band that gets lighter each generation.<br>DNA was separated by density in a cesium chloride (CsCl) gradient.", itens=['X1', 'L4'], lacuna=RPE_),
 au('rpe-ligase-passos', ORGD("<b>DNA ligase</b> seals a nick in three steps:<br><br>- the enzyme takes AMP from NAD+, releasing {{c1::nicotinamide mononucleotide}}<br>- the AMP is passed to the nick's {{c1::5'-phosphate}}<br>- the 3'-OH attacks that activated phosphate, forming the bond and releasing AMP"), 'R-detalhe', A_, 'passos da ligase', 29, "lâmina 29 (figura NMN/PPi); lâmina 24",
    extra="In eukaryotes the AMP comes from ATP, releasing pyrophosphate instead.<br>Activating the 5'-phosphate is what pays for the new bond.<br><br>" + IMG(29), itens=['L29'], organizador=True, lacuna=RPE_),
 au('rpe-euk-pol', ORGD("<b>Eukaryotic nuclear DNA polymerases</b> by job:<br><br>- starts each fragment with its primase: polymerase {{c1::α}}<br>- makes the <b>lagging</b> strand: polymerase {{c1::δ}}<br>- makes the <b>leading</b> strand: polymerase {{c1::ε}}"), 'A-aula', A_, 'α, δ e ε por função', 30, "lâmina 30; resumo P3 p19; apostila Pio p14",
    extra="δ and ε do the job of bacterial Pol III.<br>β works in repair and γ copies mitochondrial DNA.", itens=['R3', 'L30'], organizador=True, lacuna=RPE_,
    duplicacao_ok="ganho: papel de cada polimerase nuclear eucariótica pela frente; euk-polimerases só pede a mitocondrial (γ)"),
 ak('rpe-topo1', 1509287492122, 'A-aula', A_, 'topoisomerase I corta uma fita', 25, "lâmina 3 (topoisomerases I e II); Exercícios 2 q5; apostila Pio p5-6", itens=['L3', 'X5', 'L25']),
 ak('rpe-topo2', 1509287387245, 'A-aula', A_, 'topoisomerase II corta as duas fitas', 25, "lâmina 3 (topoisomerases I e II, girase); Exercícios 2 q5; apostila Pio p5-6", itens=['L3', 'X5', 'L25']),
 au('rpe-clamp-loader', "The <b>clamp loader</b> spends {{c1::ATP}} to open the β sliding clamp and close it around the DNA", 'A-aula', A_, 'montador do grampo', 22, "lâminas 22 e 28; resumo P3 p22",
    extra="Without the clamp in place, DNA polymerase III falls off after a few hundred nucleotides.", itens=['R7', 'L22', 'L28'], lacuna=RPE_,
    duplicacao_ok="ganho: ATP do montador do grampo; helicase-atp cobra o ATP da helicase"),
 au('rpe-pol1-processividade', "<b>DNA polymerase I</b> often detaches from the template after adding a few nucleotides, so unlike Pol III it has low {{c1::processivity}}", 'A-aula', A_, 'Pol I pouco processiva', 21, "lâmina 21; apostila Pio p8",
    extra="That suits its job of filling short gaps, such as those left by removed primers.<br>Pol III stays on because the β clamp holds it.", itens=['L21', 'L11'], lacuna=RPE_,
    duplicacao_ok="ganho: a baixa processividade da Pol I; grampo cobra a alta processividade da Pol III pelo grampo β"),
 au('rpe-epsilon', "In <b>DNA polymerase III</b>, the 3'→5' exonuclease that proofreads sits in the {{c1::ε}} subunit, while the α subunit adds nucleotides", 'R-detalhe', A_, 'subunidade ε revisa', 21, "lâminas 21 e 28; apostila Pio p10-11",
    extra="The α-ε-θ core appears twice in the dimer, one for each strand.", itens=['L21', 'L28'], lacuna=RPE_,
    duplicacao_ok="ganho: subunidade ε da Pol III bacteriana, não a polimerase ε eucariótica de rpe-euk-pol"),
 au('rpe-pcna', "In <b>eukaryotes</b>, the sliding clamp that keeps polymerases δ and ε on the template is {{c1::PCNA}}, the counterpart of the bacterial β clamp", 'A-aula', A_, 'PCNA', 30, "apostila Pio p14-15; lâmina 30; resumo P3 p19",
    extra="PCNA = proliferating cell nuclear antigen, a ring of three subunits around the DNA.<br>It gives δ and ε the processivity to copy chromosomes tens of megabases long.", itens=['R3', 'L30'], lacuna=RPE_),
 au('rpe-okazaki-ciclo', ORGD("<b>Each Okazaki fragment</b>, in order:<br><br>- lays a short RNA primer on the lagging template: {{c1::primase}}<br>- extends it until reaching the <b>previous primer</b>: {{c1::Pol III}}<br>- replaces that older primer with DNA: Pol I<br>- seals the remaining nick: ligase"), 'V-pilar', A_, 'ciclo de cada fragmento', 24, "q-0398; lâmina 24; resumo P3 p22; apostila Pio p12",
    extra="Each fragment needs its own primer because Pol III can only extend an existing 3'-OH.", itens=['Q0398', 'R6', 'L24'], organizador=True, lacuna=RPE_,
    duplicacao_ok="ganho: o ciclo inteiro de um fragmento na ordem (q-0398); enzimas e polimerases dão a função isolada e okazaki-juntar só os dois últimos passos"),
 au('rpe-fidelidade', "Before any <b>proofreading</b>, DNA polymerase already rejects most wrong nucleotides, because its active site only fits a dNTP that forms a correct {{c1::base pair}} with the template", 'A-aula', A_, 'seleção do nucleotídeo', 8, "resumo P3 p21; apostila Pio p17; Alberts cap. 5",
    extra="The 3'→5' exonuclease then removes most errors that slip through.<br>The two layers together make replication highly accurate.", itens=['BL2', 'L16'], lacuna=RPE_),
 au('rpe-telomerase-mec', "<b>Telomerase</b> extends the 3' end of a chromosome by copying a template made of {{c1::RNA}} that it carries itself; primase and polymerase then fill in the complementary strand", 'A-aula', A_, 'como a telomerase estende', 30, "resumo P3 p22; apostila Pio p15; Exercícios 2 q7",
    extra="The longer 3' strand leaves room for one more primer, so the lagging strand loses no sequence.", itens=['X7'], lacuna=RPE_),
 au('rpe-origem-uma-vez', "In <b>eukaryotes</b>, each replication origin can fire only {{c1::once}} per cell cycle", 'A-aula', A_, 'origem dispara uma vez', 30, "resumo P3 p18; lâmina 30",
    extra="This keeps the genome to a single copy per S phase, and neighboring bubbles merge.<br>A bacterial origin, by contrast, can start a new round before the previous one ends.", itens=['L30', 'R1'], lacuna=RPE_),
 au('rpe-pol1-nterm', "In <b>DNA polymerase I</b>, the 5'→3' exonuclease lies in the {{c1::N-terminal}} domain, apart from the polymerase and the 3'→5' proofreading site", 'R-detalhe', A_, 'exo 5\'→3\' no N-terminal', 15, "resumo P3 p18; lâmina 15; Exercícios 2 q4",
    extra="The polymerase and 3'→5' exonuclease share the larger C-terminal part.<br>That is why mutants without polymerase activity can keep the 5'→3' exonuclease.", itens=['L15', 'X4'], lacuna=RPE_),
]
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão pós-entrega: linha da aula acrescentada ao Extra sem apagar o original"} for k in ()})

_FIG_RPE = {"rpe-epsilon": 28, "rpe-clamp-loader": 28, "rpe-topo1": 25, "rpe-topo2": 25}
_DUP_RPE = {"helicase-atp": "ganho: ATP move a helicase; no rpe-clamp-loader abre o grampo β", "rpe-clamp-loader": "ganho: o ATP aqui abre o grampo β; no helicase-atp é o que move a helicase", "rpe-telomerase-mec": "ganho: RNA molde próprio da telomerase; no rnapol-primer é o primer de RNA"}
for _c in CARDS:
    if _c["key"] in _FIG_RPE:
        if _c["kind"] == "text":
            _c["extra_add"] = (_c.get("extra_add", "") + "<br><br>" if _c.get("extra_add") else "") + IMG(_FIG_RPE[_c["key"]])
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = "revisão pós-entrega: figura da lâmina 25 acrescentada ao Extra sem apagar o original (item visual)"
        else:
            _c["extra"] = _c.get("extra", "") + "<br><br>" + IMG(_FIG_RPE[_c["key"]])
    if _c["key"] in _DUP_RPE: _c["duplicacao_ok"] = _DUP_RPE[_c["key"]]
finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "como o DNA é copiado: semiconservativa, bidirecional, semidescontínua, e o papel de cada enzima", "centrais": [["princípios", "meselson"], ["enzimas", "polimerases", "enzimas"], ["síntese e revisão", "revisao-pol1", "por-que-5-3"], ["processividade", "grampo"], ["eucariotos", "euk-origens"]], "exemplos": [], "outras_aulas": ["reparo de DNA (Exercícios 3): não dado na aula"]}
ESCOPO["centrais"].append(["revisão pós-entrega", "rpe-lider", "rpe-telo-fim", "rpe-okazaki-ciclo"])
FORMATACAO_FINAL_14 = {"rpe-fidelidade": ["Before any <b>proofreading</b>, DNA polymerase already rejects most wrong nucleotides, because its {{c1::active site}} only fits a dNTP that forms a correct base pair with the template", "dNTP is a deoxynucleoside triphosphate.<br>The 3'→5' exonuclease then removes most errors that slip through.<br>The two layers together make replication highly accurate."], "rpe-nick": ["In vitro, with only <b>DNA polymerase I</b> and dNTPs, a single-strand gap is filled but the last nick stays open, because only {{c1::DNA ligase}} can join two chain ends", "A polymerase only adds to a 3'-OH, so the last nick, a missing phosphodiester bond, stays open.<br>The strand therefore remains in two pieces until ligase seals it."], "rpe-epsilon": ["In <b>DNA polymerase III</b>, the 3'→5' exonuclease that proofreads sits in the {{c1::ε}} subunit, while the α subunit adds nucleotides", "The α-ε-θ core appears twice in the dimer, one for each strand.<br><br>"], "rpe-clamp-loader": ["The <b>clamp loader</b> spends {{c1::ATP}} to open the β sliding clamp and close it around the DNA", "Without the clamp in place, DNA polymerase III falls off after a few hundred nucleotides.<br><br>"], "rpe-okazaki-ciclo": ["<div data-nebli-organizacao=\"true\"><b>Each Okazaki fragment</b>, in order:<br><br>- lays a short RNA primer on the lagging template: primase<br>- extends it until reaching the <b>previous primer</b>: {{c1::Pol III}}<br>- replaces that older primer with DNA: {{c1::Pol I}}<br>- seals the remaining nick: ligase</div>", "Pol III and Pol I are DNA polymerase III and DNA polymerase I.<br>Each fragment needs its own primer because Pol III can only extend an existing 3'-OH."], "rpe-telomerase-mec": ["<b>Telomerase</b> extends the 3' end of a chromosome by copying a template made of {{c1::RNA}} that it carries itself, and primase and polymerase then fill in the complementary strand", "The longer 3' strand leaves room for one more primer, so the lagging strand loses no sequence."], "rpe-origem-uma-vez": ["In <b>eukaryotes</b>, each replication origin fires only once per cell cycle, during {{c1::S phase}}", "This keeps the genome to a single copy per cycle, and neighboring bubbles merge.<br>A bacterial origin, by contrast, can start a new round before the previous one ends."]}
for _c in CARDS:  # formatação final independente (14/11) prevalece
    if _c["key"] in FORMATACAO_FINAL_14:
        _c["text"], _c["extra"] = FORMATACAO_FINAL_14[_c["key"]]

_SEM_T6 = {'rpe-epsilon': ['L28'], 'rpe-clamp-loader': ['L28']}
for _c in CARDS:  # figura retirada pela formatação final: o item visual fica com o card que tem a figura
    if _c['key'] in _SEM_T6: _c['itens'] = [x for x in _c.get('itens', []) if x not in _SEM_T6[_c['key']]]

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# ── Conferência de fim de UC01 (bq16/conferencia-uc01-nebli34.json, 14/11/2026): clínica (F-20261113-CLAUDE-04/09)
UC1F_RETIRAR = {
 "sh-1791730463761": "clínica: verso cita fluoroquinolonas (fármaco); associada de outra aula, sai só deste deck",
 "sh-1792240993866": "clínica: câncer e 'hallmark of cancer' (doença); associada de outra aula, sai só deste deck",
}
UC1F_TEXTO = {  # fármaco e tumor tirados, mecanismo mantido (exercício 9)
 "quimio": ['A block of <b>DNA replication</b> hits hardest the {{c1::rapidly dividing}} cells, because every cell cycle requires copying the whole genome in S phase',
            'Cells that rarely divide do not need to copy their DNA, so a replication block spares them.'],
}
for _c in CARDS:
    if _c["key"] in UC1F_TEXTO:
        _c["text"], _c["extra"] = UC1F_TEXTO[_c["key"]]
        _f = next(iter(_c["flags"].values()))
        _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _c["text"]))}
CARDS[:] = [c for c in CARDS if c["key"] not in UC1F_RETIRAR]
UC1F_ = "conferência de fim de UC01: " + LAC_
CARDS += finalizar([
 au('uc1f-senescencia', 'Without enough <b>telomerase</b>, telomeres shorten at every division until the cell stops dividing, a state called {{c1::replicative senescence}}',
    'A-aula', A_, 'telômero curto para a divisão (sem o exemplo tumoral)', 30, "Exercícios 2 q8",
    extra='Germ cells keep telomerase active, so their telomeres do not run down.<br>A cell that turns telomerase back on escapes this limit and can divide indefinitely.',
    itens=['X8', 'X7'], lacuna=UC1F_),
], HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in UC1F_RETIRAR]
