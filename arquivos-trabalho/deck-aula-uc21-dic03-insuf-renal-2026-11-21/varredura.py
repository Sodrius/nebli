"""Varredura dos HY 1–3 das 24 seções renais (busca/hy-tema.txt, 167 notas lidas em 21/11).
Critério de Davi (F-20261121-CLAUDE-01): visão geral do mecanismo e comparações; número de índice urinário e detalhe de Step ficam fora."""
import json, re, urllib.request
from pathlib import Path

R = Path(__file__).parent
# nid → (cod, bloco, lâmina, alvo, itens)
AK = {
 "1475713391833": ('A-aula', 'B5', 6, 'Definição morfológica com imagens de dilatação da pelve e dos cálices. Abra a mídia e preserve os painéis. Complementa o card aplicado ao caso, cujo ultrassom não traz a imagem de uma obstrução.', ['L6f', 'F2p13']),
 "1475196572668": ('A-aula', 'B7', 9, 'Mostra como o fosfato capta prótons no néfron distal. A nova pergunta de carga diária distingue número e formas, sem repetir a reação.', ['F5p14', 'F5p15', 'F2p12']),
 "1475204047599": ('A-aula', 'B7', 6, 'Fórmula de Winters com teste de distúrbio misto no Extra, diretamente útil para prova Q21 e para a pergunta 7c. Preservar os dois irmãos originais e a imagem.', ['L6d']),
 "1475376588139": ("V-prova", "B3", 9, "LES faz glomerulonefrite proliferativa difusa", ["L9a", "F2p7"]),
 "1475376597881": ("A-aula", "B3", 9, "alças em arame na nefrite lúpica", ["F2p8"]),
 "1475376608583": ("V-prova", "B3", 9, "imunofluorescência granular na nefrite lúpica", ["F2p14", "L7a"]),
 "1475376612128": ("A-aula", "B3", 9, "imunocomplexos subendoteliais na nefrite lúpica", ["F2p8"]),
 "1572901198239": ("A-aula", "B3", 9, "IgG e anti-DNA dupla-hélice depositam no subendotélio", ["F2p8", "L9a"]),
 "1475376381122": ("V-pilar", "B4", 2, "nefrítica = inflamação e sangramento glomerular", ["L2a", "F5p28"]),
 "1475376384474": ("V-prova", "B4", 2, "nefrítica com proteinúria < 3,5 g/dia", ["L2a", "L6b"]),
 "1475376387061": ("A-aula", "B4", 3, "nefrítica reduz a diurese (oligúria)", ["L3b", "F5p25"]),
 "1475376389469": ("A-aula", "B4", 6, "nefrítica sobe ureia e creatinina", ["L6c"]),
 "1475376396532": ("V-prova", "B6", 3, "retenção de sal na nefrítica: edema periorbitário e hipertensão", ["L3b", "L3c"]),
 "1475376399619": ("V-prova", "B4", 6, "hematúria e cilindros hemáticos na nefrítica", ["L6a", "F2p6"]),
 "1475376406771": ("V-pilar", "B3", 9, "imunocomplexo ativa complemento (C5a) na nefrítica", ["F5p23"]),
 "1475713376048": ("A-aula", "B4", 2, "nefrítica rompe a membrana basal", ["F3p31", "F2p10"]),
 "1475376520112": ("A-aula", "B4", 7, "GN rapidamente progressiva: falência em dias a semanas", ["LV3", "L7c"]),
 "1475376529252": ("A-aula", "B4", 7, "crescentes no espaço de Bowman", ["LV3"]),
 "1475376486636": ("A-aula", "B3", 9, "IF granular na GN pós-estreptocócica", ["F5p20"]),
 "1475376498638": ("V-prova", "B3", 9, "humps subepiteliais na GN pós-estreptocócica", ["F5p22"]),
 "1503090778251": ("A-aula", "B4", 3, "urina cor de coca-cola e edema facial", ["F5p20", "L3c"]),
 "1475713367636": ("A-aula", "B3", 7, "proliferativo = glomérulo hipercelular", ["L7b"]),
 "1475354642973": ("V-pilar", "B4", 2, "nefrótica: proteinúria > 3,5 g/dia", ["L2a", "L6b"]),
 "1475363769043": ("V-pilar", "B4", 2, "nefrótica: hipoalbuminemia e edema com cacifo", ["L2a"]),
 "1475375262667": ("V-pilar", "B4", 2, "nefrótica: lesão do podócito rompe a barreira de carga", ["F2p9", "F3p31"]),
 "1475363783582": ("R-detalhe", "B4", 2, "nefrótica: urina espumosa com cilindros gordurosos", ["L2a"]),
 "1474763419291": ("V-pilar", "B2", 8, "barreira filtra por tamanho e carga", ["F2p5", "L8d"]),
 "1474763422931": ("A-aula", "B2", 8, "endotélio fenestrado na barreira", ["L8d"]),
 "1474763437090": ("A-aula", "B2", 8, "podócitos com pedicelos na barreira", ["F2p4"]),
 "1474763455361": ("V-pilar", "B2", 8, "heparan sulfato = barreira de carga negativa", ["F2p3", "F2p5"]),
 "1474763473389": ("V-prova", "B2", 9, "perder a carga da barreira causa proteinúria", ["F2p9", "L9b"]),
 "1474763655156": ("A-aula", "B2", 8, "TFG normal ~100 mL/min", ["F5p10"]),
 "1474763658246": ("A-aula", "B2", 12, "creatinina estima a TFG", ["L12a"]),
 "1474763662554": ("A-aula", "B2", 12, "depuração de creatinina superestima a TFG (secreção tubular)", ["L12a", "PRp14"]),
 "1525565689288": ("V-prova", "B2", 11, "TFG à metade dobra a creatinina", ["L11c", "PRp14", "F5p13"]),
 "1476233142595": ("A-aula", "B5", 12, "estágios da DRC pela TFG", ["F2p21"]),
 "1475704284898": ("V-pilar", "B6", 11, "pressão baixa faz as células JG liberarem renina", ["L11b", "F2p17"]),
 "1475704353903": ("A-aula", "B6", 11, "menos Na⁺ na mácula densa libera renina", ["L11b", "PRp14b"]),
 "1475704392767": ("A-aula", "B6", 11, "simpático libera renina", ["L11b"]),
 "1475704409635": ("A-aula", "B6", 11, "angiotensina II contrai o músculo liso vascular", ["F2p17"]),
 "1475704416680": ("A-aula", "B6", 11, "angiotensina II libera ADH", ["F2p17"]),
 "1475704424077": ("A-aula", "B6", 11, "ANP e BNP contrabalançam o SRAA", ["F2p17"]),
 "1475704434755": ("V-pilar", "B6", 11, "aldosterona regula volume e Na⁺ do extracelular", ["F2p17", "L10a"]),
 "1522528763868": ("A-aula", "B6", 11, "angiotensina II dá sede", ["F2p17"]),
 "1487815313912": ("V-pilar", "B3", 9, "LES é hipersensibilidade tipo III", ["L9a"]),
 "1487815322485": ("A-aula", "B1", 3, "características do LES (RASH OR PAIN)", ["L3a"]),
 "1487815326299": ("V-prova", "B1", 3, "eritema malar fotossensível no LES", ["L3a", "L4a"]),
 "1487815347337": ("A-aula", "B3", 6, "anti-DNA dupla-hélice e anti-Sm são específicos", ["L6e"]),
 "1487815356381": ("A-aula", "B3", 9, "C3 e C4 baixos no LES", ["F5p23"]),
 "1581890934727": ("V-pilar", "B3", 9, "autoanticorpo + antígeno ativam o complemento clássico no LES", ["L9a", "F5p23"]),
 "1475348251414": ("V-pilar", "B5", 6, "marca da lesão renal aguda: azotemia e oligúria", ["L7c"]),
 "1475353363846": ("A-aula", "B5", 6, "azotemia = ureia e creatinina altas", ["LV2"]),
 "1574168422150": ("V-prova", "B5", 6, "LRA pré, intra ou pós-renal sobe creatinina e/ou cai a diurese", ["L2b"]),
 "1475353660130": ("A-aula", "B5", 6, "intrarrenal menos comum por glomerulonefrite aguda", ["F2p6"]),
 "1475353493333": ("A-aula", "B5", 6, "intrarrenal mais comum: necrose tubular aguda", ["L2b"]),
 "1475353417930": ("V-prova", "B5", 6, "pós-renal: obstrução abaixo do rim", ["L2b", "F2p13"]),
 "1475353367528": ("V-prova", "B5", 6, "pré-renal: fluxo renal baixo (IC, hipotensão)", ["L2b", "LV1"]),
 "1474763665591": ("A-aula", "B5", 6, "contração de volume reduz perfusão e TFG (pré-renal)", ["LV1"]),
 "1475453501355": ("A-aula", "B5", 6, "rim terminal é pequeno", ["L6f", "F2p21"]),
 "1475453356821": ("A-aula", "B5", 12, "DRC: diabetes, hipertensão, glomerulopatia", ["F2p21"]),
 "1475453429411": ("V-pilar", "B7", 6, "falência renal causa acidose metabólica", ["L6d"]),
 "1475453432035": ("A-aula", "B5", 7, "consequências da falência renal (MAD HUNGER)", ["L1a", "LV2"]),
 "1475453434812": ("V-prova", "B7", 7, "falência renal causa hipercalemia", ["PRp13"]),
 "1475453437333": ("V-prova", "B6", 3, "retenção de sal e água: hipertensão, IC e edema pulmonar", ["L3d", "F2p16"]),
 "1577123152448": ("A-aula", "B5", 12, "hipertensão crônica faz nefroesclerose e DRC, que piora a hipertensão", ["PRp9"]),
 "1475453378032": ("V-pilar", "B5", 7, "uremia = síndrome clínica da azotemia", ["LV2"]),
 "1475453397652": ("A-aula", "B5", 7, "uremia causa pericardite", ["LV2"]),
 "1475453400568": ("A-aula", "B5", 7, "uremia causa disfunção plaquetária", ["LV2"]),
 "1475453406023": ("A-aula", "B5", 7, "uremia causa encefalopatia com asterixis", ["LV2"]),
 "1475196555715": ("V-pilar", "B7", 6, "H⁺ fixo sai como acidez titulável e NH₄⁺", ["F5p14", "F2p12"]),
 "1475196558711": ("A-aula", "B7", 6, "acidez titulável nas células intercaladas α do distal e coletor", ["F5p14"]),
 "1475196577241": ("V-prova", "B7", 6, "cada H⁺ como acidez titulável gera um HCO₃⁻ novo", ["F5p15", "F5p14"]),
}
SH = {}
FORA_TXT = "fora: detalhe além da visão geral do mecanismo do caso (Davi, 21/11)"
MOTIVOS = {
 "1475196572668": "fora: química do fosfato urinário, detalhe; a acidez titulável entra pelo autoral (revisor)",
 "1474763464102": "fora: pergunta sim/não da barreira, coberta pelo organizador da barreira (revisor)",
 "1474763460382": "fora: pergunta sim/não da barreira, coberta pelo organizador da barreira (revisor)",
 "1475713361972": "fora: definição de difuso (> 50%), detalhe de nomenclatura (revisor)",
 "1487815304836": "fora: demografia do LES, detalhe além do mecanismo (revisor)",
 "1574107810411": "fora: lacuna longa (frase inteira); os estágios da DRC pela TFG entram pelo 1476233142595",
 "1475376412860": "fora: lacuna longa do AnKing; a GN pós-estreptocócica após impetigo ou faringite entra pelo autoral GN pós × lúpica",
 "1475353421137": "fora: resposta visível na pergunta (unilateral ou bilateral); a pós-renal entra pelo organizador pré/intra/pós",
 "1475376445664": "fora: repete a resposta (hiper-) do card de hipercalemia; a GN pós-estreptocócica hipercelular entra pelo autoral GN pós × lúpica",
 "1475376514149": "fora: repete a resposta (diminuído) do 1487815356381, que já dá o complemento baixo",
 "1475196497017": "fora: repete a resposta (não) do 1474763460382; a reabsorção de bicarbonato entra pelo autoral da acidez titulável",
 "1475363777148": "fora: repete a resposta (hiper-) de outros cards; a hiperlipidemia nefrótica fica no verso do organizador nefrítica × nefrótica",
 "1574099196347": "fora: fonte marcada Only_Step_2 (regra: não entra); a definição de DRC entra pelo autoral aguda × crônica",
 "1487815342464": "fora: fonte marcada Only_Step_2 (regra: não entra); o FAN entra pelo card de especificidade",
 "1475713341830": "fora: fonte marcada Only_Step_2 (regra: não entra); cilindro hemático entra pelo 1475376399619",
 "1572910989983": "fora: repete a resposta (RPGN) do 1475376520112; o crescente entra pelo 1475376529252",
 "1475376402452": "fora: repete a resposta (hiper-) do 1475363777148; a biópsia hipercelular entra pelo card da HE da paciente",
 "1475353391644": "fora: repete a resposta (aumentado) do 1475376389469; a pré-renal entra pelo organizador pré/intra/pós",
 "1475376595559": "fora: epidemiologia (causa de morte), não mecanismo",
 "1475376614336": "fora: repete o imunocomplexo IgG da nefrite lúpica (1572901198239)",
 "1572910579709": "fora: lista de GN que evoluem para RPGN, detalhe além do caso",
 "1572911199883": "fora: conduta (corticoide IV)",
 "1475376417766": "fora: proteína M e SpeB, detalhe de microbiologia",
 "1475376433919": "fora: repete edema periorbitário da nefrítica (1475376396532)",
 "1475376436296": "fora: repete a hipertensão da nefrítica (1475376396532)",
 "1475376496099": "fora: repete a IF granular (1475376486636)",
 "1475376503087": "fora: conduta (tratamento de suporte), não mecanismo",
 "1475376509836": "fora: número epidemiológico",
 "1572897100639": "fora: repete hipercelularidade da GN pós-estreptocócica",
 "1475363772593": "fora: complicação nefrótica além do caso (infecção)",
 "1475363774930": "fora: complicação nefrótica além do caso (trombose)",
 "1475713346285": "fora: sinal de microscopia (cruz de Malta), detalhe",
 "1523409710031": "fora: complicação nefrótica além do caso",
 "1572791580176": "fora: complicação nefrótica além do caso",
 "1474763431029": "fora: repete a membrana basal (coberta pelo heparan sulfato e pelo autoral da barreira)",
 "1474763450879": "fora: resposta sim/não que repete a barreira a proteínas",
 "1474763467088": "fora: repete perda de carga na nefrótica (1475375262667)",
 "1474763614010": "fora: inulina, detalhe de fisiologia além do caso",
 "1474763631111": "fora: equação de depuração, detalhe além do caso",
 "1575660680597": "fora: idade × TFG, detalhe farmacológico",
 "1475704406483": "fora: betabloqueador, tratamento",
 "1475704420146": "fora: barorreflexo da angiotensina II, detalhe",
 "1475704431337": "fora: ADH e osmolaridade, outra aula",
 "1467927138618": "fora: anti-Sm já entra pelo card de especificidade (1487815347337)",
 "1475363908883": "fora: nefrótica membranosa do LES, a paciente é nefrítica",
 "1478995270283": "fora: anemia hemolítica do LES, além do caso",
 "1478995272978": "fora: anemia hemolítica do LES, além do caso",
 "1487815310898": "fora: epidemiologia (etnia), não mecanismo",
 "1487815316366": "fora: deficiência de complemento, detalhe",
 "1487815322484": "fora: versão longa do mnemônico; entra a nota irmã 1487815322485",
 "1487815375221": "fora: antifosfolípide, além do caso",
 "1487815385610": "fora: anticoagulante lúpico, além do caso",
 "1487815392099": "fora: anticoagulante lúpico, além do caso",
 "1487815405384": "fora: antifosfolípide, além do caso",
 "1487815411348": "fora: antifosfolípide, além do caso",
 "1503258860482": "fora: lúpus por droga, além do caso",
 "1521932145933": "fora: manifestações cardiovasculares do LES, além do caso",
 "1553188264445": "fora: neurolúpus, além do caso",
 "1587318818148": "fora: dermatopatologia, detalhe",
 "1475353522953": "fora: índice urinário (FENa) da NTA, detalhe numérico",
 "1475353531539": "fora: osmolalidade urinária, detalhe numérico",
 "1475353542027": "fora: sódio urinário, detalhe numérico",
 "1475353423739": "fora: repete que a TFG cai (coberto)",
 "1475353426552": "fora: razão ureia/creatinina, detalhe numérico",
 "1475353441259": "fora: índice urinário, detalhe numérico",
 "1475353449001": "fora: índice urinário, detalhe numérico",
 "1475353462486": "fora: índice urinário, detalhe numérico",
 "1475353473389": "fora: índice urinário, detalhe numérico",
 "1475353480624": "fora: índice urinário, detalhe numérico",
 "1475353488376": "fora: índice urinário, detalhe numérico",
 "1474763667904": "fora: repete que a pré-renal sobe ureia e creatinina",
 "1475353373738": "fora: repete a TFG baixa",
 "1475353377699": "fora: reabsorção de ureia, detalhe numérico da razão",
 "1475353380175": "fora: detalhe da razão ureia/creatinina",
 "1475353382499": "fora: razão normal, detalhe numérico",
 "1475353385337": "fora: razão > 20, detalhe numérico",
 "1475353394787": "fora: FENa, detalhe numérico",
 "1475353404759": "fora: osmolalidade urinária, detalhe numérico",
 "1475353413358": "fora: sódio urinário, detalhe numérico",
 "1475453432034": "fora: versão longa do mnemônico; entra a irmã 1475453432035",
 "1475453498841": "fora: tratamento (diálise e transplante), não mecanismo",
 "1475453503432": "fora: cistos do rim dialítico, além do caso",
 "1475453511065": "fora: carcinoma em rim dialítico, além do caso",
 "1574109298595": "fora: estenose de artéria renal, além do caso",
 "1475453375270": "fora: repete a definição de falência renal",
 "1475453422378": "fora: sintomas GI da uremia, lista de detalhe",
 "1475453425482": "fora: cristais de ureia na pele, detalhe",
 "1574094661281": "fora: prurido urêmico, detalhe",
 "1475196487814": "fora: transportadores basolaterais do HCO₃⁻, detalhe",
 "1475196505087": "fora: saturação do HCO₃⁻, detalhe",
 "1475196511133": "fora: efeito do volume sobre o HCO₃⁻, detalhe",
 "1475196524399": "fora: efeito do volume sobre o HCO₃⁻, detalhe",
 "1475196534698": "fora: angiotensina II e HCO₃⁻, detalhe",
 "1475196542262": "fora: compensação renal de distúrbio respiratório, outra aula",
 "1475196548894": "fora: compensação renal de distúrbio respiratório, outra aula",
 "1475196564387": "fora: bombas da célula intercalada, detalhe",
 "1475196569576": "fora: aldosterona na H⁺-ATPase, detalhe",
 "1475196585261": "fora: tampão e pK, detalhe",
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
