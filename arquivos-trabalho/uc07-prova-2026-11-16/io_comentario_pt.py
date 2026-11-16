"""Comentário PT embaixo de todo IO da UC07 (F-20261116-CLAUDE-02): um fato que nenhum card do deck trata.
   python3 io_comentario_pt.py gerar|aplicar [--simular]|verificar"""
import json,re,sys,html,unicodedata,collections
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parent; sys.path.insert(0,str(R.parents[1]))
from nebli.decks import Anki,escrita,em_tela
from nebli import explicacoes
explicacoes.MODEL="sonnet"
A=Anki(); OUT=R/"io-comentario-pt.json"
PROMPT="""Você escreve o comentário de uma linha que aparece embaixo de um card de identificação anatômica (imagem com seta) no Anki de um estudante de medicina brasileiro, no padrão AnKing.
O card mostra a estrutura; o verso já mostra o nome. O comentário acrescenta UM fato curto sobre a estrutura que NÃO esteja em nenhum dos cards do deck listados em "ja_no_deck": função, relação principal, o que passa por ela, o que separa, o que irriga ou drena, ou a consequência típica da lesão.

Regras (duras):
- Português do Brasil, nomenclatura do Machado/Terminologia Anatômica, 4 a 12 palavras (conte: nunca mais de 12), uma linha, sem ponto e vírgula, sem ponto final.
- Exatamente um <b>…</b>, na palavra ou expressão (1 a 3 palavras) que carrega o fato. Nada mais formatado.
- Não repetir o nome da estrutura nem dizer onde ela está desenhada; nunca começar com "A estrutura" ou "É".
- Sem hífen no início, sem ponto e vírgula, sem "não", sem rodeio ("geralmente", "pode").
- Fato correto em anatomia padrão (Machado, Moore, Gray). Na dúvida, escolha um fato clássico seguro.
- O fato precisa ser diferente do que os cards em "ja_no_deck" já dizem; se a função já tem card, use outra relação.
- Estruturas diferentes pedem frases diferentes; não use molde.

Bons exemplos:
corpo caloso -> Maior <b>comissura</b>: une os dois hemisférios cerebrais
pedúnculo cerebelar inferior -> Leva a <b>propriocepção</b> da medula ao cerebelo ipsilateral
confluência dos seios -> Recebe sagital superior e reto e drena para os <b>seios transversos</b>
forame magno -> Dá passagem ao <b>bulbo</b> e às artérias vertebrais

Entrada: lista JSON de {"id","pt","en","unidade","ja_no_deck"}. Saída: SOMENTE um objeto JSON {"<id>": "<linha>", ...} com todos os ids."""
def limpo(s): return html.unescape(re.sub(r"<[^>]+>"," ",s or "")).strip()
def norm(s):
    s=limpo(re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}",r"\1",s or ""))
    return re.sub(r"\s+"," ",unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().lower())
def problemas(linha,nomes=()):
    p=[];t=limpo(linha);n=len(t.split())
    if not 3<=n<=15: p.append(f"{n} palavras")
    if len(re.findall(r"<b>",linha))!=1: p.append("negrito ≠ 1")
    if re.match(r"\s*[-–—•]",t): p.append("hífen")
    if ";" in t: p.append("ponto e vírgula")
    if re.search(r"\bnão\b",t,re.I): p.append("negação")
    if t.endswith("."): p.append("ponto final")
    if re.search(r"[A-Za-z]",t) and re.search(r"\b(the|of|and|with)\b",t): p.append("inglês")
    for nm in nomes:
        nm=(nm or "").strip().lower()
        if len(nm)>5 and nm in t.lower(): p.append("repete o nome"); break
    return p
def coletar():
    q='"deck:NEBLI*UC07*"'
    cids=A("findCards",query=q); dk={}
    for i in range(0,len(cids),1000):
        for c in A("cardsInfo",cards=cids[i:i+1000]): dk.setdefault(c["note"],re.sub(r" \(\d+\|\d+\|\d+\)","",c["deckName"]))
    nids=sorted(dk); notas=[]
    for i in range(0,len(nids),500): notas+=A("notesInfo",notes=nids[i:i+500])
    return notas,dk
def gerar():
    notas,dk=coletar()
    textos=[norm(n["fields"].get("Text",{}).get("value","")+" "+n["fields"].get("Extra",{}).get("value","")) for n in notas if n["modelName"]!="NEBLI Kenhub IO v1"]
    io=[n for n in notas if n["modelName"]=="NEBLI Kenhub IO v1"]
    feito=json.loads(OUT.read_text()) if OUT.exists() else {}
    chave=lambda f:(f["Nome PT"]["value"] or f["Nome EN"]["value"]).strip().lower()
    un={}
    for n in io: un.setdefault(chave(n["fields"]),n)
    falta=[(k,n) for k,n in un.items() if k not in feito]
    print(len(io),"IO,",len(un),"estruturas,",len(falta),"a gerar",flush=True)
    def ctx(nome):
        nm=norm(nome); 
        if len(nm)<4: return []
        return [t[:220] for t in textos if nm in t][:6]
    lotes=[falta[i:i+25] for i in range(0,len(falta),25)]
    def um(b):
        pay=[{"id":str(i),"pt":n["fields"]["Nome PT"]["value"],"en":n["fields"]["Nome EN"]["value"],"unidade":dk[n["noteId"]].split("::")[-1],
              "ja_no_deck":ctx(n["fields"]["Nome PT"]["value"])} for i,(k,n) in enumerate(b)]
        for _ in range(2):
            try:
                res,_x=explicacoes.claude(PROMPT,pay); return {k:res.get(str(i),"") for i,(k,n) in enumerate(b)}
            except Exception as e: err=e
        print("lote falhou",str(err)[:150],flush=True); return {}
    with ThreadPoolExecutor(3) as ex:
        for j,r in enumerate(ex.map(um,lotes),1):
            feito.update({a:b for a,b in r.items() if b}); OUT.write_text(json.dumps(feito,ensure_ascii=False,indent=1))
            print(f"lote {j}/{len(lotes)}",flush=True)
    ruins={k:(v,problemas(v,(k,))) for k,v in feito.items() if problemas(v,(k,))}
    print(len(feito),"linhas;",len(ruins),"com defeito:",list(ruins.items())[:15])
def aplicar(sim):
    notas,dk=coletar(); linhas=json.loads(OUT.read_text()); tela=em_tela(A); mud=[]
    for n in notas:
        if n["modelName"]!="NEBLI Kenhub IO v1" or n["noteId"] in tela: continue
        f={k:v["value"] for k,v in n["fields"].items()}
        k=(f["Nome PT"] or f["Nome EN"]).strip().lower(); l=linhas.get(k)
        if not l or problemas(l,(f["Nome PT"],)): continue
        imgs="".join(re.findall(r"<img[^>]*>",f.get("Extra","")))
        novo=l+("<br><br>"+imgs if imgs else "")
        if novo!=f.get("Extra"): mud.append((n["noteId"],novo,f.get("Extra","")))
    (R/"io-comentario-pt.antes.json").write_text(json.dumps([{"nid":a,"Extra":c} for a,_,c in mud],ensure_ascii=False))
    print(len(mud),"IO a atualizar")
    if sim:
        for a,b,c in mud[:10]: print(a,"|",limpo(c)[:70],"→",b[:110]); 
        return
    with escrita(A,"uc07-io-comentario-pt",sync=False):
        A("multi",actions=[{"action":"updateNoteFields","params":{"note":{"id":a,"fields":{"Extra":b}}}} for a,b,_ in mud])
        for i in range(0,len(mud),500): A("addTags",notes=[a for a,_,_ in mud[i:i+500]],tags="NEBLI::uc07::io-comentario-pt-2026-11-16")
def verificar():
    notas,dk=coletar(); ruins=[]
    for n in notas:
        if n["modelName"]!="NEBLI Kenhub IO v1": continue
        f={k:v["value"] for k,v in n["fields"].items()}; l=re.split(r"<br>|<img",f.get("Extra",""))[0]
        p=problemas(l,(f["Nome PT"],)) if limpo(l) else ["sem comentário"]
        if p: ruins.append((n["noteId"],f["Nome PT"],p))
    print(len(ruins),"IO da UC07 fora do padrão",ruins[:20]); return 1 if ruins else 0
if __name__=="__main__":
    c=sys.argv[1]
    if c=="gerar": gerar()
    elif c=="limpar":
        d=json.loads(OUT.read_text()); bad=[k for k,v in d.items() if problemas(v,(k,))]
        for k in bad: d.pop(k)
        OUT.write_text(json.dumps(d,ensure_ascii=False,indent=1)); print("removidos",len(bad))
    elif c=="aplicar": aplicar("--simular" in sys.argv)
    else: sys.exit(verificar())
