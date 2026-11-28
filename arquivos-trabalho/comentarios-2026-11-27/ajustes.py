"""Corte de tamanho (≤ 45 palavras frente + verso nos autorais) depois do lint; roda depois de textos.py."""
import json, re
from pathlib import Path
A = Path(__file__).resolve().parent
T = json.loads((A / "texto.json").read_text()); N = {n["chave"]: n for n in json.loads((A / "novas.json").read_text())}
IMG = '<img src="{}" style="width:100%;max-width:850px;height:auto">'
def ex(nid, txt): T[str(nid)]["fields"]["Extra"] = txt
def tx(nid, txt): T[str(nid)]["fields"]["Text"] = txt
ex(1792348880739, 'It is the main output of the hippocampus, part of the Papez circuit for memory<br><br>' + IMG.format("kh-fornix.jpg"))
ex(1792439182903, 'Smell skips it because olfactory fibers reach the cortex directly<br><br>' + IMG.format("kh-thalamus.jpg"))
tx(1794420135379, '<div data-nebli-organizacao="true"><b>Cell cycle checkpoints</b>: what each checks and who holds the cell<br><br>'
   '{{c2::<b>G1/S</b>}}, <u>damaged DNA</u>: {{c1::<b>p53</b>}}<br>'
   '{{c2::<b>G2/M</b>}}, <u>unreplicated DNA</u>: inactive {{c1::<b>Cdc25</b>}}<br>'
   '{{c2::<b>Spindle</b>}}, <u>unattached chromosome</u>: inactive {{c1::<b>APC</b>}}</div>')
ex(1794420135379, 'p53 acts through p21; without Cdc25 or APC (anaphase-promoting complex), M-Cdk stays off or the sisters stay joined<br><br>'
   + IMG.format("coment2511-checkpoints.png"))
ex(1794506375794, 'CTLA-4 binds B7 more strongly than CD28 does, so priming fails')
ex(1794791913690, 'So the sympathetic postganglionic fiber is long and the parasympathetic one short<br><br>'
   + IMG.format("c2611-1794791913690-pre-curta-longa-moore141.png"))
tx(1792347669041, 'O núcleo {{c2::<b>lentiforme</b>}}, nomeado pela <u>forma de lente</u>, reúne o {{c1::<b>putâmen</b>}} e o globo {{c1::<b>pálido</b>}}')
ex(1795688932136, 'The small intestine is where most secretion and absorption happen, so it needs the mucosal control this plexus gives')
ex(1795688932384, 'Motor neurons contract the muscle above the bolus and relax it below, so the bolus moves on')
ex(1795688932882, 'They feed neurons with glutamine and help keep the epithelial tight junctions closed')
ex(1795688938011, 'So nerve and artery reach each gut segment together, through the periarterial plexuses<br><br>'
   + IMG.format("c2611-1795688938011-gg-prevertebral-moore588b.png"))
ex(1795688941252, 'They cross the celiac plexus without synapsing and synapse in the wall plexuses<br><br>'
   + IMG.format("nebli-uc08-an14-p19-jejuno-ileo.png"))
ex(1795688943633, 'It is where both systems meet for the pelvis, supplying rectum, bladder and internal anal sphincter<br><br>'
   + IMG.format("nebli-uc08-an14-p21-colo-reto.png"))
N["an14-visao-geral"]["Extra"] = 'Sympathetic fibers synapse outside the gut wall; parasympathetic ones, inside it'
N["an14-ordem-ganglios"]["Extra"] = 'Each sits at the root of its artery: celiac trunk, renal arteries, SMA and IMA'
N["an14-esofago"]["Extra"] = 'Both kinds of fibers mix in the esophageal plexus'
N["an14-estomago"]["Extra"] = 'Vagal activity drives acid secretion and antral motility'
N["an14-delgado"]["Extra"] = 'Both reach the gut along the superior mesenteric artery'
N["an14-grosso"]["Extra"] = 'The flexure is the midgut–hindgut boundary, where SMA gives way to IMA'
N["an14-reto"]["Extra"] = 'The external anal sphincter is skeletal muscle, supplied by the pudendal nerve'
N["f05-simpatico-parassimpatico"]["Extra"] = 'So the sympathetic fiber after the ganglion is long and the parasympathetic one short'
N["an01-vias"]["Text"] = ('<div data-nebli-organizacao="true"><b>Vias periféricas</b>, por direção e alvo:<br><br>'
   'Da pele e músculo ao SNC: {{c1::<b>aferente somática</b>}}<br>Das vísceras ao SNC: {{c1::<b>aferente visceral</b>}}<br>'
   'Do SNC ao músculo esquelético: {{c2::<b>eferente somática</b>}}<br>Do SNC às vísceras, 2 neurônios: {{c2::<b>eferente visceral</b>}}</div>')
N["an01-vias"]["Extra"] = 'The visceral efferent pathway is the autonomic nervous system'
N["an04-willis-colateral"]["Text"] = ('Se uma <b>carótida interna</b> se ocluir, seu território ainda recebe sangue pelo <u>polígono de Willis</u>, '
   'através das comunicantes {{c1::<b>anterior</b>}} e {{c1::<b>posterior</b>}}')
N["an04-willis-colateral"]["Extra"] = 'How well this works depends on the size of the communicating arteries, which varies a lot'
(A / "texto.json").write_text(json.dumps(T, ensure_ascii=False, indent=1))
(A / "novas.json").write_text(json.dumps(list(N.values()), ensure_ascii=False, indent=1))
T = json.loads((A / "texto.json").read_text())
ex(1794420135379, 'p53 acts through p21; APC is the anaphase-promoting complex<br><br>' + IMG.format("coment2511-checkpoints.png"))
T["1794791913690"]["fields"]["Text"] = T["1794791913690"]["fields"]["Text"].replace(" ou na parede dela", "")
(A / "texto.json").write_text(json.dumps(T, ensure_ascii=False, indent=1))
