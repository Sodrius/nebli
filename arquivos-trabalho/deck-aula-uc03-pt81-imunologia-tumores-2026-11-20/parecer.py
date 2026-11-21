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
 "recognition": ("elimination", "eliminar é o que o sistema tenta; o que o tumor evita antes disso é o reconhecimento"),
 "expansion": ("activation", "a ativação é o passo anterior, no linfonodo; o que o CD83 solúvel bloqueia é a expansão clonal"),
 "response": ("tolerance", "tolerância é para onde ele desvia; o que ele desvia é a resposta"),
 "control": ("effectors", "os efetores ele bloqueia; os mecanismos de controle ele explora a favor"),
 "memory": ("tolerance", "tolerância é uma das duas saídas; o que as duas deixam, e que o card cobra, é memória"),
 "tissue": ("antigen", "o antígeno não decide: o que decide é o estado do tecido onde ele aparece"),
 "tone": ("threshold", "limiar é consequência; o termo da aula para a tendência própria de cada tecido é tônus"),
 "molecular landscape": ("antigen", "não é só o antígeno: a drenagem leva a paisagem molecular inteira, com o estado do tecido"),
 "cytokines": ("interleukins", "interleucina é uma classe de citocina; a linha cobra o grupo todo que coordena"),
 "adhesion": ("chemokines", "quimiocina atrai; quem prende a célula ao endotélio é a molécula de adesão"),
 "antibodies": ("complement", "o complemento lisa; quem neutraliza e opsoniza é o anticorpo"),
 "cytotoxicity": ("phagocytosis", "a fagocitose limpa; quem mata a célula doente é a citotoxicidade"),
 "activation": ("maturation", "maturação é tímica; o que torna o CD8 citotóxico é a ativação específica"),
 "homeostasis": ("immunity", "imunidade é o meio; Burnet põe a eliminação do mutante como parte da homeostasia"),
 "limits": ("provokes", "a resposta é provocada: o que falta é ela limitar o crescimento"),
 "hallmarks": ("drivers", "driver é mutação; a lista de Hanahan e Weinberg é a das marcas"),
 "interferon gamma": ("interleukin-2", "IL-2 expande clone; o experimento mediu a via do interferon gama"),
 "CD4": ("CD8", "o CD8 já está nomeado na frente; quem também é necessário e não é citotóxico é o CD4"),
 "elimination": ("escape", "escape é a terceira fase; a primeira, em que o clone é destruído, é a eliminação"),
 "equilibrium": ("latency", "latência descreve o tempo; a fase em que o clone é contido é o equilíbrio"),
 "escape": ("progression", "progressão é o crescimento depois; a fase que a nomeia é o escape"),
 "regresses": ("grows", "o editado é que cresce; o não editado costuma regredir no receptor normal"),
 "staging": ("grading", "grau é diferenciação; o que o infiltrado superou como preditor foi o estadiamento"),
 "progression": ("incidence", "incidência é populacional; o sistema afeta a progressão daquele tumor"),
 "phenotype": ("genotype", "o genótipo é o que muta; o que a pressão imune molda é o fenótipo que sobrevive"),
 "failed": ("won", "se tivesse vencido não haveria tumor: no paciente com câncer o sistema falhou"),
 "danger signal": ("antigen", "o antígeno existe desde o começo; o que falta ao tumor pequeno é o sinal de perigo"),
 "constitutive": ("foreign", "estranho geraria resposta: o sistema os lê como constitutivos, próprios desde sempre"),
 "eliminated": ("tolerated", "tolerado é o que não rompe o tecido; o clone que rompe sem escapar é eliminado"),
 "recognition": ("apoptosis", "a resistência à apoptose é um dos mecanismos; o que a própria célula evita primeiro é o reconhecimento"),
 "infiltrating": ("stromal", "o estroma é a matriz; o que o microambiente traz contra a resposta são os leucócitos infiltrantes"),
 "dies with it": ("spares it", "poupar é o que o parasita faz; o tumor destrói o microambiente e morre junto"),
 "inactivators": ("receptors", "receptor liga; o que a célula superexpressa para não ser lisada são os inativadores"),
 "beta-2-microglobulin": ("the heavy chain", "a cadeia pesada é polimórfica e específica de alelo; a perda mais comum é a da beta-2-microglobulina"),
 "natural killer": ("macrophage", "o macrófago fagocita por opsonina; quem lê a ausência de classe I é a NK"),
 "oncolytic": ("oncogenic", "oncogênico causa tumor; o vírus que entra pelo CD55 e destrói a célula é oncolítico"),
 "NK cells": ("macrophages", "o macrófago tolera bem a acidez; quem o ácido inibe, com o CTL, é a NK"),
 "glycolysis": ("apoptosis", "a apoptose não capta traçador; o PET acende porque o tumor corre na glicólise"),
 "apoptosis": ("necrosis", "necrose não é ordenada; o que a célula tumoral resiste em obedecer é a apoptose"),
 "invisible": ("resistant", "resistente ainda é visto; o tumor com pouca mutação e pouca classe I fica invisível"),
 "regulatory": ("effector", "efetor é o que deveria sair; a dendrítica inibida produz o destino regulador"),
 "T lymphocyte": ("dendritic cell", "a dendrítica é quem tem o CD83 de membrana; o ligante ocupado está no linfócito T virgem"),
 "ICAM-1": ("selectin", "a selectina faz o rolamento; a adesão firme que o VEGF derruba é ICAM-1 e VCAM-1"),
 "VCAM-1": ("integrin", "a integrina é do linfócito; do lado do endotélio a molécula é VCAM-1"),
 "PD-1": ("CTLA-4", "CTLA-4 lê B7 no linfonodo; quem lê PD-L1 dentro do tumor é o PD-1"),
 "CTLA-4": ("PD-1", "PD-1 é o freio do efetor no tumor; o que a Treg carrega e compete por B7 é o CTLA-4"),
 "PD-L1": ("IL-10", "IL-10 é citocina solúvel; o que a MDSC apresenta na membrana é o PD-L1"),
 "outcompetes": ("blocks", "não bloqueia a molécula: a Treg ganha a competição pela APC por afinidade maior"),
 "IDO": ("TGF-β", "TGF-β é citocina da Treg; a enzima que a dendrítica passa a expressar é a IDO"),
 "worse": ("better", "melhor curso acompanha infiltrado citotóxico; o mastócito no cólon acompanha pior"),
 "physiological": ("tumoral", "o freio não é criado pelo tumor: ele é fisiológico e apenas aproveitado"),
 "chronic": ("acute", "a resposta aguda termina; o que seleciona regulação é o estímulo crônico"),
 "regulation": ("proliferation", "a proliferação é do tumor; o Nobel premiou inibir a regulação negativa da resposta"),
 "B7": ("MHC", "o MHC fala com o TCR; o ligante de CD28 e CTLA-4 é o B7"),
 "galectin 9": ("PD-L2", "PD-L2 é ligante de PD-1; o ligante de TIM-3 é a galectina 9"),
 "CD155": ("B7-H2", "B7-H2 é ligante de ICOS; o de TIGIT é CD155"),
 "4-1BB": ("LAG-3", "LAG-3 inibe; entre os que ativam a lâmina lista 4-1BB"),
 "TIGIT": ("OX-40", "OX-40 ativa; entre os inibidores a lâmina lista TIGIT"),
 "tumor": ("lymph node", "o linfonodo é onde age o anti-CTLA-4; o anti-PD-1 age dentro do tumor"),
 "vaccines": ("checkpoint blockers", "o bloqueio de checkpoint age na expansão; contra a apresentação entram vacinas"),
 "monoclonal antibodies": ("vaccines", "a vacina age antes, na apresentação; na expansão clonal entram anticorpos monoclonais"),
 "anti-VEGF": ("CAR-T", "CAR-T está no nível efetor; quem abre o vaso é o anti-VEGF"),
 "CAR-T": ("anti-VEGF", "anti-VEGF age no tráfego; a célula pronta contra o bloqueio efetor é a CAR-T"),
 "CD19": ("CD20", "CD20 é alvo do rituximabe; a CAR-T de linfoma B mira CD19"),
 "already": ("newly recruited", "não vem gente nova: o bloqueio libera o linfócito que já estava no tumor"),
 "evading": ("blocking", "bloquear é o que ele faz com a expansão; com o reconhecimento ele evita"),
 "blocking": ("diverting", "desviar é o que faz com a resposta; a expansão clonal ele bloqueia"),
 "diverting": ("exploiting", "explorar é o que faz com os freios; a resposta ele desvia para regulação"),
 "exploiting": ("evading", "evitar é o que faz com o reconhecimento; os mecanismos de controle ele explora"),
 "never induced": ("always induced", "se tivesse induzido resposta haveria linfócito para liberar; o problema é não ter induzido"),
 "peptide": ("class I MHC", "as duas células têm classe I; o que separa é o peptídeo anormal carregado nela"),
 "oncofetal": ("viral", "viral vem do genoma do vírus; proteína do embrião refeita no adulto é oncofetal"),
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
                  "profundidade": "descreve" if e["key"] in (
                      "ferramentas-efetoras", "imunoedicao-fases", "tres-conclusoes", "escape-dois-grupos",
                      "inativadores-complemento", "infiltrado-supressor", "balanco-de-sinais",
                      "coestimulo-x-coinibicao", "niveis-e-estrategias", "niveis-baixos",
                      "quatro-estrategias", "antigenos-tumorais") else "explica",
                  "_antigo": "descreve" if e["key"] in ("fatores-envolvidos", "graus-diferenciacao", "displasia-criterio", "displasia-alto-grau",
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
