import sys
from pathlib import Path
from nebli import fontes
R=Path("arquivos-trabalho/uc07-prova-2026-11-16")
O=Path("/Users/davisousa/Library/CloudStorage/GoogleDrive-dpbdes@gmail.com/Mon Drive/MEGA DRIVE/Medicina/Material de estudo/A - Primeiro ano (2026)/UC07/Outros")
T=Path("/Users/davisousa/Library/CloudStorage/GoogleDrive-davi.sousa@fm.usp.br/Drive partagés/TURMA 114/1º ano/UC07 - Sistema Nervoso I/Material para Estudos")
alvos={"vet-monitoria-resumo-geral":T/"Monitoria - Resumo Geral.pdf","vet-resumos-sis-nervoso":O/"Resumos Sis Nervoso _251010_090928.pdf",
"vet-neuroanato-251109":O/"Neuroanato_251109_134802.pdf","vet-monitoria-neuroanato-2":O/"Monitoria Neuroanato ;) 2.pdf"}
fontes._drive_aberto()
tmp=R/"tmp"; tmp.mkdir(exist_ok=True)
for k,src in alvos.items():
    dst=tmp/(k+".pdf")
    if not dst.exists(): print(k,"copia",fontes._copiar(src,dst,tentativas=40),flush=True)
    t,n=fontes.extrair(dst,tmp)
    (R/"fontes"/(k+".txt")).write_text(t); print(k,n,len(t),flush=True)
