"""Terceiro lote da rodada, com as marcações novas encontradas no readback."""
import json
import re
from pathlib import Path


from preparar_comentarios import add, cmd, figura, img, por_indice, propostas, reescrever, visual, R
from restaurar_io import MIDIA, A
from nebli.kenhub import mascara
from PIL import Image
from shutil import copyfile
import fitz

propostas.clear()

base = MIDIA/'kh-area-vestibularis.jpg'
w,h=Image.open(base).size
reg=mascara.regiao(str(base),margem=0)
cx = round(w*.378)
cy = round(h*.665)
pts = [(y,x) for y,x in zip(*reg.nonzero()) if x<w/2]
assert pts
cx,cy=376,660
assert reg[cy,cx]
bx,by=round(w*.10),round(h*.442)
prefix='coment1911-area-vestibular'
arrow=f'<defs><marker id="a" markerWidth="9" markerHeight="9" refX="8" refY="3" orient="auto"><path d="M0 0L8 3L0 6Z" fill="#c62828"/></marker></defs><path d="M{bx+210} {by+50}L{cx} {cy}" fill="none" stroke="#c62828" stroke-width="7" marker-end="url(#a)"/>'
label=f'<rect x="{bx}" y="{by}" width="463" height="58" rx="6" stroke="#202020" stroke-width="2" fill="white"/><text x="{bx+15}" y="{by+42}" font-family="sans-serif" font-weight="600" font-size="41">Área vestibular</text>'
for side,content in [('q',arrow),('r',arrow+label)]:
    (R/'img'/f'{prefix}-{side}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{content}</svg>')
add(15,'A chamada lateral foi ampliada. A seta termina na área em verde, e o quarto ventrículo fica explicitado no verso como contexto anatômico.',
    mais={'MascaraP':f'<img src="{prefix}-q.svg">','MascaraR':f'<img src="{prefix}-r.svg">',
          'Pergunta':'No quarto ventrículo, qual estrutura está indicada?',
          'Extra':'Cobre os <b>núcleos vestibulares</b> e se estende ao recesso lateral.'},
    origem='Kenhub, Area vestibularis ventriculi quarti, e figura da vista dorsal com o alvo verde.')
reescrever(0,'A <b>posterior gastric ulcer</b> can erode the {{c1::splenic}} artery as it penetrates into the lesser sac behind the stomach.',
    por_indice(0)['Extra'],
    'A frente começa pela posição da úlcera e estabelece o compartimento alcançado. A relação com o pâncreas permanece como pista anatômica no verso.',
    [('into the lesser sac behind the stomach','gastroduodenal','The gastroduodenal artery is classically at risk in a posterior ulcer of the proximal duodenum.')],
    ['Identifica a parede gástrica que determina o vaso em risco.'],
    ['Marca a relação do vaso com a borda superior do pâncreas no leito gástrico.'],tipo=7,status='parcial',origem='Moore, estômago, leito gástrico e ramos do tronco celíaco.')
reescrever(30,'Na <b>via motora visceral</b>, o axônio pré-ganglionar sai do {{c1::sistema nervoso central}} e faz sinapse no {{c1::gânglio autônomo}} antes que o pós-ganglionar chegue ao órgão.',
    'O <b>relé ganglionar</b> distingue essa via em dois neurônios da saída motora somática, que alcança músculo esquelético diretamente.'+figura(30),
    'A frente separa o ponto de origem e a primeira sinapse e conserva as duas lacunas no mesmo índice, com o contraste somático no verso.',
    [('o axônio pré-ganglionar sai do','gânglio sensitivo','O corpo do neurônio motor pré-ganglionar fica no encéfalo ou na medula, e não em um gânglio da raiz posterior.'),
     ('faz sinapse no','placa motora','A primeira sinapse desta via é de neurônio para neurônio antes do órgão. A placa motora da via somática está sobre músculo esquelético.')],
    ['Define o eixo como a inervação de um órgão por uma cadeia de dois neurônios.'],
    ['Identifica a diferença estrutural que confere função à primeira sinapse.'],tipo=2,status='parcial',
    outra_evidencia=cmd('comentario','O verso distingue diretamente a via autônoma da via somática pela presença do relé.'))
add(46,'Os destaques passam a marcar o ponto de partida e as duas formas em que a viremia pode ser observada. A lacuna original conserva o mesmo termo.',
    text='From the <b>epithelium</b>, viruses can reach blood through {{c1::lymphatics}}, then circulate free in plasma or within <b>leukocytes</b>.',
    extra=por_indice(46)['Extra'],
    revisao=([('reach blood through','sensory axons','Axonal movement leads along the nervous system rather than through a drainage route into blood.')],
             {'Text':['Dá o compartimento em que começa o deslocamento descrito.','Marca uma forma de transporte no sangue que contrasta com plasma.']},
             'A mudança segue o percurso já formulado e apenas torna explícita a origem e a comparação que têm de continuar legíveis.'))
reescrever(73,'In the <b>gut</b>, food-antigen presentation in TGF-β and retinoic acid induces Tregs. The resulting antigen-specific reduction of systemic responses to that food is {{c1::oral tolerance}}.',
    '<b>Regulatory T cells</b> restrain responses to the ingested antigen. Deletion or anergy can also help, depending on the exposure.'+figura(73),
    'A frente separa indução local de consequência sistêmica específica. O termo final é a resposta à exposição pela via oral.',
    [('food-antigen presentation','central tolerance','Central tolerance occurs during lymphocyte development; this card describes peripheral tolerance to an ingested antigen.')],
    ['Especifica o local inicial da exposição e a razão da tolerância ser oral.'],
    ['Mostra o agente celular que sustenta a alteração específica.'],tipo=1,status='parcial')
add(78,'O negrito privilegia a perda do tônus após uma lesão medular. O verso distingue a alteração hemodinâmica do choque espinal neurológico.',
    text='After a <b>high spinal cord injury</b>, interruption of descending sympathetic input causes distributive shock through loss of {{c1::vasomotor tone}}.',
    extra='Arterioles dilate and veins pool blood. Unlike hypovolemic shock, <b>bradycardia</b> can occur when sympathetic drive to the heart is interrupted.'+figura(78),
    revisao=([('interruption of descending sympathetic input','preload','Preload may fall downstream when veins dilate, but the directly lost function is the neural control of vascular tone.')],
             {'Text':['Situa a lesão que corta o controle simpático descendente.'],
              'Extra':['Destaca a pista que distingue a resposta cardíaca da hipovolemia.']},
             'O negrito torna a causa anatômica reconhecível e o verso explica o resultado circulatório, enquanto a auditoria inteira permanece separadamente em aberto.'),
    status='parcial')
reescrever(90,'In <b>sepsis</b>, lymphocytes can undergo apoptosis while surviving cells become less responsive. These changes leave the patient with {{c1::immunosuppression}}.',
    'Counter-regulation includes <b>IL-10</b> signaling, which restrains inflammatory responses. Reduced lymphocyte function leaves some patients susceptible to secondary infections.'+figura(90),
    'A frente apresenta perda de células e função das que permanecem. O verso dá o mediador e a consequência para defesa do hospedeiro.',
    [('surviving cells become less responsive','hyperinflammation','The stem describes less immune function from both cell loss and reduced responsiveness; hyperinflammation describes increased inflammatory activity.')],
    ['Localiza a condição em que perda celular e contrarregulação coexistem.'],
    ['Identifica o mediador de contrarregulação citado na aula.'],status='parcial')
reescrever(104,'<b>Drug targets by function</b><br><br>Binds a signal and changes cell activity: {{c1::receptor}}<br>Conducts ions across a membrane, like the Na⁺ pathway blocked by lidocaine: {{c1::ion channel}}<br><br>Binds a solute and alternates access to opposite sides of a membrane: {{c2::transporter}}<br>Catalyzes a reaction, like cyclooxygenase: {{c2::enzyme}}<br>Stores genetic information and can be cross-linked by cisplatin: {{c2::nucleic acid}}',
    'These categories describe <b>what the target does</b>. A ligand-gated channel can be both a receptor and an ion channel.'+figura(104),
    'Cada linha explicita a operação do alvo com exemplo onde ajuda, e o verso declara a sobreposição real entre receptor e canal iônico.',
    [('Binds a signal and changes cell activity','enzyme','The class is distinguished by sensing a signal and initiating a response; some receptors also contain catalytic domains.'),
     ('Conducts ions across a membrane','pump','An ion channel allows ions down their electrochemical gradient, while a pump uses energy to maintain a gradient.'),
     ('Binds a solute and alternates access to opposite sides of a membrane','receptor','The front describes the solute translocation performed during reuptake, not signal detection.'),
     ('Catalyzes a reaction','ion channel','Cyclooxygenase catalyzes product formation, while an ion channel transports ions.'),
     ('cross-linked by cisplatin','enzyme','Cisplatin links bases in nucleic acid. Enzyme inhibition would change reaction rate rather than cross-link the genetic polymer.')],
    ['Define a função atribuída aos alvos como eixo da lista.'],
    ['Marca o critério que explica a sobreposição de dois rótulos.'],tipo=4)
reescrever(134,'Do ângulo duodenojejunal à junção ileocecal, a {{c1::raiz do mesentério}} cruza o <b>andar infracólico</b> e o divide nos espaços direito e esquerdo.',
    'The right compartment is narrower and more bounded. The left opens more freely toward the <b>pelvis</b>.'+figura(134),
    'A frente cobra a estrutura que divide os compartimentos em vez de pedir os dois lados que se deduzem por oposição.',
    [('Do ângulo duodenojejunal à junção ileocecal','mesocolo transverso','O mesocolo transverso divide os andares supra e infracólico, enquanto a prega oblíqua liga os dois marcos do intestino delgado.')],
    ['Localiza o que é dividido, distinguindo da separação entre andares.'],
    ['Marca o destino que diferencia a comunicação inferior entre os lados.'],tipo=5,origem='UC08 AN13, lâmina 17 e Moore, raiz do mesentério.')
add(143,'A prancha frontal do Kenhub deixa visível a extensão do avental omental e sua relação com o estômago e o cólon em vez de mostrar vários ligamentos gástricos.',
    extra=re.sub(r'(?:<br\s*/?>\s*)*<img\b[^>]+>','',por_indice(143)['Extra'],flags=re.I).strip().rstrip()+'<br><br>'+img('khatlas-1093-en.jpg'),
    comandos=visual('A vista frontal mostra o omento em avental sobre as alças. A função permanece explicada no verso.','Kenhub Atlas, Greater omentum anatomy, verificação da figura a 390 px.'),
    origem='Kenhub Atlas, Greater omentum anatomy.')
add(149,'O verso substitui a analogia lateral por uma explicação do próximo elo: o efeito hepático do estrogênio sobre produção de proteínas da coagulação.',
    extra='Estrogen increases hepatic production of several <b>coagulation proteins</b>. The change in hemostatic balance contributes to higher venous thromboembolism risk during pregnancy and with some estrogen-containing contraceptives.'+figura(149),
    comandos=cmd('comentario','O verso liga o efeito hormonal ao fígado e ao equilíbrio de coagulação, sem desviar para anabolizantes.'))

ref=Path.home()/'NEBLI-privado/kenhub/referencia-externa'
copyfile(ref/'histologia/02-sistemas-corporais/07-09-figado/img/liver-sinusoid.jpg', R/'img'/'coment1911-sinusoide.jpg')
fonte_corno = Image.open(ref/'histologia/02-sistemas-corporais/01-05-medula-espinal/img/cornu-laterale-medullae-spinalis.jpg').convert('RGB')
zoom = fonte_corno.crop((205,160,485,400))
logo = fonte_corno.crop((607,607,680,680))
painel = Image.new('RGB',(zoom.width,zoom.height+73),'white')
painel.paste(zoom,(0,0))
painel.paste(logo,(zoom.width-logo.width,zoom.height))
painel.save(R/'img'/'coment1911-corno-lateral.jpg',quality=95)
preview = R/'preview-tuba.pdf'
with fitz.open(preview) as doc:
    next(page for page in doc if "Abdominal ostium" in page.get_text()).get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(42,71,479,289)).save(R/'img'/'coment1911-ostio-abdominal.png')

add(28,'A estrutura antes não estava separada dos cornos anterior e posterior. O recorte Kenhub agora mostra o corno lateral destacado em corte histológico.',
    extra='Os neurônios pré-ganglionares simpáticos ocupam a <b>coluna intermediolateral</b> em níveis toracolombares.<br><br>'+img('coment1911-corno-lateral.jpg')+'<style>.ankihub-view-note{box-sizing:border-box!important;width:100%!important;max-width:100%!important;overflow-wrap:anywhere!important;white-space:normal!important}</style>',
    comandos=visual('O verde destaca o corno lateral no corte real da medula, em vez de mostrar apenas a raiz motora.','Kenhub Histologia, Cornu laterale medullae spinalis, render a 390 px.'),
    origem='Kenhub Histologia, Cornu laterale medullae spinalis.')
add(36,'A antiga lacuna dizia “sinusoides são sinusoidais”. A distinção agora é a parede descontínua e a figura mostra o vaso entre placas de hepatócitos.',
    text='<b>Hepatic sinusoids</b> let plasma macromolecules reach hepatocytes because their capillary wall is {{c1::discontinuous}}.',
    extra='Continuous capillaries have an uninterrupted lining and basal lamina.<br>Fenestrated capillaries have pores with an intact basal lamina.<br>Hepatic sinusoids have large fenestrae and lack a continuous <b>basal lamina</b>.<br><br>'+img('coment1911-sinusoide.jpg'),
    tipo=5,
    revisao=([('let plasma macromolecules reach hepatocytes','continuous','A continuous endothelium and basal lamina would restrict the macromolecular exchange characteristic of hepatic sinusoids.')],
             {'Text':['Define o leito capilar específico com o tipo de troca que caracteriza a parede.'],
              'Extra':['Diferencia os sinusóides do exemplo em que há poros com lâmina basal ainda contínua.']},
             'A frente liga a troca de macromoléculas ao tipo de endotelização. O Extra distingue os três tipos sem entregar a classe na pergunta.'),
    comandos=visual('A micrografia destaca o canal irregular entre placas, com aproximação da mesma estrutura.','Kenhub Histologia, Liver sinusoid, render a 390 px.'),
    origem='Junqueira, cap. 16, descrição de capilares sinusoides. Kenhub Histologia, Liver sinusoid.')
add(43,'O destaque marca a posição lateral do trato e a região corporal que cada fascículo representa. Os dois índices de revisão foram mantidos.',
    text='No <b>funículo posterior</b>, acima de aproximadamente {{c2::T6}}, fibras do tronco superior e do braço passam lateralmente no fascículo {{c1::cuneiforme}}. Fibras da perna já subiam medialmente no {{c1::grácil}}.',
    extra='Both carry <b>vibration and conscious proprioception</b> ipsilaterally to the medulla, where the second-order fibers cross.'+figura(43),
    tipo=3,
    revisao=([('fibras do tronco superior e do braço passam lateralmente','T1','O fascículo também cresce com aferências do tronco superior em níveis torácicos acima de aproximadamente T6.'),
              ('fibras do tronco superior e do braço passam lateralmente','grácil','O grácil é medial e carrega aferências da metade inferior.'),
              ('Fibras da perna já subiam medialmente','cuneiforme','O cuneiforme fica lateral e recebe aferência do tronco e membro superior.')],
             {'Text':['Nomeia o funículo cuja divisão espacial e funcional precisa ser recuperada.'],
              'Extra':['Identifica as modalidades que passam juntas pelo sistema.']},
             'A posição medial/lateral é explicada pela altura em que se somam fibras de regiões superiores, deixando as duas pistas visíveis.'))
reescrever(83,'In <b>hypovolemic shock</b>, low venous return reduces ventricular stretch. The {{c1::Frank–Starling}} mechanism then lowers stroke volume despite tachycardia.',
    'Follow the same curve to the left as <b>preload</b> drops. Stroke volume falls without requiring a loss of intrinsic contractility.<br><br>'+img('b797f6f9cf3417f2318432fb458b6458.webp'),
    'A frente encadeia perda de volume, enchimento e ejeção. O verso explica como ler a curva ao mudar a pré-carga na mesma condição de contratilidade.',
    [('low venous return reduces ventricular stretch','Bainbridge reflex','This describes how ventricular filling changes ejection per beat, not an atrial stretch reflex that changes heart rate.')],
    ['Situa a causa inicial da perda de enchimento.'],['Marca a variável que muda no eixo horizontal, mantendo a mesma curva.'],
    outra_evidencia=visual('O gráfico fornece a relação entre preenchimento e ejeção que a lacuna nomeia.','AnKing 1471224780838, curvas de Frank–Starling, render em 390 px.'),
    origem='AnKing 1471224780838, curvas de função ventricular e aula UC03 PT70, choque hipovolêmico.')
add(84,'O verso separa pressão fora do coração de volume disponível. A figura compara coração livre ao coração comprimido pelo conteúdo pericárdico.',
    extra='In tamponade, elevated <b>pericardial pressure</b> limits chamber filling despite high venous pressure upstream. Hypovolemia instead reduces filling because there is less circulating volume.<br><br>'+img('c8ed4628b02ed0946ae350cc4c8aed27.webp'),
    comandos=visual('Os dois painéis mostram o aumento de líquido pericárdico e as setas de compressão das câmaras.','AnKing 1472161242542, imagem de tamponamento, render a 390 px.')|
             cmd('comentario','O verso explica o paradoxo de pressão venosa alta com enchimento reduzido, contrastado com hipovolemia.'),
    origem='AnKing 1472161242542, compressão pericárdica.')
add(98,'O verso explica como a plasmina gera fragmentos que dificultam a hemostasia. A figura docente mostra a via fibrinolítica convergindo para sangramento.',
    extra='Plasmin cleaves deposited fibrin. The resulting <b>fibrin degradation products</b> can impair fibrin polymerization and platelet function, compounding depletion of factors.<br><br>'+img('pt70-civd-patogenese.png'),
    comandos=visual('O esquema da aula tem a via de ativação de plasmina e a convergência para hemorragia.','UC03 PT70, esquema de patogênese da CIVD em 390 px.')|
    cmd('comentario','O verso explica o efeito dos fragmentos na polimerização e nas plaquetas, em vez de apenas citar D-dímero.'),
    origem='UC03 PT70, lâminas 26–28. Patogênese de coagulação intravascular disseminada.')
add(140,'A figura da tuba marca separadamente o óstio abdominal, as fímbrias e o infundíbulo.',
    extra='The route continues through uterine tube, uterus and vagina.<br><br>'+img('coment1911-ostio-abdominal.png'),
    comandos=visual('A seta de abdominal ostium é distinta das setas de fímbrias e do infundíbulo.','Cambridge, Fig. 1.1, render a 390 px.'),
    origem='Bahathiq e Ledger, Historical Background and Functional Anatomy, em The Fallopian Tube in Infertility and IVF Practice (Cambridge), fig. 1.1, p. 3.')

(R/'propostas-comentarios.json').write_text(json.dumps(propostas,ensure_ascii=False,indent=1)+'\n')
(R/'novos-comentarios.json').write_text('[]\n')
print(len(propostas),'propostas lote 3')
