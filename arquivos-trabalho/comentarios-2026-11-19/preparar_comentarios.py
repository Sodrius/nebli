"""Prepara alterações editoriais documentadas para revisão antes da escrita."""
import json
import re
from pathlib import Path
import sys

R = Path(__file__).resolve().parent
sys.path.insert(0, str(R.parents[1]))
from nebli.revisao_feedback import conferir, hash_campos, texto

rodada = json.loads((R / 'RODADA.json').read_text())
itens = rodada['itens']
propostas = {}

MODELOS = {1:'1791631347467',2:'1792713403703',3:'1791625427907',4:'1792787231967',5:'1790972069911',6:'1791826286795',7:'1791000313954'}

def por_indice(j):
    return itens[j]['antes_campos']

def add(j, motivo, text=None, extra=None, mais=None, revisao=None, tipo=1, cobre=None, status='corrigido', comandos=None, origem=None):
    item = itens[j]
    before = por_indice(j)
    fields = dict(mais or {})
    if text is not None:
        fields['Text'] = text
    if extra is not None:
        fields['Extra'] = extra
    after = before | fields
    if fields and not all(k in before for k in fields):
        raise ValueError((j, 'campo inexistente'))
    if text is not None:
        if revisao is None:
            raise ValueError((j, 'sem revisão'))
        antigo = set(re.findall(r'{{c(\d+)::', before['Text']))
        novo = set(re.findall(r'{{c(\d+)::', text))
        if antigo != novo:
            raise ValueError((j, 'índices mudaram', antigo, novo))
        focus = {k:after[k] for k in ('Text','Extra') if k in after}
        lacunas, negritos, clareza = revisao
        answers = re.findall(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}', text, re.S)
        analyzed = [{'resposta':texto(a),'pista':p,'alternativa':b,'porque_nao':c}
                    for a,(p,b,c) in zip(answers,lacunas)]
        destaques = {}
        for k in ('Text','Extra'):
            used = re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>', after.get(k,''),re.I|re.S)
            funcoes = negritos[k] if k in negritos else []
            if len(used) != len(funcoes):
                raise ValueError((j,k,'negritos',list(map(texto,used)),funcoes))
            destaques[k] = [{'trecho':texto(a),'funcao':f} for a,f in zip(used,funcoes)]
        revisao = dict(sha256=hash_campos(focus), lacunas=analyzed, destaques=destaques, clareza=clareza)
        if erros:=conferir(focus,revisao):
            raise ValueError((j,erros))
    propostas[item['nid']] = dict(indice=j, antes=before, campos=fields, estado=status, motivo=motivo,
        reescrito=text is not None, modelo={'tipo':f'T{tipo}','nid':MODELOS[tipo]} if text is not None else {},
        revisao_feedback=revisao, cobertura=cobre or [], comandos=comandos or {}, fonte=origem,
        pedidos=item['tipos'], fala=item['fala'])

def figura(j):
    value = por_indice(j).get('Extra','')
    return ''.join('<br><br>' + m[0] for m in re.finditer(r'<img\b[^>]+>', value, re.I))

def cmd(dimensao, evidencia):
    return {dimensao:{'motivo':evidencia}}

add(4, 'Os transportadores já têm frentes específicas nas aulas da UC01. GLUT1, GLUT2, GLUT3, GLUT4 e GLUT5 são recuperados, inclusive o transporte de frutose no enterócito.',
    cobre=[1791647346246,1791647346120,1791647346370,1791054011372,1791000306552],status='ja_atendido',
    origem='Busca viva por GLUT na UC01 e confirmação das frentes por transportador.')
add(5, 'O destaque se desloca para o glicocálix e borda em escova, que ficam visíveis enquanto as duas respostas estão cobertas.',
    text='Enterocytes keep {{c1::disaccharidases}} and {{c1::peptidases}} in the <b>glycocalyx</b>, finishing digestion at the <u>brush border</u>.',
    revisao=([('finishing digestion at the brush border','pancreatic amylase','Pancreatic amylase acts in the lumen rather than at the brush border. The original pair names the terminal carbohydrate and peptide enzymes.'),
              ('finishing digestion at the brush border','pepsin','Pepsin starts protein digestion in the stomach and is not a brush-border enzyme.')],
             {'Text':['Localiza a etapa final da digestão na superfície apical sem ocultar o local nos clozes.']},
             'Edição de formatação no enunciado da nota. Conserva a recuperação agrupada de dois grupos ensinados nessa fronteira epitelial.'))
add(9, 'A nota já destaca em negrito a célula que apresenta o antígeno e o nome do processo quando revelado. O evento X ativo de 18/11 coincide com o hash da versão atualmente em estudo.', status='ja_atendido',
    origem='Evento ativo de gostei de 18/11 09:25 e campos do card ao abrir a rodada.')
add(11,'O contraste com IL-13 era correto, mas faltava situar o sinal de cooperação que permite à célula B trocar para IgE.',
    extra='A helper T cell supplies <b>IL-4</b> to direct the switch and CD40L to engage CD40 on the B cell.<br>IL-13 can also support IgE switching in humans.'+figura(11),
    comandos=cmd('comentario','O verso distingue o sinal da citocina do contato CD40L–CD40 na troca de classe.'))
add(12,'O verso atribuía a liberação de endotoxina apenas à lise. A distinção entre LPS inteiro e sua porção ativa dá contexto ao alvo da frente.',
    extra='<b>Lipid A</b> is the inflammatory part of lipopolysaccharide (LPS). Gram-negative bacteria can shed LPS in outer-membrane vesicles during growth and release it at lysis.'+figura(12),
    comandos=cmd('comentario','O verso identifica lipid A e distingue liberação por vesículas durante crescimento da liberação por lise.'))
add(14,'A oposição “os oportunistas precisam de imunossupressão” era absoluta. O verso agora descreve a via de aquisição dos endêmicos e o aumento do risco de invasão nos oportunistas.',
    extra='Endemic dimorphic fungi typically enter by <b>inhalation</b>. For opportunists, factors such as neutropenia or loss of a mucosal barrier raise the risk of invasive disease.'+figura(14),
    comandos=cmd('comentario','O contraste agora distingue aquisição ambiental de predisposição à invasão sem transformar os fatores de risco em requisito.'))
add(34,'A fala pede confirmar o hormônio. O verso identifica secretina, sua origem duodenal e a resposta bicarbonatada dos ductos.',
    extra='Acid in the duodenum triggers <b>secretin</b> release from S cells. Secretin acts on pancreatic duct cells to increase bicarbonate secretion.'+figura(34),
    origem='Fisiologia hepatobiliar UC08, seção First Aid Gastrointestinal Regulatory Substances: Secretin.')
add(39,'O Extra repetia uma pista topográfica. O verso liga o relevo ventral do bulbo ao cruzamento das fibras e à lateralidade.',
    extra='A maior parte das fibras cruza na <b>decussação das pirâmides</b>, no bulbo caudal, e continua no trato corticoespinal lateral.'+figura(39),
    comandos=cmd('comentario','O verso apresenta a consequência da decussação no trajeto do trato visto como relevo ventral.'))
add(44,'C1–C7 designam os nervos; C7 e T1 na linha de C8 designam vértebras. A mesma distinção aparece em todas as linhas.',
    text='<b>Saída dos nervos espinais</b><br><br>Nervos cervicais C1–C7: {{c1::acima}} da vértebra de mesmo número<br>Nervo C8: entre as vértebras C7 e T1<br>Nervos T1–L5: {{c1::abaixo}} da vértebra de mesmo número',
    extra='Eight cervical nerve pairs fit around seven vertebrae. <b>C1</b> passes between the occiput and atlas. Sacral nerves have separate exits through the sacrum.'+figura(44), tipo=4,
    revisao=([('Nervos cervicais C1–C7','abaixo','O ponto de referência é a vértebra de mesmo número; os pares C1 a C7 emergem acima dela.'),
              ('Nervos T1–L5','acima','Após a transição em C8 a relação passa a ser inferior à vértebra de mesmo número.')],
             {'Text':['Nomeia a relação dos nervos com as vértebras antes da lista.'],
              'Extra':['Situa a exceção aparente do primeiro nervo na junção craniovertebral.']},
             'O título e as linhas identificam as duas séries numéricas. O verso explica por que a transição exige uma linha separada para C8.'))
add(48,'O termo clínico é definido pelo curso dos sintomas. O comentário agora esclarece o contraste com a persistência de um genoma latente.',
    extra='During untreated HIV clinical latency, a person can feel well while <b>CD4 cells decline</b>. In herpesvirus latency, the viral genome persists in cells with restricted expression until reactivation.'+figura(48),
    comandos=cmd('comentario','O verso liga a fase assintomática ao declínio de CD4 e define a diferença para a latência celular.'))
add(51,'Distinguir o par de coletas orienta a leitura. A lacuna continua reservada para o nome da passagem de soronegativo a soropositivo.',
    text='When <b>acute serum</b> is antibody-negative but <b>convalescent serum</b> is positive for the same antibody, the patient shows {{c1::seroconversion}}.',
    extra='A rise in titer in <b>paired sera</b> can also support recent infection when antibody was already detectable in the first sample.'+figura(51),tipo=5,
    revisao=([('antibody-negative but convalescent serum is positive','fourfold titer rise','A rise can be demonstrated from a positive baseline, whereas this pair explicitly moves from negative to positive.')],
             {'Text':['Marca a coleta inicial em que o anticorpo está ausente.','Marca a segunda coleta em que ocorre a mudança decisiva.'],
              'Extra':['Realça a comparação temporal necessária para avaliar uma elevação de título.']},
             'A frase deixa claro que as duas amostras são do mesmo paciente e testadas para o mesmo anticorpo.'))
add(59,'O verso agora explica o papel do fator V ativado e como as duas perdas dos freios convergem para a geração de trombina.',
    extra='Normally, <b>activated protein C</b> inactivates factor Va. Factor V Leiden resists that cleavage, while antithrombin deficiency leaves more active thrombin and factor Xa.'+figura(59),
    comandos=cmd('comentario','O comentário descreve o alvo concreto de proteína C ativada e de antitrombina, distinguindo dois freios da coagulação.'))
add(62,'Expande a sigla e especifica o substrato e os produtos que alteram a atividade das células T.',
    extra='<b>Indoleamine 2,3-dioxygenase</b> (IDO) degrades tryptophan along the kynurenine pathway. Tryptophan depletion and kynurenine metabolites help restrain local effector T-cell responses.'+figura(62),
    comandos=cmd('comentario','O verso nomeia a via da quinurenina, a queda do substrato e a consequência para as células T.'))
add(64,'O negrito passou de uma frase inteira no verso para o alvo funcional da regulação. Na frente o contraste é a reação contra os comensais.',
    text='In the <b>gut</b>, mice lacking {{c1::IL-10}} develop severe colitis because responses to <u>commensal bacteria</u> go unchecked.',
    extra='This cytokine restrains <b>intestinal antigen-presenting cells</b>. Without that brake, ordinary stimulation by commensals sustains inflammation.'+figura(64),
    revisao=([('mice lacking','IL-6','IL-6 is typically inflammatory in this context, whereas the missing cytokine normally suppresses intestinal activation.')],
             {'Text':['Situa a homeostase intestinal no modelo murino antes de apresentar a consequência.'],
              'Extra':['Identifica as células cuja ativação é limitada em condições normais.']},
             'A frente encadeia falta de freio, resposta a comensais e colite; a hipótese concorrente deve explicar inflamação pela perda de regulação.'))
add(70,'O destaque mostra as duas vias do defeito e o verso distingue o nível do fundo cego, mantendo a figura da septação.',
    text='An <b>imperforate anus</b> can result when the {{c1::anal membrane}} <u>persists</u> or when the <b>urorectal septum</b> divides the cloaca abnormally.',
    extra='A persistent membrane obstructs the <b>anal opening</b>. In a high malformation, the rectum can end above the pelvic floor.'+figura(70),tipo=7,
    revisao=([('divides the cloaca abnormally','urogenital membrane','The urogenital membrane closes the anterior compartment; its persistence does not explain an obstructed anal opening.')],
             {'Text':['Nomeia a malformação que ambas as vias podem produzir.','Marca a estrutura do mecanismo alternativo de septação.'],
              'Extra':['Situa a obstrução baixa no ponto de abertura do canal.']},
             'O card separa falha de abertura e divisão da cloaca, com o nível anatômico da obstrução explicado no verso.'))
add(74,'O verso anterior repetia a oposição medial e lateral. Agora percorre a saída do relé auditivo talâmico até a área cortical e a vizinhança na cápsula interna.',
    extra='As <b>radiações auditivas</b> passam pela porção sublenticular da cápsula interna e chegam aos giros temporais transversos (de Heschl).'+figura(74),
    comandos=cmd('comentario','O verso acrescenta a relação sublenticular e o destino das fibras do relé talâmico auditivo.'))
add(88,'A cadeia do verso agora começa na resposta da sepse e explica por que a glicose sobe apesar de haver insulina.',
    extra='In sepsis, <b>stress hormones</b> increase hepatic glucose output while inflammatory signals reduce peripheral insulin sensitivity. The rise in glucose further impairs neutrophil chemotaxis and phagocytosis.'+figura(88),
    text='In <b>sepsis</b>, stress-driven glucose production and insulin resistance raise blood glucose, impairing {{c1::neutrophil}} chemotaxis and phagocytosis.',
    revisao=([('chemotaxis and phagocytosis','T cell','T cells do not phagocytose; the card asks for an innate phagocyte whose acute recruitment and uptake suffer under hyperglycemia.')],
              {'Text':['Mantém o contexto de hiperglicemia de estresse no quadro séptico.'],
               'Extra':['Identifica o impulso hormonal que aumenta a produção hepática durante a sepse.']},
              'A frente liga hiperglicemia de estresse à função efetora concreta, e o verso explica o ponto de origem da subida da glicose.'))
add(89,'Retira a generalização sobre corticoide e diferencia insuficiência relativa da lesão por hemorragia adrenal.',
    extra='During severe sepsis, the <b>cortisol effect</b> can be inadequate for the degree of stress. Bilateral adrenal hemorrhage can separately cause acute primary adrenal failure.'+figura(89),
    comandos=cmd('comentario','O verso separa resposta de cortisol insuficiente para a demanda de uma causa estrutural própria de insuficiência adrenal.'))
add(91,'O negrito orienta o intervalo que separa as duas fases da resposta inflamatória e a imagem temporal foi preservada.',
    text='After <b>LPS</b> enters the blood, the early proinflammatory pair is {{c2::TNF}} and {{c2::IL-1}}. They induce {{c1::IL-6}}, which <u>rises later</u> and drives the hepatic acute-phase response.',
    extra='Early TNF and IL-1 increase IL-6 production. <b>Hepatocytes</b> respond to IL-6 by making acute-phase proteins.'+figura(91),tipo=2,
    revisao=([('early proinflammatory pair','IL-6','IL-6 is the downstream signal for liver acute-phase protein production and rises later in the sequence.'),
              ('early proinflammatory pair','IL-10','IL-10 is a later counter-regulatory signal, not one of the paired early proinflammatory cytokines in this response.'),
              ('the hepatic acute-phase response','TNF','TNF is part of the early pair; IL-6 is the downstream signal for hepatic acute-phase proteins.')],
             {'Text':['Define o estímulo em relação ao qual os picos são ordenados.'],
              'Extra':['Assinala o destino celular funcional da fase posterior.']},
             'O par inicial está num índice e a etapa hepática no outro, com a causalidade preservada na ordem temporal.'))
add(99,'O verso expõe o elo entre trombomodulina e proteína C, além do segundo freio atingido na sepse.',
    extra='The thrombin–thrombomodulin complex activates <b>protein C</b>, which inactivates factors Va and VIIIa. Increased PAI-1 separately limits fibrinolysis by inhibiting plasminogen activators.'+figura(99),
    comandos=cmd('comentario','O verso distingue o freio da geração de trombina do bloqueio da remoção de fibrina e nomeia os alvos.'))
add(106,'Os dois alvos ocultos foram mantidos. Destacar a despolarização sustentada liga o distúrbio do potássio à perda de canais disponíveis e à condução lenta.',
    text='Severe {{c2::hyperkalemia}} sustains <b>cardiomyocyte depolarization</b> and inactivates voltage-gated {{c1::Na⁺ channels}}, slowing cardiac conduction.',
    extra='Higher extracellular K⁺ weakens the outward K⁺ gradient. Persistent depolarization keeps many fast sodium channels <b>inactivated</b>, slowing the phase-0 upstroke.'+figura(106),
    comandos=cmd('comentario','O verso explica a partir do gradiente de potássio por que a despolarização sustentada inativa canais e reduz condução.'),
    revisao=([('sustains cardiomyocyte depolarization','hypokalemia','A queda do potássio extracelular não explica a perda do gradiente de potássio que despolariza de modo sustentado.'),
              ('slowing cardiac conduction','Ca²⁺ channels','A fase 0 dos miócitos de resposta rápida depende da corrente rápida de sódio e de sua disponibilidade.')],
             {'Text':['Destaca o elo comum às duas lacunas quando o outro índice está visível.'],
              'Extra':['Distingue canal indisponível por inativação de canal aberto pela despolarização.']},
             'O mecanismo ocupa a frente e liga as duas lacunas antigas sem mexer nos índices ou na recuperação de cada irmão.'))
add(107,'A fala “melhorei” aprova a edição, que põe em evidência a condutância de cloreto e preserva a mnemônica Fre/nzodiazepines. O hash do evento X anterior diverge, por isso a evidência usada aqui é o elogio textual e o estado da nota.',
    status='visto',origem='Fala literal e versão recuperada do Anki em 19/11.')
add(110,'Preserva a frente aprovada e o gráfico. O verso agora explica como comparar a altura do platô e a concentração para metade do próprio efeito máximo.',
    extra='Read <b>efficacy</b> at the plateau (Emax). Read <b>potency</b> along the concentration axis at half of each drug’s own Emax. A and B reach the same plateau, despite different concentrations.',
    status='visto',comandos=cmd('comentario','O verso descreve como ler Emax e EC50 na curva e explica por que A e B têm a mesma eficácia.'))
img111 = re.search(r'<img\b[^>]+>',por_indice(111)['Text'])[0]
add(111,'A curva saiu da frente conforme o pedido. A pergunta descreve a condição necessária e a figura continua disponível no verso para conferir o contraste.',
    text='On a receptor with <b>constitutive activity</b>, which ligand leaves the basal response unchanged? {{c1::Neutral antagonist}}',
    extra=por_indice(111)['Extra']+'<br><br>'+img111, tipo=6,
    revisao=([('leaves the basal response unchanged','inverse agonist','An inverse agonist reduces spontaneous receptor activity, shifting the basal response below its usual level.')],
             {'Text':['Explicita a condição em que o antagonista neutro pode ser distinguido do agonista inverso.']},
             'A condição de atividade constitutiva está na frente. A curva ilustrativa fica com as diferenças entre ligantes no verso.'))
add(112,'O pedido explícito deixa o termo discriminante em negrito em cada lacuna. Os critérios visíveis seguem curtos e o sublinhado destaca as condições que separam as classes.',
    text='<b>Agonists by receptor response</b><br><br>Reaches the <u>maximal</u> response: {{c1::<b>full</b>}}<br>Stays <u>submaximal</u> even at full occupancy: {{c1::<b>partial</b>}}<br>Pushes activity <u>below basal</u>: {{c2::<b>inverse</b>}}<br>Favors <u>one signaling pathway</u>: {{c2::<b>biased</b>}}',
    extra='Full and partial agonists differ in the response at saturation. Inverse agonism is visible when the receptor has <b>constitutive activity</b>.'+figura(112),tipo=4,
    revisao=([('Reaches the maximal response','partial','Partial agonists reach a lower plateau even at full receptor occupancy.'),
              ('even at full occupancy','full','Full agonists can reach the system maximum at sufficient concentration.'),
              ('Pushes activity below basal','neutral antagonist','A neutral antagonist blocks ligand binding without reducing basal receptor signaling.'),
              ('Favors one signaling pathway','partial','Partial agonism describes total response in a readout; it does not establish preferential signaling across pathways.')],
             {'Text':['Define o eixo único do organizador pela resposta do receptor.','Destaca no verso o termo de eficácia plena conforme a preferência explícita.','Marca o termo de eficácia parcial quando revelado.','Marca o termo de redução basal quando revelado.','Marca o termo de seletividade de via quando revelado.'],
              'Extra':['Sinaliza a condição necessária para observar o efeito inverso no basal.']},
             'Cada linha contém uma condição observável para classificar a resposta e mantém os dois índices que já existiam.'))
add(113,'A frente conserva o contraste entre vias. O verso tira a promessa clínica excessiva e explica que o viés exige comparar duas vias para o mesmo receptor.',
    extra='A <b>biased agonist</b> preferentially activates one downstream response of the same receptor relative to a reference agonist. Partial efficacy in a single readout alone does not establish bias.'+figura(113),
    comandos=cmd('comentario','O verso esclarece o comparador necessário para demonstrar viés e diferencia viés de eficácia parcial.'),
    status='parcial')
add(120,'A redação agora tem uma sequência simples: o complexo aproxima os dois receptores e o receptor inibitório reduz o sinal do antígeno.',
    text='When an <b>IgG-coated antigen</b> binds the B-cell receptor, its IgG also engages {{c1::FcγRIIB}}, which dampens B-cell activation.',
    extra='The inhibitory receptor recruits <b>SHIP</b> through an inhibitory motif, opposing signals normally generated by the B-cell receptor.'+figura(120),
    comandos=cmd('escrita','A frente identifica o antígeno ligado a IgG, a ponte entre receptores e o efeito sobre a ativação.'),
    revisao=([('its IgG also engages','FcγRIIA','FcγRIIA transmits an activating signal, but this B-cell feedback depends on the inhibitory Fc receptor.')],
             {'Text':['Localiza o evento de retroalimentação na presença de IgG já produzida.'],
              'Extra':['Identifica o efetor intracelular que reduz a sinalização pelo receptor do antígeno.']},
             'A frente separa o antígeno reconhecido pelo receptor de célula B da porção IgG reconhecida pelo receptor inibitório.'))
add(121,'O destaque saiu do título isolado e marca a etapa atingida em cada linha. A referência a bloqueio clínico saiu para manter o contraste de mecanismos.',
    text='<b>T-cell checkpoints</b><br><br>Limits <b>costimulation</b> by competing for B7: {{c1::CTLA-4}}<br>Limits <b>effector signaling</b> after binding PD-L1 or PD-L2: {{c1::PD-1}}',
    extra='CTLA-4 competes with CD28 for <b>B7</b>. PD-1 restrains activated T cells when it encounters its ligands in tissues.'+figura(121),tipo=4,
    revisao=([('by competing for B7','CD28','CD28 uses B7 to activate T cells; it is the costimulatory receptor that CTLA-4 competes with.'),
              ('effector signaling','CTLA-4','CTLA-4 interacts with B7 and does not provide the inhibitory signal elicited by PD-L1/PD-L2.')],
             {'Text':['Define o eixo da comparação como freios de células T.','Sinaliza a etapa de coestímulo que caracteriza a primeira linha.','Distingue a etapa efetora atingida no segundo caso.'],
              'Extra':['Assinala o ligante disputado por CTLA-4 e CD28.']},
             'São duas linhas visualmente independentes. Cada pista distingue o tipo de freio e como ele reduz a ativação.'),
    status='parcial')
add(123,'O organizador dá uma ação por linha e mantém o paralelo entre consumo de IL-2, retirada de B7 e secreção de citocina.',
    text='<b>How Tregs suppress effector T cells</b><br><br>Capture <b>IL-2</b> through its high-affinity receptor chain: {{c1::CD25}}<br>Remove <b>B7</b> from dendritic cells: {{c1::CTLA-4}}<br>Secrete an inhibitory cytokine that <b>dampens antigen presentation</b>: {{c1::IL-10}}',
    extra='Less IL-2 limits effector expansion. Less B7 reduces <b>CD28 costimulation</b>, while IL-10 quiets local antigen-presenting cells.'+figura(123),tipo=4,status='parcial',
    comandos=cmd('escrita','A lista está em três ações paralelas com o intermediário concreto antes de cada lacuna.'),
    revisao=([('through its high-affinity receptor chain','CD122','CD122 is the shared beta chain; CD25 is the alpha chain that confers high-affinity IL-2 binding.'),
              ('from dendritic cells','CD28','CD28 gets a costimulatory signal from B7 and does not remove B7 from dendritic cells.'),
              ('dampens antigen presentation','TGF-β','TGF-β can also regulate antigen-presenting cells; a more specific contrast may be needed here.')],
             {'Text':['Define o eixo como as três formas de reduzir uma resposta efetora.','Destaca o mediador consumido na primeira forma.','Destaca o ligante removido na segunda forma.','Expõe o local funcional da supressão da terceira linha.'],
              'Extra':['Explica que retirar B7 atinge diretamente o coestímulo via CD28.']},
             'Duas linhas têm alvo inequívoco. A identificação de IL-10 precisa de pista adicional se outro mediador também cumprir o critério.'))
add(124,'O sublinhado localiza o tipo celular e o co-sinal do Th17 enquanto a citocina fica coberta.',
    text='<b>Helper T-cell differentiation</b><br><br><u>Th1</u>: {{c1::IFN-γ}}<br><u>Th2</u>: {{c1::IL-4}}<br><u>Th17</u>: <u>TGF-β plus</u> {{c1::IL-6}}',
    extra='IFN-γ reinforces Th1 differentiation, while <b>IL-12</b> from antigen-presenting cells is a major initiating signal. In the Th17 line, the inflammatory co-signal changes the outcome of TGF-β.'+figura(124),tipo=4,status='parcial',
    revisao=([('Th1','IL-12','IL-12 also drives Th1 differentiation, so this line needs an explicit distinction before application.'),
              ('Th2','IL-13','IL-13 is a Th2 effector cytokine, whereas IL-4 directly reinforces Th2 differentiation.'),
              ('TGF-β plus','IL-21','IL-21 can also support Th17 differentiation; the source-specific context must narrow this line.')],
             {'Text':['Nomeia o eixo da lista como diferenciação de células T auxiliares.'],
              'Extra':['Identifica o outro estímulo real de Th1, que precisa ser distinguido na frente.']},
             'A formatação torna as linhas visíveis. A revisão de unicidade precisa distinguir iniciação de reforço em Th1 e especificar o contexto de Th17.'))
add(125,'Encurta a cadeia na frente e reserva o verso para a expansão das siglas e o retorno do cortisol.',
    text='<b>Inflammatory IL-1 and IL-6</b> drive hypothalamic CRH. Pituitary {{c2::ACTH}} then stimulates adrenal release of {{c1::cortisol}}.',
    extra='CRH is corticotropin-releasing hormone. ACTH is adrenocorticotropic hormone.<br><b>Cortisol</b> feeds back to limit the inflammatory response.'+figura(125),tipo=2,status='parcial',
    comandos=cmd('comentario','O verso elimina a digressão de estrogênio e preserva expansão das siglas e feedback anti-inflamatório.'),
    revisao=([('Pituitary','TSH','TSH targets thyroid hormone production, while the card traces the pituitary signal to the adrenal cortex.'),
              ('adrenal release of','aldosterone','The ACTH–adrenal link in an inflammatory stress response predominantly raises cortisol, not mineralocorticoid production.')],
             {'Text':['Situa a citocina e o início do eixo de resposta inflamatória.'],
              'Extra':['Identifica o produto que fecha a alça sobre a inflamação.']},
             'A frente segue numa única direção entre os três órgãos, mantendo dois índices e retirando detalhes laterais.'))
add(126,'A frente agora explicita a parede abdominal como origem do mapa somático, com o contraste visceral no verso.',
    text='O <b>peritônio parietal</b> dói de forma bem localizada porque seus aferentes seguem os nervos {{c1::somáticos}} da parede abdominal.',
    extra='Somatic afferents preserve a map of the abdominal wall. <b>Visceral afferents</b> converge with somatic input in the cord, so visceral pain is diffuse or referred.'+figura(126),
    comandos=cmd('escrita','A frente parte do tecido, dá a qualidade clínica e localiza a via na parede abdominal sem repetir a direção espacial.'),
    revisao=([('bem localizada porque seus aferentes seguem os nervos','autonômicos','Os aferentes viscerais que acompanham vias autonômicas geram dor difusa ou referida neste contraste.')],
             {'Text':['Distingue a lâmina da parede da lâmina visceral.'],
              'Extra':['Marca a via que explica o caso contrastante de dor pouco localizada.']},
             'A palavra que se recupera identifica a via do mapa de dor abdominal, e o verso diferencia a convergência visceral.'))
add(127,'A camada dupla aparece como organização que permite conduzir nervos e vasos entre parede e víscera.',
    text='O <b>mesentério</b> leva vasos e nervos da parede posterior à víscera por uma {{c1::lâmina dupla}} de peritônio.',
    comandos=cmd('escrita','A frente começa pela prega que a nota cobra e vincula a disposição das folhas ao trajeto neurovascular.'),
    revisao=([('vasos e nervos da parede posterior à víscera','camada simples','Os vasos e nervos percorrem o espaço entre duas folhas peritoneais, que deixam a víscera suspensa.')],
             {'Text':['Marca a estrutura de referência cujo arranjo explica a condução.'],
              'Extra':['Assinala o trajeto funcional entre parede e intestino.']},
             'A frente explica a dupla lâmina pela função e conserva o mesmo alvo e o mesmo índice.'))
add(132,'O verso agora percorre a abertura e contextualiza a tríade no limite anterior, em vez de repetir somente um vizinho posterior.',
    extra='The foramen connects the <b>greater sac</b> to the lesser sac behind the free edge of the lesser omentum. The portal triad runs in that anterior edge.'+figura(132),
    comandos=cmd('comentario','O verso conecta o limite anterior ao trajeto entre os sacos e à presença da tríade portal nessa borda.'))
add(135,'A frente situa as células no filme que banha as serosas e o verso distingue patrulha imune da pequena quantidade normal de líquido.',
    text='No <b>líquido peritoneal</b>, {{c1::macrófagos}} fagocitam detritos e {{c1::linfócitos}} ajudam na vigilância imune.',
    extra='A thin film normally allows surfaces to slide. Resident peritoneal macrophages can <b>phagocytose</b> microbes and debris before more cells are recruited.'+figura(135),
    comandos={'comentario':{'motivo':'O verso explica a ação das células residentes no peritônio e a natureza do filme lubrificante.'},
              'escrita':{'motivo':'A frente troca a descrição genérica da composição por duas ações de defesa situadas.'}},
    revisao=([('fagocitam detritos','neutrófilos','Neutrófilos podem fagocitar em inflamação; a frente precisaria especificar que a célula pedida é residente basal.'),
              ('ajudam na vigilância imune','mastócitos','Mastócitos também participam de vigilância; falta diferenciar a resposta adaptativa na frente.')],
             {'Text':['Localiza as células da lacuna no filme seroso peritoneal.'],
              'Extra':['Realça a atividade constitutiva que distingue os macrófagos na cavidade.']},
             'A nota associa ações a células, mas os dois alvos precisam de critérios mais específicos que incluam o contexto basal.'),status='parcial')
add(139,'O verso localiza a barreira no lado esquerdo e explica por que os derrames vindos do andar inferior podem subir preferencialmente à direita.',
    extra='The <b>phrenicocolic ligament</b> limits upward flow at the left colic flexure. On the right, fluid can reach the posterior subhepatic space between liver and right kidney.'+figura(139),
    comandos=cmd('comentario','O verso liga a limitação à flexura esquerda e dá o destino anatômico preciso do percurso direito.'))
add(142,'A frente cobra a película pelo que ela faz, e o verso descreve a redução de atrito em vez de mudar para funções dos mesentérios.',
    text='Quando as vísceras se movem, o <b>peritônio</b> permite que elas deslizem graças à película de {{c1::líquido peritoneal}} entre suas lâminas.',
    extra='The opposing mesothelial surfaces glide over this <b>thin film</b> with little friction. A pathologic excess in the cavity is ascites.'+figura(142),
    comandos={'escrita':{'motivo':'O movimento das vísceras dá contexto concreto à ação da película entre as lâminas.'},
              'comentario':{'motivo':'O verso explica a relação entre filme e baixo atrito e contrasta a pequena quantidade normal com o excesso.'}},
    revisao=([('película de','líquido intersticial','O card pergunta pelo líquido entre as superfícies da cavidade peritoneal, e não o líquido que banha células nos tecidos.')],
             {'Text':['Situa a cavidade em que a película permite o movimento visceral.'],
              'Extra':['Identifica a forma de distribuição que permite o deslizamento com pouco atrito.']},
             'A frente localiza o filme e descreve sua função mecânica. O alvo continua no único índice anterior.'))
add(144,'O destaque de cada linha foi conferido ao ocultar a lacuna: delgado, dois andares e fossa ilíaca esquerda são critérios distintos. O verso agora nomeia a fixação à parede, o plano transversal e a alça do sigmoide.',
    extra='These folds carry vessels from the <b>posterior abdominal wall</b> to bowel. The transverse mesocolon separates the supracolic and infracolic compartments. The appendix has its own mesoappendix.'+figura(144),status='parcial')

def img(name, width=850):
    return f'<img src="{name}" style="display:block;width:100%!important;max-width:{width}px!important;height:auto!important;max-height:none!important;margin:auto">'

def io_img(name):
    return f'<img src="{name}">'

def visual(razão, prova):
    return {'imagem':{'motivo':razão,'inspecao':prova}}

add(7,'A edição acrescenta a tabela comparativa ao verso da nota de sublingual preservando o alvo de tamanho. A tabela diferencia três glândulas pelo tipo secretor.',
    extra='Mixed gland, mostly mucous<br><br><table style="margin:auto;width:100%;font-size:18px;text-align:left;line-height:1.35"><thead><tr><th style="font-size:18px!important;line-height:1.3">Major gland</th><th style="font-size:18px!important;line-height:1.3">Secretory units</th></tr></thead><tbody><tr><td style="font-size:18px!important;line-height:1.3">Parotid</td><td style="font-size:18px!important;line-height:1.3"><b>Serous only</b></td></tr><tr><td style="font-size:18px!important;line-height:1.3">Submandibular</td><td style="font-size:18px!important;line-height:1.3">Mixed, mainly <b>serous</b></td></tr><tr><td style="font-size:18px!important;line-height:1.3">Sublingual</td><td style="font-size:18px!important;line-height:1.3">Mixed, mainly <b>mucous</b></td></tr></tbody></table>'+figura(7),
    origem='Junqueira, Histologia Básica, cap. 16, pp. 333–335, seções das três glândulas salivares maiores.')
add(13,'Adiciona nota de Tfh separada para a ajuda às células B no centro germinativo; a frente da célula M permanece como estava.',
    status='depende_novos',origem='Abbas, Imunologia Celular e Molecular, cap. 7, sinais de sobrevida no centro germinativo; busca AnKing por follicular helper e Tfh retornou apenas contexto de linfoma ou menção indireta.')
add(22,'Oculomotor originalmente já usava a figura do Kenhub. As duas máscaras que davam sentido à frente e ao verso estavam ausentes e voltaram da cópia idêntica.',
    status='ja_atendido',comandos={'escrita':{'motivo':'O alvo já é da figura Kenhub e agora a seta/legenda originais estão visíveis no lugar da máscara ausente.','io_kenhub':True}},
    origem='Restauração IO e render 390/1280 do NID 1792338878331.')
add(23,'A ponta da seta antiga caía fora da coluna verde. As novas máscaras foram compostas nas dimensões da figura-base, com a ponta em (450,824) dentro da região marcada pelo Kenhub.',
    mais={'MascaraP':io_img('coment1911-acessorio-q.png'),'MascaraR':io_img('coment1911-acessorio-r.png')},
    origem='Figura Kenhub kh-nucleus-nervi-accessorii.jpg, pixel (450,824) verificado na região da estrutura.')
add(24,'A seta e o rótulo do seio petroso superior voltaram a aparecer. O verso específico distingue a comunicação cavernoso–transverso pela crista petrosa.',
    status='parcial',origem='Restauração da mídia e render de frente e verso. A revisão textual de todos os Kenhub da aula segue aberta.')
add(27,'A figura e as máscaras originais do seio transverso foram conferidas no render de pergunta e resposta. A auditoria de todos os tipos IO identificados terminou sem referência ausente.',
    status='ja_atendido',origem='Restauração IO e render 390/1280 do NID 1792572870733.')
add(33,'Os ductos principais já têm frentes AnKing de desenvolvimento e desembocadura. A associação torna recuperáveis o ducto principal e o acessório na aula de embriologia, sem copiar notas.',
    cobre=[1792659599853,1790972069210,1790972069613],status='depende_associar',origem='Frentes AnKing vivas e Moore, anatomia de pâncreas e vias biliares.')
add(35,'O verso explicita onde nasce a secretina e onde ela age. A nota aponta os ductos como sede da secreção de bicarbonato.',
    extra='Acid entering the <b>duodenum</b> stimulates S cells to release secretin. It acts mainly on pancreatic duct and centroacinar cells, whose bicarbonate neutralizes gastric acid.'+figura(35),
    status='parcial',origem='Fisiologia hepatobiliar UC08 e First Aid, Secretin. Buscar figura que mostre células e efeito no ducto.')
add(37,'Mantém o card que cobra o escoamento do sangue no ácino. O verso compara as três lentes e o organizador recupera cada modelo; os avulsos cobram o centro ou eixo de cada um.',
    text='Hepatic acini receive blood from <u>terminal portal venules and hepatic arterioles</u>, then drain toward {{c1::central veins}}.',
    revisao=([('then drain toward','bile ducts','Bile ducts receive bile rather than the sinusoidal blood that the stem asks about.')],
             {'Text':[],'Extra':['Marca o modelo voltado à drenagem sanguínea.','Marca o modelo voltado à drenagem biliar.','Marca o modelo voltado ao gradiente de perfusão.']},
             'O sublinhado identifica as fontes do sangue, permitindo distinguir o vaso de saída do fluxo oposto de bile.'),
    extra='The <b>classic lobule</b> follows blood toward a central vein.<br>The <b>portal lobule</b> follows bile toward one interlobular duct.<br>The <b>acinus</b> follows perfusion from zone 1 to zone 3.<br><br><img src="coment1711-acino.png" style="width:100%!important;max-width:850px!important;height:auto!important">',
    cobre=[1792659608252],status='depende_novos',origem='Junqueira cap. 16, fig. 16.9–16.10 e comparação de modelos em coment1711-acino.png. Busca AnKing sem equivalente.')
add(53,'Preserva a comparação existente, explicando a sequência direta, indireta e sanduíche com notas complementares de recuperação da especificidade e do sinal.',
    status='depende_novos',cobre=[1793199679508,1792044821879,1795088284517],
    origem='UC03 Virologia prática, slides 51–54. Figuras OpenStax comparadas às frentes de reconhecimento já instaladas.')
add(95,'O campo de imagem estava vazio. A micrografia renal da aula mostra o dano tubular no recorte da discussão de órgãos-alvo do choque.',
    extra=por_indice(95)['Extra']+'<br><br>'+img('pt70-rim.png'),
    comandos=visual('A figura é o painel renal da aula de choque e dá uma referência visual ao dano tubular isquêmico.','Conferência no CSS do modelo e painel pt70-rim.png.'),
    origem='UC03 Patologia 70, slides de lesão de órgão-alvo.')
add(108,'A curva de dose–resposta no verso mostra como identificar a eficácia pela altura do platô.',
    extra=por_indice(108)['Extra']+'<br><br>'+img('u19fa01-s40-curvas-abc.png'),
    comandos=visual('O gráfico orienta a recuperação de Emax pela altura do platô para A, B e C.','UC19 FA01, slide 40, curva a 390 px.'),
    origem='UC19 FA01, slide 40.')
add(109,'O gráfico no verso mostra a projeção da meia resposta até o eixo da concentração.',
    extra=por_indice(109)['Extra']+'<br><br>'+img('u19fa01-s54-competitivo-naocompetitivo.png'),
    comandos=visual('As projeções pontilhadas demonstram a diferença entre EC50 e a resposta máxima.','UC19 FA01, slide 54, linhas de projeção de dose–resposta.'),
    origem='UC19 FA01, slide 54.')
add(115,'A figura focal do antagonismo competitivo reversível mostra o deslocamento para a direita da curva do agonista.',
    extra=por_indice(115)['Extra']+'<br><br>'+img('coment1911-antagonismo-competitivo.png'),
    comandos=visual('O painel mostra a concentração maior para meia resposta com antagonista competitivo.','UC19 FA01 slide 54A, escala 390 px.'),
    origem='UC19 FA01, slide 54A. Rang & Dale, cap. 2, fig. 2.4.')
add(116,'O painel da figura associa o platô preservado ao bloqueio competitivo reversível.',
    extra=por_indice(116)['Extra']+'<br><br>'+img('coment1911-antagonismo-competitivo.png'),
    comandos=visual('O painel mostra duas curvas com a mesma altura final e doses diferentes.','UC19 FA01 slide 54A, escala 390 px.'),
    origem='UC19 FA01, slide 54A. Rang & Dale, cap. 2, fig. 2.4.')
add(117,'O gráfico é o caso idealizado que conserva EC50 enquanto baixa a resposta máxima. A frente agora apresenta essa condição em vez de generalizar para todos os casos.',
    text=img('coment1911-antagonismo-nao-competitivo.png')+'<br><br>In this <b>noncompetitive antagonism</b> curve, what happens to agonist potency? {{c1::No change}}',
    extra='In this idealized example, the antagonist lowers Emax while the agonist <b>EC50</b> stays at the same concentration. With receptor reserve or other allosteric effects, the concentration–response pattern can differ.'+figura(117),tipo=6,
    comandos=visual('A curva mostra EC50 igual no exemplo idealizado e queda de Emax, com as duas meias-respostas marcadas.','UC19 FA01 slide 54B, render 390 px.'),
    origem='UC19 FA01, slide 54B. Rang & Dale cap. 2, antagonismo insuperável e reserva de receptores.',
    revisao=([('what happens to agonist potency?','decreases','The two half-maximal responses in the supplied panel occur at the same agonist concentration.')],
             {'Text':['Identifica a condição do gráfico que o card está pedindo para interpretar.'],
              'Extra':['Nomeia a coordenada de concentração que permanece fixa no gráfico.']},
             'A pergunta se limita ao gráfico idealizado e exige ler a concentração de meia resposta, sem generalização de mecanismo.'))
add(130,'A figura Kenhub anterior apontava genericamente para a gordura do omento. A peça da lâmina 11 marca o ligamento com o alfinete verde entre a curvatura maior e o colo transverso.',
    mais={'Image':img('coment1911-gastrocolico.jpg'),
          'Question Mask':img('coment1911-gastrocolico-q.svg'),
          'Answer Mask':img('coment1911-gastrocolico-a.svg'),
          'Original Mask':io_img('coment1911-gastrocolico-o.svg'),
          'Remarks':'<style>.io-field-descr,#io-revl-btn{display:none}</style><b>Ligamento gastrocólico</b><br>Links the <b>greater curvature</b> to the transverse colon'},
    origem='UC08 AN13, lâmina 11, peça dissecada, alvo marcado com alfinete verde.')
add(137,'O rótulo da identificação passa a indicar o lado direito. O Extra diz entre quais superfícies fica esse espaço: diafragma e fígado.',
    mais={'Nome PT':'Recesso subfrênico direito',
          'Imagem Frente':io_img('coment1911-recesso-direito-frente.jpg'),
          'Imagem Verso':io_img('coment1911-recesso-direito-verso.jpg')+'<div class="kh-com" style="margin-top:10px">Between the <b>right hemidiaphragm</b> and the liver</div>'},
    origem='Kenhub, Relações peritoneais, Subphrenic recess, corte sagital. A figura aponta ao espaço entre diafragma e fígado.')

novos = [
 {'key':'tfh-sobrevida','parent':1791780605649,'tipo':1,'modelo':MODELOS[1],
  'Text':'In a <b>germinal center</b>, a B cell that presents antigen peptide receives CD40L and IL-21 from a {{c1::follicular helper}} T cell.',
  'Extra':'Higher-affinity B cells capture more antigen and display more peptide–MHC II. Access to <b>Tfh help</b> favors their survival.',
  'alvo':'CD4 folicular provê seleção de células B, distinto da apresentação de antígeno pela célula dendrítica folicular.'},
 {'key':'tres-modelos-figado','parent':1792659607326,'tipo':4,'modelo':MODELOS[4],
  'Text':'<b>Liver organization by flow</b><br><br>Blood converging on one <u>central vein</u>: {{c1::classic lobule}}<br>Bile converging on one <u>portal duct</u>: {{c1::portal lobule}}<br>Blood perfusing zones from one <u>portal supply</u>: {{c1::hepatic acinus}}',
  'Extra':'The same tissue is grouped by <b>blood drainage</b>, bile drainage or perfusion, depending on the question.<br><br>'+img('coment1711-acino.png'),
  'alvo':'Três operações de fluxo em um comparativo, sem sobrescrever a nota antiga.'},
 {'key':'lobulo-classico','parent':1792659607326,'tipo':5,'modelo':MODELOS[5],
  'Text':'In the <b>classic liver lobule</b>, blood from peripheral portal tracts flows through sinusoids toward the {{c1::central vein}}.',
  'Extra':'Bile takes the <b>opposite direction</b> through canaliculi toward ducts in the portal tracts.',
  'alvo':'Sentido da perfusão e referência de centro no lóbulo clássico.'},
 {'key':'lobulo-portal','parent':1792659607326,'tipo':5,'modelo':MODELOS[5],
  'Text':'A <b>portal liver lobule</b> groups hepatocytes whose bile drains into the same {{c1::interlobular bile duct}}.',
  'Extra':'The portal tract is at the <b>center</b>. Three neighboring central veins mark the corners.',
  'alvo':'Centro do lóbulo portal e percurso biliar.'},
 {'key':'elisa-direto-anticorpo','parent':1793199679755,'tipo':2,'modelo':MODELOS[2],
  'Text':'In <b>direct ELISA</b>, antigen is fixed on the plate. An enzyme is linked to the {{c1::primary antibody}} that binds the antigen.',
  'Extra':'The labeled antibody binds <b>directly to the antigen</b>. The enzyme then converts an added substrate into a detectable product.',
  'alvo':'Explicar o que liga o alvo ao sinal no formato direto.'},
 {'key':'elisa-indireto-anticorpo','parent':1793199679755,'tipo':2,'modelo':MODELOS[2],
  'Text':'In <b>indirect ELISA for serology</b>, patient antibodies bind known antigen on the plate. The enzyme-linked {{c1::anti-human antibody}} detects those bound antibodies.',
  'Extra':'The <b>secondary antibody</b> recognizes human immunoglobulin. The antigen coating determines the specificity being tested.',
  'alvo':'Recuperar o alvo da ligação do secundário e distinguir de antígeno na placa.'},
]
if __name__ == '__main__':
    (R/'novos-comentarios.json').write_text(json.dumps(novos,ensure_ascii=False,indent=1)+'\n')

def reescrever(j, text_novo, extra_novo, motivo, lacunas, frente_negritos, verso_negritos, tipo=1, status='corrigido', outra_evidencia=None, origem=None):
    comandos = cmd('escrita',motivo) | (outra_evidencia or {})
    add(j,motivo,text=text_novo,extra=extra_novo,tipo=tipo,
        revisao=(lacunas,{'Text':frente_negritos,'Extra':verso_negritos},motivo),
        status=status,comandos=comandos,origem=origem)

reescrever(17,'Nos <b>nervos espinais</b>, o ramo {{c1::anterior}} leva fibras motoras e sensitivas à face ventral e lateral do tronco e aos membros.',
    'Os ramos anteriores formam os <b>plexos dos membros</b>. Os posteriores permanecem segmentares e suprem a pele e a musculatura intrínseca do dorso.'+figura(17),
    'O ramo é identificado pelo território e pela composição mista. O verso liga a distribuição aos plexos e distingue o território posterior.',
    [('à face ventral e lateral do tronco e aos membros','posterior','O ramo posterior supre músculos intrínsecos do dorso e a pele adjacente, sem formar os plexos dos membros.')],
    ['Situa a divisão do nervo misto de que partem os territórios.'],['Destaca o destino da maioria das fibras para os membros.'],tipo=5)
reescrever(31,'Below the heart, the <b>septum transversum</b> receives the invading {{c1::liver}} bud. Its cranial mesoderm supplies the central tendon of the {{c2::diaphragm}}.',
    'Where developing liver stays against the diaphragm, the surface lacks <b>peritoneum</b> and becomes the bare area.'+figura(31),
    'A frente separa as duas relações com a mesma placa mesodérmica. O verso explica a consequência de contato para a área nua do fígado.',
    [('receives the invading','pancreatic','The liver diverticulum invades septum transversum mesenchyme, while pancreatic buds form in the dorsal and ventral mesenteric regions.'),
     ('supplies the central tendon','liver','The cranial mesoderm contributes the central tendon, while liver parenchyma comes from foregut endoderm.')],
    ['Nomeia a origem mesodérmica que conecta as duas linhas de desenvolvimento.'],['Marca a cobertura que não se interpõe no contato.'],tipo=2)
reescrever(40,'<b>Emergência dos nervos no bulbo</b><br><br>Entre a pirâmide e a oliva: {{c1::XII}}<br>Posterior à oliva: {{c2::IX}}, {{c2::X}} e {{c2::XI}}',
    'O <b>hipoglosso</b> emerge pelo sulco lateral anterior (pré-olivar). Glossofaríngeo, vago e a raiz craniana do acessório emergem pelo sulco lateral posterior.'+figura(40),
    'A frente usa a oliva como marco comum e recupera os nervos por posição. O verso nomeia os dois sulcos e os nervos por extenso.',
    [('Entre a pirâmide e a oliva','X','O vago emerge atrás da oliva, e não no sulco entre a oliva e a pirâmide.'),
     ('Posterior à oliva','XII','O hipoglosso emerge anterior à oliva. A ordem superior–inferior separa IX, X e XI atrás dela.'),
     ('Posterior à oliva','VII','O facial emerge na junção bulbopontina, fora do conjunto atrás da oliva.'),
     ('Posterior à oliva','VI','O abducente emerge no sulco bulbopontino perto da linha média, fora do sulco retro-olivar.')],
    ['Deixa o universo dos nervos emergindo do bulbo claro acima do mapa.'],['Separa o único nervo pré-olivar dos três vizinhos.'],tipo=4)
reescrever(42,'No <b>tronco encefálico</b> visto pela frente, o sulco {{c1::bulbopontino}} fica entre ponte e bulbo. O sulco {{c2::pontomesencefálico}} fica entre ponte e mesencéfalo.',
    'O <b>abducente</b> emerge perto da linha média na junção bulbopontina. O oculomotor emerge mais acima, na fossa interpeduncular.'+figura(42),
    'A frente usa os mesmos pares de estruturas para orientar as duas lacunas. O verso oferece marcos que localizam níveis distintos do tronco.',
    [('fica entre ponte e bulbo','pontomesencefálico','A junção pedida é inferior à ponte e toca o bulbo, enquanto a outra fica superior à ponte.'),
     ('fica entre ponte e mesencéfalo','bulbopontino','A parte superior limita a ponte com o mesencéfalo, enquanto o sulco bulbopontino separa ponte e bulbo.')],
    ['Define a orientação da vista e o contexto das duas fronteiras.'],['Acrescenta um marco nervoso observável à junção inferior.'],tipo=3)
reescrever(45,'Pelo ligamento esplenorrenal passam os vasos do <b>hilo do baço</b>: {{c1::artéria e veia}} esplênicas.',
    'The splenorenal ligament also contains the <b>tail of the pancreas</b>, close to the splenic hilum.'+figura(45),
    'A frente define a localização e pede o par vascular do pedículo. O verso acrescenta a relação que explica por que a cauda do pâncreas fica perto do hilo.',
    [('Pelo ligamento esplenorrenal','vasos gástricos curtos','Vasos gástricos curtos são ramos que passam no ligamento gastroesplênico para o fundo gástrico, não o par hilar.')],
    ['Localiza o par vascular no ponto de entrada das estruturas no órgão.'],['Destaca a relação que pode ser confundida com parte do pedículo.'],tipo=5)
reescrever(54,'In an <b>acute viral infection</b>, type I interferons and NK cells act early. Later, {{c1::T cells}} eliminate infected cells and {{c2::antibodies}} neutralize extracellular virus.',
    'The first response is <b>innate</b>. The later responses require activation and expansion of antigen-specific lymphocytes.'+figura(54),
    'A sequência diferencia o alvo intracelular do extracelular. O verso diz por que os efetores adaptativos aparecem depois.',
    [('eliminate infected cells','NK cells','NK cells act early in the innate phase; antigen-specific T cells expand and then act on infected cells.'),
     ('neutralize extracellular virus','type I interferons','Type I interferons induce cellular antiviral states, while antibodies bind extracellular particles and neutralize them.')],
    ['Nomeia a condição temporal em que se está comparando as respostas.'],['Marca a classe da resposta que não depende de expansão clonal específica.'],tipo=2)
reescrever(66,'The <b>hindgut</b> ends in the {{c1::cloaca}}, a chamber that receives the allantois and is closed to the exterior by a membrane.',
    'Endoderm meets <b>surface ectoderm</b> at the cloacal membrane. The two future outlets form when the chamber is partitioned.'+figura(66),
    'A frente apresenta localização, continuidade com alantoide e fechamento ao exterior, dando três marcos concretos ao nome pedido.',
    [('receives the allantois','urogenital sinus','The urogenital sinus is the ventral derivative after partition, whereas the question asks for the common hindgut chamber.')],
    ['Identifica a origem embrionária da câmara antes de sua partição.'],['Marca a outra camada que se toca na membrana.'],tipo=2)
reescrever(67,'The <b>urorectal septum</b> separates the cloaca into a ventral {{c1::urogenital sinus}} and a dorsal {{c2::anorectal canal}}.',
    'The ventral part gives rise to the bladder and most of the urethra. The dorsal part forms the rectum and upper anal canal.'+figura(67),
    'A frente contrapõe os dois compartimentos pelo nome embrionário. O verso acompanha as duas derivações sem cobrar a frase longa que estava na lacuna.',
    [('ventral','anorectal canal','The compartment continuous with the hindgut lies dorsally, while the ventral compartment is urogenital.'),
     ('dorsal','urogenital sinus','The urogenital sinus is the ventral compartment, and the dorsal compartment continues into the hindgut.')],
    ['Destaca a estrutura que produz a partição comparada nas duas lacunas.'],[],tipo=2)
reescrever(69,'The <b>pectinate line</b> marks where hindgut {{c1::endoderm}} meets ectoderm of the {{c2::proctodeum}} in the anal canal.',
    'Above the line, the canal keeps <b>visceral innervation</b>. Below it, the inferior rectal nerves carry somatic sensation.'+figura(69),
    'A linha fica no centro da frente como junção das duas origens. O verso transforma essa origem em diferença de sensibilidade.',
    [('hindgut','mesoderm','The hindgut lining is endodermal. The question concerns the source of the epithelial lining, not supporting tissue.'),
     ('meets ectoderm','cloaca','The ectodermal depression outside the membrane is the proctodeum; the cloaca is the endodermal chamber.')],
    ['Nomeia o marco anatômico em que se encontram as duas origens.'],['Marca a consequência que distingue a metade superior.'],tipo=3)
reescrever(86,'<b>Endothelial changes in sepsis</b><br><br>More <u>tissue factor</u> and less thrombomodulin promote {{c1::thrombosis}}<br>Leaky junctions allow fluid into tissues, causing {{c1::edema}}<br>More <u>nitric oxide</u> relaxes arteriolar muscle, causing {{c1::vasodilation}}',
    'Microbial products and inflammatory cytokines drive all three. <b>Fluid loss into tissues</b> and loss of vascular tone both reduce effective perfusion.'+figura(86),
    'O mesmo eixo mostra a mudança na parede do vaso em três linhas paralelas. Cada lacuna é a consequência, com o mecanismo visível.',
    [('More tissue factor and less thrombomodulin','fibrinolysis','This pairing boosts thrombin generation and weakens protein C activation, so net fibrin deposition increases.'),
     ('fluid into tissues','vasodilation','Fluid leaving the vessel causes interstitial edema. Vasodilation is a separate change in arteriolar tone.'),
     ('relaxes arteriolar muscle','thrombosis','Relaxing vascular smooth muscle increases lumen caliber. It does not itself make fibrin clots.')],
    ['Define o eixo de alterações endoteliais no choque séptico.'],['Liga a fuga capilar à perda de perfusão efetiva.'],tipo=4,origem='UC03 PT70, lâminas de patogênese da sepse e figura Robbins preservada no card.')
reescrever(93,'In <b>septic shock</b>, prolonged hypoperfusion kills cells by {{c1::necrosis}}. Their released damage signals drive inflammation and further impair perfusion.',
    '<b>Damage-associated molecular patterns</b> can sustain the inflammatory loop even after the original microbial stimulus falls.'+figura(93),
    'A frente liga hipoperfusão, modo de morte, liberação de sinais e piora da perfusão. O verso explica por que o ciclo persiste.',
    [('Their released damage signals drive inflammation','apoptosis','Apoptotic material is normally enclosed and cleared with little inflammation. The card describes leakage of inflammatory cell contents.')],
    ['Situa o mecanismo de retroalimentação da hipoperfusão.'],['Nomeia os sinais que conectam dano estéril ao ciclo.'])
reescrever(94,'In <b>septic shock</b>, an acute splenic infiltrate of {{c1::neutrophils}} softens the spleen as released enzymes damage its supporting framework.',
    'Septic splenitis can also show <b>congestion and edema</b>. Those changes add to the softness on gross examination.'+figura(94),
    'A frente liga o infiltrado inflamatório agudo ao aspecto macroscópico e explica a mudança pelo dano ao arcabouço.',
    [('acute splenic infiltrate of','lymphocytes','The acute suppurative infiltrate in septic splenitis is rich in neutrophils, unlike a chronic lymphocytic infiltrate.')],
    ['Mantém o contexto do achado visceral de inflamação sistêmica.'],['Assinala a alteração que acompanha o dano ao suporte do baço.'])
reescrever(97,'<b>Initiating pathways in DIC</b><br><br>Placental material or tumor mucin supplies <u>procoagulant activity</u>: release of {{c1::thromboplastic substances}}<br>Immune complexes, burns or infection damage the <u>vascular lining</u>: widespread {{c1::endothelial injury}}',
    'Both pathways increase <b>thrombin</b> generation and fibrin deposition. Ongoing clot formation consumes platelets and coagulation factors.'+figura(97),
    'A primeira linha parte do material que ativa coagulação e a segunda do dano da parede. O verso dá o desfecho comum em lugar de atribuir a ambos o mesmo primeiro passo.',
    [('supplies procoagulant activity','endothelial injury','Placental material or mucin can supply procoagulant activity without the stem describing direct damage to the vascular lining.'),
     ('damage the vascular lining','release of thromboplastic substances','The initiating event described is the diffuse endothelial damage. Tissue factor can be exposed downstream of that injury.')],
    ['Nomeia o eixo único como o evento que inicia a coagulação.'],['Identifica o ponto de convergência das duas vias.'],tipo=4,origem='UC03 PT70, lâminas 25–28.')
add(105,'O verso explica dois exemplos do eixo sem receptor. Acidificação e permanência no lúmen descrevem os mecanismos em compartimentos distintos.',
    extra='An antacid consumes <b>gastric H⁺</b> by an acid–base reaction. Filtered mannitol stays in the tubule and holds water there because it is poorly reabsorbed.'+figura(105),
    comandos=cmd('comentario','O verso usa as duas localizações como exemplo concreto de ação química e osmótica sem ligação a receptores.'))
reescrever(114,'<b>Antagonism at the target</b><br><br><b>Reversible</b> occupation of the <u>agonist site</u>, overcome by more agonist: {{c1::competitive}}<br><b>Persistent loss</b> of available receptors after <u>covalent binding</u>: {{c1::irreversible}}<br><b>Response limited</b> through a <u>different site</u>: {{c1::noncompetitive}}<br><br><b>Antagonism outside the target</b><br><br><b>Direct binding</b> between the substances <u>inactivates</u> one: {{c2::chemical}}<br><b>Less drug</b> reaches the site after altered <u>disposition</u>: {{c2::pharmacokinetic}}<br><u>Another receptor</u> produces an <b>opposite effect</b>: {{c2::physiological}}',
    'An irreversible blocker can bind the same receptor site as the agonist. A fall in <b>maximum response</b> shows loss of surmountability and can occur with several mechanisms.'+figura(114),
    'Os dois índices correspondem à intervenção no alvo e à intervenção fora dele. O verso distingue a posição de ligação da reversibilidade e do efeito máximo.',
    [('overcome by more agonist','irreversible','A covalently occupied receptor cannot be reclaimed simply by increasing agonist concentration.'),
     ('after covalent binding','competitive reversible','A reversible antagonist equilibrates and can be displaced, unlike a persistent covalent blocker.'),
     ('through a different site','competitive reversible','Competitive reversible antagonism at the agonist site is overcome by raising agonist concentration; the different site can limit efficacy.'),
     ('Direct binding between the substances','physiological','Chemical neutralization directly binds the other substance, without a second receptor producing an opposing response.'),
     ('after altered disposition','competitive','Changed disposition changes the concentration delivered to the site, rather than occupation of that site at a given concentration.'),
     ('Another receptor','chemical','The counter-effect comes via a separate receptor and does not require the drugs to bind each other.')],
    ['Define o eixo comum das três primeiras linhas.','Distingue competição superável de bloqueio persistente.','Marca que a perda de receptores continua após a ligação.','Marca o desfecho funcional de ligação num sítio diferente.','Define por que as três outras classes são recuperadas em outro índice.','Distingue a interação química direta da oposição farmacológica.','Marca o parâmetro que se altera quando muda a disposição.','Distingue oposição por segundo receptor da neutralização direta.'],
    ['Sinaliza a variável que muda na curva quando a resposta deixa de ser superável.'],tipo=4,origem='Rang & Dale cap. 2, antagonismo competitivo e outros mecanismos; aula UC19 FA01.')
add(138,'Destaca o vetor de subida e a referência anatômica sem modificar o conjunto de números no verso.',
    text='Com as variações de pressão na <b>respiração</b>, o líquido peritoneal sobe pelos <u>sulcos paracólicos</u> até o recesso {{c1::hepatorrenal}} e o andar supramesocólico.',
    revisao=([('até o recesso','pélvico','Este card segue o trajeto ascendente até o andar supramesocólico. Os recessos pélvicos estão no trajeto descendente.')],
             {'Text':['Assinala a causa da subida em cada ciclo de variação de pressão.'],
              'Extra':['Liga o número da figura ao sulco direito.','Liga o número da figura ao sulco esquerdo.','Liga o número da figura às regiões sob o diafragma.','Liga o número da figura ao destino hepatorrenal.']},
             'A sequência deixa o motor da circulação e os canais de passagem visíveis; o verso interpreta a numeração preservada.'))
# Propostas com pendência técnica ou de unicidade continuam no material de revisão.
if __name__ == "__main__":

    (R/'propostas-comentarios.json').write_text(json.dumps(propostas,ensure_ascii=False,indent=1)+'\n')
    print(len(propostas),'propostas')
