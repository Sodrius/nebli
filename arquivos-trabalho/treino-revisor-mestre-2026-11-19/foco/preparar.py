import json
import random
from pathlib import Path

d = Path(__file__).parent
rng = random.Random(191914)
def export(name, rows):
    rng.shuffle(rows)
    entradas, gabarito = [], {}
    for j, (data, label, group) in enumerate(rows, 1):
        key = f"{name[:1].upper()}{j:02}"
        entradas.append({"id": key, **data})
        gabarito[key] = {"rotulo": label, "grupo": group}
    for kind, data in [('entrada', entradas), ('gabarito', gabarito)]:
        (d / f'{name}-{kind}.json').write_text(json.dumps(data, ensure_ascii=False, indent=2))

# Controles construídos em pares com o mesmo conteúdo. Defeito único por versão.
pairs = [
('negrito', 'In <b>atopic dermatitis itchy skin triggers scratching</b>, which worsens {{c1::skin barrier injury}}.',
 'In atopic dermatitis, <b>scratching</b> worsens {{c1::skin barrier injury}}.'),
('negrito','<b>Hyperosmotic solution</b>: water leaves the cell.<br><b>Hypo-osmotic solution</b>: water enters the cell.',
 'Outside effective osmolarity is <b>higher</b>: water leaves the cell.<br>Outside effective osmolarity is <b>lower</b>: water enters the cell.'),
('negrito','In a <b>competitive inhibition assay, Km rises because inhibitor and substrate compete for the same active site</b>.',
 'In a competitive inhibition assay, <b>Km rises</b> because inhibitor and substrate compete for the same active site.'),
('negrito','<b>Diffusion</b><br>Down a concentration gradient: {{c1::passive transport}}<br>Against the gradient using ATP directly: {{c1::primary active transport}}.',
 'Membrane transport<br><b>Down</b> a concentration gradient: {{c1::passive transport}}<br><b>Against</b> the gradient using ATP directly: {{c1::primary active transport}}.'),
('lacuna','The parietal cell secretes hydrochloric acid through the proton pump called the gastric {{c1::proton pump}}.',
 'The parietal cell exchanges luminal K⁺ for H⁺ through the apical {{c1::H⁺/K⁺ ATPase}}.'),
('lacuna','A rise in extracellular K⁺ can make the resting membrane potential {{c1::less negative because the concentration gradient for outward K⁺ movement falls}}.',
 'A rise in extracellular K⁺ weakens the gradient for K⁺ efflux, making the resting membrane potential {{c1::less negative}}.'),
('lacuna','At very low substrate concentration, reaction rate changes because {{c1::the enzyme}} binds more substrate as concentration rises.',
 'At substrate concentrations far below Km, velocity rises approximately {{c1::linearly}} with substrate concentration.'),
('lacuna','A duct that carries bile into the duodenum is the {{c1::common bile duct}}.',
 'Union of the common hepatic duct and cystic duct forms the {{c1::common bile duct}}.'),
]
rows=[]
for i,(dim,bad,good) in enumerate(pairs):
    rows.extend([({"dimensao":dim,"frente":bad},"defeito",i),({"dimensao":dim,"frente":good},"bom",i)])
export('cards',rows)

# Each packet has an explicit scope and tests recovery of one named relation.
data=[
('card','L9: Difusão simples não apresenta saturação de transporte.','ausência de saturação','Simple diffusion has no carrier that can become saturated, so the rate {{c1::does not plateau}} as the gradient rises.',
 'Simple diffusion moves solute {{c1::down}} its concentration gradient. [Extra: this process does not saturate.]'),
('card','L13: Se as concentrações de glicose se igualassem, não haveria mais fluxo resultante.','sem fluxo resultante com concentrações iguais','When glucose concentrations on both sides are equal, the net flux is {{c1::zero}}.',
 'At equilibrium the concentrations on both sides are {{c1::equal}}. [Extra: net flux is zero.]'),
('card','L9: Malignas epiteliais são carcinomas; a organização tecidual informa o subtipo, por exemplo o carcinoma epidermoide.','diferenciação escamosa → carcinoma epidermoide','An epithelial malignancy with squamous differentiation is a {{c1::squamous cell carcinoma}}.',
 'An epithelial malignancy is a {{c1::carcinoma}}.'),
('deck','L8: benignas epiteliais conforme arranjo: adenomas, papilomas e cistadenomas.','arquitetura cística glandular → cistadenoma',
 'Glandular benign epithelium: {{c1::adenoma}}.|Papillary benign epithelium: {{c1::papilloma}}.|Benign cystic glandular epithelium: {{c1::cystadenoma}}.',
 'Glandular benign epithelium: {{c1::adenoma}}.|Papillary benign epithelium: {{c1::papilloma}}.'),
('deck','L8–9: Origem mesenquimal benigna usa sufixo oma, e a maligna usa sarcoma.','origem mesenquimal maligna → sarcoma',
 'Benign mesenchymal neoplasm: suffix {{c1::-oma}}.|Malignant mesenchymal neoplasm: {{c1::sarcoma}}.',
 'Benign mesenchymal neoplasm: suffix {{c1::-oma}}.|Tumor classification uses the {{c1::tissue of origin}}. [Extra: malignant mesenchymal tumors are sarcomas.]'),
('deck','L9 e L13: Não há saturação na difusão simples. Se as concentrações de glicose se igualassem, não haveria fluxo resultante.','sem fluxo líquido com concentrações iguais',
 'Simple diffusion has no transport {{c1::saturation}}.|At equal concentrations across a membrane, the net glucose flux is {{c1::zero}}.',
 'Simple diffusion has no transport {{c1::saturation}}.|Glucose metabolism can reduce intracellular {{c1::glucose}}.'),
]
rows=[]
for i,(escopo,fonte,alvo,good,bad) in enumerate(data):
    for text,label in [(good,'bom'),(bad,'defeito')]:
        rows.append(({"escopo":escopo,"fonte":fonte,"alvo":alvo,"frentes":text.split('|')},label,i))
export('cobertura',rows)
