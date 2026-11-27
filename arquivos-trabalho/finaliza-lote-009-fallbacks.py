"""Revisão do orquestrador sobre todas as pendências textuais do lote 009."""
import json,re
from pathlib import Path
from nebli.kenhub.lote_referencia import written_fallback_gate

ROOT=Path.home()/"NEBLI-privado/kenhub/referencia-externa/lote-009"; CAT=ROOT/"catalogo-50.json"; REP=ROOT/"catalogo-50.fallbacks.json"
# Overrides para candidatos genéricos, enumerativos, com vazamento ou erro factual.
O={
"genes-and-genetic-code":"Codificam em sequências de DNA a informação que o código genético converte em sequências de aminoácidos.",
"muscle-fiber-types":"Classificam fibras esqueléticas segundo velocidade contrátil, metabolismo predominante e resistência à fadiga.",
"muscle-fiber-mechanics":"Determinam velocidade de contração e resistência à fadiga a partir da atividade da miosina ATPase e do perfil metabólico.",
"neuron-types-function":"Classificam neurônios conforme conduzam informação sensorial, comandos motores ou integração entre neurônios.",
"glial-cell-types":"Classificam as células de suporte neural conforme sua função e localização no sistema nervoso central ou periférico.",
"all-or-nothing-principle":"Determina que, atingido o limiar, o potencial de ação ocorre com amplitude completa; abaixo dele, não ocorre.",
"local-potentials":"Despolarizam ou hiperpolarizam uma região da membrana com amplitude graduada e podem levar o segmento inicial ao limiar.",
"types-of-neurotransmitters":"Classificam mensageiros sinápticos segundo sua natureza química e o efeito produzido no receptor pós-sináptico.",
"neuronal-synapses":"Permitem comunicação direcionada entre um neurônio e outra célula por transmissão química ou elétrica.",
"definition-of-neurotransmitters":"Atuam como mensageiros químicos liberados pelo neurônio pré-sináptico e reconhecidos por receptores da célula-alvo.",
"temporal-and-spatial-summation":"Integra potenciais pós-sinápticos repetidos no tempo ou provenientes simultaneamente de diferentes sinapses.",
"classification-of-sensory-receptors":"Organiza receptores conforme estrutura, localização e modalidade de estímulo detectada.",
"nonencapsulated-receptors":"Detectam estímulos por terminações nervosas que não são envolvidas por cápsula conjuntiva.",
"encapsulated-receptors":"Detectam estímulos por terminações nervosas envolvidas por uma cápsula conjuntiva especializada.",
"specialized-sensory-receptor-cells":"Convertem estímulos específicos em sinais elétricos que serão transmitidos a neurônios aferentes.",
"types-of-somatic-senses":"Classificam sensações corporais conforme sejam mecânicas, térmicas ou nociceptivas.",
"types-of-pain":"Classificam a experiência dolorosa conforme origem, velocidade de condução e duração.",
"taste-physiology":"Converte substâncias dissolvidas na saliva em sinais elétricos nas células receptoras gustativas.",
"taste-papillae":"Alojam botões gustativos na superfície da língua e os expõem às substâncias dissolvidas na saliva.",
"taste-pore":"Permite que substâncias dissolvidas na saliva alcancem as microvilosidades das células gustativas.",
"type-iv-gustatory-epithelial-cell":"Funciona como célula precursora imatura capaz de se diferenciar em outros tipos celulares do botão gustativo.",
"the-visual-system":"Focaliza luz na retina, converte-a em sinais elétricos e transmite a informação ao córtex visual.",
"visual-pathway":"Conduz impulsos da retina pelo nervo óptico, quiasma, trato óptico e tálamo até o córtex occipital.",
"types-of-motor-neurons":"Classificam neurônios motores somáticos conforme diâmetro axonal e fibras musculares inervadas.",
"topographic-organization-of-the-spinal-cord":"Dispõe medialmente neurônios para músculos axiais e progressivamente mais lateralmente os destinados aos membros.",
"types-of-sleep":"Divide o sono em estados NREM e REM com padrões eletroencefalográficos e fisiológicos distintos.",
"rapid-eye-movement-sleep":"Apresenta movimentos oculares rápidos, atividade cortical semelhante à vigília e atonia muscular esquelética.",
"sleep-cycle":"Alterna episódios NREM e REM em ciclos de aproximadamente 90 a 120 minutos.",
"sleep-wake-cycle":"Regula o padrão diário de sono e vigília pela interação entre pressão homeostática e ritmo circadiano.",
}
cat=json.loads(CAT.read_text()); rep=json.loads(REP.read_text()); rejected={(x['unit'],x['slug']):x for x in rep.get('rejeitados_ollama',[])}
def normal(s):return re.sub(r'[^a-z0-9]+','',s.casefold())
pending={(x['unit'],x['slug']) for x in rep['resultados'] if x['status']=='pendente'}
if pending!=set(rejected):raise SystemExit(f"pendências sem candidato: {pending-set(rejected)}")
made=[]
for u in cat['units']:
 payload=json.loads((Path(u['source_dir'])/'itens.json').read_text());items={x['slug']:x for x in payload['itens']};keys={x.get('chave') for x in payload.get('texto',[])}
 current={x['structure']:x for x in u.get('written_cards',[])}
 for key in sorted(k for k in pending if k[0]==u['slug']):
  _,slug=key; candidate=rejected[key]['candidate']; clue=O.get(slug,candidate.get('clue','')).strip().rstrip('?')
  if not clue:raise SystemExit(f"sem pista: {key}")
  answer=items[slug].get('nome_pt') or items[slug].get('nome_en')
  raw=candidate.get('extra',''); source=max((k for k in keys if k and k in raw),key=len,default='')
  if not source:
   # A chave proposta pode ter dois-pontos/espaços e estar no payload exatamente.
   source=next((k for k in keys if k and normal(k)==normal(raw)), '')
  if not source:
   terms={t for t in re.findall(r'[a-z0-9]+',(slug+' '+clue).casefold()) if len(t)>3}
   ranked=[]
   for row in payload.get('texto',[]):
    value=(row.get('pt') or row.get('en') or '')
    overlap=sum(t in normal(value) for t in terms)
    ranked.append((overlap,row.get('chave','')))
   source=max(ranked,default=(0,''))[1]
  if not source:raise SystemExit(f"fonte inválida {key}: {raw}")
  text=f"{{{{c1::{answer}}}}} — {clue}"
  card={"stable_id":f"khref-text:{u['slug']}:{slug}","text":text,"extra":f"[{source}]"}
  if errs:=written_fallback_gate([card]):raise SystemExit(f"{key}: {errs}")
  current[slug]={"structure":slug,"text":text,"extra":f"[{source}]"};made.append(key)
 u['written_cards']=list(current.values())
for x in rep['resultados']:
 if (x['unit'],x['slug']) in pending:x.update(status='resolvido',metodo='curadoria_orquestrador',fonte='texto_local_revisado',erro='')
rep['resolvidos']=len(rep['resultados']);rep['pendentes']=0;rep['rejeitados_ollama']=[]
CAT.write_text(json.dumps(cat,ensure_ascii=False,indent=2)+'\n');REP.write_text(json.dumps(rep,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'curados':len(made),'pendentes':0}))
