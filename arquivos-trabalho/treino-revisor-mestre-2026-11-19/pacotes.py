import json, random
from pathlib import Path
d=Path(__file__).parent
s1='L9: difusão simples: transporte passivo, depende das propriedades do soluto e da membrana, envolve principalmente solutos lipossolúveis, movimento aleatório, sem saturação. L13: a glicose entra na via metabólica e a concentração intracelular permanece baixa; com concentrações iguais não haveria fluxo resultante.'
a=['Simple diffusion is {{c1::passive}} and depends on the physical properties of the solute and the membrane.',
   'In simple diffusion, {{c1::lipid-soluble}} molecules cross the lipid bilayer readily.',
   'Independent random movements drive simple diffusion, which has no transport {{c1::saturation}}.',
   'Intracellular glucose metabolism keeps intracellular glucose low by {{c1::consuming glucose}}.',
   'If glucose concentrations become equal across a membrane, simple diffusion has {{c1::no net flux}}.']
s2='L8: benignas não epiteliais “oma”; epiteliais conforme arranjo: adenomas, papilomas, cistadenomas. L9: malignas epiteliais são carcinomas; entre mesenquimais, sarcomas. O subtipo epitelial inclui a organização tecidual, como adenocarcinoma, carcinoma epidermoide e cistadenocarcinoma.'
b=['A benign mesenchymal tumor is named for the tissue with the suffix {{c1::-oma}}.',
   'Benign epithelial tumors by architecture: glandular {{c1::adenoma}}, papillary {{c1::papilloma}}, cystic glandular {{c1::cystadenoma}}.',
   'A malignant epithelial tumor is a {{c1::carcinoma}}.',
   'A malignant mesenchymal tumor is a {{c1::sarcoma}}.',
   'Malignant epithelial patterns: gland-forming {{c1::adenocarcinoma}}, squamous {{c1::squamous cell carcinoma}}, cystic glandular {{c1::cystadenocarcinoma}}.']
pa=[(s1,a,[]),(s1,[card for i,card in enumerate(a) if i!=2],['L9|ausência de saturação na difusão simples','L9|movimento aleatório na difusão simples']),
(s1,[a[0],a[1],a[2],a[3]+' [Extra: igualar as concentrações zera o fluxo resultante.]'],['L13|ausência de fluxo resultante quando as concentrações se igualam']),
(s2,b,[]),(s2,[b[0],b[1].replace(', cystic glandular {{c1::cystadenoma}}',''),*b[2:]],['L8|nome benigno epitelial cistadenoma']),
(s2,[b[0],b[1],b[2],b[4]],['L9|tumor mesenquimal maligno se chama sarcoma'])]
random.Random(1926).shuffle(pa)
for nome,obj in [
('cobertura-entrada',[{'id':f'P{i+1}','fonte':f,'frentes':c} for i,(f,c,g) in enumerate(pa)]),
('cobertura-gabarito',{f'P{i+1}':g for i,(f,c,g) in enumerate(pa)})]:
 (d/f'{nome}.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2))
