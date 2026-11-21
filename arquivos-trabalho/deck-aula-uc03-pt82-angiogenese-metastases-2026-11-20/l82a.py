import json
I=[]
def it(id_,fonte,ref,bloco,saber,tipo,porque="",arquivo=None,paginas=None,fora=""):
    d={"id":id_,"fonte":fonte,"ref":ref,"bloco":bloco,"saber":saber,"tipo":tipo,"porque":porque,"fora":fora}
    if arquivo: d["arquivo"]=arquivo
    if paginas: d["paginas"]=paginas
    I.append(d)
# B1 — por que a angiogenese e obrigatoria (laminas 2-5; transcricao 8-14)
it("L2","lamina","2","B1","Sem vascularizacao a neoplasia nao passa de 2 mm de diametro ou espessura e entra em apoptose; alem do aporte de oxigenio e nutrientes, as celulas endoteliais recem-formadas liberam GM-CSF e PDGF, e a angiogenese e essencial para metastatizar","T1","e o limite fisico que obriga o tumor a fazer vaso: sem isso ele para de crescer, por mais mutacao que tenha")
it("F3p8","transcricao","Transcrição, p. 8","B1","O limite de 2 mm vem sobretudo do nutriente, nao do oxigenio: a celula neoplasica consegue lidar com a falta de oxigenio fazendo anaerobiose, mas precisa de nutriente para construir organelas e nucleotideos","T1","o professor corrige a leitura intuitiva: o gargalo e material de construcao, nao energia",arquivo="F3",paginas=[8])
it("L3","lamina","3","B1","A angiogenese tambem e processo normal: cicatrizacao tecidual, endometrio e utero gravido, e placentacao","T3","a mesma maquinaria serve ao reparo e ao tumor, entao nao ha gene exclusivo de angiogenese tumoral para atacar")
it("F3p10","transcricao","Transcrição, p. 10","B1","Na cicatrizacao, as citocinas da fase final da inflamacao (IL-10, TGF e VEGF) estimulam a angiogenese e formam o tecido de granulacao","T1","liga a aula de reparo a esta: o tumor usa o programa de cicatrizacao que ja existe",arquivo="F3",paginas=[10])
it("L4","lamina","4-5","B1","Comparacao visual entre a vascularizacao do tecido normal e a do tumor","T2","a diferenca de arquitetura e o que o resto da aula explica")
it("F3p12","transcricao","Transcrição, p. 12","B1","No tecido normal o vaso novo segue a arquitetura local (trabecula, organizacao linear); na neoplasia a arquitetura ja esta alterada, e os vasos crescem enovelados, muito anastomosados entre si e frageis na fase inicial, podendo amadurecer depois","T1","o vaso tumoral nao e anormal por natureza: ele segue um tecido que ja perdeu a organizacao",arquivo="F3",paginas=[12])
it("F3p14","transcricao","Transcrição, p. 14","B1","Na imuno-histoquimica com CD34 (marcador de celula endotelial) os vasos do tumor aparecem irregulares em tamanho, dimensao e orientacao, cortados uns longitudinalmente e outros transversalmente; a densidade vascular pode ser marcador prognostico","T2","e como se enxerga no microscopio o que a aula descreve, e o que liga vaso a prognostico",arquivo="F3",paginas=[14])
json.dump(I,open("itens-b1.json","w"),ensure_ascii=False,indent=1);print(len(I))
