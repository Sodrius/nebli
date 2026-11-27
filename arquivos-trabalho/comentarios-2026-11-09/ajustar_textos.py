import json,shutil
from pathlib import Path
from PIL import Image
P=Path(__file__).parent;D=json.loads((P/'propostas-textos.json').read_text());ROOT=Path('/Users/davisousa/NEBLI-privado/kenhub');M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip())
def img(n,files):
 f=D[str(n)]['fields'];base=f['Extra'].split('<br><br><img')[0];f['Extra']=base+''.join('<br><br><img src="'+name+'" style="display:block;width:100%;max-width:950px;height:auto;margin:18px auto">'for name in files)
for source,name in [(ROOT/'referencia-externa/anatomia/08-cabeca-e-pescoco/10-02-musculos-da-faringe/img/musculus-stylopharyngeus.jpg','nebli-0911-estilofaringeo.jpg'),(ROOT/'medula-espinal/morfologia-interna-da-medula-espinal/img/cuneate-fasciculus.jpg','nebli-0911-cuneiforme.jpg')]:shutil.copyfile(source,P/'img'/name)
img(1792697327853,['nebli-0911-estilofaringeo.jpg']);img(1792697132505,['nebli-0911-cuneiforme.jpg'])
Image.open(ROOT/'introducao-ao-sistema-nervoso/sistema-nervoso-periferico-nervos-ganglios-e-plexos/img/autonomic-preganglionic-nerve-fibers.jpg').crop((0,680,1000,1000)).save(P/'img/nebli-0911-cadeia-autonoma.jpg');img(1792588686967,['nebli-0911-cadeia-autonoma.jpg'])
img(1792697132656,['kh-anterior-funiculus-of-spinal-cord.jpg','kh-funiculus-lateralis.jpg','kh-posterior-funiculus.jpg'])
D['1792697128479']['fields']['Text']='As <b>intumescências medulares</b> têm maior número de {{c1::neurônios}} e conexões para inervar os membros.'
D['1792697134942']['fields']['Text']='Os <b>neurônios sensitivos do gânglio espinal</b> são {{c1::pseudounipolares}}.'
f=D['1792697443254']['fields'];f['Text']='<div data-nebli-organizacao="true"><b>Divisão funcional do cerebelo</b><br><br><b>Floculonodular</b>: {{c1::vestibulocerebelo}}<br><b>Vérmis + zona intermédia</b>: {{c1::espinocerebelo}}<br><b>Zona lateral</b>: {{c1::cerebrocerebelo}}</div>';f['Extra']='These territories chiefly support balance and eye movements, axial/limb coordination, and motor planning, respectively. Arqui-, paleo- and neocerebellum are historical terms used in the lecture; modern anatomical terminology favors the functional division and avoids treating the old schemes as exact anatomical equivalents.';img(1792697443254,['5d907e2ba4f0ec34d84b08404ad9e5d8.jpg'])
D['1792697443254']['motivo']='Machado cap21 p209 substitui divisão filogenética pela funcional; aula transcrição4 linhas94–110 usa esquema antigo, explicitado como histórico no Extra. Recuperar territórios atuais por critério comum, com figura funcional correspondente.'
(P/'propostas-textos.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));print('6 ajustes do parecer preparados')
