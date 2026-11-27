"""Varredura dos HY 1–3 das seções de diabetes, insulina, glucagon, corpos cetônicos e potássio (busca/hy-tema.txt, 159 notas lidas em 21/11).
Critério de Davi (F-20261121-CLAUDE-01): visão geral do mecanismo e comparações; tratamento e detalhe laboratorial ficam fora."""
import json, re, urllib.request
from pathlib import Path

R = Path(__file__).parent
# nid → (cod, bloco, lâmina, alvo, itens)
AK = {
 "1462327441833": ("A-aula", "B6", 8, "estado hiperosmolar: glicose acima de 600 e osmolaridade alta", ["L8g"]),
 "1462327588618": ("A-aula", "B7", 9, "glicação de pequenos vasos: nódulos de Kimmelstiel-Wilson", ["L9c", "F2p17"]),
 "1462327570500": ("A-aula", "B7", 9, "glicação de vasos grandes: doença vascular periférica e amputação", ["L6b", "F2p17"]),
 "1484603685634": ("A-aula", "B7", 9, "retinopatia proliferativa: vasos novos tracionam a retina", ["L6b", "L9c"]),
 "1573310478617": ("A-aula", "B5", 5, "potássio acima de 6,5: emergência no ECG", ["L5c"]),
 "1462809734046": ("A-aula", "B2", 7, "glucagon é catabólico", ["L7e", "L7f"]),
 "1462122701249": ("A-aula", "B3", 7, "peptídeo C mostra a função da célula beta", ["L7j"]),
 "1462127759504": ("A-aula", "B2", 7, "glicoquinase fosforila a glicose na célula beta", ["L7d"]),
 "1462327346466": ("V-pilar", "B5", 5, "potássio intracelular baixo na cetoacidose", ["L5c"]),
 "1462326105448": ("V-pilar", "B3", 7, "DM1 é deficiência de insulina", ["L7a"]),
 "1462326951145": ("V-pilar", "B3", 7, "DM2 é resistência à insulina", ["L7a"]),
 "1462326961450": ("V-pilar", "B7", 7, "DM1: destruição autoimune por T CD8 com anti-GAD", ["L7a", "LV4", "F2p15"]),
 "1487983956917": ("A-aula", "B7", 9, "HLA DR3 e DR4 no DM1", ["L9a", "L4a"]),
 "1462327031605": ("A-aula", "B3", 7, "insulite: infiltrado leucocitário na ilhota do DM1", ["LV4"]),
 "1487550549393": ("A-aula", "B3", 7, "amiloide (amilina) na ilhota do DM2", ["LV4"]),
 "1584133908547": ("A-aula", "B6", 8, "esgotamento da célula beta no DM2", ["L8h"]),
 "1462327073683": ("V-pilar", "B4", 3, "perda de peso e músculo no DM1: lipólise e proteólise sem oposição", ["L3a", "LV1"]),
 "1462327089156": ("V-pilar", "B4", 3, "poliúria e polidipsia: glicose filtrada puxa água", ["L3a", "LV1", "L8f"]),
 "1462327178225": ("V-prova", "B3", 7, "jejum ≥ 126 mg/dL diagnostica diabetes", ["L7b"]),
 "1462327170017": ("A-aula", "B3", 7, "HbA1c ≥ 6,5% diagnostica diabetes", ["L7b", "F2p3"]),
 "1462327161497": ("A-aula", "B3", 7, "HbA1c reflete a glicemia média de 3 meses", ["F2p3", "L7c"]),
 "1462123239655": ("V-pilar", "B2", 7, "a glicose é o principal regulador da insulina", ["L7d"]),
 "1462127745460": ("A-aula", "B2", 7, "glicose entra na célula beta por GLUT2", ["L7d"]),
 "1462127805913": ("V-pilar", "B2", 7, "ATP alto fecha canal de K-ATP e despolariza", ["L7d"]),
 "1462127846011": ("A-aula", "B2", 7, "despolarização abre canais de Ca2+", ["L7d"]),
 "1462127869624": ("A-aula", "B2", 7, "Ca2+ intracelular dispara exocitose de insulina", ["L7d"]),
 "1462128186045": ("V-pilar", "B2", 8, "insulina insere GLUT4 em músculo e adiposo", ["L8a", "L7i", "F2p9"]),
 "1462128205014": ("A-aula", "B2", 7, "insulina promove glicogênio e inibe glicogenólise", ["L7e"]),
 "1462128243453": ("V-pilar", "B2", 7, "insulina deposita gordura e inibe lipólise", ["L7e", "L8d"]),
 "1462128264089": ("V-pilar", "B4", 8, "insulina freia a formação de cetoácidos", ["L8d", "L8g"]),
 "1462128277353": ("A-aula", "B2", 7, "insulina aumenta captação de aminoácidos e síntese proteica", ["L7e"]),
 "1462809460228": ("A-aula", "B2", 7, "efeitos da insulina são anabólicos", ["L7e", "L1a"]),
 "1462809621604": ("A-aula", "B2", 8, "GLUT2 bidirecional e independente de insulina no fígado", ["L8b"]),
 "1462809636467": ("V-pilar", "B2", 7, "tecidos que captam glicose sem insulina (BRICK LIPS)", ["L7i"]),
 "1472435618038": ("A-aula", "B2", 7, "receptor de insulina com atividade tirosina-quinase", ["L7h"]),
 "1472435639812": ("A-aula", "B2", 7, "PI3K leva GLUT4 à membrana", ["L7h", "F2p9"]),
 "1462131726115": ("A-aula", "B2", 7, "hipoglicemia estimula o glucagon", ["L7f"]),
 "1462131783153": ("A-aula", "B2", 7, "insulina reduz a secreção de glucagon", ["L7g", "F2p6"]),
 "1462131802276": ("V-pilar", "B2", 7, "glucagon sobe a glicose por glicogenólise e gliconeogênese", ["L7f"]),
 "1462131831506": ("V-pilar", "B2", 7, "glucagon aumenta lipólise", ["L7f", "L8d"]),
 "1524705541467": ("A-aula", "B7", 9, "glucagon, cortisol e adrenalina induzem resistência à insulina", ["L9b", "L3d", "F2p16"]),
 "1476154095169": ("V-pilar", "B4", 8, "cetogênese parte do acetil-CoA da beta-oxidação", ["L8d"]),
 "1476154190117": ("A-aula", "B4", 8, "cetogênese quando falta oxaloacetato", ["L8d"]),
 "1462327286091": ("V-pilar", "B4", 8, "no DM1 a lipólise manda ácidos graxos ao fígado, que faz cetonas", ["L8d", "F2p16"]),
 "1462327309654": ("A-aula", "B4", 8, "beta-hidroxibutirato e acetoacetato", ["LV2"]),
 "1462128449086": ("V-pilar", "B5", 5, "a acidose metabólica do diabetes vem dos cetoácidos", ["L5a", "L5b"]),
 "1462327329868": ("V-prova", "B5", 4, "Kussmaul compensa a acidose metabólica", ["L4c"]),
 "1462327363797": ("A-aula", "B5", 5, "a cetoacidose é de ânion gap alto", ["L5b"]),
 "1570740458445": ("V-pilar", "B5", 4, "diabetes descontrolado contrai o volume com hiperosmolaridade", ["L4b", "L8f", "L4d"]),
 "1524165085062": ("V-prova", "B7", 3, "infecção precipita hiperglicemia no diabético", ["L3d", "L9b"]),
 "1462327389480": ("A-aula", "B6", 8, "estado hiperosmolar é complicação do DM2", ["L8g"]),
 "1462327461738": ("V-pilar", "B6", 8, "sem cetose no hiperosmolar porque há insulina", ["L8g", "F2p14"]),
 "1462128459898": ("V-pilar", "B5", 5, "K+ sérico alto por menos captação celular", ["L5c"]),
 "1475028554589": ("V-pilar", "B5", 5, "falta de insulina tira K+ das células", ["L5c"]),
 "1475028551112": ("A-aula", "B5", 5, "insulina põe K+ na célula pela Na+/K+-ATPase", ["L5c"]),
 "1475028611617": ("A-aula", "B5", 5, "hiperosmolaridade tira K+ das células", ["L5c"]),
 "1462327481691": ("V-pilar", "B7", 9, "glicação não enzimática das membranas basais", ["L9d", "LV5"]),
 "1462327545263": ("V-pilar", "B7", 9, "glicação de vasos médios e grandes: aterosclerose", ["L9c", "L6b"]),
 "1462327558597": ("A-aula", "B7", 9, "infarto é a principal causa de morte no diabetes", ["L9c"]),
 "1462327651340": ("V-pilar", "B7", 9, "dano osmótico: aldose redutase faz sorbitol", ["L9d"]),
 "1462327670273": ("A-aula", "B7", 9, "dano osmótico à célula de Schwann: neuropatia", ["L9c", "F2p17"]),
}
FORA_TXT = "fora: detalhe além da visão geral do mecanismo do caso (Davi, 21/11)"
MOTIVOS = {
 "1686427339913": "fora: fonte marcada Only_Step_2; a família autoimune entra pelo hla-familia",
 "1496697312223": "fora: fonte marcada Only_Step_2; o lactato da hipoperfusão entra pelo autoral hipovolemia-choque",
 "1500922191457": "fora: fonte marcada Only_Step_2; a amputação entra pelo 1462327570500",
 "1550626495694": "fora: fonte marcada Only_Step_2; o hiperosmolar sem cetonas entra pelo cad-x-ehh e pelo 1462327441833",
 "1502845294644": "fora: fonte marcada Only_Step_2; o potássio corporal baixo entra pelo autoral potassio",
 "1475364120802": "fora: resposta longa (frase inteira); a nefropatia entra pelo Kimmelstiel-Wilson e pelo micro × macro",
 "1584369552972": "fora: lacuna de 4 palavras; a lesão pré-renal entra pelo autoral pre-renal",
 "1475028568425": "fora: lacuna longa (H+/K+); a troca pela acidose entra no autoral potassio e no 1475028554589",
 "1502564341435": "fora: fonte marcada Only_Step_2; os sintomas da cetoacidose entram pelo autoral sintomas-cad",
 "1584134575365": "fora: a gordura que bloqueia a insulina no músculo entra pelo autoral com a figura do grupo (resistencia-figura)",
 "1462327341080": "fora: repete o potássio alto no DM1, coberto pelo 1462128459898 com o porquê",
 "1462128367235": "fora: resposta genérica (decreased) que colide com outras; o potássio entra pelo 1475028551112",
 "1476154090457": "fora: repete os corpos cetônicos do 1462327309654",
 "1462327189114": "fora: corte do TOTG, detalhe numérico; o diagnóstico entra por jejum e HbA1c",
 "1462327382493": "fora: tratamento da cetoacidose (conduta fora do pedido)",
 "1502414496794": "fora: tratamento da cetoacidose (conduta fora do pedido)",
 "1462327377004": "fora: mucormicose, complicação rara fora do caso",
 "1584374402105": "fora: pseudo-hiponatremia; o caso tem sódio alto pela perda de água",
}


def _call(a, **p):
    return json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:8765", json.dumps({"action": a, "version": 6, "params": p}).encode())))["result"]


def copias(nids):
    # notas criadas por esta própria corrida (journal addNote) não são "cópia de outra aula": senão o plano as trocaria por sh e a delta apagaria
    proprias = set()
    if (R / "journal.jsonl").exists():
        for l in (R / "journal.jsonl").read_text().splitlines():
            try:
                j = json.loads(l)
            except ValueError:
                continue
            if j.get("op") == "addNote" and j.get("nid"):
                proprias.add(j["nid"])
    out = {}
    for n in nids:
        r = [x for x in _call("findNotes", query=f'"tag:NEBLI::source::nid-{n}"') if x not in proprias]
        if r:
            out[n] = r[0]
    return out


if __name__ == "__main__":
    hy = [l.split(" | ")[0] for l in (R / "busca" / "hy-tema.txt").read_text().splitlines()]
    cop = copias(list(AK))
    (R / "busca" / "copias-nebli.json").write_text(json.dumps(cop, indent=1))
    dec = {}
    for n in hy:
        if n in AK and n in cop:
            dec[n] = f"fora: a cópia NEBLI viva {cop[n]} desta mesma nota é que entra na aula ({AK[n][3]}), preservando histórico"
        elif n in AK:
            dec[n] = "entra"
        else:
            dec[n] = MOTIVOS.get(n, FORA_TXT)
    secoes = json.loads((R / "busca" / "_secoes_tmp.json").read_text())["secoes"]
    (R / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": secoes, "decisoes": dec}, ensure_ascii=False, indent=1))
    print(len(hy), "HY;", sum(v == "entra" for v in dec.values()), "entram;", len(cop), "cópias vivas;", sum(1 for n in hy if n not in AK and n not in MOTIVOS), "fora genérico")
