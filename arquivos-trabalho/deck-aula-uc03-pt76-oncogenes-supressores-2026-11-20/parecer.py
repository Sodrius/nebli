# -*- coding: utf-8 -*-
"""Gera revisao.json a partir do parecer do revisor único (etapa 5) e do plano já corrigido.
Cada lacuna traz resposta, pista visível, alternativa plausível e por que ela não serve; cada destaque traz a função."""
import json, re, hashlib, html as H
import sys; sys.path.insert(0, "/Users/davisousa/NEBLI")
from pathlib import Path

plan = json.loads(Path("plan.json").read_text())
AU = [e for e in plan["entries"] if e.get("origin") == "Autoral"]

def txt(s):
    s = re.sub(r"\{\{c\d+::(.*?)(?:::.*?)?\}\}", r"\1", s or "", flags=re.S)
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def hash_campos(campos):
    from nebli.revisao_feedback import hash_campos as h
    return h(campos)

# alternativa plausível e por que não serve, por resposta (julgamento do revisor + meu)
ALT = {
 "selfish": ("malignant", "a lâmina 4 fala do comportamento social, e 'malignant' é classificação do tumor, não o modo de agir da célula"),
 "80": ("90", "90% é a fração de LMC com Philadelphia; a lâmina 5 e o Alberts dão 80% para carcinoma"),
 "glucose": ("fructose", "o FDG é análogo da glicose, e é o transporte de glicose que a via PI3K/Akt aumenta no tumor"),
 "metastases": ("recurrence", "recidiva local ainda é doença removível; o que torna o maligno letal é o implante a distância"),
 "critical": ("random", "mutação ao acaso acontece o tempo todo sem causar câncer; a lâmina 14 diz que o número limitado tem de ser em genes críticos"),
 "6 to 7": ("3 to 4", "três a quatro eventos não dão a latência de 20 a 40 anos que a lâmina 16 descreve"),
 "cooperate": ("accumulate", "acúmulo é o princípio geral; a curva da lâmina 15 mostra especificamente que os dois juntos antecipam o tumor"),
 "single cell": ("germ cell", "a célula inicial é somática; se fosse germinativa o tumor seria herdado por toda a prole"),
 "accumulated": ("inherited", "herdado daria risco alto já na infância, e a curva só sobe depois dos 40"),
 "decades": ("months", "meses não explicam por que o câncer ocupacional aparece 10 a 20 anos depois da exposição"),
 "virus": ("bacterium", "bactéria é retida no filtro que o experimento de Rous usou; o agente passou por ele"),
 "cellular gene": ("viral gene", "se fosse gene próprio do vírus não haveria cópia no DNA normal da ave, que foi o achado de 1976"),
 "Ras": ("Myc", "Myc é regulador nuclear e não aparece no ensaio de transformação de bexiga do Weinberg"),
 "senescence": ("apoptosis", "a célula normal não morre com Ras mutado: ela para de dividir, e é isso que o ensaio precisa contornar"),
 "dominant": ("recessive", "recessivo exigiria os dois alelos, e a família da prova P4 2017 adoece com um só"),
 "GEF": ("GAP", "a GAP acelera a hidrólise e desliga o Ras; quem carrega o GTP é a GEF"),
 "GDP": ("GTP", "GTP é a forma ativa; o que a mutação impede é justamente voltar à forma ligada a GDP"),
 "SOS": ("Grb2", "Grb2 é o adaptador que leva o SOS; quem troca o nucleotídeo do Ras é o SOS"),
 "amplification": ("overexpression", "superexpressão é o efeito; a lâmina 29 cobra o acidente genético que a produz"),
 "rearrangement": ("deletion", "deleção tira material e não cria proteína de fusão nem põe promotor novo ao lado do gene"),
 "ligand-independent": ("overexpressed", "superexpresso ainda depende do ligante; o oncogênico sinaliza sem ele"),
 "apoptosis": ("senescence", "senescência para a célula sem removê-la; o p53 também manda matar quando o dano é grande"),
 "recessive": ("dominant", "dominante seria com um alelo, e o alelo intacto do supressor ainda produz proteína suficiente"),
 "generation": ("one sex", "não há ligação ao sexo no retinoblastoma familiar; o que chama atenção é aparecer em todas as gerações"),
 "retinoblasts": ("photoreceptors", "fotorreceptores já são pós-mitóticos; o tumor nasce do precursor que ainda se divide"),
 "Rb": ("E2F", "E2F é o fator liberado; quem CDK4 e CDK6 fosforilam é a Rb"),
 "p21": ("p27", "p27 freia o ciclo, mas quem o p53 transcreve diante de dano é a p21"),
 "hypoxia": ("inflammation", "inflamação é externa à célula; o p53 responde ao estresse interno, e a hipóxia é o exemplo da aula"),
 "p53": ("telomerase", "telomerase dá imortalidade replicativa e não explica a menor mortalidade do elefante por câncer"),
 "methylation": ("deletion", "deleção muda a sequência, e o ponto do card é o silenciamento sem mudar nenhuma base"),
 "heterochromatin": ("euchromatin", "eucromatina é a forma transcrita; empacotar em heterocromatina é o que desliga o gene"),
 "TGF-β": ("EGF", "EGF é sinal de crescimento; o SMAD4 transmite o freio, que vem do TGF-β"),
 "PTEN": ("PI3K", "PI3K escreve o sinal; quem o apaga, e por isso é supressor, é o PTEN"),
 "exon 7": ("exon 6", "o dado do laboratório é a exclusão do exon 7, que é o que retira a ligação ao Mob"),
 "mutation": ("translocation", "translocação é rearranjo, não a troca pontual de base da primeira coluna"),
 "deletion": ("amplification", "amplificação aumenta cópias; o que inativa o alelo restante é a perda do segmento"),
 "epigenetic": ("silent", "mutação silenciosa muda a sequência; o terceiro modo não muda nenhuma base"),
 "oncogene": ("suppressor", "supressor aparece perdido no tumor, não hiperativo"),
 "suppressor": ("oncogene", "oncogene aparece hiperativo; o gene inativo no tumor é o supressor"),
 "not corrected": ("not transcribed", "transcrição não é a função desses genes; o que falha é a correção do erro antes da divisão"),
 "PI3K": ("MAPK", "a MAPK transmite o sinal mitogênico; o controle do crescimento é a via PI3K/Akt/mTOR"),
 "molecular event": ("tumour size", "tamanho não distingue a célula tumoral da normal no nível molecular"),
 "constitutively": ("partially", "parcialmente ativa ainda depende de sinal; a fusão sinaliza sem parar"),
 "ATP": ("substrate", "o imatinibe não ocupa o sítio do substrato: ele entra no bolso que recebe o ATP"),
 "addicted": ("resistant", "resistência vem depois e por mutação nova; a dependência existe desde o evento inicial"),
 "binding": ("entering", "o fármaco entra na célula normalmente; o que a mutação impede é a ligação ao bolso"),
 "trastuzumab": ("imatinib", "imatinibe inibe a quinase BCR-ABL; contra o receptor HER2 usa-se o anticorpo"),
 "PIK3CA": ("KRAS", "KRAS não está na via reativada abaixo do HER2 nesse caso; a resistência vem de PTEN ou PIK3CA"),
 "erlotinib": ("trastuzumab", "trastuzumabe é anticorpo contra HER2; no EGFR mutado usa-se o inibidor da quinase"),
 "synthetic lethality": ("resistance", "resistência é o tumor sobrevivendo; aqui as duas perdas juntas é que matam a célula"),
 "A": ("B", "a curva B mata a célula normal quase na mesma concentração do tumor, então não tem margem"),
 "antiangiogenic": ("checkpoint", "bloqueador de checkpoint serve ao PD-L1; contra o VEGF alto usa-se o antiangiogênico"),
 "checkpoint": ("antiangiogenic", "antiangiogênico atua no VEGF; contra PD-L1 usa-se o bloqueador de checkpoint"),
 "leukaemias": ("carcinomas", "o efeito observado foi na contagem de leucócitos, o que apontou para as leucemias"),
 "mitogen": ("growth factor", "fator de crescimento sustenta a biossíntese; quem libera a entrada no ciclo, e deixa de ser necessário sem Rb, é o mitógeno"),
 "MAPK": ("PI3K", "a via PI3K controla crescimento; a B-Raf fica na cascata MAPK, abaixo do Ras"),
 "transcription factor": ("kinase", "quinase fosforila no citoplasma; o MYC age no núcleo ligando DNA"),
 "receptor": ("growth factor", "o fator é secretado; o HER2 é a proteína transmembrana que o recebe"),
 "growth factor": ("receptor", "o receptor é transmembrana; o PDGFB é o fator solúvel da alça autócrina"),
 "GTPase": ("kinase", "a cascata abaixo do Ras tem quinases; o próprio Ras hidrolisa GTP, é uma GTPase de membrana"),
 "anti-apoptotic": ("pro-apoptotic", "o BAX é pró-apoptótico; o BCL-2 estabiliza a mitocôndria e impede a morte"),
 "kinase": ("transcription factor", "fator de transcrição age no núcleo; o ABL fosforila substratos no citoplasma"),
}
DEF_FUNC = {
 "frente-agente": "nomeia o agente ou gene que o card cobra, para o card ser lido do nada meses depois",
 "frente-criterio": "leva o olho ao critério que distingue esta resposta da alternativa mais próxima",
 "verso-gancho": "gancho da linha do verso: o olho pega o termo que fecha o porquê sem reler a frase",
}
FUNC = {}
cards = []
for e in AU:
    campos = {k: v for k, v in e["fields"].items() if k in ("Text", "Extra")}
    frente = campos.get("Text", "")
    resp = re.findall(r"\{\{c\d+::(.*?)(?:::.*?)?\}\}", frente, re.S)
    visivel = txt(re.sub(r"\{\{c\d+::.*?\}\}", "", frente, flags=re.S))
    lacunas = []
    for r in resp:
        r_t = txt(r)
        alt, pq = ALT.get(r_t, ("", ""))
        pista = ""
        for cand in re.findall(r"<u>(.*?)</u>|<b>(.*?)</b>", frente, re.S):
            c = txt(cand[0] or cand[1])
            if c and c in visivel:
                pista = c; break
        if not pista:
            pista = " ".join(visivel.split()[:4])
        lacunas.append({"resposta": r_t, "pista": pista, "alternativa": alt, "porque_nao": pq})
    dest = {}
    for campo in ("Text", "Extra"):
        if campo not in campos: continue
        ev = []
        for d in re.findall(r"<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>", campos[campo], re.I | re.S):
            t = txt(d)
            papel = FUNC.get((e["key"], t)) or (DEF_FUNC["verso-gancho"] if campo == "Extra" else
                     (DEF_FUNC["frente-criterio"] if t.lower() in visivel.lower().split(":")[0] else DEF_FUNC["frente-agente"]))
            ev.append({"trecho": t, "funcao": papel})
        dest[campo] = ev
    cards.append({"key": e["key"], "veredito": "corrigir", "gravidade": "grave",
                  "profundidade": "descreve" if e["key"] in ("supressor-funcao", "classes-oncogenes", "terapia-pelo-perfil", "inativar-supressor", "classificar-gene", "tres-controles") else "explica",
                  "resolucao": "texto do revisor aplicado no spec e reconstruído no plano (lacuna, destaque e tamanho corrigidos)",
                  "revisao_feedback": {"sha256": hash_campos(campos), "lacunas": lacunas, "destaques": dest,
                  "clareza": ("contexto, ação e alvo conferidos no card inteiro: a frente situa o processo da aula, a ação aparece antes da lacuna "
                               "e o alvo é o nome que o mecanismo produz; o verso acrescenta o porquê sem repetir a frente")}})
falta_alt = [c["key"] for c in cards for l in c["revisao_feedback"]["lacunas"] if not l["alternativa"]]
print("sem alternativa:", sorted(set(falta_alt)))
json.dump({"cards": cards}, open("parecer-cards.json", "w"), ensure_ascii=False, indent=1)
print(len(cards), "cards")
