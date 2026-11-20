"""G3 — monta propostas-G3.json e similares (sem escrita no Anki)."""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P.parents[1]))
from nebli.revisao_feedback import conferir, hash_campos, texto

R = {i['nid']: i for i in json.load(open(P/'RODADA.json'))['itens']}
VIVO = {int(k): v for k, v in json.load(open('/private/tmp/claude-501/-Users-davisousa-NEBLI/75cbbc3f-9f15-4497-a58d-969b33a4ac9f/scratchpad/g3/vivo.json')).items()}
IMG = lambda f, w=850: f'<img src="{f}" style="display:block;width:100%;max-width:{w}px;height:auto;margin:12px auto">'

def L(resp, pista, alt, pq): return dict(resposta=resp, pista=pista, alternativa=alt, porque_nao=pq)
def B(trecho, funcao): return dict(trecho=trecho, funcao=funcao)

PREV_NEG = dict(gate='excesso_negrito', indicacao='Negrito na palavra que separa a linha ou carrega a relação; sublinhado no atributo que puxa a resposta',
                exemplo='italico em activation/effector e negrito só no título → negrito em activation × effector, uma palavra por linha')
PREV_TAM = dict(gate='', nao_mecanizavel='O gate 7 mede média do deck só em corrida nova; card isolado grande em deck antigo depende do revisor contar frente+verso de cada autoral comentado.',
                indicacao='Autoral de frente+verso acima de 45 palavras é reescrito: uma cadeia na frente, verso de 1-2 linhas com o porquê',
                exemplo='alça neuroendócrina de 58 palavras com CRH/ACTH definidos no verso → 34 palavras, ACTH expandido em uma linha')
PREV_ESC = dict(gate='', nao_mecanizavel='Escrita confusa ou genérica exige julgamento do mecanismo que a frente promete; o gate só confere forma, não se a pista é específica.',
                indicacao='Frente com o mecanismo concreto (o que a célula faz, qual sinal muda) e lacuna no nome que ele produz; nada de "lower suppression"',
                exemplo='danger signals lower Treg suppression → danger signals let it make IL-2 and proliferate')
PREV_IMG = dict(gate='imagens_batem', indicacao='conferir se a figura real mostra exatamente o alvo do cloze; preferir figura de livro da UC (Abbas, Junqueira) recortada no alvo',
                exemplo='micrografia borrada sem rótulo → Abbas 6-6 com Th1/Th2 e hanseníase tuberculoide × lepromatosa')

itens = []
def item(nid, campos, comandos, ev, reescrito, modelo, rf, familia, busca, nids, corrigidos, causa, prev, como, evid, midia=(), estado='corrigido', valid='sem_validacao'):
    f = dict(VIVO[nid]); f.update(campos)
    d = dict(nid=nid, grupo='G3', campos=campos, estado=estado, pendente_motivo='', comandos=comandos, comandos_evidencias=ev,
             reescrito=reescrito, modelo=modelo or {'tipo': '', 'nid': ''}, familia=familia,
             similares=dict(busca=busca, nids=nids, corrigidos=corrigidos), causa=causa, prevencao=prev,
             memoria=dict(como_melhorou=como, evidencia=evid, validacao_davi=valid), midia=list(midia))
    if reescrito:
        rf = dict(rf); rf['sha256'] = hash_campos({k: f[k] for k in ('Text', 'Extra')})
        erros = conferir({k: f[k] for k in ('Text', 'Extra')}, rf)
        assert not erros, (nid, erros)
        rf.pop('sha256')
        d['revisao_feedback'] = rf
    itens.append(d)

BUSCA72 = 'inventário do deck 72 vivo (28 notas: 9 autorais da aula, 2 AnKing, 17 associadas de 45/51/65/67), frente+verso contados e negrito lido nota a nota'
N72 = [1794506374633,1794506375191,1794506375541,1794506375794,1794506376110,1794506376369,1794506376619,1794506376871,1794506377721,1794506377119,1794506377369,1791625428782,1791625429533,1791625434983,1791625434632,1791625433083,1794313587358]

# ---- deck 72 ----
item(1794506374633,
 {'Text': '<div data-nebli-organizacao="true">Why the <b>immune response</b> needs regulation:<br><br>Harmless <u>foreign</u> antigen: no {{c1::allergy}}<br>Damaged <u>self</u> tissue: no {{c1::autoimmunity}}<br><u>Eye and brain</u>, where inflammation costs function: {{c1::immune privilege}}</div>',
  'Extra': 'Regulation also switches a response off once the antigen is gone<br><br>'},
 ['escrita'], {'escrita': {'motivo': 'Linhas longas com verbo "prevents" e sítio sem exemplo viraram critério curto por linha (estranho × próprio × olho e cérebro), título com o eixo e lacuna no nome.'}},
 True, {'tipo': 'T4', 'nid': '1792787231967'},
 dict(lacunas=[L('allergy','Harmless foreign antigen: no','hypersensitivity','Hypersensitivity also covers immune-complex and self-directed reactions; the lesson ties harmless environmental antigens to allergy and asthma in 20% of people.'),
               L('autoimmunity','Damaged self tissue: no','autoinflammation','Autoinflammation is innate inflammation without antigen-specific recognition; an adaptive response against damaged self structures is autoimmunity.'),
               L('immune privilege','where inflammation costs function:','tolerance','Tolerance is unresponsiveness to a given antigen anywhere; restricting responses in particular sites such as eye and brain is immune privilege.')],
      destaques={'Text':[B('immune response','Situa o card no motivo da regulação; o olho cai primeiro no universo do organizador.')],'Extra':[]},
      clareza='Título diz o eixo (por que regular), cada linha traz um critério concreto (estranho inócuo, próprio lesado, olho e cérebro) e a lacuna é o desfecho evitado ou o nome do sítio; o verso acrescenta a quinta razão da lâmina 3, encerrar a resposta.'),
 'deck72-escrita-negrito', BUSCA72, N72, [], 'Organizador nasceu da lista da lâmina 3 copiada com verbos ("keeps responses from harming", "prevents"), sem critério curto por linha; o negrito ficou só no título.', PREV_NEG,
 'Linhas encurtadas para critério + nome, sublinhado no que separa cada linha (foreign, self, eye and brain); 38 palavras em vez de 51.', {'comando:escrita': 'frente reescrita e conferida com a lacuna tapada; alternativa por linha registrada'})

item(1794506375191,
 {'Text': '<div data-nebli-organizacao="true"><b>Activated macrophages</b> change output over time:<br><br>First hours: IL-1, IL-6 and TNF <u>start</u> inflammation<br>After about {{c1::72}} hours: IL-10 and TGF-β <u>restrain</u> it<br>Arachidonic-acid mediators that <u>end</u> it: {{c1::lipoxins}}</div>',
  'Extra': 'The cell that starts inflammation later ends it, so tissue injury stops once the threat is gone<br><br>'},
 ['comentario','escrita'], {'comentario': {'motivo': 'Verso com metáfora vaga ("repair after the battle") trocado pela consequência: a mesma célula encerra a inflamação e limita a lesão.'},
                            'escrita': {'motivo': 'Lacuna "72 hours" reduzida ao número e linhas reorganizadas por verbo de fase (start, restrain, end) em vez de "early:/after about:".'}},
 True, {'tipo': 'T4', 'nid': '1792787231967'},
 dict(lacunas=[L('72','IL-10 and TGF-β restrain it','24','In the lesson\'s LPS experiment 24 hours is still the pro-inflammatory peak; IL-10 dominates only after about 72 hours, when IL-1, IL-6 and TNF have fallen.'),
               L('lipoxins','Arachidonic-acid mediators that end it:','resolvins','Resolvins derive from omega-3 fatty acids (EPA and DHA), not arachidonic acid; the arachidonic-acid pro-resolving mediators named on slide 7 are lipoxins.')],
      destaques={'Text':[B('Activated macrophages','Mostra de quem é a mudança de produto ao longo do tempo; o resto é lido por fase.')],'Extra':[]},
      clareza='Contexto (macrófago ativado) no título; cada linha diz a fase pelo verbo sublinhado e a lacuna cobra o tempo da virada e o nome do mediador lipídico; o verso dá a consequência para o tecido.'),
 'deck72-escrita-negrito', BUSCA72, N72, [], 'O organizador copiou a sequência da lâmina 7 com rótulos de tempo ("early:", "after about") e lacuna de duas palavras; o verso usou metáfora em vez do porquê.', PREV_ESC,
 'Fases com verbo sublinhado, lacuna só no número e verso com a consequência.', {'comando:escrita':'frente nova conferida com cada lacuna tapada','comando:comentario':'verso trocado e lido'})

item(1794506375541,
 {'Text': '<b>IgG-coated antigen</b> shuts off a naive B cell by binding its B-cell receptor (BCR) together with the inhibitory Fc receptor {{c1::FcγRIIB}}',
  'Extra': 'So no new B-cell clone starts while specific immunoglobulin G (IgG) is still present<br>Anti-D IgG given to a mother lacking the Rhesus D antigen uses this to prevent sensitization<br><br>'},
 ['escrita'], {'escrita': {'motivo': 'Frase de 30 palavras com dois-pontos e "feeds back" virou uma cadeia: antígeno revestido por IgG → BCR + FcγRIIB → célula B desligada.'}},
 True, {'tipo': 'T1', 'nid': '1791625434983'},
 dict(lacunas=[L('FcγRIIB','inhibitory Fc receptor','CD22','CD22 is an inhibitory B-cell coreceptor but binds sialic acid, not the Fc of IgG; the only inhibitory Fc receptor for IgG on B cells is FcγRIIB.')],
      destaques={'Text':[B('IgG-coated antigen','O que dispara a inibição é o antígeno já revestido por IgG; é a pista que leva ao receptor de Fc.')],'Extra':[]},
      clareza='A frente diz quem (antígeno revestido por IgG), sobre quem (célula B virgem) e como (BCR junto com receptor de Fc inibitório); a lacuna é o receptor; o verso dá a consequência e a aplicação Rh.'),
 'deck72-escrita-negrito', BUSCA72, N72, [], 'Frase longa com dois-pontos e voz figurada ("feeds back") em vez da cadeia de ligação.', PREV_ESC,
 '30 → 21 palavras na frente; sigla BCR por extenso.', {'comando:escrita':'frente reescrita e lida com lacuna tapada'})

item(1794506375794,
 {'Text': '<div data-nebli-organizacao="true">T-cell brakes that appear after repeated stimulation:<br><br>Limits <b>activation</b> by taking B7 from CD28: {{c1::CTLA-4}}<br>Limits <b>effector</b> activity of clones that fail to clear antigen: {{c1::PD-1}}</div>',
  'Extra': 'CTLA-4 is cytotoxic T-lymphocyte antigen 4 and PD-1 is programmed cell death protein 1<br>Blocking either brake releases T cells, with autoimmunity as the cost<br><br>'},
 [], {}, True, {'tipo': 'T3', 'nid': '1791625427907'},
 dict(lacunas=[L('CTLA-4','Limits activation by taking B7 from CD28:','PD-1','PD-1 binds PD-L1 and PD-L2, not B7, and acts on effector function, which is the next line; competing with CD28 for B7 at priming is CTLA-4.'),
               L('PD-1','Limits effector activity of clones that fail to clear antigen:','CTLA-4','CTLA-4 acts at priming by competing for B7 (previous line); the checkpoint that dampens effector clones that keep dividing without clearing antigen is PD-1.')],
      destaques={'Text':[B('activation','Separa a primeira linha (freio na ativação) da segunda; é a palavra que decide CTLA-4.'),B('effector','Separa a segunda linha (freio na função efetora); é a palavra que decide PD-1.')],'Extra':[]},
      clareza='Título situa (freios que surgem após estimulação repetida); cada linha tem o momento em negrito e o mecanismo concreto; as duas lacunas são os nomes; o verso dá a consequência de bloquear.'),
 'deck72-escrita-negrito', BUSCA72, N72, [], 'O destaque estava em itálico nas palavras que discriminam e o negrito só no título; o verso tinha três linhas e ponto e vírgula.', PREV_NEG,
 'Negrito em activation × effector (o critério que separa as linhas, como no Modelo 1791625427907); verso numa linha.', {'comentario':'fala "negrito" atendida: negrito movido para o fragmento discriminante'}, valid='reprovado: "negrito"')

item(1794506376369,
 {'Text': 'Natural <b>Tregs</b> on the same dendritic cell keep a nearby naive T cell off until <u>danger signals</u> let it make {{c1::IL-2}} and proliferate',
  'Extra': 'Danger raises B7 on the dendritic cell, so costimulation overrides the Treg brake<br>Without danger, a foreign peptide on that cell would be ignored<br><br>'},
 ['escrita'], {'escrita': {'motivo': 'Lacuna genérica "danger signals" virou a consequência concreta da fala (a célula T passa a produzir IL-2 e prolifera), com o perigo visível como pista.'}},
 True, {'tipo': 'T1', 'nid': '1791625434983'},
 dict(lacunas=[L('IL-2','and proliferate','IFN-γ','IFN-γ is an effector cytokine of differentiated Th1 cells; the autocrine growth factor a naive T cell makes to proliferate once costimulated is IL-2.')],
      destaques={'Text':[B('Tregs','Quem freia a célula vizinha; o olho cai no agente e depois no sublinhado do que libera o freio.')],'Extra':[]},
      clareza='Agente (Treg natural na mesma dendrítica), alvo (célula T virgem vizinha), condição que muda (sinais de perigo) e efeito nomeado na lacuna (IL-2); o verso explica o como (B7) e o contraste sem perigo; metatexto do professor retirado.'),
 'deck72-escrita-negrito', BUSCA72, N72, [], 'A lacuna caía na expressão genérica "danger signals" e a consequência ficava vaga ("let it respond"); o verso tinha metatexto ("The professor presents...").', PREV_ESC,
 'Frente diz o que o perigo faz (IL-2 e proliferação, fala p.35) e o verso o como (B7 na dendrítica, p.22).', {'comentario':'"poderia ser mais específico": mecanismo concreto na frente','comando:escrita':'frente reescrita'}, valid='reprovado: "poderia ser mais específico"')

item(1794506376619,
 {'Text': '<div data-nebli-organizacao="true">How <b>Tregs</b> suppress nearby T cells:<br><br><u>Steal IL-2</u> with the high-affinity receptor chain: {{c1::CD25}}<br><u>Strip B7</u> from dendritic cells: {{c1::CTLA-4}}<br><u>Secrete</u> TGF-β, IL-35 and {{c1::IL-10}}</div>',
  'Extra': 'Without IL-2 and costimulation, effector T cells cannot expand<br>The cytokines also turn dendritic cells tolerogenic<br><br>'},
 ['escrita'], {'escrita': {'motivo': 'Linhas reescritas com o verbo de ação no começo (Steal, Strip, Secrete), sem "soak up" e "such as"; cada mecanismo lê-se em 4-7 palavras.'}},
 True, {'tipo': 'T4', 'nid': '1792787231967'},
 dict(lacunas=[L('CD25','Steal IL-2 with the high-affinity receptor chain:','CD122','CD122 is the IL-2 receptor β chain shared with the low-affinity receptor; the α chain that makes the receptor high-affinity and marks Tregs is CD25.'),
               L('CTLA-4','Strip B7 from dendritic cells:','PD-1','PD-1 binds PD-L1 and PD-L2, not B7; removing B7 from dendritic cells by trans-endocytosis is done by CTLA-4.'),
               L('IL-10','Secrete TGF-β, IL-35 and','IL-4','IL-4 is a Th2 cytokine that drives IgE and Th2 growth; the third inhibitory cytokine that Tregs secrete with TGF-β and IL-35 is IL-10.')],
      destaques={'Text':[B('Tregs','Situa o organizador nas células reguladoras; cada linha começa pelo verbo sublinhado que diferencia o mecanismo.')],'Extra':[]},
      clareza='Título nomeia o eixo (como a Treg suprime), cada linha tem a ação concreta sublinhada e o nome na lacuna; o verso diz a consequência para a célula efetora e para a dendrítica.'),
 'deck72-escrita-negrito', BUSCA72, N72, [], 'Escrita confusa: verbos coloquiais ("soak up"), "its" ambíguo e lista com "such as"; negrito só no sujeito.', PREV_ESC,
 'Ações sublinhadas no início de cada linha; 62 → 47 palavras.', {'comentario':'"negrito / boa ideia, mas escrita confusa": destaque nas ações e frases curtas','comando:escrita':'frente reescrita'}, valid='reprovado: "negrito / boa ideia, mas escrita confusa"')

item(1794506376871,
 {'Text': '<div data-nebli-organizacao="true">Cytokine that each <b>helper T-cell</b> pattern uses in an <u>autocrine loop</u> to expand itself:<br><br>Th1: {{c1::IFN-γ}}<br>Th2: {{c1::IL-4}}<br>Th17: {{c1::IL-21}}</div>',
  'Extra': 'IL-17 is the Th17 effector cytokine, acting on epithelium and neutrophils, not on T cells<br>Th17 starts from TGF-β plus IL-6, and TGF-β alone gives Tregs<br><br>'},
 [], {}, True, {'tipo': 'T4', 'nid': '1792787231967'},
 dict(lacunas=[L('IFN-γ','Th1:','IL-12','IL-12 comes from dendritic cells and macrophages, not from Th1 cells; the title asks for the pattern\'s own product that reinforces it, IFN-γ (slide 50).'),
               L('IL-4','Th2:','IL-13','IL-13 is also a Th2 product but acts mainly on epithelium and B cells; the Th2 cytokine that feeds back on Th2 differentiation is IL-4.'),
               L('IL-21','Th17:','IL-17','IL-17 is the Th17 effector cytokine that acts on epithelium and neutrophils, not back on T cells; the Th17 product in an autocrine loop that amplifies Th17, listed on slide 50, is IL-21.')],
      destaques={'Text':[B('helper T-cell','Situa o organizador nos padrões de célula T auxiliar; o sublinhado diz qual relação se cobra (alça autócrina, que exclui a IL-17 efetora).')],'Extra':[]},
      clareza='O sublinhado põe à vista a regra da lâmina 50 (cada padrão é reforçado pela citocina que produz); a linha Th17 passou de IL-6 (que não é produto do Th17) para IL-21, como na lâmina, e a indução por TGF-β mais IL-6 foi para o verso.'),
 'deck72-escrita-negrito', BUSCA72, N72, [], 'O título prometia "its own cytokine" mas a linha Th17 cobrava IL-6, que não é produto do Th17; faltava o sublinhado que mostra a relação de retroalimentação.', PREV_NEG,
 'Sublinhado na relação (alça autócrina); linha Th17 corrigida pela lâmina 50 (IL-21); IL-17 efetora e TGF-β + IL-6 no verso.', {'comentario':'"sublinhado" atendido: sublinhado em "autocrine loop"'}, valid='reprovado: "sublinhado"')

item(1794506377721,
 {'Text': '<b>IL-1 and IL-6</b> reach the hypothalamus, pituitary {{c2::ACTH}} rises, and the adrenal releases {{c1::cortisol}}, which brakes inflammation',
  'Extra': 'ACTH is adrenocorticotropic hormone<br>The stronger the inflammation, the more cortisol: a closed loop<br><br>'},
 ['comentario'], {'comentario': {'motivo': 'Verso de três linhas (definição de CRH, alça, estrogênio lateral) virou duas: a expansão da sigla cobrada e a alça fechada; total do card 58 → 34 palavras.'}},
 True, {'tipo': 'T2', 'nid': '1792713404156'},
 dict(lacunas=[L('ACTH','pituitary','CRH','CRH is the hypothalamic releasing hormone; the pituitary hormone that drives the adrenal cortex is ACTH.'),
               L('cortisol','the adrenal releases','adrenaline','Adrenaline comes from the adrenal medulla under sympathetic drive, not from ACTH; the ACTH-driven adrenal hormone that suppresses immune cells is cortisol.')],
      destaques={'Text':[B('IL-1 and IL-6','O olho cai no gatilho da alça (as citocinas da inflamação); o resto é a sequência hipotálamo → hipófise → adrenal.')],'Extra':[]},
      clareza='Sequência em ordem natural (citocinas → hipotálamo → hipófise → adrenal → freio), sem parênteses de siglas na frente; lacunas no hormônio hipofisário e no adrenal; verso expande a sigla cobrada e dá a consequência.'),
 'deck72-tamanho', BUSCA72, N72, [], 'Card autoral grande: frente com parênteses (CRH, ACTH), "neuroendocrine loop" como rótulo e verso com três linhas, uma lateral (estrogênios).', PREV_TAM,
 '58 → 34 palavras; uma cadeia na frente e duas linhas no verso.', {'comentario':'"cards autorais tão vindo mt grandes": encurtado e lição levada ao revisor (modelos-G3.md)','comando:comentario':'verso trocado'}, valid='reprovado: "cards autorais tão vindo mt grandes"')

# ---- 67 mucosas ----
B67 = 'deck 67 vivo (44 autorais) lido nota a nota: negrito em palavra de contexto, hífen no verso, frente descritiva'
N67 = [1794313585558,1794313586606,1794313587889,1794323273167,1794323273817,1794313587635,1791625433083,1791629595197,1794313585057,1794313586058]
item(1794313585558,
 {'Text': '{{c3::Gut dendritic}} cells make {{c2::TGF-β}} <u>rather than IL-12 or IL-4</u> because the <b>epithelium</b> and the cells themselves supply {{c1::retinoic acid}}',
  'Extra': 'The epithelium conditions these cells with retinoic acid and TGF-β<br>They pass both to naive T cells, making <b>FOXP3 Tregs</b> that home to the gut and tolerate food and commensals<br><br>'},
 ['comentario'], {'comentario': {'motivo': 'Verso passou a contar o processo pedido: de onde vem o sinal (epitélio), o que a dendrítica faz com ele (passa TGF-β e ácido retinoico) e por quê (Treg FOXP3 que volta ao intestino → tolerância).'}},
 True, {'tipo': 'T1', 'nid': '1791625434983'},
 dict(lacunas=[L('Gut dendritic','rather than IL-12 or IL-4','Intestinal macrophages','Lamina propria macrophages make IL-10 but do not prime naive T cells; the cells whose choice of TGF-β over IL-12 or IL-4 shapes T-cell priming are gut dendritic cells.'),
               L('TGF-β','rather than IL-12 or IL-4','IL-10','IL-10 is also regulatory, but the cytokine that with retinoic acid converts naive T cells into FOXP3 Tregs, and that the lesson contrasts with IL-12 and IL-4, is TGF-β.'),
               L('retinoic acid','epithelium and the cells themselves supply','TSLP','TSLP is an epithelial cytokine but dendritic cells do not make it; the vitamin A metabolite supplied by both epithelium and the dendritic cells is retinoic acid.')],
      destaques={'Text':[B('epithelium','Leva o olho à origem do sinal condicionante, a pista que puxa o ácido retinoico.')],'Extra':[B('FOXP3 Tregs','Marca o desfecho do processo (Treg induzida), o porquê do card no verso.')]},
      clareza='O negrito saiu de "cells" (palavra vazia) para a fonte do sinal; o sublinhado mostra o contraste que define a dendrítica tolerogênica; o verso responde como e por quê em duas linhas.'),
 'mucosas-verso-processo', B67, N67, [], 'Negrito ficou na palavra vazia "cells" (resto da lacuna c3) e o verso dizia só a consequência, sem o como (condicionamento pelo epitélio) nem o porquê (Treg que volta ao intestino).', PREV_NEG,
 'Negrito na origem do sinal, sublinhado no contraste e verso com o processo inteiro em duas linhas.', {'comentario':'"explica no comentário o processo, o porquê e como; arruma o negrito": verso e destaque refeitos','comando:comentario':'verso trocado'}, valid='reprovado: "explica no comentário o processo... arruma o negrito"')

item(1794313586606,
 {'Text': '<b>Secretory IgA</b> protects mucosae by {{c1::neutralization}}, blocking adhesion and toxins <u>without complement or inflammation</u>',
  'Extra': 'Its Fc binds neither complement nor phagocyte Fc receptors, so microbes are held off without inflaming the mucosa<br>That is why Neisseria makes an IgA protease to colonize<br><br>' + IMG('coment2011-iga-neutraliza.png', 420)},
 ['multiplos'], {'multiplos': {'motivo': 'Vários: frente sem dois-pontos, verso com o mecanismo (Fc sem complemento nem receptor de fagócito) e figura do Abbas 8-11 com a IgA secretada presa ao micro-organismo no lúmen.', 'inspecao': 'Recorte do Abbas básico fig. 8-11 aberto: IgA secretada ligada a um vírus no lúmen e clivagem do receptor, rótulos legíveis a 390 px (472 px de largura, max 420).'}},
 True, {'tipo': 'T1', 'nid': '1791625434983'},
 dict(lacunas=[L('neutralization','blocking adhesion and toxins','opsonization','Opsonization needs phagocyte Fc receptors and recruits inflammation; blocking attachment and toxins without effector cells is neutralization.')],
      destaques={'Text':[B('Secretory IgA','Universo do card; o sublinhado leva ao traço que separa a IgA dos outros anticorpos.')],'Extra':[]},
      clareza='Frente numa frase sem dois-pontos; o sublinhado no traço discriminante (sem complemento nem inflamação) preservado da versão elogiada no conteúdo; o verso explica por que (Fc) e dá a consequência (protease de IgA); figura mostra a neutralização no lúmen.'),
 'mucosas-verso-processo', B67, N67, [], 'O comando R (vários) ficou ativo porque só o negrito tinha mudado; o verso repetia a frente ("protected without being inflamed") e faltava figura num conceito visual.', PREV_IMG,
 'Mecanismo do Fc no verso, frase sem dois-pontos e figura real da neutralização.', {'comando:multiplos':'frente, verso e figura alterados; figura aberta'}, midia=['coment2011-iga-neutraliza.png'])

item(1794323273817,
 {'Text': 'Eating a protein makes <b>gut</b> dendritic cells induce Tregs specific to it, so the <u>whole body</u> later responds weakly to that protein: {{c1::oral tolerance}}',
  'Extra': 'Those Tregs circulate and suppress that antigen anywhere, not only in the gut<br>High doses also tolerize by anergy or deletion<br><br>'},
 ['multiplos'], {'multiplos': {'motivo': 'Frente descritiva em duas frases virou uma cadeia simples (comer → Treg específica → resposta sistêmica fraca → nome); verso explica por que a tolerância é do corpo todo.'}},
 True, {'tipo': 'T1', 'nid': '1792695019413'},
 dict(lacunas=[L('oral tolerance','Eating a protein','mucosal tolerance','Mucosal tolerance also includes nasal and airway exposure; the systemic unresponsiveness induced by feeding an antigen is specifically oral tolerance.')],
      destaques={'Text':[B('gut','Situa onde a indução acontece; o sublinhado mostra o alcance sistêmico que define o fenômeno.')],'Extra':[]},
      clareza='Causa (comer uma proteína) → mecanismo (dendrítica do intestino induz Treg específica) → consequência sistêmica sublinhada → nome; sem jargão "antigen-specific reduction of systemic responses".'),
 'mucosas-verso-processo', B67, N67, [], 'A frente juntava duas frases técnicas e descrevia o fenômeno em vez de contar o processo, o que Davi pediu em 17/11 ("explique de forma simples, mas mais profunda").', PREV_ESC,
 'Uma cadeia de 25 palavras com o porquê; verso com o alcance sistêmico.', {'comando:multiplos':'frente e verso reescritos'})

item(1794313587889,
 {'Extra': 'Avascular cornea and local inhibitory signals limit inflammatory damage to the <b>visual axis</b><br><br>' + IMG('khref-d85023fa9512d937889f-back.jpg')},
 ['imagem'], {'imagem': {'motivo': 'Fragmento de desenho com números (1, 11, 12, 13) e legenda no verso trocado pela figura Kenhub com a câmara anterior em verde e rotulada.', 'inspecao': 'Figura Kenhub aberta (1360 px): câmara anterior do bulbo destacada em verde entre córnea e íris/lente, rótulo grande legível a 390 px, marca Kenhub preservada.'}},
 False, None, {}, 'imagem-alvo', B67, N67, [], 'A figura era um recorte numerado sem rótulo e dependia de legenda no verso ("Figure: 1 cornea…"), que distrai e não mostra a câmara.', PREV_IMG,
 'Câmara anterior destacada e nomeada; linha de legenda removida.', {'comando:imagem':'figura aberta e conferida'}, midia=[])

item(1794323273167,
 {'Extra': 'This route samples antigen without an M cell<br>The dendrite itself makes tight-junction proteins (occludin, claudins), so the barrier stays sealed<br><br>' + IMG('coment2011-dc-dendrito-epitelio.png', 700)},
 ['imagem'], {'imagem': {'motivo': 'Figura de revisão sem o dendrito atravessando o epitélio trocada por recorte do Abbas 1-14 em que a dendrítica estende o prolongamento entre enterócitos até o lúmen.', 'inspecao': 'Recorte aberto (716×424): dendrítica na lâmina própria com prolongamento entre células do epitélio mucoso até o lúmen, rótulo "Epitélio mucoso" legível a 390 px.'}, 'comentario_extra': {}},
 False, None, {}, 'imagem-alvo', B67, N67, [], 'A figura anterior mostrava dendríticas sob o epitélio e apoptose, sem o prolongamento transepitelial que o card cobra; o verso tinha uma ressalva vaga.', PREV_IMG,
 'Figura mostra o dendrito entre células; verso troca a ressalva pelo como (proteínas de junção no próprio dendrito).', {'comando:imagem':'recorte aberto e conferido'}, midia=['coment2011-dc-dendrito-epitelio.png'])

# ---- avulsos ----
item(1791625426108,
 {'Extra': 'In the classic lepromatous pattern, <b>poor effective Th1–macrophage control</b> permits a high bacillary burden despite abundant antibodies.<br>Th2 cytokines (IL-4, IL-10, IL-13) inhibit macrophage killing, while tuberculoid patients keep a Th1 response and few bacilli.<br><br>' + IMG('coment2011-th1-th2-hanseniase.png')},
 ['imagem'], {'imagem': {'motivo': 'Micrografia borrada sem rótulo trocada pela figura 6-6 do Abbas básico: Th1 × Th2, citocinas que ativam ou inibem o macrófago e a tabela com hanseníase tuberculoide × lepromatosa.', 'inspecao': 'Figura aberta (921×830): esquema Th1/Th2 com IFN-γ × IL-4/IL-10/IL-13 e tabela "Mycobacterium leprae: TH1 → tuberculoide; TH1 defeituosa → lepromatosa (contagem bacteriana elevada)"; texto legível a 390 px.'}},
 False, None, {}, 'imagem-alvo', 'nota AnKing do deck 22 e irmãos AnKing de hanseníase (1503262092441, 1503263010001) com Sketchy; Abbas básico procurado por "hanseníase" (fig. 6-6)', [1503262965875,1503262092441,1503263010001], [], 'A cópia AnKing tinha perdido o Sketchy e recebido uma micrografia de bacilos que não mostra a relação cobrada (Th2 humoral × Th1 celular).', PREV_IMG,
 'Figura mostra exatamente a relação do cloze (padrão Th2 → hanseníase lepromatosa); verso ganhou a linha do contraste tuberculoide.', {'comando:imagem':'figura de livro aberta e conferida'}, midia=['coment2011-th1-th2-hanseniase.png'])

item(1791625429033,
 {'Extra': VIVO[1791625429033]['Extra'].rstrip() .removesuffix('<br><br>') + '<br><br>' + IMG('coment2011-il2-autocrina.png', 700)},
 ['imagem'], {'imagem': {'motivo': 'Card sem figura recebeu a fig. 5-11 do Abbas básico: célula T ativada secreta IL-2, expressa a cadeia α (CD25) e prolifera pelo receptor de alta afinidade.', 'inspecao': 'Figura aberta (820×841): etapas ativação → secreção de IL-2 → IL-2Rα de alta afinidade → proliferação, rótulos legíveis a 390 px.'}},
 False, None, {}, 'imagem-alvo', 'deck 45 vivo por "IL-2" e o par IL-2 × IL-12 do comentário de 26/10', [1791625429033,1791625422657], [], 'Card de mecanismo autócrino sem figura; o pedido de imagem seguia aberto desde a rodada de 19/11.', PREV_IMG,
 'Figura do ciclo autócrino da IL-2 no verso.', {'comando:imagem':'figura de livro aberta e conferida'}, midia=['coment2011-il2-autocrina.png'])

item(1792695026035,
 {'Text': '<b>Viral DNA</b> replication can start in two ways:<br><br>From <u>RNA primers</u>, as in host DNA: {{c1::replication fork}}<br>From a <u>protein or DNA hairpin</u> primer: {{c2::strand displacement}}',
  'Extra': 'Adenovirus uses a terminal protein and parvovirus a hairpin at the genome end<br><br><img src="mb58-mecanismos.png" style="width:100%;max-width:1300px;height:auto;display:block;margin:18px auto">'},
 ['escrita'], {'escrita': {'motivo': 'Frase com duas lacunas negritadas e "while" virou contraste em pé: critério de iniciação sublinhado em cada linha e o nome na lacuna; negrito saiu de dentro das lacunas.'}},
 True, {'tipo': 'T3', 'nid': '1792697136054'},
 dict(lacunas=[L('replication fork','as in host DNA:','rolling circle','Rolling circle extends a nicked 3\' end of a circular genome without RNA primers; RNA-primed copying like the host is the replication fork.'),
               L('strand displacement','From a protein or DNA hairpin primer:','rolling circle','Rolling circle starts from a nick in a circular template; a protein or hairpin primer on a linear genome that displaces the other strand defines strand displacement.')],
      destaques={'Text':[B('Viral DNA','Universo do contraste; o olho vai depois aos dois critérios sublinhados que decidem cada linha.')],'Extra':[]},
      clareza='Contraste em pé com o mesmo critério (o que inicia a síntese) em cada linha; lacunas nos nomes dos mecanismos; verso dá os exemplos de cada iniciador sem repetir a frente.'),
 'escrita-contraste', 'deck 58 vivo por "replication fork|strand displacement|hairpin"', [1792695026035], [], 'O card juntava os dois mecanismos numa frase com "while" e negrito dentro das lacunas, sem critério visível separado.', PREV_ESC,
 'Contraste em pé (Modelo forame 1792697136054), negrito fora da lacuna e verso de uma linha.', {'comando:escrita':'frente reescrita'})

item(1792787231967,
 {'Text': '<b>Regulatory RNAs</b> act by:<br><br>Folding into a <b>ligand</b>-sensitive shape: {{c1::riboswitch}}<br><b>Perfectly</b> base-pairing with a target RNA: {{c1::siRNA}}<br>Recruiting silencing proteins onto its <b>own chromosome</b>: {{c1::Xist}}'},
 [], {}, True, {'tipo': 'T4', 'nid': '1792787231967'},
 dict(lacunas=[L('riboswitch','sensitive shape:','aptamer','An aptamer is only the ligand-binding domain; the whole RNA element whose fold change regulates expression is the riboswitch.'),
               L('siRNA','Perfectly base-pairing with a target RNA:','miRNA','miRNA pairs imperfectly and mainly represses translation; perfect pairing that guides Argonaute to cut the target is siRNA.'),
               L('Xist','Recruiting silencing proteins onto its','HOTAIR','HOTAIR acts in trans on HOX loci of another chromosome; coating and silencing the chromosome that makes it, in cis, is Xist.')],
      destaques={'Text':[B('Regulatory RNAs','Título do eixo, preservado como Davi aprovou.'),B('ligand','Palavra que separa o riboswitch: muda de forma ao ligar uma molécula.'),B('Perfectly','Palavra que separa siRNA de miRNA (pareamento perfeito → corte), fechando a unicidade da linha.'),B('own chromosome','Palavra que separa o Xist: age em cis no cromossomo que o produz.')],'Extra':[]},
      clareza='Estrutura do Modelo elogiado intacta (título, espaço, critério: nome); só entrou um negrito por linha no fragmento que discrimina, e "Perfectly" fecha a ambiguidade siRNA × miRNA apontada na rodada anterior.'),
 'negrito-modelo', 'organizadores T4 de RNA do deck 54 e o mesmo Modelo no MODELOS-AUTORAL', [1792787231967], [], 'O Modelo tinha negrito só no título (C1: "não deixar só no título"); a linha do siRNA admitia miRNA.', PREV_NEG,
 'Um negrito por linha no fragmento discriminante, estrutura preservada.', {'comentario':'"NEGRITO": negrito distribuído'}, valid='aprovado (estrutura: "EXEMPLO DE BOM ORGANIZADOR"); reprovado: "NEGRITO"')

item(1794313583505,
 {'Extra': 'Crypts enlarge antigen-contact area<br>The pharyngeal tonsil is mainly covered by respiratory epithelium, so squamous epithelium is not a rule for every tonsil<br><br>' + IMG('coment2011-tonsila-cripta.png', 750)},
 ['imagem'], {'imagem': {'motivo': 'Micrografia sem cripta visível trocada pelo painel b da fig. 14-12 do Junqueira: cripta (C) revestida por epitélio (E) com nódulos linfoides e centros germinativos ao redor.', 'inspecao': 'Recorte aberto (736×530): cripta C, epitélio E, nódulos LN e GC, cápsula CT rotulados; legível a 390 px.'}},
 False, None, {}, 'imagem-alvo', 'acervo por "palatine tonsil" com figura (AnKing, Kenhub, Junqueira 14-12)', [1794313583505,1701979460587], [], 'A figura mostrava só epitélio sobre tecido linfoide, sem a cripta que o card cobra.', PREV_IMG,
 'Cripta e folículos rotulados na figura.', {'comando:imagem':'recorte aberto e conferido'}, midia=['coment2011-tonsila-cripta.png'])

item(1794499369934,
 {'Text': 'A {{c1::biased}} agonist stabilizes a receptor shape that <b>favors one pathway</b>, such as G-protein signaling over {{c2::β-arrestin}}'},
 [], {}, True, {'tipo': 'T1', 'nid': '1791762420550'},
 dict(lacunas=[L('biased','favors one pathway','partial','A partial agonist lowers the maximal response in every pathway; preferring one downstream pathway of the same receptor defines a biased agonist.'),
               L('β-arrestin','G-protein signaling over','Gq','Gq is itself a G-protein pathway; the non-G-protein branch recruited by activated GPCRs is β-arrestin.')],
      destaques={'Text':[B('favors one pathway','É o que define o agonista enviesado e o que leva às duas lacunas; o olho cai no critério, não no exemplo.')],'Extra':[B('biased agonist','Retoma no verso o termo cobrado para a definição precisa contra a eficácia parcial.')]},
      clareza='O negrito saiu de "G-protein" (exemplo) para o critério que define o enviesamento; frente em uma frase com mecanismo e exemplo; verso inalterado diferencia viés de eficácia parcial.'),
 'negrito', 'deck UC19 01 vivo por "agonist" (organizadores de agonismo)', [1794499369934,1791762419322], [], 'Negrito estava no exemplo (G-protein) e não no critério que leva à resposta.', PREV_NEG,
 'Negrito no critério definidor.', {'comentario':'"NEGRITO": destaque movido para o critério'}, valid='reprovado: "NEGRITO"')

json.dump(itens, open(P/'propostas-G3.json', 'w'), ensure_ascii=False, indent=1)

# ---- similares ----
sim = []
def s(nid, campos, motivo, criterio):
    sim.append(dict(nid=nid, campos=campos, motivo=motivo, criterio=criterio))
s(1791625429533, {'Extra': VIVO[1791625429533]['Extra'].replace('- Too much', 'Too much', 1) + '<br><br>'}, 'Verso começava com hífen (regra C3, gate verso_com_hifen).', 'verso_com_hifen nos autorais associados ao deck 72')
s(1791625434983, {'Extra': VIVO[1791625434983]['Extra'].replace('- Without', 'Without', 1) + '<br><br>'}, 'Verso do Modelo 1791625434983 começava com hífen; o MODELOS-AUTORAL cita o verso sem hífen.', 'verso_com_hifen nos autorais associados ao deck 72')
s(1794313587635, {'Text': VIVO[1794313587635]['Text'].replace('<b>Thelper</b> <b>subset</b> the gut MALT', 'Helper T-cell subset the gut mucosa')}, 'Título com palavra quebrada ("Thelper") e negrito em fragmentos de contexto; o negrito fica só nos critérios das linhas (intracellular × helminths).', 'negrito em palavra de contexto no deck 67 (mesma fala de 1794313585558)')
json.dump(sim, open(P/'similares-G3.json', 'w'), ensure_ascii=False, indent=1)
print(len(itens), 'propostas;', len(sim), 'similares')
