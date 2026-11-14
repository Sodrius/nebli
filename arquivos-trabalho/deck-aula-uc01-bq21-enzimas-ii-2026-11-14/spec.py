# Especificação — 21 Enzimas II (UC01 P2, Bioquímica; 35 lâminas pessoais + 9 da turma). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"irrev-mcat": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "suicida": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "comp-sitio": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "comp-vmax": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual", "Extra": "largura fixa das figuras do Extra trocada por largura responsiva (legível no celular); conteúdo igual"}, "ncomp-vmax": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual", "Extra": "largura fixa das figuras do Extra trocada por largura responsiva (legível no celular); conteúdo igual"}, "nc-alosterico": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "acomp-es": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "tab-comp": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "tab-acomp": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "tab-ncomp": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "efetor": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "cooperativa": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "fosforilacao": {"Text": "formatação retirada de dentro da lacuna e lacuna longa encurtada para o termo; conteúdo igual"}, "sh-1794621334313": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647344895": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1792240370195": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794624646155": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791000307300": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794500225735": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791000307677": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791000307927": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794624645603": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621334714": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647344519": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647344393": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647346746": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791000307427": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1791647345145": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621318321": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621332462": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}, "sh-1794621332851": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq21-20261114a"
SHORT = "bq21"
LESSON = "2026-uc01-bioquimica-21-enzimas-ii"
DECK = "NEBLI::UC01::P2::Bioquímica::21 Enzimas II"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 14/11/2026"
MEDIA = {f: f"img/{f}" for f in ('bq21-competitiva-mm.png', 'bq21-competitiva-lb.png', 'bq21-acompetitiva-lb.png', 'bq21-mista-lb.png', 'bq21-resumo-lb.png', 'bq21-sigmoide.png', 'bq21-sistema-k.png', 'bq21-sistema-v.png', 'bq21-pepsina.png', 'bq21-g6pase.png', 'bq21-fosforilase.png', 'bq21-malonato.png', 'bq21-atcase.png', 'bq21-acompetitiva-lb2.png')}
IMG = lambda f: f'<img src="{f}" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (14/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = []  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
ESCOPO = {"objetivo": "inibição (tipos e leitura gráfica), pH e regulação (alosteria, modificação covalente, isoenzimas, zimogênios)", "centrais": [["inibição", "reversivel", "irreversivel", "dialise", "competitiva-mm", "competitiva-lb", "comp-vmax", "resumo-tipos", "tab-comp", "q0276", "xy-exercicio", "cox2-seletivo"], ["regulação", "regulacao-vias", "alosterica-def", "sigmoide-fa", "k05", "alost-vs-covalente", "zimogenio"]], "exemplos": ["malonato", "dfp", "atcase", "retroinibicao", "fosforilase"], "outras_aulas": ["PFK-1 e F2,6BP (glicólise)", "piruvato carboxilase (gliconeogênese)", "Hb e cooperatividade (Hemoglobina)"]}
A_ = "A-bq21"
LAC_ = ("busquei em AnKing e AnKing-MCAT por palavra e por significado e li inteiras as seções FirstAid Enzyme kinetics, B&B Enzyme Inhibitors, Bootcamp Drug-Enzyme Interactions, "
        "MCAT Kaplan Ch-02 Enzymes, UWorld Enzyme Activity, Khan e MileDown Enzymes Regulation, OME, Physeo e Systems (busca/secoes-tema.txt), com as notas NEBLI vivas (busca/semantica.jsonl); "
        "nenhum card cobra esta relação do item")
EXCLUIDOS = [(1472426600174, "repete 1472426585896 (inibidor competitivo irreversível muda Vmax)"), (1554089858860, "cooperatividade com lacuna longa; Hb é outra aula"),
             (1554094176747, "efetor homotrópico: cooperatividade da Hb; a aula não usa o termo"), (1554090666541, "retroinibição: cópia NEBLI viva 1791647344519 já cobre"),
             (1554079067191, "fosforilase como classe de enzima: aula 20/glicogênio")]
FORA_DO_RECORTE = []
YES = "ganho: pergunta diferente (semelhança ao substrato, reversão por [S] ou sítio ativo) e tipo de inibidor diferente; a resposta curta é sim/não"
CARDS = [
 # B1 — inibição (lâminas 1-19 e turma)
 au('freio-controle', '<b>Inhibition</b> blocks an enzyme from outside, temporarily or permanently, whereas {{c1::regulation}} uses sensors built into the enzyme to adjust its activity in real time', 'A-aula', A_, 'inibição × regulação', 1, "lâmina 1",
    extra='Inhibition only lowers activity, and from outside.<br>Regulation can raise or lower it, through sensors built into the enzyme, such as allosteric sites.', itens=['L1'], lacuna=LAC_),
 au('reversivel', 'A <b>reversible inhibitor</b> stays in equilibrium with the enzyme because it binds by {{c1::noncovalent}} bonds', 'V-pilar', A_, 'inibidor reversível', 2, "lâminas 2-3; lâmina 3 da turma",
    extra='Binding and release are fast, so removing the inhibitor, for example by dialysis, restores the activity.<br>Inhibitors can be normal cell constituents or foreign substances.', itens=['L2', 'T3'], lacuna=LAC_),
 au('irreversivel', '<b>Irreversible inhibitors</b> such as organophosphates bind the enzyme {{c1::covalently}}, so activity returns only when new enzyme is made', 'V-pilar', A_, 'inibidor irreversível', 3, "lâmina 3; lâmina 3 da turma",
    extra='Examples: DFP on acetylcholinesterase, cyanide on cytochrome oxidase and aspirin on cyclooxygenase.', itens=['L3', 'T3'], lacuna=LAC_),
 ak('irrev-mcat', 1554093318717, 'A-aula', A_, 'irreversível liga covalentemente o sítio ativo', 3, "lâmina 3", origin="MCAT", itens=['L3'],
    text='A/an {{c2::irreversible}} <i>inhibitor</i> is any inhibitor that {{c1::covalently binds}} to the {{c1::active}} site of some enzyme, thus eliminating its activity.'),
 ak('suicida', 1554093396253, 'A-aula', A_, 'inibição suicida', 3, "Lehninger 6.3", origin="MCAT", itens=['F69-1'],
    text='{{c1::Suicide inhibition::... inhibition}} is an {{c2::irreversible}} form of enzyme inhibition that occurs when an enzyme binds a substrate analog and forms a stable complex.'),
 au('dialise', '<b>Reversible</b> and irreversible inhibition can be told apart by removing the inhibitor through {{c1::dialysis}} and checking whether the activity returns', 'V-prova', A_, 'diálise distingue reversível', 3, "prova P1 2020 Exercício 4",
    extra='Activity returns only if the inhibitor was reversible.<br>An irreversible inhibitor stays bound covalently and is not removed by dialysis.', itens=['F13-1'], lacuna=LAC_),
 au('irrev-alvos', ORG('<b>Irreversible inhibitors</b> and the enzyme each one blocks:<br><br>- organophosphate DFP: {{c1::acetylcholinesterase}}<br>- cyanide: {{c1::cytochrome oxidase}}<br>- aspirin, by acetylation: {{c1::cyclooxygenase}}'), 'A-aula', A_, 'alvos dos irreversíveis', 3, "lâmina 3",
    extra='Each one blocks its enzyme for good, so activity returns only when new enzyme is made.<br>Cyanide stops the last complex of the respiratory chain.', itens=['L3'], organizador=True, lacuna=LAC_),
 au('iodoacetamida', '<b>Iodoacetamide</b>, a group-specific irreversible inhibitor, reacts with the <u>SH group</u> of {{c1::cysteine}} residues in the active site', 'R-detalhe', A_, 'reagente grupo-específico', 3, "lâmina 3 da turma",
    extra='Organophosphates are group-specific too, reacting with the active-site serine.', itens=['T3'], lacuna=LAC_),
 au('dfp', '<b>DFP</b> (diisopropyl fluorophosphate) covalently blocks acetylcholinesterase, so acetylcholine {{c1::accumulates}} at the synapse and the impulse does not end', 'A-aula', A_, 'DFP e acetilcolinesterase', 6, "lâmina 6",
    extra='The muscles stay contracted, including the respiratory ones.', itens=['L6'], lacuna=LAC_),
 au('aspirina-plaqueta', '<b>Aspirin</b> inhibits cyclooxygenase irreversibly, and because the anucleate cells that aggregate to plug a wound cannot make new enzyme, the effect lasts until the marrow releases new {{c1::platelets}}', 'A-aula', A_, 'irreversível dura até nova enzima', 3, "lista INIBIÇÃO q4 e resolução",
    extra='Aspirin acetylates the enzyme covalently.<br>Recovery takes about 7 to 10 days.', itens=['F4-4', 'F65-2'], lacuna=LAC_),
 au('ki', 'In <b>competitive inhibition</b>, the inhibitor (I) binds the free enzyme (E) to form EI, and the dissociation constant [E][I]/[EI] is called {{c1::Ki}}', 'A-aula', A_, 'constante Ki', 10, "lâmina 10; resumo de veterano",
    extra='A smaller Ki means tighter binding, so a more effective inhibitor.<br>E and I stay in equilibrium with EI.', itens=['L10'], lacuna=LAC_),
 ak('comp-sitio', 1554090838792, 'A-aula', A_, 'competitivo no sítio ativo', 10, "lâmina 10", origin="MCAT", itens=['L10'],
    text='A/an {{c1::competitive inhibitor::... inhibitor}} binds at the {{c2::active}} site and thus prevents the substrate from binding.'),
 au('malonato', '<b>Malonate</b>, a structural analog of succinate, binds succinate dehydrogenase but does not react, so it inhibits the enzyme {{c1::competitively}}', 'A-aula', A_, 'malonato', 11, "lâmina 11",
    extra='It has two carboxylates like succinate but no CH2-CH2 to oxidize.<br><br>' + IMG('bq21-malonato.png'), itens=['L11'], lacuna=LAC_),
 au('competitiva-mm', 'With a <b>competitive inhibitor</b>, the Michaelis-Menten curves still reach the same Vmax, but the substrate (S) concentration giving Vmax/2 rises to the apparent Km, {{c1::αKm}}', 'V-pilar', A_, 'competitiva na hipérbole', 12, "lâmina 12; resumo de veterano",
    extra='α = 1 + [I]/Ki grows with inhibitor concentration.<br>Enough substrate displaces the inhibitor.<br><br>' + IMG('bq21-competitiva-mm.png'), itens=['L12', 'F44-1'], lacuna=LAC_),
 au('competitiva-lb', 'In a <b>Lineweaver-Burk</b> plot with a competitive inhibitor, the lines cross the y axis at the same {{c1::1/Vmax}}, while the slope rises by α = 1 + [I]/Ki', 'V-pilar', A_, 'competitiva no duplo-recíproco', 13, "lâmina 13",
    extra='[I] is the inhibitor concentration and Ki its dissociation constant.<br>The x intercept, −1/αKm, moves toward zero as Km rises.' + '<br><br>' + IMG('bq21-competitiva-lb.png'), itens=['L13'], lacuna=LAC_),
 ak('comp-vmax', 1472426576894, 'V-pilar', A_, 'competitivo reversível: Km muda', 13, "lâminas 12-13", itens=['L12', 'L13'],
    text='When using a(n) {{c1::reversible competitive}} inhibitor, the {{c2::Km}} changes, while the {{c2::Vmax}} remains the same'),
 ak('ncomp-vmax', 1472426585896, 'A-aula', A_, 'não competitivo: Vmax muda', 14, "lâmina 14; resumo de veterano", itens=['L14', 'F44-1'],
    text='When using a(n) {{c1::noncompetitive}} or {{c1::irreversible competitive}} inhibitor, the {{c2::Vmax}} changes, while the {{c2::Km}} remains the same'),
 ak('rc-semelhante', 1472426609949, 'A-aula', A_, 'competitivo reversível lembra o substrato', 10, "lâmina 10", itens=['L10']),
 ak('ic-semelhante', 1472426614133, 'A-aula', A_, 'competitivo irreversível lembra o substrato', 10, "lâmina 10", itens=['L10'], duplicacao_ok=YES),
 ak('nc-semelhante', 1472426616871, 'A-aula', A_, 'não competitivo não lembra o substrato', 14, "lâmina 14", itens=['L14'], duplicacao_ok=YES),
 ak('rc-supera', 1472426619514, 'A-aula', A_, 'competitivo reversível superado por [S]', 10, "lâmina 4 da turma", itens=['T4'], duplicacao_ok=YES),
 ak('ic-supera', 1472426621969, 'A-aula', A_, 'irreversível não é superado por [S]', 10, "lâmina 4 da turma", itens=['T4'], duplicacao_ok=YES),
 ak('nc-supera', 1472426624361, 'A-aula', A_, 'não competitivo não é superado por [S]', 14, "lâmina 4 da turma; resumo de veterano", itens=['T4', 'F44-1'], duplicacao_ok=YES),
 ak('rc-sitio', 1472426626716, 'A-aula', A_, 'competitivo reversível no sítio ativo', 10, "lâmina 10", itens=['L10'], duplicacao_ok=YES),
 ak('ic-sitio', 1472426629660, 'A-aula', A_, 'competitivo irreversível no sítio ativo', 10, "lâmina 10", itens=['L10'], duplicacao_ok=YES),
 ak('nc-sitio', 1472426631686, 'A-aula', A_, 'não competitivo fora do sítio ativo', 14, "lâmina 14", itens=['L14'], duplicacao_ok=YES),
 ak('nc-alosterico', 1554091775134, 'A-aula', A_, 'não competitivo em sítio alostérico', 14, "lâmina 14", origin="MCAT", itens=['L14'],
    text='A/an {{c1::noncompetitive inhibitor::... inhibitor}} binds at a(n) {{c2::allosteric site}}, away from the active site.'),
 ak('acomp-es', 1554091252557, 'A-aula', A_, 'acompetitivo liga só ES', 15, "lâmina 15", origin="MCAT", itens=['L15'],
    text='A/an {{c1::uncompetitive inhibitor::... inhibitor}} binds only with the {{c2::enzyme-substrate complex}}.'),
 au('nc-porque', 'Vmax falls with a <b>noncompetitive</b> inhibitor because there is {{c1::less active enzyme}}, while Km stays the same because substrate binding is not affected', 'A-aula', A_, 'por que Vmax cai no não competitivo', 14, "resumo de veterano P2",
    extra='Extra substrate cannot rescue the enzyme, since the inhibitor does not compete for the active site.', itens=['F44-1'], lacuna=LAC_),
 au('acompetitiva', 'An <b>uncompetitive inhibitor</b> binds only the enzyme-substrate complex, so in a Lineweaver-Burk plot the lines stay {{c1::parallel}} while Km and Vmax both fall', 'A-aula', A_, 'acompetitiva no duplo-recíproco', 16, "lâminas 15-16",
    extra='The slope Km/Vmax is unchanged because both fall by the same factor α′.' + '<br><br>' + IMG('bq21-acompetitiva-lb2.png'), itens=['L15', 'L16'], lacuna=LAC_),
 au('mista', 'A <b>mixed inhibitor</b> binds both the free enzyme and the enzyme-substrate complex, away from the active site, so its Lineweaver-Burk lines cross {{c1::left}} of the y axis', 'A-aula', A_, 'mista no duplo-recíproco', 18, "lâminas 17-18",
    extra='Both slope and y intercept change.<br>Vmax always falls and Km usually changes.<br><br>' + IMG('bq21-mista-lb.png'), itens=['L17', 'L18'], lacuna=LAC_),
 au('nao-comp-puro', '<b>Pure noncompetitive</b> inhibition is the special mixed case in which the inhibitor binds the free enzyme (E) and the enzyme-substrate complex (ES) equally, so Vmax falls and Km {{c1::stays the same}}', 'A-aula', A_, 'não competitivo puro', 19, "lâmina 19; Lehninger 6.3",
    extra='Uncompetitive and mixed inhibition are seen mostly in enzymes with two or more substrates.', itens=['L19', 'F69-2'], lacuna=LAC_),
 au('nc-puro-lb', 'In pure <b>noncompetitive</b> inhibition (α = α′), the Lineweaver-Burk lines cross at one point on the {{c1::x axis}}', 'A-aula', A_, 'não competitiva pura no duplo-recíproco', 18, "lâmina 18; Lehninger 6.3",
    extra='Km is unchanged and 1/Vmax rises, so every line keeps the same x intercept.<br>α and α′ measure binding to the free enzyme and to the enzyme-substrate complex.<br>Mixed inhibitors, with α different from α′, cross left of the y axis.', itens=['L19', 'F69-2'], lacuna=LAC_),
 au('km-aparente', ORG('<b>Apparent Km</b> with a reversible inhibitor:<br><br>- competitive: {{c1::αKm}}<br>- uncompetitive: {{c1::Km/α′}}<br>- mixed: {{c1::αKm/α′}}'), 'R-org', A_, 'Km aparente por tipo', 19, "Lehninger 6.3; lâminas 12, 16 e 18",
    extra='α grows when the inhibitor binds the free enzyme, and α′ when it binds the enzyme-substrate complex.<br>Apparent Vmax is Vmax/α′.', itens=['F69-2'], organizador=True, lacuna=LAC_),
 au('resumo-tipos', ORG('<b>Lineweaver-Burk change</b> by inhibitor type:<br><br>- slope changes, y intercept same: {{c1::competitive}}<br>- slope same, both intercepts change: {{c1::uncompetitive}}<br>- slope and y intercept change: {{c1::mixed}}'), 'V-pilar', A_, 'tipos de inibição no duplo-recíproco', 19, "lâmina 19",
    extra='Competitive raises Km, uncompetitive lowers Km and Vmax, noncompetitive lowers only Vmax.', itens=['L19'], organizador=True, lacuna=LAC_),
 ak('tab-comp', 1554091909204, 'V-pilar', A_, 'competitiva: Vmax igual, Km sobe', 19, "lâmina 19; q-0276", origin="MCAT", itens=['L19', 'Q0276'],
    text='In {{c2::competitive}} <i>inhibition</i>:<br><br>Vmax: {{c1::has no change}}.<br>Km: {{c1::goes up}}.'),
 ak('tab-acomp', 1554091974685, 'A-aula', A_, 'acompetitiva: os dois caem', 19, "lâmina 19", origin="MCAT", itens=['L19'],
    text='In {{c2::uncompetitive}} <u>inhibition</u>:<br><br>Vmax: {{c1::goes down}}.<br>Km: {{c1::goes down}}.'),
 ak('tab-ncomp', 1554092016577, 'A-aula', A_, 'não competitiva: Vmax cai', 19, "lâmina 19", origin="MCAT", itens=['L19'],
    text='In {{c2::noncompetitive}} <b>inhibition</b>:<br><br>Vmax: {{c1::goes down}}.<br>Km: {{c1::has no change}}.'),
 ak('graf-comp', 1554092788739, 'A-aula', A_, 'gráfico competitivo', 19, "lâminas 12-13", origin="MCAT", itens=['L13']),
 ak('graf-acomp', 1554092854995, 'A-aula', A_, 'gráfico acompetitivo', 19, "lâmina 16", origin="MCAT", itens=['L16']),
 ak('graf-ncomp', 1554093123904, 'A-aula', A_, 'gráfico não competitivo', 19, "lâmina 18", origin="MCAT", itens=['L18']),
 au('q0276', 'If an inhibitor leaves Vmax unchanged but doubles the substrate concentration needed for half of <b>Vmax</b>, the inhibition is {{c1::competitive}}', 'V-prova', A_, 'Vmax igual, Km dobra', 19, "prova P2 (q-0276)",
    extra='Excess substrate displaces the inhibitor, so the same Vmax is still reached.', itens=['Q0276'], lacuna=LAC_),
 au('xy-exercicio', 'With a first <b>inhibitor</b>, Km rose from 10 to 30 µM at the same Vmax, and with a second, Vmax fell from 44 to 9 at the same Km, so they are {{c1::competitive}} and {{c1::noncompetitive}}, in that order', 'V-prova', A_, 'inibidores X e Y', 19, "prova: lista INIBIÇÃO q1 e resolução",
    extra='Higher Km at the same Vmax: competitive.<br>Lower Vmax at the same Km: noncompetitive.', itens=['F4-1', 'F65-1'], lacuna=LAC_),
 sh(1794621334313, 'azul', A_, 'intercepto y = 1/Vmax', 19, "nota viva da 20 (AnKing): compilado 2023 q15 e P1 2021 q15 (antabuse)", itens=['F6-2', 'F14-1']),
 sh(1794621334714, 'azul', A_, 'intercepto y maior, Vmax menor', 19, "nota viva da 20 (AnKing): antabuse diminui Vmax", itens=['F6-2', 'F14-1']),
 au('metanol', '<b>Methanol</b> and ethanol are substrates of the same alcohol dehydrogenase, and ethanol, with higher affinity, slows methanol oxidation by raising the apparent {{c1::Km}} of methanol', 'A-aula', A_, 'etanol compete com metanol', 10, "lista INIBIÇÃO q3; Lehninger 6.3",
    extra='Ethanol acts as a competitive inhibitor of methanol oxidation.<br>Vmax does not change, because excess substrate can still win the active site.', itens=['F4-3'], lacuna=LAC_),
 au('cox2-seletivo', 'Selective <b>COX-2</b> (cyclooxygenase-2) inhibitors exploit {{c1::structural differences}} between the substrate-binding sites of COX-1 and COX-2', 'V-prova', A_, 'desenho racional seletivo', 9, "prova P1 2020 Exercício 5; lâminas 5-6 da turma",
    extra='Rational drug design uses the enzyme structure to make inhibitors with fewer side effects.', itens=['T5', 'F13-2'], lacuna=LAC_),
 sh(1794621332462, 'azul', A_, 'Km e afinidade (Ks)', 2, "nota viva da 20: lâmina 1 da turma", itens=['T1']),
 sh(1794621332851, 'azul', A_, 'kcat', 2, "nota viva da 20: lâmina 2 da turma", itens=['T2']),
 sh(1794621333100, 'azul', A_, 'kcat/Km eficiência', 2, "nota viva da 20: lâmina 2 da turma (eficiência e limite da difusão)", itens=['T2']),
 # B2 — pH (lâminas 20-23)
 au('ph-indica', 'Activity depends on <b>pH</b> because the {{c1::charge}} of catalytic amino acids changes with it, so the activity × pH curve reveals which of them take part in catalysis', 'A-aula', A_, 'pH indica resíduos catalíticos', 20, "lâmina 20",
    extra='Each enzyme has an optimal pH where activity is highest.', itens=['L20'], lacuna=LAC_),
 sh(1794621318068, 'azul', A_, 'curva em sino', 20, "nota viva da 20: lâmina 20 (pH ótimo)", itens=['L20']),
 sh(1794621320758, 'azul', A_, 'quimotripsina ótimo pH 8', 20, "nota viva da 20: lâminas 20-22", itens=['L20']),
 sh(1794621318321, 'azul', A_, 'grupo catalítico e Vmax com o pH', 20, "nota viva da 20: lâmina 20 e lista ENZIMAS q1", itens=['L20']),
 au('ph-otimos', 'Optimal <b>pH</b>: pepsin works best near pH {{c1::2}}, and glucose 6-phosphatase near pH {{c1::8}}', 'A-aula', A_, 'pH ótimo de pepsina e glicose 6-fosfatase', 21, "lâminas 21-22",
    extra='The optimum tracks the surroundings: gastric juice is pH 1 to 2 and liver cytosol about 7.2.' + '<br><br>' + IMG('bq21-pepsina.png') + IMG('bq21-g6pase.png'), itens=['L21', 'L22'], lacuna=LAC_),
 au('pka-ambiente', 'A <b>lysine</b> side chain near positive charges has a {{c1::lower}} pKa, because repulsion destabilizes its protonated NH3+ form', 'A-aula', A_, 'pKa muda com o ambiente', 23, "lâmina 23",
    extra='Near negative charges the NH3+ form is stabilized and the pKa rises.<br>So a residue in the folded enzyme may titrate far from its free value.', itens=['L23'], lacuna=LAC_),
 # B3 — regulação (lâminas 24-35 e turma)
 au('regulacao-vias', ORG('<b>Ways to regulate</b> enzyme activity:<br><br>- changes the amount of enzyme: {{c1::synthesis and degradation}}<br>- noncovalent binding of a modulator: {{c1::allosteric}} regulation<br>- group added by a bond: {{c1::covalent modification}}<br>- peptide bonds cut: {{c1::proteolytic activation}}'), 'V-pilar', A_, 'vias de regulação', 24, "lâmina 6 da turma; resumo de veterano",
    extra='Changing the amount is slow, the other three act on enzyme already present.', itens=['T6', 'F44-2'], organizador=True, lacuna=LAC_),
 sh(1791647344393, 'azul', A_, 'quantidade de enzima é o controle mais lento', 24, "nota viva da UC03: lâmina 6 da turma", itens=['T6']),
 au('homotropico', 'In a <b>homotropic</b> allosteric enzyme, the molecule that modulates the enzyme is its own {{c1::substrate}}', 'A-aula', A_, 'homotrópico × heterotrópico', 25, "q-0328; Lehninger 6.5",
    extra='In a heterotropic enzyme the modulator is a different molecule, such as CTP on aspartate transcarbamoylase.<br>Substrate-induced cooperativity is the homotropic case.', itens=['Q0328'], lacuna=LAC_),
 au('alost-irreversiveis', '<b>Allosteric enzymes</b> usually catalyze the {{c1::irreversible}} steps of a pathway, so controlling them controls the whole sequence', 'A-aula', A_, 'alostéricas nos passos irreversíveis', 25, "resumo de veterano P2; Lehninger 6.5",
    extra='Shutting the first step saves all the material of the later steps.', itens=['F44-2'], lacuna=LAC_),
 au('alosterica-def', 'In an <b>allosteric</b> interaction, a ligand bound at one site changes the {{c1::binding properties}} of another site on the protein', 'V-prova', A_, 'definição de alosteria', 25, "prova P2 (q-0328); caderno P2",
    extra='Cooperativity is different: a ligand at one site changes later binding at the same kind of site.<br>Allosteric effects act between different sites.', itens=['Q0328', 'F48-1'], lacuna=LAC_),
 ak('efetor', 1554093877892, 'A-aula', A_, 'efetor alostérico', 25, "lâmina 25", origin="MCAT", itens=['L25'], uncloze=[2],
    text='A/an {{c1::allosteric effector::... effector}} binds at the allosteric site and induces a change in the conformation of the enzyme, which could increase or decrease enzymatic activity.'),
 au('modulador-positivo', 'A positive <b>allosteric modulator</b> binds a site away from the active site and favors the {{c1::relaxed}} form, which is the more active one', 'A-aula', A_, 'modulador positivo', 25, "lâmina 25; resumo de veterano",
    extra='Negative modulators favor the less-active, tense form.<br>The modulator binds elsewhere, so it does not compete with the substrate.', itens=['L25', 'F44-2'], lacuna=LAC_),
 au('atcase', '<b>CTP</b> (cytidine triphosphate), the end product of the pathway, binds the regulatory subunits of aspartate transcarbamoylase and favors its inactive, {{c1::tense}} state', 'A-aula', A_, 'ATCase e CTP', 26, "lâmina 26; lâminas 7-8 da turma; Lehninger 6.5",
    extra='The tense state is called T and the relaxed state R.<br>ATP, a positive modulator, favors the active R state.<br>The enzyme has six catalytic and six regulatory chains.' + '<br><br>' + IMG('bq21-atcase.png'), itens=['L26', 'T7', 'F69-4'], lacuna=LAC_),
 au('atcase-reacao', '<b>Aspartate transcarbamoylase</b> joins carbamoyl phosphate with aspartate in the first step of {{c1::pyrimidine}} synthesis', 'R-detalhe', A_, 'reação da ATCase', 26, "lâmina 8 da turma; Lehninger 6.5",
    extra='CTP, an end product of that pathway, is its feedback inhibitor.', itens=['T7'], lacuna=LAC_),
 au('retroinibicao', 'In <b>feedback inhibition</b>, isoleucine, the end product of its pathway, inhibits {{c1::threonine dehydratase}}, the first enzyme of the pathway', 'A-aula', A_, 'treonina desidratase e isoleucina', 27, "lâmina 27",
    extra='The end product shuts down its own pathway, so the cell does not waste material making more than it needs.', itens=['L27'], lacuna=LAC_),
 sh(1791647344519, 'azul', A_, 'retroinibição', 27, "nota viva da UC03: lâmina 27", itens=['L27']),
 sh(1794624645603, 'verde', A_, 'alostérica sigmoide', 28, "cópia NEBLI viva da AnKing 1472426633744: lâmina 28", itens=['L28']),
 ak('cooperativa', 1554089562589, 'A-aula', A_, 'cooperatividade positiva sigmoide', 28, "lâmina 28; Lehninger 6.5", origin="MCAT", itens=['L28', 'F69-3'],
    text='{{c2::Positive cooperative}} enzymes display a {{c1::sigmoidal::shape}} curve.'),
 au('k05', 'For an <b>allosteric enzyme</b>, the substrate concentration giving Vmax/2 is called {{c1::K0.5}}, not Km, because the sigmoid curve does not follow Michaelis-Menten', 'V-pilar', A_, 'K0,5', 28, "lâmina 28; Lehninger 6.5",
    extra='The sigmoid shape reflects cooperation between subunits.<br><br>' + IMG('bq21-sigmoide.png'), itens=['L28', 'F69-3'], lacuna=LAC_),
 au('sistema-k', 'A positive <b>modulator</b> of a K-type allosteric enzyme shifts the sigmoid curve and {{c1::lowers}} K0.5, while Vmax stays the same', 'A-aula', A_, 'modulador muda K0,5', 29, "lâmina 29",
    extra='A negative modulator shifts it to the right and raises K0.5.' + '<br><br>' + IMG('bq21-sistema-k.png'), itens=['L29'], lacuna=LAC_),
 au('sistema-v', 'In an <b>allosteric</b> enzyme whose modulator raises or lowers the plateau of the curve but leaves K0.5 unchanged, the system is called {{c1::V-type}}', 'A-aula', A_, 'modulador muda Vmax', 30, "lâmina 30",
    extra='K-type systems, the more common ones, change K0.5 instead.' + '<br><br>' + IMG('bq21-sistema-v.png'), itens=['L30'], lacuna=LAC_),
 au('fosforilase', 'Phosphorylase kinase uses ATP to phosphorylate a {{c1::serine}} of glycogen <b>phosphorylase</b> b, converting it into the more active phosphorylase a', 'A-aula', A_, 'fosforilase b → a', 32, "lâmina 32; lâmina 8 da turma",
    extra='Phosphorylase phosphatase removes the phosphate and returns it to the b form.' + '<br><br>' + IMG('bq21-fosforilase.png'), itens=['L32'], lacuna=LAC_),
 au('quinases', 'Protein kinases transfer the terminal phosphate of <b>ATP</b> to the hydroxyl group of serine, threonine or {{c1::tyrosine}}', 'A-aula', A_, 'quinases e resíduos', 32, "lâmina 32; Lehninger 6.5",
    extra='The added phosphate carries negative charges that change the enzyme\'s shape and activity.<br>Phosphatases remove it by hydrolysis.', itens=['L32'], lacuna=LAC_),
 sh(1791647345145, 'azul', A_, 'fosforilação inativa a glicogênio sintase', 32, "nota viva da UC03 (AnKing): q-0286", itens=['Q0286']),
 sh(1791647344895, 'azul', A_, 'fosforilação ativa a glicogênio fosforilase', 32, "nota viva da UC03 (AnKing): lâmina 32", itens=['L32']),
 sh(1792240370195, 'azul', A_, 'desfosforilação inativa a glicogênio fosforilase', 32, "nota viva NEBLI (AnKing): lâmina 32", itens=['L32']),
 ak('fosforilacao', 1554094374277, 'A-aula', A_, 'fosforilação é covalente', 32, "lâmina 32; questão q-0286", origin="MCAT", itens=['L32', 'Q0286'],
    text='{{c1::Phosphorylation}} is the {{c3::covalent::type of bond}} binding of a {{c2::phosphoryl group}} (PO<sub>3</sub><sup>-</sup>) to an organic molecule.'),
 au('alost-vs-covalente', '<b>Allosteric</b> regulation works by {{c1::noncovalent}} binding of a modulator, whereas phosphorylation adds a group by a {{c1::covalent}} bond to specific residues', 'V-prova', A_, 'alosteria × fosforilação', 32, "prova: compilado 2023 q13; P2 turma 113 q13; q-0286",
    extra='The binding is reversible, and a phosphatase reverses phosphorylation.<br>The same enzyme can be controlled both ways, for example by a modulator and by phosphorylation.', itens=['F6-1', 'F36-1', 'Q0286', 'F44-2'], lacuna=LAC_),
 au('inibidores-naturais', '<b>Inhibitors</b> made by the cell itself usually act as {{c1::allosteric}} modulators, so changing their concentration controls the rate of the reaction', 'R-detalhe', A_, 'inibidores naturais', 25, "resumo de veterano P2",
    extra='Foreign inhibitors include drugs and poisons.', itens=['F45-1'], lacuna=LAC_),
 sh(1794621331502, 'azul', A_, 'isoenzimas', 33, "nota viva da 20: lâmina 33", itens=['L33', 'F45-1']),
 sh(1794621330658, 'azul', A_, 'hexoquinase × glicoquinase', 33, "nota viva da 20: lâminas 33-34", itens=['L33', 'L34']),
 sh(1791647346746, 'azul', A_, 'glicoquinase Km alto', 34, "nota viva da UC03: lâmina 34", itens=['L34']),
 sh(1794624646155, 'azul', A_, 'hexoquinase inibida por G6P', 34, "nota viva NEBLI (AnKing): lâmina 34", itens=['L34']),
 au('gk-g6p', 'In the liver, <b>glucokinase</b>, unlike hexokinase, is not inhibited by {{c1::glucose 6-phosphate}}', 'A-aula', A_, 'glicoquinase sem inibição por G6P', 34, "lâmina 34",
    extra='With its high Km it keeps phosphorylating glucose after a meal.', itens=['L34'], lacuna=LAC_),
 au('aldh-isoformas', 'The <b>aldehyde dehydrogenase</b> isoform with the low Km, which works on acetaldehyde even at low concentration, is the {{c1::mitochondrial}} one', 'A-aula', A_, 'isoformas da aldeído desidrogenase', 33, "lâmina 1 da turma",
    extra='The cytosolic isoform has the high Km.<br>Variants of the same enzyme with different Km are isoenzymes.', itens=['T1'], lacuna=LAC_),
 au('zimogenio', '<b>Zymogens</b> such as pepsinogen are activated by cleavage of {{c1::peptide bonds}}, an irreversible step that exposes the active site only where the enzyme is needed', 'V-pilar', A_, 'zimogênio', 35, "lâmina 35; resumos de veterano",
    extra='Storing the inactive form protects the producing cell from digesting itself.<br>The cleavage happens outside the cell, where the enzyme is needed.', itens=['L35', 'F44-3', 'F45-2'], lacuna=LAC_),
 ak('zimogenio-mcat', 1554094708656, 'A-aula', A_, 'zimogênio precisa ser modificado', 35, "lâmina 35", origin="MCAT", itens=['L35']),
 sh(1791000307300, 'azul', A_, 'proteases pancreáticas como zimogênios', 35, "nota viva da UC08: lâmina 35", itens=['L35']),
 sh(1791000307427, 'azul', A_, 'tripsinogênio → tripsina', 35, "nota viva da UC08: lâmina 35", itens=['L35', 'T8']),
 sh(1794500225735, 'azul', A_, 'enteropeptidase ativa tripsinogênio', 35, "nota viva NEBLI: lâmina 35", itens=['L35', 'T8']),
 sh(1791000307677, 'azul', A_, 'tripsina ativa as pró-enzimas', 35, "nota viva da UC08: lâmina 35; cascata", itens=['T8']),
 sh(1791000307927, 'azul', A_, 'quimotripsinogênio ativado por tripsina', 35, "nota viva NEBLI: lâmina 35", itens=['L35']),
 au('quem-age', ORG('<b>What acts</b> on the enzyme in each mechanism:<br><br>- allosteric regulation: a {{c1::modulator}} bound to a regulatory site<br>- phosphorylation: a {{c1::kinase}} that transfers phosphate from ATP<br>- zymogen activation: a {{c1::protease}} that cuts peptide bonds'), 'A-aula', A_, 'quem age em cada mecanismo', 35, "lista INIBIÇÃO q2",
    extra='A phosphatase undoes phosphorylation.<br>Kinase and zymogen cascades also amplify the first signal.', itens=['F4-2'], organizador=True, lacuna=LAC_),
 au('cascata', 'In the <b>coagulation cascade</b>, each activated protease cuts the next inactive precursor, a {{c1::zymogen}}, so a small initial signal is amplified', 'A-aula', A_, 'cascata de zimogênios', 35, "lâminas 8-9 da turma",
    extra='Phosphorylation cascades amplify signals in the same way.', itens=['T8'], lacuna=LAC_),
 au('comparacao', ORG('<b>Regulation mechanisms</b> by speed and permanence:<br><br>- change in enzyme amount: the {{c1::slowest}} response<br>- allosteric modulation: {{c1::reversible}}, lasts while the modulator stays bound<br>- phosphorylation: removed by a {{c1::phosphatase}}<br>- zymogen activation: {{c1::irreversible}} cleavage'), 'A-aula', A_, 'comparação dos mecanismos de regulação', 35, "lista INIBIÇÃO q2",
    extra='Cascades of kinases or of zymogens amplify the first signal.<br>Allosteric and covalent changes act on enzyme already present.', itens=['F4-2'], organizador=True, lacuna=LAC_),
]

from nebli.spec_lib import _call as _c_
for _k, _nid in (('comp-vmax', 1472426576894), ('ncomp-vmax', 1472426585896)):
    _x = _c_("notesInfo", notes=[_nid])[0]["fields"]["Extra"]["value"]
    _cr = _re.compile(r"(?:\s*<br\s*/?>\s*)*(?:<(?:em|span|i|div)[^>]*>\s*)*(?:Photo\s*cr(?:<[^>]*>)*edit|Image\s*cr(?:<[^>]*>)*edit|Image licensed|Image\(s\) licensed|Image\(s\) provided)[\s\S]*?(?=<img|\Z)", _re.I)
    _cr2 = _re.compile(r"(?:\s*<br\s*/?>\s*)*<(em|i|span)\b[^>]*>(?:(?!</\1>)[\s\S])*?(?:Wikimedia Commons|Public domain|CC BY)(?:(?!</\1>)[\s\S])*?</\1>", _re.I)
    _x = _re.sub(r"(?:\s*<br\s*/?>\s*)+$", "", _cr2.sub("", _cr.sub("", _x))).strip()
    next(c for c in CARDS if c["key"] == _k)["extra"] = _re.sub(r'\swidth="\d+"', ' style="width:100%;max-width:700px;height:auto"', _x)
# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/aplicado-bq21.json): chaves bqr-
BQR_YESNO = {"rc-semelhante", "ic-semelhante", "nc-semelhante", "rc-supera", "ic-supera", "nc-supera", "rc-sitio", "ic-sitio", "nc-sitio"}
BQR_RETIRAR = BQR_YESNO | {"irreversivel", "tab-comp", "tab-ncomp", "nao-comp-puro", "cooperativa", "fosforilacao", "zimogenio-mcat",
                           "sh-1791647344393", "sh-1791000307427"}  # sh: só sai a associação (nota de outra aula, não se suspende); motivos em retirado-motivos.json
_it = {c["key"]: c.get("itens", []) for c in CARDS}
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
RPE_ = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
CARDS += [
 au('bqr-inibidores-sitio', ORGD('<b>Reversible inhibitors</b> by where they bind:<br><br>- free enzyme at the active site, displaced by more substrate: {{c1::competitive}}<br>- only the enzyme-substrate complex: {{c1::uncompetitive}}<br>- free enzyme and complex equally, away from the active site: {{c1::noncompetitive}}<br>- free enzyme and complex unequally, away from the active site: {{c1::mixed}}'), 'V-pilar', A_, 'os quatro reversíveis pelo local de ligação', 19, "lâminas 10, 14, 15, 17 e 19; lâmina 4 da turma; resumo de veterano P2 (Aula 9, §3); Lehninger 6.3",
    extra='Only the competitive inhibitor resembles the substrate, and only it is overcome by raising [S].<br>Irreversible inhibitors bind covalently and are not removed by dialysis.',
    itens=list(dict.fromkeys(['L10', 'L14', 'L15', 'L17', 'L19'] + [i for k in sorted(BQR_YESNO) for i in _it[k]])), lacuna=RPE_, organizador=True),
]
for _c in CARDS:
    if _c["key"] == "irrev-alvos":
        _c["text"] = ORG('<b>Irreversible inhibitors</b> and the enzyme each one blocks:<br><br>- organophosphate DFP: {{c1::acetylcholinesterase}}<br>- aspirin, by acetylation: {{c1::cyclooxygenase}}<br>- penicillin, by acylation: bacterial {{c1::transpeptidase}}')
        _c["extra"] = 'Each one binds covalently, so activity returns only when new enzyme is made.<br>The lecture also lists cyanide as irreversible, but it binds the heme iron of cytochrome oxidase tightly and reversibly.'
    if _c["key"] == "k05":
        _c["extra"] = _c["extra"].replace("The sigmoid shape reflects cooperation between subunits.", "The sigmoid shape reflects cooperation between subunits.<br>A Hill coefficient above 1 measures this positive cooperativity.")
    if _c["key"] == "metanol":
        _c["extra"] += "<br>Formaldehyde is the toxic product, so competition keeps methanol unchanged long enough to be excreted."
    if _c["key"] == "zimogenio":
        _c["extra"] += "<br>Because cleavage cannot be undone, active proteases are switched off by inhibitor proteins, such as pancreatic trypsin inhibitor."
for _g in ESCOPO["centrais"]:
    _g[:] = [k for k in _g if k not in BQR_RETIRAR]
ESCOPO["centrais"].append(["revisão Bioquímica UC01", "bqr-inibidores-sitio"])

finalizar(CARDS, HERE, BUSCA)
for _c in CARDS:
    for _n in _c.get('uncloze', []):
        _c['flags'].pop(_n, None)
