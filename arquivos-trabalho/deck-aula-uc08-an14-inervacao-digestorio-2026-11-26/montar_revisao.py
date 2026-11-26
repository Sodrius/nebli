import json, re, sys
sys.path.insert(0, '/Users/davisousa/NEBLI')
from nebli.revisao_feedback import hash_campos, conferir, texto
P = json.load(open('plan.json')); R = json.load(open('revisao-parecer.json'))
# análise por autoral: lacunas [(pista, alternativa, porque_nao)], destaques {trecho: função}, clareza
A = {
 "au-sne-ductos": ([("vias biliares", "pancreático e biliar", "a lacuna é um adjetivo do ducto e 'biliar' já aparece fora dela como vias biliares; só sobra o ducto do pâncreas")],
   {"além do tubo digestório": "chama o olho para a ideia nova do card: o SNE fora do tubo, que é o que distingue esta frente das outras do SNE", "vias biliares": "segundo lugar do SNE fora do tubo; destacado fica claro que a lacuna é o outro ducto"}),
 "au-fibras-acompanham-vasos": ([("junto das artérias", "parede abdominal", "as fibras extrínsecas não chegam pela parede; o caminho junto das artérias até o intestino é a prega peritoneal que as carrega, o mesentério")],
   {"extrínsecas": "separa estas fibras (SNA) dos plexos intrínsecos dos cards vizinhos; é o sujeito que define a resposta"}),
 "au-submucoso-onde": ([("escasso no esôfago e no estômago", "intestino grosso", "a rede é contínua A PARTIR do delgado (lâmina 5); o grosso vem depois, então o ponto de início é o delgado")],
   {"escasso": "a palavra que dá o contraste da frente (pouco no esôfago e estômago), puxando o segmento onde ele começa"}),
 "au-reflexo-curto": ([("neurônios motores", "neurônios sensitivos", "os sensitivos já estão nomeados como IPANs; o elo entre o sensitivo e o motor que falta é o interneurônio")],
   {"reflexo curto": "situa o card no arco local (não no vago-vagal), que é o que torna o interneurônio a resposta"}),
 "au-org-plexos-sne": ([("Entre as camadas musculares", "submucoso", "o submucoso fica na tela submucosa, mais perto do lúmen; entre as camadas musculares só está o mioentérico"),
                        ("Mais perto do lúmen", "mucoso", "o plexo mucoso não é um dos dois plexos ganglionados da aula; o que comanda a secreção, junto ao lúmen, é o submucoso")],
   {"Plexos": "título que nomeia o eixo do organizador, para o olho saber que as duas linhas são os dois plexos", "peristalse": "o critério que discrimina a primeira linha: função motora leva ao mioentérico", "secreção": "o critério que discrimina a segunda linha: função secretora leva ao submucoso"}),
 "au-glia-enterica": ([("Semelhantes a astrócitos", "neurônios entéricos", "neurônios não são semelhantes a astrócitos e não sustentam outros neurônios; a célula de sustentação é a glia")],
   {"astrócitos": "a comparação que identifica a célula glial no intestino, pista direta para o nome"}),
 "au-microbiota-sne": ([("Os ácidos graxos de", "cadeia longa", "os de cadeia longa vêm da dieta e são absorvidos; os que a microbiota produz por fermentação e que ativam FFAR são os de cadeia curta")],
   {"microbiota": "a origem bacteriana é a pista que leva ao tipo de ácido graxo produzido por fermentação"}),
 "au-dii-sne": ([("lesa neurônios e células da", "músculo liso", "a frase fala de células do sistema nervoso entérico ao lado dos neurônios; a célula do SNE além do neurônio é a glia")],
   {"inflamação crônica": "o agente da lesão; dirige o olhar ao mecanismo e não ao nome da doença"}),
 "au-esplancnico-preganglionar": ([("sem fazer sinapse", "pós-ganglionares", "pós-ganglionar só existe depois de uma sinapse; como não houve sinapse no tronco, as fibras continuam pré-ganglionares")],
   {"nervo esplâncnico maior": "o objeto do card, o nervo da prova prática, situando de qual fibra se fala"}),
 "au-esplancnico-diafragma": ([("do diafragma", "hiato aórtico", "os esplâncnicos não passam pelo hiato aórtico; perfuram o pilar do diafragma, segundo Moore p. 831")],
   {"nervos esplâncnicos": "o objeto que faz o trajeto do tórax ao abdome, ligando o card às fotos de cadáver"}),
 "au-frenico-vago-raiz": ([("o nervo frênico desce", "lateralmente", "na lâmina 12 os dois nervos são separados pela raiz do pulmão em frente e atrás; o frênico passa à frente"),
                          ("o nervo vago passa", "medialmente", "o vago vai para trás da raiz para chegar ao esôfago no mediastino posterior; o par cobrado é anterior × posterior")],
   {"raiz do pulmão": "o marco que define as duas posições; sem ele, anterior e posterior não teriam referência"}),
 "au-simpatico-tubo": ([("nos vasos da parede", "vasodilatação", "na luta ou fuga o sangue é desviado do intestino; o simpático contrai, não dilata, os vasos da parede")],
   {"simpático": "a divisão que decide o efeito; distingue este card do par parassimpático associado"}),
 "au-esofago-simpatico": ([("artéria gástrica esquerda", "frênica superior", "a parte abdominal do esôfago é suprida pela frênica inferior, abaixo do diafragma; a superior fica no tórax")],
   {"simpático": "a divisão cobrada, para não confundir com o plexo esofágico vagal do card anterior"}),
 "au-ganglio-raiz-arteria": ([("dele as fibras", "pré-ganglionares", "as pré-ganglionares chegam ao gânglio; as que saem dele, depois da sinapse, são as pós-ganglionares")],
   {"gânglio pré-vertebral": "o objeto do card; leva ao par pré × pós em torno da sinapse"}),
 "au-org-simpatico-segmento": ([("estômago e duodeno", "mesentérico superior", "o estômago é intestino anterior, irrigado pelo tronco celíaco; o gânglio na raiz dele é o celíaco"),
                               ("jejuno, íleo e colo ascendente", "celíaco", "esses segmentos são do intestino médio, irrigados pela artéria mesentérica superior, em cuja raiz está o gânglio mesentérico superior"),
                               ("colo descendente e reto", "hipogástrico superior", "o hipogástrico é plexo sem gânglio nomeado na aula; o gânglio do intestino posterior é o mesentérico inferior")],
   {"Gânglio simpático": "nomeia o eixo do organizador: em cada linha se lembra um gânglio"}),
 "au-estomago-vago-curvatura": ([("descem junto à curvatura", "maior", "a curvatura maior recebe o omento maior e os vasos gastromentais; os troncos vagais descem pela curvatura menor, no omento menor")],
   {"troncos vagais": "o objeto do trajeto, separando este card do simpático do estômago ao lado"}),
 "au-estomago-simpatico": ([("pelo nervo esplâncnico", "menor", "o esplâncnico menor sai de T10 e T11 e vai ao mesentérico superior; T6 a T9 levam ao maior, que chega ao celíaco")],
   {"T6 a T9": "o nível medular é a pista que separa o esplâncnico maior (T5 a T9) do menor (T10 e T11)"}),
 "au-plexo-celiaco-raizes": ([("como raiz parassimpática principal, o ramo celíaco do tronco vagal", "anterior", "o tronco anterior manda só um ramo celíaco pequeno; a raiz parassimpática principal do plexo, pelo Moore p. 832, vem do posterior")],
   {"plexo celíaco": "o objeto do card, cujas raízes simpáticas e parassimpáticas são cobradas"}),
 "au-vagotomia-piloroplastia": ([("o piloro não se abre bem", "gastrectomia", "a gastrectomia remove o estômago; o procedimento que alarga o piloro para compensar a perda vagal é a piloroplastia")],
   {"vagotomia troncular": "a intervenção do caso clínico; o olho liga a causa à conduta que corrige o esvaziamento"}),
 "au-dor-gastrica-simpatico": ([("fibras aferentes viscerais que acompanham o", "vago", "o vago leva aferências reflexas inconscientes; a dor volta pelas fibras que seguem o simpático até gânglios torácicos")],
   {"dor de úlcera gástrica": "situa a modalidade (dor) que separa a via simpática da aferência vagal"}),
 "au-tronco-posterior-delgado": ([("que o leva pelo plexo celíaco", "anterior", "o tronco anterior não manda ramo ao plexo celíaco; é o posterior que chega ao delgado e colo ascendente por ele")],
   {"parassimpático": "a divisão cobrada; o olho a liga ao vago e não ao simpático do mesmo segmento"}),
 "au-flexura-esquerda": ([("até a flexura", "direita", "na flexura direita o vago ainda continua pelo colo transverso; o limite com os esplâncnicos pélvicos é a flexura esquerda")],
   {"vago": "a origem craniana do parassimpático, que tem um limite distal; destacado, o card pergunta até onde ele vai"}),
 "au-org-parassimpatico-segmento": ([("Estômago e duodeno: troncos vagais", "esquerdo e direito", "os vagos esquerdo e direito já se reorganizaram no plexo esofágico; no estômago chegam como troncos anterior e posterior"),
                                    ("Jejuno, íleo e colo ascendente: tronco vagal", "anterior", "o anterior fica no estômago e fígado; o que segue pelo plexo celíaco até o intestino médio é o posterior"),
                                    ("Colo descendente e reto: nervos", "hipogástricos", "os nervos hipogástricos são simpáticos; o parassimpático do intestino posterior vem de S2 a S4 pelos esplâncnicos pélvicos")],
   {"Parassimpático": "nomeia o eixo do organizador e o separa do organizador simpático por segmento"}),
 "au-hipogastrico-superior-posicao": ([("continua o plexo aórtico abdominal à frente da", "origem da artéria mesentérica inferior", "a origem da AMI fica acima; o plexo hipogástrico superior está abaixo dela, à frente da bifurcação")],
   {"plexo hipogástrico superior": "o objeto do card, identificado na peça de cadáver da aula"}),
 "au-hipogastrico-inferior-misto": ([("o parassimpático pelos nervos", "hipogástricos", "os hipogástricos já estão na frase como a via simpática; o parassimpático vem de S2 a S4 pelos esplâncnicos pélvicos")],
   {"misto": "a propriedade explicada pela frase; o olho procura as duas origens"}),
 "au-aferentes-reto": ([("abaixo da linha de dor pélvica", "simpático", "acima da linha de dor a dor segue o simpático; o reto está abaixo dela e suas aferentes seguem o parassimpático até S2 a S4")],
   {"aferentes viscerais": "situa o card na via sensitiva, não na motora, que é o que inverte a regra"}),
 "au-esfincter-interno-simpatico": ([("mantêm o tônus", "parassimpáticas", "no esfíncter liso quem mantém o tônus é o simpático; o parassimpático relaxa na evacuação"),
                                    ("o relaxam, o inverso do resto do tubo", "simpáticas", "o que relaxa o esfíncter interno é o parassimpático, o inverso de seu papel motor no resto do tubo")],
   {"esfíncter interno do ânus": "o alvo onde os papéis se invertem; destacado separa do resto do tubo"}),
 "au-linha-pectinea-sensibilidade": ([("inervação do canal anal é visceral", "dor", "a dor é do território abaixo da linha (pudendo); acima, a inervação visceral só percebe distensão")],
   {"linha pectínea": "o marco que separa as duas inervações e as duas sensibilidades"}),
}
CLAREZA = "contexto (órgão ou via da inervação do tubo), agente e ação concretos na frente e alvo único na lacuna; o verso acrescenta o porquê ou a consequência sem repetir a frente; conferido no card final"
prev = {c['key']: c for c in R['cards']}
cards, faltam = [], []
for e in P['entries']:
    if e['origin'] != 'Autoral': continue
    k = e['key']; f = {x: y for x, y in e['fields'].items() if x in ('Text', 'Extra')}
    resp = re.findall(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}', f['Text'], re.S)
    lac = [{"resposta": texto(r), "pista": p, "alternativa": a, "porque_nao": q} for r, (p, a, q) in zip(resp, A[k][0])]
    des = {"Text": [{"trecho": texto(x), "funcao": A[k][1][texto(x)]} for x in re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>', f['Text'], re.I | re.S)],
           "Extra": []}
    fb = {"sha256": hash_campos(f), "lacunas": lac, "destaques": des, "clareza": CLAREZA}
    er = conferir(f, fb)
    if er: faltam.append((k, er))
    pv = prev.get(k, {})
    novo = k not in prev
    c = {"key": k, "veredito": pv.get("veredito", "corrigir" if novo else "ok"), "profundidade": "explica", "gravidade": pv.get("gravidade", "grave" if novo else ""),
         "problema": pv.get("problema", "falta apontada pelo revisor: card novo com o texto proposto por ele"),
         "resolucao": ("texto do revisor aplicado (correcoes_revisor.py) e plano reconstruído" if pv.get("veredito") == "corrigir" else
                       "card novo da falta do revisor, com o texto proposto por ele" if novo else ""),
         "revisao_feedback": fb}
    cards.append(c)
# não-autorais corrigidos/retirados
dec = {"kh-nervo-retal-inferior": "nota retirada do plano: a seta da figura do Kenhub aponta fora do nervo; o pudendo (IO e AnKing) cobre o ramo",
       "kh-ramo-pilorico": "nota retirada: resposta pela raiz; o fato foi para o verso de au-vagotomia-piloroplastia",
       "ak1480875922836": "nota retirada: núcleo dorsal do vago é UC07; o vago entra pelos associados",
       "ak1578931163024": "figura retirada do Extra (crédito embutido e fármacos); a explicação do mecanismo fica",
       "ak1479351943301": "HTML sem fechamento removido; a figura fica"}
for k, pv in prev.items():
    if k.startswith("au-"): continue
    if pv.get("veredito") == "corrigir":
        res = dec.get(k) or ("comentário do IO do Kenhub (kh-com) trocado pelo texto do revisor" if k.startswith("kh-") and k not in ("kh-ramo-hepatico", "kh-plexo-esofagico") else
                             "frente e verso do revisor aplicados" if k in ("kh-ramo-hepatico", "kh-plexo-esofagico") else
                             "Remarks do IO trocado pelo texto do revisor, com negrito na função" if k.startswith("io-") else "aplicado")
        cards.append({**{x: pv.get(x) for x in ("key", "veredito", "gravidade", "problema")}, "resolucao": res})
comp = []
for c in R['completude']:
    c = dict(c)
    if c.get('veredito') == 'falta':
        it = str(c.get('item'))
        c['resolucao'] = ("organizador novo au-org-plexos-sne" if 'PO-q9' in it else "organizador novo au-org-parassimpatico-segmento" if 'L17a' in it else
                          "card novo au-aferentes-reto" if 'M923' in it else "card novo au-frenico-vago-raiz" if 'L12a' in it else "card novo")
    comp.append(c)
leech = [dict(x, resolucao=x.get('resolucao') or "organizador indicado já existe no deck ou foi criado (plexos, simpático e parassimpático por segmento); avulsos mantidos por ensinarem o mecanismo") for x in R.get('risco_leech', [])]
out = {"revisor": {"identidade": R['revisor'].get('identidade') or "agente revisor-autorais (Sonnet)", "execucao": (R['revisor'].get('execucao') or "") + " | correções aplicadas pelo executor em 26/11 (correcoes_revisor.py)", "passadas": 1},
       "plan_hash_revisado": R.get('plan_hash_revisado'), "completude": comp, "cards": cards, "risco_leech": leech, "deck": R.get('deck', {}),
       "plan_hash_final": P['selection_hash'],
       "metricas": {"autorais": len([c for c in cards if c['key'].startswith('au-')]), "faltas": 4, "corrigir_graves": 14, "corrigir_leves": 29, "retirados": 3}}
json.dump(out, open('revisao.json', 'w'), ensure_ascii=False, indent=1)
print("falhas conferir:", faltam)
