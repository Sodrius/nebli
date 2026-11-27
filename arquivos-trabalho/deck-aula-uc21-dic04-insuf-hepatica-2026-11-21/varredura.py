"""Varredura dos HY 1–3 das 22 seções de fígado (busca/hy-tema.txt, 91 notas lidas em 21/11).
Critério de Davi (F-20261121-CLAUDE-01): visão geral do mecanismo e comparações; tratamento e detalhe laboratorial ficam fora."""
import json, re, urllib.request
from pathlib import Path

R = Path(__file__).parent
# nid → (cod, bloco, lâmina, alvo, itens)
AK = {
 "1475204055693": ('A-aula', 'B7', 13, 'compensação respiratória esperada pela fórmula de Winter', ['L9a']),
 "1476583592918": ('A-aula', 'B2', 13, 'vitamina B6 na transaminação', ['L13a']),
 "1576690231792": ("A-aula", "B6", 2, "IC direita causa ascite por hipertensão portal pós-hepática", ["LV5"]),
 "1486770898373": ("A-aula", "B6", 8, "varizes: atalho entre gástrica esquerda e ázigos", ["L8a", "F2p10"]),
 "1486522637384": ("V-pilar", "B3", 10, "cirrose = fibrose em faixas com nódulos de regeneração", ["L10a", "L1a"]),
 "1486522654540": ("V-pilar", "B3", 10, "a fibrose vem do TGF-β das células estreladas", ["LV4", "L10b"]),
 "1486522667060": ("A-aula", "B6", 2, "cirrose se complica com hipertensão portal", ["F2p8"]),
 "1486522670366": ("A-aula", "B5", 6, "a cirrose eleva as duas bilirrubinas", ["L6a"]),
 "1486591387909": ("A-aula", "B7", 6, "fosfatase alcalina sobe na colestase", ["L6c"]),
 "1486591392171": ("A-aula", "B7", 6, "gama-GT sobe no fígado e nas vias biliares, não no osso", ["L6c"]),
 "1521424292009": ("A-aula", "B3", 14, "balonização = hepatócito inchado e vazio", ["L14a"]),
 "1486522744760": ("A-aula", "B4", 4, "sinais cutâneos da cirrose", ["L4a", "L5a"]),
 "1486522750998": ("V-pilar", "B4", 4, "o estrogênio sobe na cirrose", ["L4a", "LV2"]),
 "1486522758122": ("V-prova", "B4", 4, "estrogênio dá spiders e eritema palmar", ["L4a", "LV2"]),
 "1486522762686": ("A-aula", "B4", 4, "estrogênio dá ginecomastia e atrofia testicular", ["L4a"]),
 "1486522771132": ("V-pilar", "B4", 12, "coagulopatia por menos síntese de fatores", ["L12a", "F2p11", "L6b"]),
 "1486591400578": ("A-aula", "B4", 12, "TP alargado na doença hepática avançada", ["L12a"]),
 "1486591413282": ("A-aula", "B6", 4, "plaquetas caem na hipertensão portal (hiperesplenismo)", ["L4c"]),
 "1486522695665": ("V-pilar", "B4", 3, "encefalopatia pela amônia sérica", ["L3a", "F2p12", "L12b"]),
 "1486522702734": ("V-prova", "B4", 4, "encefalopatia e asterixis", ["L4d"]),
 "1486522711455": ("V-prova", "B4", 8, "mais produção de amônia (proteína, sangue no intestino) precipita a encefalopatia", ["L8d"]),
 "1486522717354": ("A-aula", "B4", 8, "menos remoção de amônia (insuficiência renal) precipita a encefalopatia", ["L8d"]),
 "1486522673379": ("V-prova", "B6", 2, "cirrose é a causa mais comum de hipertensão portal", ["L2a", "LV5"]),
 "1486522676151": ("A-aula", "B6", 2, "trombose da porta e Budd-Chiari também causam hipertensão portal", ["LV5"]),
 "1486522681611": ("V-pilar", "B6", 4, "hipertensão portal causa ascite", ["L4b", "L11d"]),
 "1486522684741": ("V-pilar", "B6", 8, "shunts portossistêmicos: varizes esofágicas, gástricas, retais e cabeça de medusa", ["L8a", "F2p10", "L4b"]),
 "1486522690115": ("A-aula", "B6", 4, "esplenomegalia congestiva e hiperesplenismo", ["L4c"]),
 "1486522767302": ("A-aula", "B4", 6, "edema periférico pela hipoalbuminemia", ["L6b"]),
 "1581190590300": ("A-aula", "B3", 11, "hipoglicemia de jejum na cirrose", ["L11b", "F2p15"]),
 "1486522786197": ("A-aula", "B3", 3, "álcool é a causa mais comum de doença hepática no Ocidente", ["L3d"]),
 "1486591396296": ("A-aula", "B3", 6, "gama-GT alta se associa ao álcool", ["L6c"]),
 "1486522804267": ("A-aula", "B3", 10, "esteatose é macrovesicular", ["L10a"]),
 "1486522811003": ("V-prova", "B3", 10, "esteatose é reversível com abstinência", ["L10a"]),
 "1486522813431": ("A-aula", "B3", 10, "hepatite alcoólica: hepatócito inchado, necrose e neutrófilos", ["L10a", "L14a"]),
 "1486522818318": ("V-prova", "B3", 14, "corpúsculos de Mallory: queratina danificada", ["L14b"]),
 "1486522822101": ("V-pilar", "B3", 11, "o acetaldeído medeia a lesão", ["L11a", "F2p16"]),
 "1486522828840": ("V-prova", "B3", 6, "hepatite alcoólica com AST > ALT", ["L6c", "F2p16"]),
 "1486522380118": ("A-aula", "B5", 4, "icterícia aparece primeiro na esclera", ["L3b"]),
 "1486522390591": ("A-aula", "B5", 3, "icterícia com bilirrubina acima de ~2,5 mg/dL", ["L3b"]),
 "1486522549639": ("V-pilar", "B5", 3, "urina escura pela bilirrubina conjugada", ["L3b", "L11c"]),
 "1486522563815": ("A-aula", "B5", 11, "fezes claras na icterícia obstrutiva", ["L11c"]),
 "1476667635005": ("A-aula", "B5", 11, "heme → biliverdina pela heme oxigenase no macrófago", ["L11c"]),
 "1476669544873": ("V-pilar", "B5", 11, "bilirrubina não conjugada circula ligada à albumina", ["L11c"]),
 "1476669552837": ("V-pilar", "B5", 11, "o fígado conjuga pela UDP-glucuronosiltransferase", ["L6a", "L11c"]),
 "1476669559297": ("A-aula", "B5", 11, "a conjugada sai na bile e vira urobilinogênio", ["L11c"]),
 "1476669563594": ("A-aula", "B5", 11, "estercobilina dá a cor marrom das fezes", ["L11c"]),
 "1476669576211": ("V-prova", "B5", 11, "não conjugada é insolúvel em água", ["L11c"]),
 "1476669579159": ("V-prova", "B5", 11, "conjugada é solúvel em água", ["L3b", "L11c"]),
 "1486776332176": ("A-aula", "B2", 10, "Kupffer = macrófagos dos sinusoides", ["L10b", "F2p1"]),
 "1486776364876": ("A-aula", "B2", 10, "zona I = periportal", ["L10e"]),
 "1486776374938": ("A-aula", "B2", 10, "zona III = centrolobular", ["L10e"]),
 "1486776390497": ("A-aula", "B2", 10, "isquemia atinge primeiro a zona III", ["F2p17"]),
 "1486776394241": ("A-aula", "B3", 14, "citocromo P-450 está na zona III", ["L14b"]),
 "1486776403243": ("V-prova", "B3", 14, "hepatite alcoólica na zona III", ["L14b"]),
 "1486775502282": ("V-pilar", "B2", 10, "tríade portal: ducto biliar, artéria hepática e veia porta", ["L10e"]),
 "1486776242882": ("A-aula", "B2", 10, "o sangue corre da tríade para a veia central", ["L10e"]),
 "1486776248771": ("A-aula", "B2", 10, "a bile corre da veia central para a tríade", ["L10e", "F2p2"]),
 "1486776347708": ("A-aula", "B2", 10, "estreladas no espaço de Disse guardam vitamina A", ["L10b", "L10d"]),
 "1486776353051": ("V-pilar", "B3", 10, "estrelada ativada produz matriz", ["LV4", "L10b"]),
}
SH = {}
FORA_TXT = "fora: detalhe além da visão geral do mecanismo do caso (Davi, 21/11)"
MOTIVOS = {
 "1546272011259": "fora: fonte com tag Only_Step_2; o corte 1,1 e o mecanismo vão no autoral gasa",
 "1550761848902": "fora: fonte marcada só Step 2 (only_step2); a definição do GASA vai no autoral gasa",
 "1580917307640": "fora: lacuna longa do AnKing; a zona III do álcool entra pelo 1486776403243",
 "1486522543509": "fora: resposta visível na pergunta (não conjugada ou conjugada); a obstrutiva entra pelo organizador dos três tipos",
 "1486522395177": "fora: resposta visível na pergunta (não conjugada ou conjugada); a icterícia hemolítica entra pelo organizador dos três tipos e pelo card RN × cirrótico",
 "1486522708305": "fora: resposta visível na pergunta (reversível ou irreversível); a reversibilidade fica no card do sangue → amônia",
 "1461634662371": "fora: tratamento da encefalopatia (rifaximina, neomicina)",
 "1461634642138": "fora: tratamento da encefalopatia (lactulose)",
 "1461634655914": "fora: mecanismo do tratamento (lactulose), farmacologia",
 "1486771318902": "fora: TIPS é tratamento, além do caso",
 "1486591406864": "fora: repete a plaquetopenia, que entra pelo card da hipertensão portal",
 "1581188859654": "fora: cálcio sérico na cirrose, detalhe laboratorial",
 "1581190799155": "fora: vitamina D na cirrose, detalhe",
 "1581190905795": "fora: potássio na cirrose, detalhe",
 "1581190994920": "fora: sódio na cirrose, detalhe laboratorial",
 "1486522799728": "fora: repete esteatose macrovesicular (1486522804267)",
 "1486522825676": "fora: hepatomegalia dolorosa da hepatite alcoólica, o paciente tem fígado pequeno",
 "1580914799721": "fora: IL-8 e neutrófilos, detalhe molecular",
 "1584909513781": "fora: repete que as duas bilirrubinas sobem (1486522670366)",
 "1486519322563": "fora: definição trivial de icterícia",
 "1486522403872": "fora: urobilinogênio urinário na hemólise, detalhe",
 "1486522534230": "fora: causas de obstrução biliar, além do caso",
 "1486522541319": "fora: tumores que obstruem a via biliar, além do caso",
 "1486522556268": "fora: urobilinogênio na obstrução, detalhe",
 "1486522566796": "fora: prurido por ácidos biliares, detalhe",
 "1486522573745": "fora: xantomas, detalhe",
 "1486522580002": "fora: esteatorreia, detalhe",
 "1525899000205": "fora: razões numéricas de bilirrubina, detalhe",
 "1525899048575": "fora: razões numéricas de bilirrubina, detalhe",
 "1476669535017": "fora: repete a formação da não conjugada no macrófago",
 "1476669538969": "fora: repete a formação da não conjugada no macrófago",
 "1476669549324": "fora: repete a captação pelo fígado, coberta pela conjugação",
 "1486776378880": "fora: zona I na hepatite viral, outra doença",
 "1486776382915": "fora: zona I em toxinas ingeridas, detalhe",
 "1486776399210": "fora: lista de toxinas da zona III, detalhe; o álcool entra pelo 1486776403243",
 "1486776254440": "fora: repete o lóbulo (veia central), coberto pela tríade",
 "1486776257809": "fora: repete o lóbulo (tríades nos cantos), coberto pela tríade",
 "1486776358379": "fora: repete a estrelada como fonte de fibrose (1486776353051)",
 "1580917307640x": "",
}
MOTIVOS.pop("1580917307640x")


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
