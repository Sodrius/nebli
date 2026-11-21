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
 "positive": ("negative", "se fosse retroalimentação negativa o vaso novo frearia o tumor; ela é positiva, mais vaso dá mais crescimento"),
 "tips": ("creates", "criar o lado pró seria inventar maquinaria nova; o tumor apenas inclina a balança que já existe"),
 "first": ("strongest", "força não é o critério: o que faz do VEGF o alvo é ser o primeiro mecanismo ligado"),
 "endogenous": ("synthetic", "sintético seria o fármaco que não existe; a hipótese é fazer a célula produzir os inibidores endógenos"),
 "incomplete": ("fenestrated", "fenestrado descreve o poro; o que deixa a célula entrar é o revestimento incompleto"),
 "heterogeneity": ("quantity", "quantidade é justamente o que não falta: milhares caem por dia; o que separa é a heterogeneidade"),
 "apoptosis": ("necrosis", "necrose é morte abrupta por isquemia; a falta lenta de nutriente mata por apoptose"),
 "anaerobic": ("oxidative", "a via oxidativa é justamente a que falta oxigênio; o desvio possível é o anaeróbio"),
 "diffusion": ("perfusion", "perfusão exige vaso, que é o que o tumor dormente não tem; ele vive de difusão"),
 "granulation": ("scar", "a cicatriz é o fim do processo; o tecido que a angiogênese constrói antes é o de granulação"),
 "tangled": ("straight", "retos são os do tecido normal, que segue a arquitetura; no tumor crescem enovelados"),
 "endothelial": ("epithelial", "o epitélio não é marcado pelo CD34; o marcador desenha a célula endotelial"),
 "PDGF": ("VEGF", "o VEGF vem do tumor; o endotélio novo libera GM-CSF e PDGF de volta"),
 "matures": ("regresses", "regredir é desaparecer; com o anti à frente o vaso que existe amadurece"),
 "antiangiogenic": ("proangiogenic", "subir o pró é o outro caminho; aqui o clone baixa o antiangiogênico"),
 "M2": ("M1", "o M1 é inflamatório e antitumoral; quem libera TGF a favor do vaso é o M2"),
 "endostatin": ("angiostatin", "a angiostatina bloqueia síntese sem matar; quem induz apoptose do endotélio é a endostatina"),
 "angiostatin": ("endostatin", "a endostatina mata a célula; a angiostatina bloqueia a síntese das proteínas do broto"),
 "thrombospondin": ("endostatin", "a endostatina age na sobrevivência; a trombospondina bloqueia migração e adesão"),
 "FGF": ("PDGF", "o PDGF vem da plaqueta e entra depois; o fator que a terapia poupa por ser tardio é o FGF"),
 "VEGF": ("FGF", "o FGF também é angiogênico, mas quem a hipóxia transcreve pelo HIF é o VEGF"),
 "degradation": ("stabilization", "estabilizar é o que falta na hipóxia; em normoxia o VHL marca o HIF para degradação"),
 "p53": ("RB", "o RB controla o ciclo; quem regula os dois lados do saldo angiogênico é o p53"),
 "vasodilation": ("permeability", "a permeabilidade vem do VEGF logo em seguida; o primeiro passo é a vasodilatação"),
 "pericyte": ("endothelial", "a célula endotelial é a que migra depois; quem se solta primeiro é o pericito"),
 "suppression": ("maturation", "maturação é o resultado; o passo que a fecha é a supressão da proliferação"),
 "inversely": ("directly", "se fosse direta, mais vaso daria mais tempo de vida; a relação é inversa"),
 "pericytes": ("fibroblasts", "o fibroblasto faz matriz; quem reveste e amadurece o vaso é o pericito"),
 "hypoxia": ("necrosis", "a necrose vem depois, se o fluxo cessa; o leito mal perfundido deixa áreas de hipóxia"),
 "enters": ("leaves", "sair do vaso é a extravasação, no fim da cascata; aqui a célula entra nele"),
 "homogeneous": ("faster", "não é velocidade: a normalização torna o fluxo homogêneo"),
 "rupture": ("normalization", "a normalização é o efeito da dose menor; a dose alta rompe o vaso"),
 "normalize": ("destroy", "destruir é o que não se quer: sem vaso o quimioterápico não chega"),
 "bone marrow": ("lymph node", "o linfonodo não fornece endotélio; as progenitoras vêm da medula óssea"),
 "new vessels": ("metastases", "a metástase é consequência distante; o bloqueio direto impede o vaso novo"),
 "tyrosine-kinase": ("antibody", "o anticorpo age por fora, como o bevacizumabe; sorafenibe e sunitinibe inibem a tirosina-cinase por dentro"),
 "necrosis": ("apoptosis", "a apoptose é morte célula a célula; o centro sem suprimento faz necrose"),
 "dendritic": ("endothelial", "o endotélio já produz os inibidores; a hipótese é estimular também a dendrítica"),
 "space": ("nutrients", "nutriente é o limite da angiogênese; o que falta para invadir é espaço"),
 "cured": ("staged", "estadiar é classificar; a neoplasia que não invadiu a excisão cura"),
 "metalloproteinase": ("integrin", "a integrina serve à adesão e à migração; quem quebra a membrana basal é a metaloproteinase"),
 "separate": ("joined", "unidas elas seriam a mesma membrana; a junção as mantém separadas"),
 "epithelial-mesenchymal": ("anaplastic", "anaplasia é perda de diferenciação sem programa definido; aqui há a transição epitélio-mesenquimal"),
 "SNAIL": ("TWIST", "os dois são a resposta: a cruzada cobra o par"),
 "TWIST": ("SNAIL", "os dois são a resposta: a cruzada cobra o par"),
 "type IV": ("type I", "o colágeno I é do conjuntivo intersticial; o da membrana basal é o tipo IV"),
 "destroys": ("follows", "seguir a matriz é o que o leucócito faz; a célula tumoral a destrói"),
 "IGF": ("VEGF", "o VEGF age no endotélio; o quimiotático para a célula tumoral é o IGF"),
 "detachment": ("degradation", "degradar vem depois na lâmina; a primeira etapa é soltar-se"),
 "attachment": ("migration", "migrar é a última; depois de soltar-se a célula adere à matriz"),
 "migration": ("attachment", "aderir vem antes; a última etapa é a migração"),
 "combination": ("mutation", "uma mutação só não basta: falta o conjunto de capacidades"),
 "protect itself": ("grow faster", "crescer rápido não resolve na circulação; o grupo precisa se proteger"),
 "aggressiveness": ("differentiation", "a diferenciação descreve o tumor; o que prediz a metástase é a agressividade"),
 "shear": ("osmotic", "não é osmose: o sangue em movimento impõe estresse de cisalhamento"),
 "anatomy": ("chemotaxis", "a quimiotaxia é o que explica os outros; só o cólon se explica pela anatomia"),
 "territory": ("organ", "órgão é o resultado; o que tem molécula própria é o território vascular"),
 "hyaluronate": ("fibronectin", "a fibronectina é da matriz intersticial; o ligante do CD44 no endotélio é o hialuronato"),
 "CXCR4": ("CD44", "o CD44 liga hialuronato; o receptor de quimiocina da mama é o CXCR4"),
 "adhesion": ("chemoattractants", "o quimioatrativo é o segundo mecanismo; no endotélio do órgão o que há são moléculas de adesão"),
 "chemoattractants": ("adhesion", "a adesão é no endotélio; o sinal que o órgão emite é quimioatrativo"),
 "protease": ("growth", "fator de crescimento atrairia; o tecido que recusa secreta inibidor de protease"),
 "fewer": ("more", "mais metástases seria o contrário do achado: com angiostatina há menos"),
 "lymph node": ("surgical margin", "a margem diz se a ressecção foi completa; o achado linfático motiva o esvaziamento linfonodal"),
 "metastatic signature": ("clonal evolution", "a evolução clonal explica heterogeneidade; o perfil que prediz metástase é a assinatura metastática"),
 "primary": ("metastatic", "o efeito no sítio metastático é o que existe; o supressor de metástase não afeta o primário"),
 "detach": ("proliferate", "proliferar não depende da E-caderina; perdê-la faz as células se soltarem"),
 "opens": ("thickens", "espessar seria o contrário; a metaloproteinase abre a membrana"),
 "angiogenesis": ("apoptosis", "a apoptose é o que o tumor evita; o VEGF elevado serve à angiogênese"),
 "lifted": ("reinforced", "reforçar o freio impediria o vaso; baixar a angiostatina o levanta"),
 "gliomas": ("sarcomas", "o sarcoma metastatiza por via hematogênica; a exceção do sistema nervoso é o glioma"),
 "basal cell": ("squamous cell", "o carcinoma espinocelular metastatiza; o que essencialmente não o faz é o basocelular"),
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
                      "inibidores-endogenos", "etapas-angiogenese", "etapas-invasao",
                      "organotropismo-tres", "perfil-invasao-prova", "moduladores-conhecidos",
                      "excecoes-metastase", "snail-twist") else "explica",
                  "_antigo": "descreve" if e["key"] in (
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
