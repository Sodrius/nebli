"""Publica só a interseção entre IDs conferidos e pendências vivas."""
from pathlib import Path
from contextlib import closing
from datetime import datetime
import json,shutil
from nebli import explicacoes as e
from nebli.decks import Anki,escrita,em_tela
P=Path(__file__).resolve().parent

def main():
    triage=json.loads((P/'triagem.json').read_text())
    live=json.loads((P/'inventario-pre-publicacao.json').read_text())
    ids=sorted(set(triage['aptos']) & set(live['faltantes']))
    (P/'ids-conferidos.json').write_text(json.dumps(ids))
    a=Anki()
    with escrita(a,'Tabs faltantes 27/11',sync=False):
        report=e.publicar_base(a,P/'rascunhos.sqlite',ids,substituir=True)
        protected=em_tela(a)
        report['figuras']=[]
        figures=[(1795688931032,'khazul-en-742cc2198b3a-back.jpg','Micrografia do plexo mioentérico entre camadas musculares, com o gânglio destacado e ampliado.'),
                 (1795688938760,'nebli-uc08-an14-p16b.png','Dissecção da região da cárdia com ramo vagal anterior assinalado na parede anterior.')]
        cached={c['cardId']:c for c in json.loads((P/'cards.json').read_text())}
        for cid,file,alt in figures:
            if cid in report['publicados'] and cached[cid]['note'] not in protected:
                e.anexar_imagem(a,cid,file,alt)
                report['figuras'].append(cid)
    report['quando']=datetime.now().isoformat(timespec='seconds')
    (P/'publicacao.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    with closing(e.open_store()) as dest,closing(e.open_store(P/'rascunhos.sqlite')) as source:
        mismatches=[]
        for cid in report['publicados']:
            fields='hash,status,texto,estilo'
            if dest.execute(f'select {fields} from explicacoes where card_id=?',(cid,)).fetchone()!=source.execute(f'select {fields} from explicacoes where card_id=?',(cid,)).fetchone(): mismatches.append(cid)
        (P/'leitura-pos-publicacao.json').write_text(json.dumps({'conferidos':len(report['publicados']),'divergencias':mismatches},ensure_ascii=False,indent=2))
    glossary=e.ROOT/'config/siglas-tab.json'
    original=glossary.read_text()
    (P/'siglas-backup.json').write_text(original)
    data=json.loads(original)
    approved=json.loads((P/'siglas-aprovadas.json').read_text())
    added=[]
    for key,item in approved.items():
        if key in data['siglas']:continue
        data['siglas'][key]=[{k:v for k,v in item.items() if k!='sigla'}]
        added.append(key)
    glossary.write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
    target=e.anki_base()/'addons21'/e.ADDON/'siglas-tab.json'
    shutil.copy2(glossary,target)
    (P/'siglas-publicadas.json').write_text(json.dumps(added,ensure_ascii=False,indent=2))
    inventory=e.listar_faltantes(a)
    (P/'inventario-final.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2))
    print('Publicados:',len(report['publicados']),'Figuras:',len(report['figuras']),'Pendências de publicação:',report['pendentes'],'Divergências:',mismatches,'Siglas novas:',len(added),'Faltantes vivos:',len(inventory['faltantes']),flush=True)

if __name__=='__main__':main()
