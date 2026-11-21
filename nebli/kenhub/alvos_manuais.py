"""Correções anatômicas conferidas, vinculadas aos bytes da figura (F-20261109-CODEX-01)."""
import hashlib,json
from pathlib import Path

def parametros(slug, imagem):
    db=json.loads(Path(__file__).with_suffix('.json').read_text())
    if slug not in db:return {}
    alvo=db[slug]
    if hashlib.sha256(Path(imagem).read_bytes()).hexdigest()!=alvo['sha256']:
        raise ValueError(f'F-20261109-CODEX-01: figura de {slug} mudou; reconferir alvo anatômico antes de desenhar')
    validar(alvo,alvo['ponta'])
    return {k:alvo[k] for k in ('ponta','cauda')}

def validar(alvo,ponta):
    x0,y0,x1,y1=alvo['alvo_bbox'];x,y=ponta
    if not(x0<=x<=x1 and y0<=y<=y1):
        raise ValueError('F-20261109-CODEX-01: seta fora do alvo anatômico conferido')
