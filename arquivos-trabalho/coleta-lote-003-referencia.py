"""Descobre e coleta as próximas 50 aulas na ordem oficial do Kenhub."""
from __future__ import annotations
import json,re,subprocess,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from nebli.kenhub.navegador import conectar

BASE=Path.home()/"NEBLI-privado/kenhub/referencia-externa"; OUT=BASE/"lote-003";OUT.mkdir(parents=True,exist_ok=True)
PAGES=[
 (3,"Membro inferior","membro-inferior","lower-extremity"),
 (4,"Coluna e dorso","coluna-e-dorso","trunk"),
 (5,"Tórax","torax","thorax"),
 (6,"Abdome","abdome","abdomen-pelvis"),
]
def slugify(s):
 import unicodedata
 s=unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().lower()
 return re.sub(r"[^a-z0-9]+","-",s).strip("-")
def page_units(page,locale,page_slug):
 for attempt in range(3):
  try:
   page.goto(f"https://www.kenhub.com/{locale}/start/{page_slug}",wait_until="domcontentloaded",timeout=60000);break
  except Exception:
   if attempt==2: raise
 page.wait_for_timeout(1000)
 return page.evaluate("""()=>{let sec='',so=0,uo=0,out=[];for(const e of document.querySelectorAll('h2,a[href*="/study/"]')){
 if(e.tagName==='H2'){sec=e.innerText.trim();so++;uo=0}else if(e.tagName==='A' && ['STUDY','ESTUDAR'].includes(e.innerText.trim())){
 uo++;out.push({section:sec,section_order:so,unit_order:uo,slug:e.getAttribute('href').split('/').pop(),title:e.parentElement.innerText.trim().split('\\n')[0]})}}
 return out}""")
with sync_playwright() as p:
 ctx=conectar(p);page=ctx.new_page(); discovered=[]
 for mo,m,ms,ps in PAGES:
  en=page_units(page,'en',ps);pt=page_units(page,'pt',ps)
  if len(en)!=len(pt) and ps!="abdomen-pelvis":raise SystemExit(f"catálogo divergente {ps}: {len(en)} EN != {len(pt)} PT")
  for x,y in zip(en,pt):
   discovered.append({"slug":x["slug"],"title":y["title"],"domain":"Anatomia","domain_order":1,
    "module":m,"module_slug":ms,"module_order":mo,"section":y["section"],"section_order":y["section_order"],
    "unit_order":y["unit_order"],"source_dir":str(BASE/"anatomia"/f"{mo:02d}-{ms}"/f"{y['section_order']:02d}-{y['unit_order']:02d}-{slugify(y['title'])}")})
 page.close()
done=set()
for f in BASE.glob("lote-*/catalogo*.json"):
 if f.parent==OUT: continue
 try: done.update(x["slug"] for x in json.loads(f.read_text()).get("units",[]))
 except Exception: pass
done.update({"main-arteries-found-in-upper-limb","upper-arm-bones-and-ligaments","types-of-loose-connective-tissue"})
units=[x for x in discovered if x["slug"] not in done][:50]
if len(units)!=50:raise SystemExit(f"G40 descoberta retornou {len(units)} aulas")
(OUT/"catalogo-descoberto.json").write_text(json.dumps({"batch":3,"units":units},ensure_ascii=False,indent=2)+"\n")
for i,x in enumerate(units,1):
 p=Path(x["source_dir"]);rel=p.relative_to(Path.home()/"NEBLI-privado/kenhub")
 if not (p/"itens.json").exists():
  print(f"[{i:02d}/50] {x['module']} › {x['section']} › {x['title']}",flush=True)
  cmd=[sys.executable,"-m","nebli.kenhub.coleta",x["slug"],str(rel.parent),rel.name]
  for attempt in range(3):
   if subprocess.run(cmd).returncode==0: break
  else: raise SystemExit(f"coleta falhou após 3 tentativas: {x['slug']}")
 cmd=[sys.executable,"-m","nebli.kenhub.coleta_texto",str(rel)]
 for attempt in range(3):
  if subprocess.run(cmd).returncode==0: break
 else: raise SystemExit(f"texto falhou após 3 tentativas: {x['slug']}")
print(OUT/"catalogo-descoberto.json")
