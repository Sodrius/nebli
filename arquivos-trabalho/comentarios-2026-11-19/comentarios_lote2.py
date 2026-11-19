"""Segundo lote de propostas da rodada de 19/11."""
import json
import re

from PIL import Image
from preparar_comentarios import add, cmd, figura, img, por_indice, propostas, reescrever, visual, R
from restaurar_io import MIDIA
from nebli.revisao_feedback import texto

propostas.clear()
I=R/'img'

def sem_figura(j):
    return re.sub(r'(?:<br\s*/?>\s*)*<img\b[^>]+>', '', por_indice(j)['Extra'], flags=re.I).strip()

def recorte(original, arquivo, proporcoes):
    src=Image.open(MIDIA/original)
    box=tuple(round(v*(src.width if j%2==0 else src.height)) for j,v in enumerate(proporcoes))
    src.crop(box).convert('RGB').save(I/arquivo,quality=95)

def foto(j, nome, prova, motivo, fonte):
    add(j,motivo,extra=sem_figura(j)+'<br><br>'+img(nome),comandos={'imagem':{'motivo':motivo,'inspecao':prova,'layout_alterado':True}},origem=fonte)

recorte('nebli-moore-fig-5-43.png','coment1911-mesocolos.jpg',(.403,0,1,.515))
recorte('nebli-moore-fig-5-52.png','coment1911-exterior-colon.jpg',(.0,0,1,.57))
recorte('tg-sulcus.jpg','coment1911-sulco-terminal.jpg',(.01,.0,.99,.57))
recorte('bc10-cloaca-septacao.png','coment1911-membranas-cloacais.jpg',(.426,.418,1,1))
recorte('kh-posterior-roots.jpg','coment1911-raizes-dorsais.jpg',(.27,.35,.72,.75))
recorte('pt65-kgf-s25.png','coment1911-epitelizacao-kgf.jpg',(.0,.01,1,.91))
recorte('42624b5e15cf2111ed37f4220782672e.webp','coment1911-goteira-direita.jpg',(.0,0,1,1))

foto(1,'coment1911-mesocolos.jpg','Moore fig. 5.43, painel superior direito isolado.',
     'O verso mostra em painel único a disposição dos segmentos móveis e a suspensão dos mesocolos, com as legendas em escala maior.','Moore, figura 5.43.')
foto(3,'coment1911-exterior-colon.jpg','Moore fig. 5.52, ilustração superior com as três características.',
     'As radiografias inferiores foram removidas para ampliar apenas o painel que nomeia haustrações, tênias e apêndices omentais.','Moore, figura 5.52.')
foto(6,'coment1911-sulco-terminal.jpg','Vista dorsal da língua já usada no curso, recortada no V.',
     'A vista dorsal mostra a fileira de papilas circunvaladas junto ao sulco e a transição para a raiz, sem os painéis laterais do ápice.','Imagem de histologia da língua tg-sulcus.jpg, recorte da região posterior.')
foto(18,'kh-ganglion-spinale.jpg','Ilustração Kenhub de gânglio espinal e raiz dorsal.',
     'Troca a figura genérica do neurônio por uma vista do gânglio sensitivo destacado em seu trajeto, mostrando onde estão os corpos neuronais.','Kenhub, Ganglion spinale.')
foto(19,'coment1911-raizes-dorsais.jpg','Kenhub posterior roots em um trecho da série da medula.',
     'Um trecho curto da vista posterior aproxima as raízes dorsais do ponto de entrada. A figura inteira distribuía o espaço por todos os níveis.','Kenhub, Posterior roots of spinal nerves.')
foto(20,'kh-corpus-callosum.jpg','Kenhub corpo caloso, vista medial em que o feixe é contínuo.',
     'A substituição marca só o corpo caloso em verde, possibilitando distinguir a comissura do restante do telencéfalo.','Kenhub, corpus callosum.')
foto(26,'khatlas-130-en.jpg','Atlas Kenhub, corte coronal no nível do tálamo.',
     'O plano mencionado no card aparece em corte coronal explícito, com os hemisférios vistos lado a lado e os marcos talâmicos.','Kenhub Atlas, Coronal section of the brain, thalamus level.')
foto(28,'nebli-u7an01-medula.png','Original mede 584 px de documento numa tela de 390. Teste usa a mesma figura com container responsivo.',
     'O rodapé AnkiHub agora quebra linha para evitar largura de 584px, enquanto a figura conserva a largura útil do celular.','UC07 Anatomia 01, corte da medula e raízes.')
foto(29,'nebli-0811-raizes-kenhub.jpg','Original mede 584 px de documento numa tela de 390. Render de ambos os irmãos com figura responsiva.',
     'O rodapé AnkiHub agora quebra linha nos dois irmãos, de modo que a largura útil do verso acompanha a figura das raízes.','Kenhub, corte axial do canal vertebral e raízes espinais.')
foto(56,'coment1911-epitelizacao-kgf.jpg','A figura conserva a seta KGF e o fibroblasto abaixo da epiderme.',
     'O painel é focalizado na migração epidérmica e nas setas de KGF a partir do fibroblasto, sem incluir o rodapé.','UC03 PT65, painel da lâmina 25.')
foto(128,'nebli-uc08-an13-fig14-bolsa-sagital.png','Plano sagital de aula para seguir duas folhas de ida e retorno.',
     'A figura sagital permite seguir a descida sob o estômago e o retorno ao colo transverso, o que o esquema frontal de ligamentos não resolvia.','UC08 AN13, lâmina 14, esquema sagital da bolsa omental.')
for nid in (1792588686958,1792588686964):
    propostas[nid]['campos']['Extra'] += '<style>.ankihub-view-note{box-sizing:border-box!important;width:100%!important;max-width:100%!important;overflow-wrap:anywhere!important;white-space:normal!important}</style>'
add(136,'O verso agora explica por que a goteira permite transporte cranial e usa a figura no espaço disponível, sem largura fixa de 672 px.',
    extra='The <b>right paracolic gutter</b> connects the pelvis to the right subhepatic and subphrenic spaces. Fluid from an inflamed appendix can collect along that route.<br><br>'+img('coment1911-goteira-direita.jpg'),
    comandos=visual('A figura mantém o canal direito como alvo e passou a usar largura responsiva.','Render do percurso peritoneal a 390 px.')|cmd('comentario','O verso explica a comunicação com os espaços superiores e preserva exemplo apendicular.'),
    origem='UC08 AN13, Moore, comunicação do sulco paracólico direito.')
foto(146,'nebli-uc08-an13-fig20-recessos-infra.png','Figura docente com os marcos topográficos das fossas.',
     'O verso passa a mostrar cada fossa e sua relação com a linha umbilical e os vasos em painel único.','UC08 AN13, figura de recessos infracólicos.')

add(50,'O título aprovado e os clozes foram preservados. Em cada linha passa a ficar visível o termo que diferencia o mecanismo de RNA.',
    text='<b>Regulatory RNAs</b> act by:<br><br>Folding into a <b>ligand-sensitive shape</b>: {{c1::riboswitch}}<br><b>Base-pairing</b> with a target RNA: {{c1::siRNA}}<br>Recruiting silencing proteins onto its <b>own chromosome</b>: {{c1::Xist}}',
    tipo=4,status='parcial',
    revisao=([('Folding into a ligand-sensitive shape','siRNA','Small interfering RNA guides a silencing complex through base pairing rather than folding upon binding a small-molecule ligand.'),
              ('with a target RNA','miRNA','miRNA can also base-pair with a target RNA. This original line needs a pairing or cleavage discriminator before passing a full rewrite.'),
              ('onto its own chromosome','siRNA','Xist coats the chromosome of origin to recruit repressive chromatin complexes, unlike siRNA binding complementary transcripts.')],
             {'Text':['Preserva o eixo que Davi elogiou para o organizador.','Identifica a mudança de forma por ligação de molécula.','Marca o modo de reconhecimento da segunda linha.','Diferencia uma ação sobre o cromossomo de origem.']},
             'O pedido é de formatação. A unicidade material da linha de interferência exige discriminar siRNA de miRNA antes de alterar a nota.'))
reescrever(68,'When the <b>urorectal septum</b> reaches the cloacal membrane, the urogenital membrane closes the ventral opening. The dorsal opening is still closed by the {{c1::anal membrane}}.',
    'The membrane separates the hindgut from the <b>proctodeum</b>, the ectodermal depression outside it. Rupture connects the canal to the exterior.<br><br>'+img('coment1911-membranas-cloacais.jpg'),
    'A frente deixa a divisão visível e pede a membrana que permanece no lado dorsal. O verso mostra o painel final da septação e explica o efeito da ruptura.',
    [('dorsal opening is still closed','urogenital membrane','The urogenital membrane is explicitly the ventral closure, while the anal membrane closes the dorsal opening.')],
    ['Destaca a estrutura que produz os dois compartimentos.'],['Marca a estrutura externa que só se comunica depois que a membrana rompe.'],
    tipo=2,outra_evidencia=visual('O recorte isola a etapa final e a relação entre as duas membranas.','Painel C da figura Langman de septação cloacal.')|cmd('comentario','O verso localiza a membrana na fronteira com proctodeu e explica a abertura ao exterior.'),
    origem='UC08 BC10, Langman, figura de septação cloacal.')
reescrever(71,'When the <b>cloaca</b> is partitioned abnormally, a rectal fistula may enter the lower urinary tract at the {{c1::urethra}} or {{c1::bladder}}, or reach the female genital tract at the {{c1::vagina}}.',
    'The rectum and urogenital sinus develop in <b>adjacent compartments</b>. A residual communication can connect their derivatives.'+figura(71),
    'A frente distingue os dois sistemas que podem receber a comunicação e situa a origem na partição da cloaca.',
    [('enter the lower urinary tract','ureter','The defect connects the rectum to the cloacal derivatives in the lower tract, not the ureter from the mesonephric duct bud.'),
     ('enter the lower urinary tract','renal pelvis','The renal pelvis is an upper tract derivative remote from the cloacal partition.'),
     ('reach the female genital tract','uterus','The typical genital fistula reaches the vagina; the uterus is a more cranial Müllerian derivative.')],
    ['Destaca a câmara embrionária compartilhada antes da partição.'],['Destaca a relação topográfica que permite a comunicação.'],
    tipo=2,origem='UC08 BC10, lâminas de malformações anorretais e Langman.')
add(102,'A frente e o verso citam a distinção de fármaco e medicamento conforme Rang & Dale no capítulo de abertura e ancora o uso amplo de remédio no vocabulário da disciplina.',
    text='<b>Pharmacology terms</b><br><br>Known chemical administered to produce a biological effect: {{c1::drug}}<br>Preparation given for therapy, usually containing an active ingredient and {{c2::excipients}}: {{c1::medicine}}<br>In the course vocabulary, any resource used for relief: {{c1::remedy}}',
    tipo=4,
    revisao=([('administered to produce a biological effect','medicine','This line describes the substance administered, whereas a medicine is the therapeutic preparation.'),
              ('usually containing an active ingredient and','receptor','The added components belong to formulation rather than being biological targets.'),
              ('Preparation given for therapy','drug','The line asks for the preparation used for therapy, of which the drug is usually one component.'),
              ('any resource used for relief','medicine','The course uses the broader word for resources that include measures other than a formulated medicinal product.')],
             {'Text':['Situa as três palavras no vocabulário da aula e no capítulo inicial.'],
              'Extra':['Realça o termo definido pelo efeito biológico quando administrado.','Realça o termo definido como preparação para uso terapêutico.']},
             'As três linhas têm o mesmo eixo de definição e identificam no próprio enunciado a noção de remédio como vocabulário da disciplina.'),
    extra='Rang &amp; Dale defines a <b>drug</b> by its biological effect when administered, and a <b>medicine</b> as a preparation given for a therapeutic effect, usually with active drug and excipients.<br>In this course, a remedy is any resource used to relieve a problem.'+figura(102),
    origem='Rang & Dale, Farmacologia, cap. 1, O que é um fármaco? (PDF p. 27). Orientadoras UC19, questão 3.')
reescrever(103,'<b>From a tablet to its effect</b><br><br>The tablet <u>disintegrates and dissolves</u> in the {{c1::biopharmaceutical}} phase.<br><b>Pharmacokinetics</b> describes absorption, distribution, metabolism and excretion.<br>In pharmacodynamics, the drug interacts with its target at the {{c2::biophase}}.',
    'Dissolution makes drug available for uptake. <b>Concentration at the target</b> can lag behind plasma concentration during distribution.'+figura(103),
    'A sequência apresenta dissolução, destino no organismo e ação em três linhas curtas. A frente expande ADME e o verso diferencia concentração plasmática da concentração no alvo.',
    [('disintegrates and dissolves','pharmacokinetic','The card asks about dosage-form release before uptake, whereas pharmacokinetics includes exposure and disposition.'),
     ('interacts with its target at the','plasma','The pharmacologic effect depends on concentration where the target is located, which need not equal plasma concentration.')],
    ['Define o eixo temporal de uma forma farmacêutica até o efeito.','Marca a etapa intermediária com as operações por extenso.'],
    ['Distingue o local da ação da concentração que se mede no plasma.'],tipo=2,origem='UC19 FA01, resumo-aula1, definição de biofase e interação com alvo.')
add(133,'O verso agora explica a absorção através de estomas na superfície diafragmática. A figura aproxima o trecho que mostra a drenagem superior.',
    extra='Diaphragmatic <b>lymphatic stomata</b> open directly into the peritoneal cavity and carry fluid and particles into submesothelial lymphatics.<br><br>'+img('nebli-uc08-an13-fig19-subida.png'),
    comandos=visual('A figura da aula acompanha a direção superior do fluxo até o diafragma.','UC08 AN13, painel de subida do líquido, conferência a 390 px.')|cmd('comentario','O verso identifica os estomas e liga a absorção peritoneal ao plexo diafragmático.'),
    origem='UC08 AN13, lâmina 19 e material de drenagem peritoneal.')
add(144,'O delgado, a separação em andares e a fossa ilíaca são pistas distintas. O destaque passou também para os verbos que ajudam a diferenciar os três papéis.',
    text='<b>Mesos</b> pela relação anatômica<br><br><u>Suspende</u> alças do <b>delgado</b>: {{c1::mesentério}}<br><u>Separa</u> andares da cavidade pelo <b>colo transverso</b>: {{c1::mesocolo transverso}}<br><u>Prende</u> a alça intestinal da <b>fossa ilíaca esquerda</b>: {{c1::mesocolo sigmoide}}',
    extra='Each double fold carries blood vessels from the posterior wall. The appendix has its own <b>mesoappendix</b>.'+figura(144),
    revisao=([('Suspende alças do delgado','mesocolo transverso','The transverse mesocolon attaches the transverse large bowel rather than the jejunal and ileal loops.'),
              ('Separa andares da cavidade','mesentério','The small-bowel mesentery divides the infracolic compartment but not the supracolic from the infracolic compartment.'),
              ('fossa ilíaca esquerda','mesoapêndice','The appendix is typically in the right iliac fossa; the sigmoid loop is on the left.')],
             {'Text':['Define a classe anatômica comparada.','Marca o segmento intestinal da primeira linha.','Nomeia a referência que divide os andares.','Situa a alça mais inferior do contraste.'],
              'Extra':['Lembra a prega vizinha de um segmento omitido da lista de três.']},
             'O contraste de ações diferencia as pregas. A segunda linha ainda contém literalmente transverso; ajuste a pista para retirar a repetição antes de usar a proposta.'),
    tipo=4,status='parcial')

reescrever(47,'<b>Epstein–Barr virus (EBV)</b> can persist after infectious mononucleosis because its genome remains latent in long-lived {{c1::memory B cells}}.',
    'These cells persist after the acute response has contracted. For contrast, <b>herpes simplex virus</b> establishes latency in sensory ganglia.'+figura(47),
    'A frente nomeia EBV e liga persistência após a doença aguda ao reservatório celular. O verso diferencia o reservatório do herpes simples.',
    [('its genome remains latent in long-lived','sensory neurons','Sensory neurons are the classic latent reservoir of herpes simplex, whereas EBV persists in a B-cell lineage.')],
    ['Nomeia o vírus cujo reservatório o card está distinguindo.'],['Marca o vizinho com outro reservatório para evitar generalização.'])
add(49,'O verso liga o conceito fisiológico de movimento axonal retrógrado à dineína no neurônio e conserva a direção em relação ao SNC.',
    extra='<b>Dynein</b> is the motor for retrograde axonal transport toward the neuronal cell body and central nervous system.'+figura(49),
    origem='Fisiologia do transporte axonal retrógrado e virologia médica, conteúdo clínico do card.')
reescrever(52,'In a viral <b>infectivity assay</b>, a visible focus of <u>cell loss</u> in an otherwise intact monolayer is called a {{c1::plaque}}.',
    'A plaque is a local focus of infection-associated damage. Counting these foci reflects <b>infectious units</b>, which can be fewer than the physical particles.'+figura(52),
    'A frase dá a aparência e a origem do achado sem usar o nome no título. O verso separa a medida de infectividade da contagem de partículas.',
    [('cell loss in an otherwise intact monolayer','colony','A colony consists of cells growing in a focus; this finding is a clearing in the surrounding monolayer.')],
    ['Distingue a finalidade de medir infectividade de medir apenas partículas.'],['Marca a grandeza que a contagem estima.'],tipo=6)
reescrever(61,'In the <b>intestinal mucosa</b>, {{c3::dendritic}} cells use vitamin A to produce {{c1::retinoic acid}}. With {{c2::TGF-β}}, this environment favors regulatory T cells.',
    'Retinoic acid and TGF-β support <b>FoxP3 induction</b> during antigen presentation. Retinoic acid also induces gut-homing receptors on activated lymphocytes.'+figura(61),
    'A frente separa a enzima de origem do derivado e a combinação com a citocina. O verso liga isso à indução de FoxP3 e ao retorno ao intestino.',
    [('cells use vitamin A to produce','epithelial','Intestinal epithelium can also produce retinoic acid; the card needs to say which cell presents antigen to T cells.'),
     ('use vitamin A to produce','retinal','Retinal is an intermediate; retinoic acid is the product with the immunoregulatory effects described.'),
     ('this environment favors regulatory T cells','IL-6','IL-6 with TGF-β tends to shift differentiation toward Th17, not toward FoxP3-positive regulation.')],
    ['Localiza o ambiente de indução e evita generalizar para outras células dendríticas.'],['Nomeia o fator que torna concreta a diferenciação em Treg.'],
    tipo=1,outra_evidencia=cmd('comentario','O verso liga o mecanismo da combinação de sinais à indução de FoxP3 e aos receptores de homing.'),status='parcial')
reescrever(83,'In <b>hypovolemic shock</b>, low venous return reduces ventricular stretch. The {{c1::Frank–Starling}} mechanism then lowers stroke volume despite tachycardia.',
    'Reduced <b>preload</b> moves the heart to a lower point on its filling–stroke volume curve. Tachycardia helps preserve output briefly.<br><br>'+img('3.2 – Frank-Starling Relationship in Cardiac Muscle.png'),
    'A frente segue perda de sangue, enchimento e ejeção sem uma frase longa. O gráfico relaciona enchimento e volume sistólico no verso.',
    [('low venous return reduces ventricular stretch','Bainbridge reflex','The question concerns how stretch changes ejection at a beat, not the reflex whereby atrial stretch alters heart rate.')],
    ['Situa o contexto em que cai o enchimento, antes da lacuna.'],['Marca a variável de entrada no eixo horizontal da curva.'],
    outra_evidencia=visual('O painel estabelece a relação entre pré-carga e ejeção que a lacuna nomeia.','Curva de Frank–Starling do acervo NEBLI em 390 px.'),
    origem='UC03 PT70, choque hipovolêmico e seção de fisiologia cardíaca do acervo.')
reescrever(85,'In <b>cardiogenic shock</b>, a failing pump lowers aortic pressure. Falling {{c1::coronary perfusion}} then worsens myocardial ischemia and weakens the pump further.',
    'Most left coronary flow occurs during <b>diastole</b>. A lower aortic diastolic pressure reduces the driving pressure for that flow.'+figura(85),
    'A frente segue pressão, perfusão e nova piora da bomba. O verso explica de qual pressão depende o fluxo coronariano.',
    [('then worsens myocardial ischemia','renal perfusion','Renal hypoperfusion causes the renal hormonal response; perfusion of the myocardium directly drives this positive feedback.')],
    ['Define qual causa inicial de choque forma o ciclo.'],['Nomeia a fase do ciclo em que circula a maior parte do fluxo coronariano esquerdo.'],
    outra_evidencia=cmd('comentario','O verso liga pressão diastólica a perfusão coronariana e remove uma lista lateral de tratamentos.'),status='parcial')
reescrever(131,'<b>Recessos da bolsa omental</b> no plano sagital<br><br>O superior sobe atrás do fígado até o ligamento {{c1::coronário}}.<br>O inferior desce entre as lâminas do {{c2::omento maior}}.',
    'In adults the inferior recess often becomes shallow or disappears when the omental layers <b>fuse</b>.'+figura(131),
    'A frente descreve o sentido de cada extensão no plano sagital e conserva os índices para os dois recessos. O verso explica a variação no adulto.',
    [('sobe atrás do fígado até o ligamento','falciforme','O falciforme está na face anterior do fígado; o recesso superior sobe posteriormente, perto da reflexão coronária.'),
     ('desce entre as lâminas','omento menor','O omento menor fica acima da curvatura menor. O recesso inferior acompanha as folhas que descem da curvatura maior.')],
    ['Define o eixo por extensão espacial no mesmo plano anatômico.'],['Mostra o evento que muda o recorte inferior com o desenvolvimento.'],
    tipo=3,origem='UC08 AN13, lâmina 15, esquema sagital de recesos.')
add(113,'Destaca o contraste de vias na frente e conserva o verso que diferencia viés de eficácia parcial, já corrigido na primeira aplicação.',
    status='parcial')

(R/'propostas-comentarios.json').write_text(json.dumps(propostas,ensure_ascii=False,indent=1)+'\n')
(R/'novos-comentarios.json').write_text('[]\n')
print(len(propostas),'propostas lote 2')
