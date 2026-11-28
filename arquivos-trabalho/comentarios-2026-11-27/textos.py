"""Correções de texto da rodada 27/11 (Claude): escrita, comentário, vai e volta, destaques, deck AN14 em português.
Gera texto.json = {nid: {"fields": {...}, "cmds": [...], "marca": "corrigido"|"visto"|None, "familia": ...}} e novas.json.
Só campos que mudam; o aplicador confere contra o vivo antes de gravar."""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
T = {}


def e(nid, familia, cmds, marca="corrigido", **fields):
    T[str(nid)] = {"fields": fields, "cmds": cmds, "marca": marca, "familia": familia}


IMG = '<img src="{}" style="width:100%;max-width:850px;height:auto">'

# ---------- comentário (verso responde o porquê da resposta) ----------
e(1790999832528, "comentario", ["comentario"],
  Extra='Cajal cells sit between the muscle layers, by the myenteric plexus, and their membrane potential oscillates on its own<br>'
        'Gap junctions pass each wave to the smooth muscle, which only contracts when spikes ride on top of the wave<br><br>'
        + IMG.format("8c95b6838315e860024bc9caae2bcae1.png"))
e(1791625435783, "comentario", ["comentario"],
  Extra='FOXP3 is the transcription factor that makes a T cell a <b>regulatory T cell</b><br>'
        'Without Tregs nothing brakes self-reactive T cells, so autoimmunity starts in infancy: '
        '<b>I</b>mmune dysregulation, <b>P</b>olyendocrinopathy, <b>E</b>nteropathy, <b>X</b>-linked')
e(1791744820056, "comentario", ["comentario"],
  Extra='The capsule polysaccharide, glucuronoxylomannan, is shed into tissue and blood and dampens macrophages and dendritic cells<br>'
        'Less antigen presentation means a weak Th1 response, so the yeast is not cleared')
e(1793986746609, "comentario", ["comentario"],
  Extra='It measures how long a small skin cut takes to stop bleeding, which depends on platelets forming the plug<br>'
        'A prolonged bleeding time points to a platelet problem (count, function or vWF), not to the clotting factors')
e(1795119232254, "comentario", ["comentario"],
  Extra='Alkylating agents attach alkyl groups to DNA bases, mostly guanine, and cross-link the strands<br>'
        'A dividing tumor cell cannot copy past them and dies; a normal cell that survives may copy them wrong<br><br>'
        + IMG.format("coment2511-pt77-robbins-7-42-aduto-destino.png"))
e(1795185243304, "comentario", ["comentario"],
  Extra='A tumor larger than about 1 to 2 mm needs new vessels, so blocking <b>VEGF</b> starves its growth<br>'
        'PD-L1 on tumor cells switches T cells off through <b>PD-1</b>; blocking either one releases that brake')
e(1795688940635, "comentario", ["comentario"],
  Extra='The vagus drives antral contractions and opens the pylorus, so without it food stays in the stomach; diabetic neuropathy is the classic cause<br><br>'
        'Due to destruction of enteric neurons → failure of relaxation in fundus and uncoordinated peristalsis (↓ gastric pacemaker)')
e(1794791912794, "comentario", ["comentario"],
  Extra='Sympathetic postganglionic fibers usually release noradrenaline; sweat glands are the main exception, with acetylcholine on muscarinic M3 receptors<br>'
        'So sweating is a sympathetic response that uses a parasympathetic-type transmitter')

# ---------- escrita (estrutura nova, porquê na frente) ----------
e(1791631346967, "escrita", ["comentario", "escrita"],
  Text='An <b>epigenetic</b> state survives <u>cell division</u> because {{c1::<b>maintenance</b>}} methylation copies the methyl pattern onto the new DNA strand',
  Extra='DNMT1 recognizes hemimethylated CpG sites after replication and methylates the new strand<br>'
        'So the expression pattern is inherited without any change in the DNA sequence')
e(1792348880739, "escrita", ["escrita"],
  Text='Saindo do <u>hipocampo</u> rumo aos corpos mamilares, o <b>fórnice</b> faz um arco logo abaixo do corpo {{c1::<b>caloso</b>}}',
  Extra='It is the main output of the hippocampus, part of the Papez circuit for memory<br>'
        'Its two crura join under the splenium into the body, then split into the columns<br><br>' + IMG.format("kh-fornix.jpg"))
e(1792439182903, "escrita", ["escrita"],
  Text='Antes de chegar ao córtex, quase toda <u>via sensitiva</u> (menos a olfatória) faz relé no {{c1::<b>tálamo</b>}}, a maior massa cinzenta do diencéfalo',
  Extra='It sits in the lateral wall of the third ventricle, with the internal capsule lateral to it<br>'
        'Smell skips it because olfactory fibers reach the cortex directly<br><br>' + IMG.format("kh-thalamus.jpg"))
e(1792447781790, "escrita", ["escrita"],
  Text='A parte <u>sacral</u> do <b>parassimpático</b> sai da medula em {{c2::<b>S2–S4</b>}} pelos nervos {{c1::<b>esplâncnicos pélvicos</b>}}',
  Extra='The cranial part leaves with nerves III, VII, IX and X<br>'
        'Pelvic splanchnic nerves carry long preganglionic fibers to ganglia in the wall of the hindgut and pelvic organs<br><br>'
        + IMG.format("kh-brainstem.jpg"))
e(1792697326126, "escrita", ["comentario", "escrita"],
  Text='<div data-nebli-organizacao="true">Divisões do <b>trigêmeo (V)</b> e sua função:<br><br>'
       '{{c1::<b>Oftálmico</b>}} (V1): {{c2::<b>sensitivo</b>}}<br>'
       '{{c1::<b>Maxilar</b>}} (V2): {{c2::<b>sensitivo</b>}}<br>'
       '{{c3::<b>Mandibular</b>}} (V3): {{c2::<b>misto</b>}}</div>',
  Extra='V3 alone carries the motor root, to the muscles of mastication<br>'
        'V1 and V2 serve the upper two thirds of the face, V3 the lower third and lower teeth<br><br>'
        + IMG.format("kh-nervus-trigeminus.jpg") + '<br><br>' + IMG.format("The-Cutaneous-or-Sensory-Distribution-to-the-Head-and-Neck.jpg"))
e(1794420135379, "escrita", ["comentario", "escrita"],
  Text='<div data-nebli-organizacao="true"><b>Cell cycle checkpoints</b>, by what each one checks and the protein that holds the cell:<br><br>'
       '{{c2::<b>G1/S</b>}}, <u>damaged DNA</u>: {{c1::<b>p53</b>}}<br>'
       '{{c2::<b>G2/M</b>}}, <u>unreplicated DNA</u>: inactive {{c1::<b>Cdc25</b>}}<br>'
       '{{c2::<b>Spindle</b>}}, <u>unattached chromosome</u>: inactive {{c1::<b>APC</b>}}</div>',
  Extra='p53 turns on p21, which blocks the G1 Cdks<br>'
        'Without Cdc25, M-Cdk keeps its inhibitory phosphate; without APC (anaphase-promoting complex), securin keeps the sisters together<br><br>'
        + IMG.format("coment2511-checkpoints.png"))
e(1794506375794, "escrita", ["escrita"],
  Text='<div data-nebli-organizacao="true">Two <b>inhibitory receptors</b> that stop T cells:<br><br>'
       'Early, in the <u>lymph node</u>, pulls B7 off the APC: {{c1::<b>CTLA-4</b>}}<br>'
       'Late, in the <u>tissue</u>, binds PD-L1 and shuts effectors off: {{c1::<b>PD-1</b>}}</div>',
  Extra='CTLA-4 binds B7 more strongly than CD28 does, so priming fails<br>'
        'PD-1 dampens T-cell receptor signaling in T cells exposed to antigen for a long time')
e(1794791913690, "escrita", ["escrita"],
  Text='A fibra pré-ganglionar do <b>simpático</b> é {{c1::<b>curta</b>}}, porque o gânglio fica junto da {{c2::<b>coluna vertebral</b>}}; '
       'a do <b>parassimpático</b> é {{c1::<b>longa</b>}}, porque o gânglio fica junto da {{c3::<b>víscera</b>}} ou na parede dela',
  Extra='So the sympathetic postganglionic fiber is long and the parasympathetic one short<br>'
        'Sympathetic ganglia: paravertebral chain and prevertebral; parasympathetic: terminal ganglia<br><br>'
        + IMG.format("c2611-1794791913690-pre-curta-longa-moore141.png"))
e(1795223748390, "escrita", ["comentario", "escrita"],
  Text='A tumor infiltrated by many <b>regulatory T cells</b> grows faster, because Tregs <u>suppress</u> the {{c1::<b>CD8</b>}} T cells that would kill it',
  Extra='They use the brakes that normally prevent autoimmunity, such as IL-10, TGF-β and CTLA-4<br>'
        'Removing Tregs in mice shrinks tumors')
e(1792697328203, "escrita", ["destaques"],
  Text='O <u>nervo vago (X)</u> leva o parassimpático às vísceras do tórax e do abdome até a {{c1::<b>flexura esquerda</b>}} do colo',
  Extra='Beyond that point the hindgut gets its parasympathetic supply from the pelvic splanchnic nerves (S2–S4)<br><br>'
        + IMG.format("khatlas-738-en.jpg"))

# ---------- vai e volta ----------
e(1792347669041, "vai-e-volta", [],
  Text='O núcleo {{c2::<b>lentiforme</b>}}, nomeado pela forma de lente, reúne o {{c1::<b>putâmen</b>}} e o globo {{c1::<b>pálido</b>}}')
e(1794225832822, "vai-e-volta", [],
  Text='<div data-nebli-organizacao="true">Cada <b>músculo do olho</b> se move por um nervo diferente:<br><br>'
       '{{c2::<b>Reto lateral</b>}}: nervo {{c1::<b>abducente (VI)</b>}}<br>'
       '{{c2::<b>Oblíquo superior</b>}}: nervo {{c1::<b>troclear (IV)</b>}}<br>'
       'Todos os outros, com o levantador da pálpebra: nervo {{c1::<b>oculomotor (III)</b>}}</div>')

# ---------- destaques (r) nos cards marcados ----------
e(1792347662168, "destaques", ["destaques"],
  Text='O <u>estriado dorsal</u> (neoestriado) une o núcleo caudado e o {{c1::<b>putâmen</b>}}, que têm a mesma citoarquitetura e as mesmas conexões')
e(1792350086885, "destaques", ["destaques"],
  Text='De cada lado, a <u>carótida interna</u> se une ao sistema vertebrobasilar pela artéria {{c1::<b>comunicante posterior</b>}}')
e(1792713395706, "destaques", ["destaques"],
  Text='O <u>ligamento coronário</u> fixa o fígado ao {{c1::<b>diafragma</b>}}, e suas lâminas delimitam a {{c2::<b>área nua</b>}}.')
e(1793986737639, "destaques", ["destaques"],
  Text='<div><u>Endothelial cells</u> prevent thrombosis by producing {{c3::<b>thrombomodulin</b>}}, which <i>redirects</i> {{c1::<b>thrombin</b>}} to activate {{c2::<b>protein C</b>}}</div>')
e(1794421452608, "destaques", ["destaques"],
  Text='<div data-nebli-organizacao="true"><b>Polígono de Willis</b>:<br><br>'
       'Une os dois sistemas <u>carotídeos</u>: comunicante {{c1::<b>anterior</b>}}<br>'
       'Une carótida e <u>vertebrobasilar</u>: comunicante {{c1::<b>posterior</b>}}<br></div>')
e(1794495622445, "destaques", ["destaques"],
  Text='<b>Septos da dura-máter</b>:<br><br>'
       'Entre os <u>hemisférios cerebrais</u>: {{c1::<b>foice</b>}} do cérebro<br>'
       'Entre o <u>cérebro e o cerebelo</u>: {{c1::<b>tenda</b>}} do cerebelo<br>'
       'Entre os <u>hemisférios cerebelares</u>: {{c1::<b>foice</b>}} do cerebelo')
e(1794791911427, "destaques", ["destaques"],
  Text='No <u>reflexo de estiramento</u>, a fibra Ia do fuso excita diretamente o motoneurônio {{c1::<b>alfa</b>}} do mesmo músculo, que se contrai')
e(1794844462323, "destaques", ["destaques"],
  Text='In a virus-caused tumour the <u>viral genome</u> is present at {{c1::<b>every stage</b>}}, because the infection came before the clone grew')
e(1795185238280, "destaques", ["destaques"],
  Text='<b>Imatinib</b> blocks the {{c1::<b>BCR–ABL</b>}} kinase that drives <u>chronic myeloid leukemia</u>, so unlike cytotoxic drugs it spares normal dividing cells')
e(1795205203573, "destaques", ["destaques"],
  Text='<u>Colonic polyps</u> are grossly characterized as flat, {{c1::<b>sessile</b>}}, or {{c2::<b>pedunculated</b>}} (on a stalk)')

# ---------- AN14 em português (frente PT, verso EN) + escrita/comentário dos marcados ----------
e(1795688931635, "anato-portugues", [],
  Text='Fora do intestino, há pequenos <b>plexos entéricos</b> nas <u>vias biliares</u> e na parede do {{c1::<b>ducto pancreático</b>}}')
e(1795688931881, "anato-portugues", [],
  Text='Os <b>nervos extrínsecos</b> acompanham as <u>artérias intestinais</u> pelo {{c1::<b>mesentério</b>}} até os plexos da parede')
e(1795688932136, "anato-portugues", ["comentario"],
  Text='O <b>plexo submucoso</b> é <u>escasso no esôfago e no estômago</u> e só fica bem desenvolvido a partir do {{c1::<b>intestino delgado</b>}}',
  Extra='The small intestine is where most secretion and absorption happen, so it needs the mucosal control this plexus gives<br>'
        'The myenteric plexus, which drives motility, runs continuously from esophagus to anus')
e(1795688932384, "uma-info-mais-clozes", ["destaques"],
  Text='No <b>reflexo entérico curto</b>, a {{c2::<b>distensão</b>}} ativa neurônios sensoriais da parede, que recrutam {{c1::<b>interneurônios</b>}} '
       'e neurônios {{c1::<b>motores</b>}} <u>sem sair da parede</u> do intestino',
  Extra='Motor neurons contract the circular muscle above the bolus and relax it below, so the bolus moves on (peristaltic reflex)<br>'
        'No input from the CNS is needed')
e(1795688932633, "anato-portugues", [],
  Text='<b>Plexos entéricos</b><br><br><u>Entre as camadas musculares</u>, coordena a motilidade: {{c1::<b>mioentérico</b>}}<br>'
       '<u>Entre o músculo e a mucosa</u>, regula secreção e fluxo local: {{c1::<b>submucoso</b>}}')
e(1795688932882, "anato-portugues", ["comentario"],
  Text='Como os <u>astrócitos</u>, as células da {{c1::<b>glia</b>}} entérica sustentam os neurônios dos plexos e ajudam a manter a barreira da mucosa',
  Extra='They feed neurons with glutamine, the precursor of glutamate and GABA, and buffer the ions around them<br>'
        'Their processes reach the epithelium and release signals that keep tight junctions closed')
e(1795688934258, "anato-portugues", [],
  Text='As fibras do <b>nervo esplâncnico maior</b> <u>atravessam o tronco simpático sem sinapse</u> e chegam ao gânglio celíaco como fibras {{c1::<b>pré-ganglionares</b>}}')
e(1795688936384, "anato-portugues", [],
  Text='Na <u>raiz do pulmão</u>, o <b>nervo frênico</b> passa {{c1::<b>anteriormente</b>}} e o <b>nervo vago</b>, {{c1::<b>posteriormente</b>}}')
e(1795688936636, "anato-portugues", [],
  Text='Na <u>parede do intestino</u>, a atividade <b>simpática</b> {{c1::<b>inibe</b>}} o peristaltismo e a secreção e contrai os vasos',
  Extra='It acts mostly by inhibiting enteric neurons, not the muscle directly<br>Parasympathetic activity does the opposite')
e(1795688936884, "anato-portugues", ["destaques"],
  Text='Acima do <u>hiato esofágico</u>, as fibras dos dois vagos formam o {{c1::<b>plexo esofágico</b>}} e depois se reagrupam nos troncos vagais anterior e posterior')
e(1795688937759, "anato-portugues", [],
  Text='As fibras <b>simpáticas</b> chegam ao <u>esôfago abdominal</u> pelos plexos em torno das artérias gástrica esquerda e {{c1::<b>frênica inferior</b>}}')
e(1795688938011, "escrita", ["escrita"],
  Text='Os <b>gânglios pré-vertebrais</b> ficam na <u>origem dos ramos da aorta abdominal</u>, e suas fibras {{c1::<b>pós-ganglionares</b>}} seguem as artérias até as vísceras',
  Extra='So nerve and artery reach each gut segment together, through the periarterial plexuses<br>'
        'Celiac, superior mesenteric and inferior mesenteric ganglia sit at the roots of the arteries of the same name<br><br>'
        + IMG.format("c2611-1795688938011-gg-prevertebral-moore588b.png"))
e(1795688938258, "anato-portugues", [],   # edição de Davi preservada: c2 no sistema
  Text='<div data-nebli-organizacao="true">Gânglios {{c2::<b>simpáticos</b>}} por segmento do intestino<br><br>'
       '<u>Estômago e duodeno</u>: {{c1::<b>celíaco</b>}}<br>'
       '<u>Jejuno, íleo e colo ascendente</u>: {{c1::<b>mesentérico superior</b>}}<br>'
       '<u>Colo descendente e reto</u>: {{c1::<b>mesentérico inferior</b>}}</div>')
e(1795688939011, "escrita", ["escrita"],
  Text='Pelo <u>omento menor</u>, o <b>tronco vagal anterior</b> manda o ramo {{c1::<b>hepático</b>}} ao fígado e às vias biliares',
  Extra='The same trunk then gives the anterior gastric branches along the lesser curvature<br>'
        'Truncal vagotomy cuts these hepatic fibers too<br><br>' + IMG.format("khatlas-738-en.jpg"))
e(1795688939381, "anato-portugues", ["destaques"],
  Text='Os <b>troncos vagais</b> anterior e posterior descem ao longo da curvatura {{c1::<b>menor</b>}} do estômago e se ramificam pelas duas faces')
e(1795688939634, "anato-portugues", [],
  Text='As fibras <b>simpáticas do estômago</b> saem de <u>T6–T9</u> e chegam ao plexo celíaco pelo nervo esplâncnico {{c1::<b>maior</b>}}')
e(1795688939886, "uma-info-mais-clozes", [],
  Text='O <b>plexo celíaco</b> recebe o <u>parassimpático</u> pelo ramo celíaco do tronco vagal {{c1::<b>posterior</b>}}',
  Extra='The anterior trunk sends only a small celiac branch<br>'
        'The sympathetic input comes from the greater and lesser splanchnic nerves<br><br>' + IMG.format("khatlas-609-en.jpg"))
e(1795688940133, "anato-portugues", [],
  Text='Depois da <u>vagotomia troncular</u>, o antro e o piloro perdem o estímulo vagal e o esvaziamento atrasa; por isso se associa uma {{c1::<b>piloroplastia</b>}}')
e(1795688940382, "escrita", ["escrita"],
  Text='A <u>dor</u> do <b>estômago</b> chega à medula em T6–T9 por aferentes que acompanham o {{c1::<b>simpático</b>}}',
  Extra='That is why sympathectomy, not vagotomy, can relieve ulcer pain<br>'
        'Vagal afferents carry unconscious signals such as fullness and nausea')
e(1795688941252, "escrita", ["comentario", "escrita"],
  Text='As fibras parassimpáticas para <u>jejuno, íleo e colo ascendente</u> vêm do tronco vagal {{c1::<b>posterior</b>}} e seguem os ramos da artéria mesentérica superior',
  Extra='They come through the large celiac branch of the posterior trunk and cross the celiac plexus without synapsing<br>'
        'The synapse is in the myenteric and submucosal plexuses of the wall<br><br>'
        + IMG.format("nebli-uc08-an14-p19-jejuno-ileo.png"))
e(1795688941510, "escrita", ["escrita"],
  Text='No colo, o parassimpático passa do <u>vago</u> para os <u>esplâncnicos pélvicos</u> na {{c1::<b>flexura esquerda</b>}} do colo',
  Extra='It follows the midgut–hindgut boundary<br>Pelvic splanchnic nerves come from S2–S4<br><br>'
        + IMG.format("khref-fc04a55fca6c78b57f69-back.jpg"))
e(1795688941758, "anato-portugues", [],   # vai e volta como Davi fez no organizador do simpático
  Text='<div data-nebli-organizacao="true">{{c2::<b>Parassimpático</b>}} por segmento do intestino<br><br>'
       '<u>Estômago e duodeno</u>: troncos vagais {{c1::<b>anterior e posterior</b>}}<br>'
       '<u>Jejuno, íleo e colo ascendente</u>: tronco vagal {{c1::<b>posterior</b>}}<br>'
       '<u>Colo descendente e reto</u>: nervos {{c1::<b>esplâncnicos pélvicos</b>}}</div>')
e(1795688942760, "anato-portugues", [],
  Text='O <b>plexo hipogástrico superior</b> continua o plexo aórtico abdominal à frente da {{c1::<b>bifurcação</b>}} da aorta, abaixo da artéria mesentérica inferior')
e(1795688943633, "comentario", ["comentario"],   # edição de Davi (c2, c3) preservada
  Text='O plexo {{c2::<b>hipogástrico inferior</b>}} recebe fibras {{c3::<b>simpáticas</b>}} dos nervos hipogástricos e <u>parassimpáticas de S2–S4</u> '
       'pelos nervos {{c1::<b>esplâncnicos pélvicos</b>}}',
  Extra='It is where both systems meet for the pelvis, so the rectum, bladder and internal anal sphincter all get their autonomic supply from it<br>'
        'The superior rectal plexus also descends along the superior rectal artery from the IMA<br><br>'
        + IMG.format("nebli-uc08-an14-p21-colo-reto.png"))
e(1795688943883, "anato-portugues", [],
  Text='Abaixo da <u>linha de dor pélvica</u>, a dor do <b>reto</b> volta à medula junto das fibras {{c1::<b>parassimpáticas</b>}}')
e(1795688945559, "anato-portugues", [],
  Text='No <b>esfíncter interno do ânus</b> (músculo liso), as fibras {{c1::<b>simpáticas</b>}} mantêm o <u>tônus</u> e as {{c1::<b>parassimpáticas</b>}} promovem o relaxamento')
e(1795688945810, "elogio", [], marca="visto",   # edição de Davi: só traduzida
  Text='Acima da <b>linha pectinada</b>, a <u>sensibilidade visceral</u> detecta {{c1::<b>distensão</b>}}')
e(1792659587805, "anato-portugues", [],
  Text='A <b>rotação de 90° do estômago</b> leva o vago esquerdo para a parede {{c1::<b>anterior</b>}} e o direito para a {{c1::<b>posterior</b>}}')

# ---------- notas novas ----------
AN14 = {"deck_de": 1795688941758, "base_tags": ["NEBLI::2026-uc08-anatomia-14-inervacao-digestorio", "NEBLI::escopo::aula",
                                                "NEBLI::origem::Autoral", "NEBLI::comentarios-2026-11-27"]}
N = []


def nova(chave, onde, cor, ordem, texto, extra, pedido):
    N.append(dict(chave=chave, deck_de=onde["deck_de"], tags=onde["base_tags"] + [f"NEBLI::author::c2711-{chave}", f"NEBLI::ordem::{ordem}",
                  f"NEBLI::cor::{onde['base_tags'][0].split('::')[1]}::{cor}"], Text=texto, Extra=extra, pedido=pedido))


nova("an14-visao-geral", AN14, "verde", "an14-02",
     '<div data-nebli-organizacao="true"><b>Inervação autônoma do tubo digestório</b>, visão geral:<br><br>'
     '<u>Simpático</u>: esplâncnicos → gânglios {{c1::<b>pré-vertebrais</b>}} → plexos periarteriais<br>'
     '<u>Parassimpático</u>: {{c2::<b>vago</b>}} até a flexura esquerda; depois, {{c2::<b>esplâncnicos pélvicos</b>}}<br>'
     '<u>Intrínseco</u>: plexos {{c3::<b>mioentérico</b>}} e {{c3::<b>submucoso</b>}}</div>',
     'Sympathetic fibers synapse outside the gut wall; parasympathetic preganglionic fibers synapse inside it, in the enteric plexuses<br>'
     'Sympathetic inhibits motility and secretion; parasympathetic stimulates them',
     [1795688941510, 1795688936884])
nova("an14-ordem-ganglios", AN14, "azul", "an14-57",
     '<div data-nebli-organizacao="true"><b>Gânglios pré-vertebrais</b> ao longo da aorta, de cima para baixo:<br><br>'
     '1. {{c1::<b>celíaco</b>}}<br>2. {{c1::<b>aorticorrenal</b>}}<br>3. {{c1::<b>mesentérico superior</b>}}<br>'
     '4. {{c2::<b>mesentérico inferior</b>}}<br>5. plexo {{c2::<b>hipogástrico superior</b>}}</div>',
     'Each sits at the root of its artery: celiac trunk, renal arteries, SMA and IMA<br>'
     'Below the aortic bifurcation the chain continues as the superior hypogastric plexus',
     [1792447803187])
nova("an14-esofago", AN14, "verde", "an14-50",
     '<div data-nebli-organizacao="true">Inervação do <b>esôfago</b>:<br><br>'
     '<u>Parassimpática</u>: nervos {{c1::<b>vagos</b>}}, que formam o plexo esofágico<br>'
     '<u>Simpática</u>: {{c2::<b>tronco simpático</b>}} torácico e, no esôfago abdominal, esplâncnico maior</div>',
     'Both kinds of fibers mix in the esophageal plexus around the thoracic esophagus<br>'
     'The upper esophagus has skeletal muscle, supplied by vagal branchial motor fibers',
     [1795688936884, 1795688938258])
nova("an14-estomago", AN14, "verde", "an14-63",
     '<div data-nebli-organizacao="true">Inervação do <b>estômago</b>:<br><br>'
     '<u>Simpática</u>: nervo esplâncnico {{c1::<b>maior</b>}} → gânglio {{c1::<b>celíaco</b>}}<br>'
     '<u>Parassimpática</u>: troncos {{c2::<b>vagais</b>}} anterior e posterior</div>',
     'Sympathetic postganglionic fibers follow the gastric arteries; vagal fibers synapse in the gastric wall<br>'
     'Vagal activity drives acid secretion and antral motility',
     [1795688936884, 1795688938258])
nova("an14-delgado", AN14, "verde", "an14-75",
     '<div data-nebli-organizacao="true">Inervação do <b>jejuno e do íleo</b>:<br><br>'
     '<u>Simpática</u>: esplâncnicos maior e menor → gânglio {{c1::<b>mesentérico superior</b>}}<br>'
     '<u>Parassimpática</u>: tronco vagal {{c2::<b>posterior</b>}}</div>',
     'Both sets of fibers reach the gut along the superior mesenteric artery and its branches<br>'
     'This is the midgut pattern, which goes up to the left colic flexure',
     [1795688936884, 1795688938258])
nova("an14-grosso", AN14, "verde", "an14-79",
     '<div data-nebli-organizacao="true">Inervação do <b>intestino grosso</b>, antes e depois da <u>flexura esquerda</u>:<br><br>'
     'Simpático antes: gânglio {{c1::<b>mesentérico superior</b>}}<br>'
     'Parassimpático antes: tronco vagal {{c1::<b>posterior</b>}}<br>'
     'Simpático depois: gânglio {{c2::<b>mesentérico inferior</b>}}<br>'
     'Parassimpático depois: nervos {{c2::<b>esplâncnicos pélvicos</b>}}</div>',
     'The flexure marks the midgut–hindgut boundary, so the nerves change with the arteries (SMA to IMA)<br>'
     'Pelvic splanchnic nerves come from S2–S4',
     [1795688936884, 1795688938258, 1795688941510])
nova("an14-reto", AN14, "verde", "an14-92",
     '<div data-nebli-organizacao="true">Inervação do <b>reto</b>:<br><br>'
     '<u>Simpática</u>: plexo hipogástrico {{c1::<b>superior</b>}} e nervos hipogástricos<br>'
     '<u>Parassimpática</u>: nervos {{c1::<b>esplâncnicos pélvicos</b>}} (S2–S4)<br>'
     'Os dois se encontram no plexo hipogástrico {{c2::<b>inferior</b>}}, que forma o plexo retal</div>',
     'The external anal sphincter is skeletal muscle, supplied by the pudendal nerve<br>'
     'Above the pectinate line sensation is visceral; below it, somatic',
     [1795688936884, 1795688938258])
nova("an14-vagais-sem-sinapse", AN14, "azul", "an14-67",
     'As fibras <u>vagais</u> atravessam o <b>plexo celíaco</b> sem sinapse e só fazem sinapse nos plexos {{c1::<b>intramurais</b>}} (mioentérico e submucoso)',
     'Sympathetic fibers, in contrast, synapse in the celiac ganglion itself<br>'
     'So the vagal postganglionic neuron is very short, inside the gut wall',
     [1795688939886])

F05 = {"deck_de": 1794791912794, "base_tags": ["NEBLI::2026-uc07-fisiologia-05-sistemas-neurovegetativos", "NEBLI::escopo::aula",
                                               "NEBLI::origem::Autoral", "NEBLI::comentarios-2026-11-27"]}
nova("f05-simpatico-parassimpatico", F05, "verde", "uc07f05-14",
     '<div data-nebli-organizacao="true"><b>Simpático × parassimpático</b>, o básico:<br><br>'
     'Origem: {{c1::<b>toracolombar</b>}} × {{c1::<b>craniossacral</b>}}<br>'
     'Gânglio: perto da {{c2::<b>coluna</b>}} × perto da {{c2::<b>víscera</b>}}<br>'
     'Transmissor pós-ganglionar: {{c3::<b>noradrenalina</b>}} × {{c3::<b>acetilcolina</b>}}</div>',
     'So the sympathetic fiber after the ganglion is long and the parasympathetic one short<br>'
     'Both use acetylcholine on nicotinic receptors in the ganglion',
     [1794791912794])

AN01 = {"deck_de": 1793889229407, "base_tags": ["NEBLI::2026-uc07-anatomia-01-construcao-morfofuncional", "NEBLI::escopo::aula",
                                                "NEBLI::origem::Autoral", "NEBLI::comentarios-2026-11-27"]}
nova("an01-vias", AN01, "verde", "u7an01v2-65",
     '<div data-nebli-organizacao="true"><b>Vias do sistema nervoso periférico</b>, por direção e alvo:<br><br>'
     'Da pele, músculo e articulação ao SNC: {{c1::<b>aferente somática</b>}}<br>'
     'Das vísceras ao SNC: {{c1::<b>aferente visceral</b>}}<br>'
     'Do SNC ao músculo esquelético, 1 neurônio: {{c2::<b>eferente somática</b>}}<br>'
     'Do SNC às vísceras, 2 neurônios: {{c2::<b>eferente visceral</b>}}</div>',
     'Afferent means toward the CNS; efferent, away from it<br>'
     'The visceral efferent pathway is the autonomic nervous system',
     [1792588686967])

AN04 = {"deck_de": 1794421452608, "base_tags": ["NEBLI::2026-uc07-anatomia-04-diencefalo-telencefalo-irrigacao", "NEBLI::escopo::aula",
                                                "NEBLI::origem::Autoral", "NEBLI::comentarios-2026-11-27"]}
nova("an04-willis-composicao", AN04, "verde", "u7an04-309",
     '<div data-nebli-organizacao="true"><b>Polígono de Willis</b>, artérias que o formam, de frente para trás:<br><br>'
     '{{c1::<b>Comunicante anterior</b>}}<br>Cerebrais {{c1::<b>anteriores</b>}}<br>Carótidas {{c1::<b>internas</b>}}<br>'
     'Comunicantes {{c2::<b>posteriores</b>}}<br>Cerebrais {{c2::<b>posteriores</b>}}</div>',
     'The basilar artery feeds the posterior cerebrals from behind<br>'
     'The middle cerebral is a carotid branch but is not part of the ring',
     [1794421452608])
nova("an04-willis-colateral", AN04, "azul", "u7an04-311",
     'Se uma <b>carótida interna</b> se ocluir, o sangue ainda chega ao seu território pelo <u>polígono de Willis</u>, através das comunicantes {{c1::<b>anterior</b>}} e {{c1::<b>posterior</b>}}',
     'The anterior communicating brings blood from the other carotid; the posterior communicating brings it from the basilar<br>'
     'How well this works depends on the size of the communicating arteries, which varies a lot',
     [1794421452608])

(AQUI / "texto.json").write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
(AQUI / "novas.json").write_text(json.dumps(N, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(T), "edições;", len(N), "novas")
