"""AnKing que entram no deck 70 pela varredura (cópias no padrão do deck). Só leitura do Anki."""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P.parents[1]))
from nebli.decks import Anki

A = Anki()
DECK = 'NEBLI::Primeiro ano::Segundo semestre::UC03::P4::Patologia::70 Choque e CIVD'
L = '2026-uc03-patologia-70-choque-civd'
SPEC = [
 (1474059964300, 'verde', 'B-civd-definicao', 'V-hy: lâmina 22, definição da CIVD (ativação patológica da cascata)', "Normal clotting stays at the wound; in DIC thrombin forms throughout the microcirculation"),
 (1474060027886, 'verde', 'B-civd-consumo', 'V-hy: lâmina 28, consumo de fatores; contraste com vitamina K', "Consumption uses up every factor, including V and VIII, which do not depend on vitamin K"),
 (1474060025715, 'azul', 'B-civd-consumo', 'A-step: lâminas 24 e 28, plasmina e produtos de degradação da fibrina', "Plasmin cutting cross-linked fibrin releases D-dimer, so a high D-dimer proves clots were formed and lysed"),
 (1471547618307, 'azul', 'A-hemodinamica', 'A-step: lâmina 3, coluna pressão capilar pulmonar da tabela', "So PCWP is low when the left heart is underfilled (hypovolemia) and high when it cannot empty (cardiogenic)"),
 (1472146997848, 'verde', 'A-compensacao', 'V-hy: lâmina 4, taquicardia compensatória e seu limite', "This caps tachycardia as a compensation in shock"),
 (1472161242542, 'rosa', 'A-cardiogenico', 'R-detalhe: lâmina 6, compressão extrínseca no choque cardiogênico', "Compression limits diastolic filling, so cardiac output falls despite high venous pressure"),
 (1472161253998, 'verde', 'A-cardiogenico', 'V-hy: lâmina 3, frequência cardíaca alta na obstrução de entrada', ""),
]
FLAG = {'verde': 3, 'azul': 4, 'rosa': 5}
ns = {n['noteId']: n for n in A('notesInfo', notes=[s[0] for s in SPEC])}
out, rel = [], []
for k, (src, cor, bloco, motivo, add) in enumerate(SPEC):
    n = ns[src]
    f = {a: b['value'] for a, b in n['fields'].items()}
    ex = f.get('Extra', '')
    if add:
        i = ex.find('<img')
        if i == -1:
            base = ex.rstrip()
            while base.endswith('<br>'):
                base = base[:-4]
            ex = (base + '<br>' if base.strip() else '') + add + '<br><br>'
        else:
            pre = ex[:i]
            for w in ('<em>', '<div>', '<i>'):
                if pre.endswith(w):
                    pre = pre[:-len(w)]
                    i -= len(w)
            pre = pre.rstrip()
            while pre.endswith('<br>'):
                pre = pre[:-4]
            ex = pre + ('<br>' if pre.strip() else '') + add + '<br><br>' + ex[i:]
    tags = [t for t in n['tags'] if t.startswith('#')] + [f'NEBLI::{L}', f'NEBLI::cor::{L}::{cor}', 'NEBLI::escopo::aula',
            f'NEBLI::objetivo::{bloco}', f'NEBLI::ordem::pt70-{86 + k:02d}', 'NEBLI::origem::AnKing', 'NEBLI::run::comentarios-20261120',
            f'NEBLI::source::nid-{src}']
    assert not any('Only_Step_2' in t for t in tags), src
    out.append(dict(key=f'g1-ak{src}', parent=1794491888419, deck=DECK, modelName='NEBLI AnKing independente - v3',
                    fields={'Text': f['Text'], 'Extra': ex}, tags=tags, flag=FLAG[cor], suspender=False, motivo=motivo, origem_anking=src))
    if add:
        rel.append(dict(nid=f'nova g1-ak{src}', origem_anking=src, campo='Extra', antes=f.get('Extra', ''), depois=ex,
                        fonte='aula 70 (lâminas 3–28) e Robbins cap. 4', motivo='linha NEBLI com o porquê, acima das figuras, sem hífen'))
json.dump(out, open(P / 'novas-G1.json', 'w'), ensure_ascii=False, indent=1)
json.dump(rel, open(P / 'g1tmp/rel-novas.json', 'w'), ensure_ascii=False, indent=1)
for o in out:
    print(o['key'], re.sub('<[^>]+>', ' ', o['fields']['Text'])[:90], '|', o['fields']['Extra'][:170])
