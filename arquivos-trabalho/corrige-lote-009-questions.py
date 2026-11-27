"""Remove perguntas/vazamentos remanescentes após auditoria integral do lote 009."""
import json
from pathlib import Path
from nebli.kenhub.lote_referencia import written_fallback_gate
P=Path.home()/"NEBLI-privado/kenhub/referencia-externa/lote-009/catalogo-50.json"
Q={
("cell-nucleus","sister-chromatid"):"Corresponde a uma das duas cópias idênticas de DNA unidas pelo centrômero após a replicação.",
("protein-synthesis","transcription"):"Sintetiza uma molécula de RNA usando uma sequência de DNA como molde.",
("skeletal-muscle-fiber-types","muscle-fiber-metabolism"):"Regenera ATP por vias fosfagênica, glicolítica ou oxidativa conforme intensidade e duração da atividade.",
("skeletal-muscle-force-production","motor-unit"):"Reúne um neurônio motor e todas as fibras musculares por ele inervadas.",
("functional-divisions-of-the-nervous-system","classifications-of-the-nervous-system"):"Organizam o sistema nervoso por estruturas anatômicas ou por direção e função do fluxo de informação.",
("introduction-to-neuron-electrophysiology","phospholipid-bilayer"):"Forma a barreira seletiva da membrana celular e restringe a passagem livre de íons.",
("introduction-to-neuron-electrophysiology","cations"):"Possuem carga positiva e participam da geração de potenciais elétricos através da membrana neuronal.",
("introduction-to-neuron-electrophysiology","ion-channels"):"Permitem fluxo seletivo de íons através da membrana e alteram seu potencial elétrico.",
("introduction-to-neuron-electrophysiology","gated-ion-channels"):"Abrem ou fecham em resposta a estímulos específicos e modulam o potencial de membrana.",
("introduction-to-neuron-electrophysiology","sodium-potassium-pump"):"Transporta sódio para fora e potássio para dentro contra seus gradientes, consumindo ATP.",
("introduction-to-neuron-electrophysiology","membrane-transport"):"Controla o movimento de íons e outras substâncias através da membrana neuronal.",
("action-potential","action-potential-phases-repolarization"):"Restaura a negatividade da membrana principalmente pela saída de K⁺ após o pico do potencial de ação.",
("action-potential","action-potential-phases-hyperpolarization"):"Torna temporariamente o potencial mais negativo que o repouso devido à persistência da condutância ao K⁺.",
("action-potential","sodium-potassium-pump"):"Mantém os gradientes de Na⁺ e K⁺ que sustentam o potencial de repouso.",
("action-potential","continuous-conduction"):"Propaga o potencial de ação por cada segmento adjacente da membrana em axônios não mielinizados.",
("neurotransmitters","definition-of-neurotransmitters"):"Define mensageiros químicos liberados por neurônios para sinalizar a células-alvo.",
("neurotransmitters","neurotransmitters-and-synaptic-transmission"):"Transmite informação quando mensageiros químicos liberados pelo terminal pré-sináptico ativam receptores pós-sinápticos.",
("neurotransmitters","synaptic-vesicles"):"Armazenam neurotransmissores no terminal pré-sináptico antes da exocitose.",
("neuronal-synapses","voltage-gated-sodium-ion-channels"):"Abrem durante a despolarização e permitem influxo de Na⁺ que sustenta o potencial de ação.",
("neuronal-synapses","voltage-gated-calcium-ion-channels"):"Abrem no terminal pré-sináptico despolarizado e desencadeiam exocitose de neurotransmissores.",
("neuronal-synapses","neurotransmitters-and-synaptic-transmission"):"Transmite sinais químicos pela liberação de mensageiros na fenda sináptica e ativação de receptores.",
("neuronal-synapses","postsynaptic-potentials"):"Resultam da alteração da condutância iônica na membrana pós-sináptica após ativação de receptores.",
("mechanoreceptive-somatic-senses","mechanoreceptors"):"Detectam deformação mecânica de seus tecidos receptores.",
("somatosensory-pathways","somatosensory-pathways-classification"):"Organiza as vias ascendentes conforme modalidade transmitida, local de cruzamento e destino encefálico.",
("pain-and-thermal-sensations","pain-sensation"):"Resulta da ativação de nociceptores por estímulos potencialmente lesivos.",
("pain-and-thermal-sensations","thermal-sensation"):"Resulta da ativação de termorreceptores por mudanças na temperatura tecidual.",
("pain-and-thermal-sensations","pain-pathways"):"Conduzem informação nociceptiva da periferia à medula, ao tálamo e ao córtex.",
("pain-and-thermal-sensations","pain-modulation"):"Reduz a transmissão nociceptiva por circuitos descendentes que atuam no corno dorsal.",
("pain-and-thermal-sensations","thermal-pathways"):"Conduzem sinais de temperatura pelos tratos anterolaterais até centros talâmicos e corticais.",
("taste","type-i-gustatory-epithelial-cell"):"Fornece suporte no botão gustativo e participa da resposta a estímulos salgados.",
("taste","type-v-gustatory-epithelial-cell"):"Ocupa a periferia do botão gustativo em continuidade com o epitélio circundante.",
("taste","taste-transduction"):"Converte a interação de substâncias dissolvidas com receptores gustativos em sinal elétrico.",
("vestibular-sensations","angular-acceleration"):"É detectada pelas cristas ampulares dos canais semicirculares durante rotações da cabeça.",
("vestibular-sensations","ampullary-crest"):"Detecta aceleração angular da cabeça dentro da ampola de cada ducto semicircular.",
("reflex-arcs","reflex-arcs"):"Conectam receptor, via aferente, centro integrador, via eferente e efetor em uma resposta automática.",
("reflex-arcs","stretch-reflex"):"Contrai o músculo após seu alongamento e ajuda a preservar comprimento e postura.",
("reflex-arcs","reciprocal-inhibition"):"Inibe o músculo antagonista enquanto o agonista é ativado.",
("reflex-arcs","flexion-reflex"):"Retira um membro de um estímulo doloroso por ativação polissináptica dos flexores.",
("reflex-arcs","crossed-extension-reflex"):"Estende o membro contralateral para sustentar o corpo enquanto o lado estimulado flexiona.",
("reflex-arcs","golgi-tendon-reflex"):"Reduz a contração quando a tensão tendínea excessiva ativa o órgão tendinoso de Golgi.",
("cortical-and-brainstem-control-of-motor-function","broca-s-area"):"Coordena programas motores necessários à produção da fala.",
("cortical-and-brainstem-control-of-motor-function","movement-planning-and-initiation"):"Seleciona e prepara ações motoras antes de enviar comandos de execução.",
("cortical-and-brainstem-control-of-motor-function","movement-execution"):"Ativa vias descendentes que recrutam os músculos necessários ao movimento planejado.",
("cortical-and-brainstem-control-of-motor-function","extrapyramidal-tracts"):"Originam-se principalmente no tronco encefálico e regulam postura, tônus e movimentos automáticos.",
("autonomic-nervous-system-ans","dual-innervation"):"Permite que divisões simpática e parassimpática exerçam controle complementar ou oposto sobre o mesmo órgão.",
("functional-anatomy-of-the-cerebrum","broca-s-area"):"Programa os movimentos envolvidos na produção da linguagem falada.",
("learning-and-memory","memory-types"):"Classificam memórias segundo duração, conteúdo e dependência de recuperação consciente.",
("learning-and-memory","memory-impairments"):"Resultam de falhas na aquisição, consolidação, armazenamento ou recuperação de informações.",
("cell-cycle","interphase"):"Abrange crescimento, atividade metabólica e duplicação do DNA antes da divisão celular.",
("skeletal-muscle-metabolism","oxidative-catabolism"):"Metaboliza piruvato nas mitocôndrias com oxigênio e sustenta produção prolongada de ATP.",
("skeletal-muscle-force-production","tetanus"):"Resulta da somação de abalos tão frequentes que a tensão muscular permanece elevada sem relaxamento completo.",
}
d=json.loads(P.read_text());seen=set()
for u in d['units']:
 for c in u.get('written_cards',[]):
  key=(u['slug'],c['structure'])
  if key not in Q:continue
  answer=c['text'].split('{{c1::',1)[1].split('}}',1)[0];c['text']=f"{{{{c1::{answer}}}}} — {Q[key]}";seen.add(key)
if seen!=set(Q):raise SystemExit(f"não encontrados: {set(Q)-seen}")
cards=[{'stable_id':f"{u['slug']}/{c['structure']}",**c} for u in d['units'] for c in u.get('written_cards',[])]
if p:=written_fallback_gate(cards):raise SystemExit('\n'.join(p))
if any('?' in c['text'] for c in cards):raise SystemExit('perguntas ainda presentes')
P.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'corrigidos':len(Q),'questions':0}))
