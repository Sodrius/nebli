"""Confere identidade bibliográfica das referências PubMed/PMC/DOI."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,re,sqlite3
import requests
P=Path(__file__).resolve().parent
def main():
    db=sqlite3.connect(P/'rascunhos.sqlite')
    refs=dict(db.execute('select url,titulo from explicacao_fontes'))
    file=P/'metadados.json'
    report=json.loads(file.read_text()) if file.exists() else {}
    def fetch(pair):
        url,title=pair
        if url in report:return url,report[url]
        pubmed=re.search(r'pubmed.ncbi.nlm.nih.gov/(\d+)',url)
        pmc=re.search(r'/articles/(PMC\d+)',url)
        doi=re.search(r'(10\.\d{4,9}/[^?#\s]+)',url)
        query=f'EXT_ID:{pubmed.group(1)} AND SRC:MED' if pubmed else f'PMCID:{pmc.group(1)}' if pmc else f'DOI:"{doi.group(1)}"' if doi else None
        if not query:return url,{'citado':title,'estado':'outro_tipo'}
        try:
            r=requests.get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',params={'query':query,'format':'json'},timeout=20)
            results=r.json().get('resultList',{}).get('result',[])
            return url,{'citado':title,'estado':'localizado' if results else 'não_localizado','resultados':results[:2]}
        except Exception as ex:return url,{'citado':title,'estado':'falha','erro':str(ex)[:100]}
    with ThreadPoolExecutor(max_workers=4) as pool:report.update(pool.map(fetch,refs.items()))
    file.write_text(json.dumps(report,ensure_ascii=False,indent=2))
    from collections import Counter
    print(Counter(r['estado'] for r in report.values()))
if __name__=='__main__':main()
