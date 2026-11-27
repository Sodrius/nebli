"""Varredura dos HY 1–3 das seções de pneumonia, pneumococo, pneumócitos, surfactante, árvore respiratória, difusão, V/Q, hipóxia, curva da hemoglobina e ácido-base respiratório (busca/hy-tema.txt, 238 notas lidas em 21/11).
Critério de Davi (F-20261121-CLAUDE-01/02): visão geral do mecanismo, comparações e o que a prova cobra; tratamento só numa linha do organizador."""
import json, re, urllib.request
from pathlib import Path

R = Path(__file__).parent
# nid → (cod, bloco, lâmina, alvo, itens)
AK = {
 "1473707322300": ("A-aula", "B3", 10, "SDRA: barreira de difusão espessada", ["F4p15"]),
 "1473385008578": ("A-aula", "B3", 10, "desvio à direita descarrega mais O₂ no tecido", ["PRp12"]),
 "1473385207458": ("A-aula", "B3", 10, "pH alto desvia a curva à esquerda", ["PRp12"]),
 "1503185369445": ("A-aula", "B4", 5, "virulência do pneumococo: cápsula e protease de IgA", ["F4p22"]),
 "1503185859638": ("A-aula", "B4", 3, "pneumonia lobar e escarro cor de ferrugem: pneumococo", ["LV1", "L3a"]),
 "1475178187786": ("A-aula", "B5", 10, "pKa do bicarbonato é 6,1", ["F4p18"]),
 "1475178138461": ("A-aula", "B5", 10, "tampão funciona melhor a 1 unidade do pK (em sistema fechado)", ["F4p18"]),
 "1475178146449": ("V-pilar", "B5", 10, "bicarbonato e fosfato são os tampões extracelulares", ["L10a"]),
 "1475178204508": ("V-pilar", "B5", 10, "desoxi-hemoglobina é o principal tampão intracelular do sangue", ["L10a"]),
 "1475178170007": ("A-aula", "B5", 10, "o ácido do par bicarbonato é o CO₂", ["L10b"]),
 "1475178058540": ("V-pilar", "B5", 10, "CO₂ é ácido volátil", ["L10b"]),
 "1475178061443": ("A-aula", "B5", 8, "anidrase carbônica forma H₂CO₃", ["L8c"]),
 "1475203888674": ("V-pilar", "B5", 8, "acidose metabólica: cai o bicarbonato", ["L8c"]),
 "1475203892902": ("V-pilar", "B5", 8, "acidose metabólica compensa com hiperventilação", ["L8c"]),
 "1475203900994": ("A-aula", "B5", 8, "compensação respiratória é imediata", ["L8c"]),
 "1475203952057": ("V-pilar", "B5", 8, "acidose respiratória: hipoventilação retém CO₂", ["L8c", "L5c"]),
 "1475204002830": ("A-aula", "B5", 8, "CO₂ alto sobe o bicarbonato por ação de massa", ["L8c"]),
 "1475204013495": ("V-pilar", "B5", 8, "compensação renal é lenta", ["L8c"]),
 "1475204019349": ("V-pilar", "B5", 5, "alcalose respiratória: hiperventilação baixa o CO₂", ["L5a", "L8c"]),
 "1474426261606": ("A-aula", "B5", 5, "hipoxemia por V/Q causa hiperventilação e alcalose respiratória", ["L5a"]),
 "1474509476315": ("V-pilar", "B2", 7, "pneumócito I reveste 97% do alvéolo", ["F4p7"]),
 "1474509478829": ("A-aula", "B2", 7, "pneumócito I é fino para a difusão", ["F4p8"]),
 "1473289611174": ("V-pilar", "B2", 10, "pneumócito II produz surfactante", ["F4p7", "L10e"]),
 "1473289619233": ("V-pilar", "B2", 7, "pneumócito II regenera o epitélio", ["F4p7"]),
 "1486857214573": ("A-aula", "B2", 7, "corpos lamelares liberam surfactante", ["F4p8"]),
 "1473289622374": ("A-aula", "B2", 9, "macrófago alveolar limpa detritos e bactérias", ["L9e"]),
 "1473359937703": ("V-pilar", "B3", 10, "surfactante: fosfolípides que baixam a tensão superficial", ["L10e"]),
 "1473359947453": ("V-pilar", "B3", 10, "sem surfactante alvéolos pequenos colapsam (atelectasia)", ["F4p15", "L10e"]),
 "1473707428913": ("V-prova", "B3", 10, "surfactante impede o colapso após a expiração (prova, questão 13)", ["PRp9"]),
 "1473289461901": ("V-pilar", "B2", 9, "elevador mucociliar limpa o muco", ["F4p10", "L9e"]),
 "1473289454649": ("A-aula", "B2", 7, "cartilagem e caliciformes vão até os brônquios", ["F4p4"]),
 "1473289582577": ("A-aula", "B2", 7, "cílios terminam no bronquíolo respiratório", ["F4p4"]),
 "1473548811354": ("V-prova", "B4", 8, "aspiração vai mais ao pulmão direito (prova, questão 9)", ["PRp8b"]),
 "1473369029753": ("V-pilar", "B3", 9, "difusão proporcional à área", ["L9d"]),
 "1473369124027": ("V-pilar", "B3", 9, "difusão inversa à espessura", ["L9d", "L9b"]),
 "1473456958647": ("V-pilar", "B3", 9, "V/Q é ventilação alveolar sobre fluxo", ["L9c"]),
 "1473457064016": ("V-pilar", "B3", 9, "espaço morto: ventilado sem perfusão (V/Q infinito)", ["L9c"]),
 "1473457089774": ("V-pilar", "B3", 9, "shunt: perfundido sem ventilação (V/Q zero)", ["L9c"]),
 "1473457123360": ("V-prova", "B3", 9, "O₂ a 100% não corrige o shunt", ["F4p17", "PRp8"]),
 "1473457111077": ("A-aula", "B3", 9, "obstrução da via aérea gera shunt", ["PRp8"]),
 "1473466841624": ("V-pilar", "B6", 10, "hipóxia é queda da entrega de O₂ aos tecidos", ["L1a", "L10c"]),
 "1473466799950": ("V-pilar", "B6", 5, "hipoxemia é queda da PaO₂", ["L1a"]),
 "1473385014843": ("V-prova", "B3", 10, "efeito Bohr: CO₂ e acidez soltam O₂ da hemoglobina (prova, questão 23)", ["PRp12"]),
 "1473385001562": ("A-aula", "B3", 10, "desvio à direita = menos afinidade", ["PRp12"]),
 "1473385100104": ("A-aula", "B3", 10, "febre desvia a curva à direita", ["PRp12"]),
 "1473384984006": ("A-aula", "B6", 5, "curva plana entre 60 e 100 mmHg", ["F4p26"]),
 "1473548385834": ("V-pilar", "B4", 3, "pneumonia: murmúrio diminuído e macicez", ["L3c"]),
 "1473548392296": ("A-aula", "B4", 6, "pneumonia: febre, calafrios e leucocitose", ["L6a"]),
 "1473548398439": ("A-aula", "B4", 4, "pneumonia: taquipneia e dor pleurítica", ["L4c"]),
 "1473547676650": ("V-pilar", "B4", 8, "pneumonia é infecção do parênquima", ["L8b"]),
 "1473548355407": ("V-pilar", "B4", 3, "pneumonia surge quando a defesa falha", ["L3b", "LV3"]),
 "1473548378667": ("A-aula", "B4", 3, "escarro amarelo-esverdeado (pus) ou ferrugem (sangue)", ["L3a"]),
 "1473548408491": ("A-aula", "B4", 6, "diagnóstico: RX e Gram/cultura do escarro", ["L8b"]),
 "1473548523852": ("V-pilar", "B4", 4, "broncopneumonia: consolidação em placas em torno dos bronquíolos", ["LV1"]),
 "1473548530340": ("A-aula", "B4", 4, "broncopneumonia é multifocal e bilateral", ["L4e"]),
 "1473548430236": ("V-pilar", "B4", 3, "pneumonia lobar: lobo inteiro consolidado", ["LV1"]),
 "1473548436921": ("V-pilar", "B4", 8, "exsudato intra-alveolar com neutrófilos", ["L8a", "L10f"]),
 "1473548445520": ("A-aula", "B4", 3, "pneumonia lobar: pneumococo é o mais comum", ["LV1"]),
 "1473548462128": ("A-aula", "B4", 8, "hepatização vermelha", ["LV2"]),
 "1473548472722": ("A-aula", "B4", 8, "hepatização cinza", ["LV2"]),
 "1473548476620": ("A-aula", "B4", 8, "resolução com regeneração por pneumócito II", ["LV2"]),
 "1474503845229": ("V-pilar", "B4", 3, "consolidação: som brônquico e egofonia", ["L3c"]),
 "1474503849368": ("A-aula", "B4", 3, "consolidação: estertores crepitantes", ["L3c"]),
 "1474503857395": ("A-aula", "B4", 3, "consolidação: frêmito aumentado", ["L3c"]),
}
FORA_TXT = "fora: detalhe além da visão geral do mecanismo do caso respiratório (Davi, 21/11)"
MOTIVOS = {
 "1496528600710": "fora: fonte marcada Only_Step_2; o shunt da pneumonia entra pelos organizadores",
 "1473457119672": "fora: lacuna longa (sim, se o espaço morto < 100%); o contraste com o shunt entra no organizador shunt × espaço morto",
 "1473289531683": "fora: resposta visível na pergunta (zona respiratória); a árvore entra pelos cards de cartilagem e cílios",
 "1503185809494": "fora: fonte marcada Only_Step_2; o pneumococo como causa mais comum entra pelo autoral lavado-figura e pelo organizador",
 "1503186597699": "fora: tratamento (conduta fica numa linha do organizador do caso)",
 "1503185570647": "fora: morfologia lanceolada aos pares; o caso mostra cocos em cadeia e o card do lavado já identifica o germe",
 "1473466832973": "fora: repete o shunt refratário ao O₂ (1473457123360)",
 "1473466827229": "fora: gradiente alvéolo-arterial, detalhe além do caso",
 "1473466830217": "fora: gradiente alvéolo-arterial, detalhe além do caso",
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
