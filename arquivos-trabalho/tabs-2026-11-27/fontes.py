"""Guarda páginas referenciadas para conferência editorial; bloqueios ficam explícitos."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import json
import sqlite3
import requests
import pymupdf
import re
import xml.etree.ElementTree as ET

P = Path(__file__).resolve().parent
class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style'): self.skip+=1
    def handle_endtag(self,tag):
        if tag in ('script','style'): self.skip=max(0,self.skip-1)
        if tag in ('p','div','h1','h2','h3','li'): self.parts.append('\n')
    def handle_data(self,data):
        if not self.skip: self.parts.append(data)

def main():
    dest=P/'paginas'; dest.mkdir(exist_ok=True)
    db=sqlite3.connect(P/'rascunhos.sqlite')
    refs=dict(db.execute('select url,titulo from explicacao_fontes'))
    report=json.loads((P/'links.json').read_text()) if (P/'links.json').exists() else {}
    def fetch(item):
        url,title=item
        prior=report.get(url, {})
        if prior.get('arquivo') and not (dest/prior['arquivo']).read_text(errors='replace').startswith('%PDF'):
            return url,prior
        result={'titulo_citado':title}
        try:
            r=requests.get(url,timeout=25,headers={'User-Agent':'Mozilla/5.0'})
            result.update(http=r.status_code,url_final=r.url)
            if r.content.startswith(b'%PDF'):
                with pymupdf.open(stream=r.content,filetype='pdf') as doc:
                    body='\n'.join(page.get_text() for page in doc)
            else:
                parser=Text(); parser.feed(r.text)
                body=' '.join(''.join(parser.parts).split())
            blocked=any(t in body.lower()[:3000] for t in ('recaptcha','checking your browser','verify you are human','just a moment'))
            pmc=re.search(r'/articles/(PMC\d+)',url)
            if blocked and pmc:
                alternate='https://www.ebi.ac.uk/europepmc/webservices/rest/'+pmc.group(1)+'/fullTextXML'
                alt=requests.get(alternate,timeout=25)
                if alt.status_code==200 and alt.text.lstrip().startswith('<?xml'):
                    root=ET.fromstring(alt.content)
                    body=' '.join(root.itertext())
                    result['copia_aberta']=alternate
                    blocked=False
            result['estado']='bloqueio' if blocked or r.status_code != 200 else 'pagina_recebida'
            if result['estado']=='pagina_recebida':
                name=sha256(url.encode()).hexdigest()[:16]+'.txt'
                (dest/name).write_text(body)
                result['arquivo']=name; result['inicio']=body[:300]
        except Exception as ex: result.update(estado='falha',erro=str(ex)[:180])
        return url,result
    with ThreadPoolExecutor(max_workers=4) as pool:
        report.update(pool.map(fetch,refs.items()))
    (P/'links.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    from collections import Counter
    print(len(report),Counter(r['estado'] for r in report.values()))

if __name__=='__main__': main()
