import json
p=json.load(open("plan.json"))
T3={"adenoma-forma","viloso-maligniza","invasao-parede","acumulo-x-ordem"}
T4={"fatores-envolvidos","graus-diferenciacao","sequencia-morfologica","sequencia-genes","percentuais-sequencia","genes-por-funcao","cruzadas-sintese","pancreas-sequencia"}
T5={"evidencia-idade","evidencia-distribuicao","janela-10-anos"}
T6={"displasia-criterio","adenoma-unicriptal","displasia-alto-grau"}
T2={"conceito-sequencial","iniciacao-promocao","metastase-telomerase"}
MOD={"T1":(1791631347467,"HDAC inhibitors prevent histones from being {{c1::deacetylated}} resulting in genes such as tumor suppressors being {{c2::transcribed}}","cadeia curta visível; lacuna no efeito nomeado"),
 "T2":(1792695018715,"Viral cycle: - {{c1::adsorption}} - {{c1::penetration}} - {{c2::uncoating}}","sequência real da aula, etapas visíveis entre as lacunas"),
 "T3":(1792166970014,"Autoimmune diseases come from {{c1::adaptive}} immunity, and autoinflammatory diseases from {{c1::innate}} immunity","os dois lados na mesma frente, critério visível em cada um"),
 "T4":(1792787231967,"<b>Regulatory RNAs</b> act by:<br><br>Folding into a ligand-sensitive shape: {{c1::riboswitch}}","título que nomeia o eixo, critério concreto por linha, lacuna no nome"),
 "T5":(1790972069911,"The jejunum makes up the proximal {{c1::two-fifths}} of the small intestine beyond the duodenum","contexto que torna a resposta única e dá a vizinha de graça"),
 "T6":(1791826286795,"Which drugs have the same maximal efficacy? {{c1::A and B}}","pergunta direta sobre a figura, verso que diz como se lê")}
ANTI=(1791628675323,"chromoblastomycosis mostly affects the {{c1::lower limbs}}")
L=["# Revisão dos autorais — UC03 79 Carcinogênese sequencial","",
   "Cada autoral é filho de um Modelo elogiado do seu tipo (MODELOS-AUTORAL, Parte D); o anti-exemplar é o card que localiza sem explicar.",""]
for e in p["entries"]:
    if e.get("origin")!="Autoral": continue
    k=e["key"]
    t="T4" if k in T4 else "T3" if k in T3 else "T5" if k in T5 else "T6" if k in T6 else "T2" if k in T2 else "T1"
    nid,tr,sem=MOD[t]
    L.append(f'- {k} — par: §{t} — tipo: {t} — MODELO {nid} — ANTI {ANTI[0]} — modelo: "{tr}" — anti: "{ANTI[1]}" '
             f'— semelhança: {sem} — adaptação: o conteúdo é {e.get("alvo","o item da aula")}, com a frente carregando o porquê e a lacuna no nome que ele produz.')
L+=["","Organizadores necessários: sim — as lâminas 8, 9, 15 e 16 enumeram a sequência de genes, a progressão morfológica, os genes por função e os percentuais por estágio; cada organizador cobre um desses conjuntos, com a classificação da própria lâmina."]
open("REVISAO-AUTORAIS.md","w").write("\n".join(L)+"\n")
print(len(L)-5,"autorais")
