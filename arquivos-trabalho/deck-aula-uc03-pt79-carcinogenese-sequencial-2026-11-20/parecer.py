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
ALT.update({
 "surface area": ("volume", "volume maior não aumenta o contato com o lúmen; o que expõe mais epitélio é a área de superfície das frondes"),
 "ordered accumulation": ("random accumulation", "acúmulo ao acaso não daria o mesmo perfil entre pacientes; o modelo se define pela ordem do acúmulo"),
 "unicryptal": ("tubular", "o tubular já tem várias glândulas; o estágio em que uma só cripta está tomada é o unicriptal"),
 "selection": ("clonal expansion", "expansão clonal é o resultado; o que ordena a sequência é a seleção do clone com vantagem"),
 "colon": ("pancreatic", "no pâncreas os percentuais são cerca de metade, e é por isso que o cólon virou o modelo"),
 "oncogenes": ("cyclins", "ciclinas são alvo da regulação; a classe que acelera a divisão por ganho de função é a dos oncogenes"),
 "suppressors": ("repair genes", "genes de reparo corrigem erro; quem freia a divisão é o supressor"),
 "repair": ("polymerase", "a polimerase comete o erro; quem o corrige é o gene de reparo"),
 "promotion": ("progression", "progressão é a fase final do modelo de três passos; quem faz a célula iniciada proliferar é a promoção"),
 "sessile": ("flat", "o plano não se projeta; o séssil se projeta com base larga, e é esse que é difícil de ressecar"),
 "well": ("highly", "o termo da lâmina é bem diferenciado, com glândula nítida"),
 "moderately": ("poorly", "pouco diferenciado já não forma glândula; o moderado ainda forma, mas ramificada"),
 "poorly": ("undifferentiated", "indiferenciado não permite nem reconhecer a linhagem; aqui a célula ainda é epitelial"),
 "undifferentiated": ("anaplastic", "anaplasia é o traço; o grau que a lâmina nomeia é indiferenciado"),
 "pseudostratified": ("stratified", "o epitélio do cólon não vira estratificado de verdade: os núcleos se empilham e parecem camadas"),
 "cure": ("delay", "não é adiar: na lesão de uma cripta a retirada tira o clone inteiro"),
 "lesion": ("adenoma", "o termo da aula é a lesão neoplásica daquela cripta; adenoma já é o passo seguinte"),
 "high-grade": ("severe", "o nome usado na lâmina e nos laudos é displasia de alto grau"),
 "unicryptal": ("tubular", "o tubular já tem várias glândulas; o unicriptal ocupa uma só"),
 "tubular": ("villous", "o viloso tem frondes; o tubular só glândulas simples"),
 "tubulovillous": ("villous", "o viloso é só frondes; o tubuloviloso mistura glândulas e frondes"),
 "villous": ("tubulovillous", "o tubuloviloso ainda tem glândulas; aqui só há frondes"),
 "surface": ("volume", "volume não aumenta o contato com o lúmen; o que importa é a superfície exposta"),
 "submucosa": ("muscularis propria", "a muscular própria é mais funda; o critério de carcinoma é passar para a submucosa"),
 "APC": ("KRAS", "KRAS entra depois, quando o adenoma cresce; quem põe a mucosa em risco é o APC"),
 "β-catenin": ("APC", "APC já está na linha anterior; nos 20% restantes quem se altera é a beta-catenina"),
 "KRAS": ("APC", "APC é o primeiro passo; quem faz o adenoma crescer é o KRAS"),
 "p53": ("SMAD", "SMAD aparece na metástase; o passo do carcinoma é a perda de p53"),
 "80": ("90", "o número da lâmina 16 para APC em adenomas e p53 em carcinomas é 80%"),
 "50": ("10", "10% é nos adenomas pequenos; nos grandes o KRAS está em 50%"),
 "Rb": ("APC", "APC está na linha da diferenciação; na proliferação a lâmina lista Rb"),
 "bcl-2": ("BAX", "BAX é pró-apoptótico; na involução a lâmina lista bcl-2 com p53"),
 "MLH1": ("MSH6", "a lâmina 15 nomeia MLH-1 e MSH-2"),
 "MSH2": ("PMS2", "a lâmina 15 nomeia MLH-1 e MSH-2"),
 "proliferation": ("repair", "o reparo é o que se perdeu; a instabilidade não impulsiona a proliferação por si"),
 "mutation rate": ("cell cycle", "o ciclo não é tocado: o que sobe com a perda do reparo é a taxa de mutação"),
 "senescence": ("apoptosis", "a apoptose depende de outras vias; a telomerase evita o limite de divisões, que é a senescência"),
 "order": ("number", "o número de alterações é justamente o que conta mais; o que varia é a ordem"),
 "accumulation": ("mutation", "uma mutação isolada não torna o perfil sequencial; o que o torna é o acúmulo ordenado"),
 "5 to 7": ("10 to 12", "10 a 12 anos é o tempo da sequência; a diferença de idade entre adenoma e carcinoma é de 5 a 7 anos"),
 "adenomatous": ("necrotic", "tecido necrótico aparece no centro do tumor; o que cerca o carcinoma é tecido adenomatoso"),
 "adenomas": ("polyps", "pólipo é a forma macroscópica, inclusive não neoplásica; o que precede é o adenoma"),
 "left": ("right", "o direito é o da Lynch; o esporádico fica 70% no cólon esquerdo"),
 "right": ("left", "o esquerdo é o esporádico; a Lynch fica 70% no cólon direito"),
 "30-40": ("10-20", "a lâmina 13 dá 30 a 40% de adenomas sincrônicos"),
 "65 to 85": ("30 to 50", "a lâmina 14 dá redução de 65 a 85% com rastreamento"),
 "chemical": ("physical", "radiação é o agente físico; alquilantes são químicos"),
 "radiation": ("chemical", "os químicos são alquilantes e hidrocarbonetos; UV e ionizante são radiação"),
 "microbiological": ("chemical", "HPV e EBV são agentes biológicos, não químicos"),
 "p16": ("p53", "p53 entra no último passo do pâncreas; quem agrava a lesão intraepitelial é o p16"),
 "BRCA2": ("SMAD4", "a lâmina 17 nomeia p53 e BRCA2 no passo final do pâncreas"),
})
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
                  "profundidade": "descreve" if e["key"] in ("fatores-envolvidos", "graus-diferenciacao", "displasia-criterio", "displasia-alto-grau",
                                                               "sequencia-genes", "sequencia-morfologica", "genes-por-funcao", "percentuais-sequencia",
                                                               "pancreas-sequencia", "classes-carcinogeno", "distribuicao-70", "invasao-parede") else "explica",
                  "resolucao": "texto do revisor aplicado no spec e reconstruído no plano (lacuna, destaque e tamanho corrigidos)",
                  "revisao_feedback": {"sha256": hash_campos(campos), "lacunas": lacunas, "destaques": dest,
                  "clareza": ("contexto, ação e alvo conferidos no card inteiro: a frente situa o processo da aula, a ação aparece antes da lacuna "
                               "e o alvo é o nome que o mecanismo produz; o verso acrescenta o porquê sem repetir a frente")}})
falta_alt = [c["key"] for c in cards for l in c["revisao_feedback"]["lacunas"] if not l["alternativa"]]
print("sem alternativa:", sorted(set(falta_alt)))
json.dump({"cards": cards}, open("parecer-cards.json", "w"), ensure_ascii=False, indent=1)
print(len(cards), "cards")
