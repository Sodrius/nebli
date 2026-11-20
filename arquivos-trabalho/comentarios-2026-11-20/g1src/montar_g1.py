"""G1 (Choque/CIVD 70, Hemostasia 69, Reparo 65): monta propostas, similares, varredura e novas. Sem escrita no Anki."""
import json, re, html
from pathlib import Path

P = Path(__file__).resolve().parents[1]
R = {i['nid']: i for i in json.load(open(P / 'RODADA.json'))['itens']}
VIVO = {n['nid']: n for n in json.load(open(P / 'g1-deck70-vivo.json'))}
PLAN = json.load(open(P.parent / 'deck-aula-uc03-pt70-choque-civd-v2-2026-11-11/plan.json'))
ST = 'style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"'


def img(f):
    return f'<img src="{f}" {ST}>'


def antes(nid):
    if nid in VIVO:
        return VIVO[nid]['fields']
    return R[nid]['antes_campos']


def palavras(s):
    return len(re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', s)))).split())


PREV_NEGRITO = {"gate": "excesso_negrito",
                "indicacao": "Negrito e sublinhado dirigem o olhar ao bater o olho: em todo autoral, 1–2 negritos no objeto ou na palavra que discrimina e um sublinhado no mecanismo que puxa a resposta; nunca só o tema do deck, nunca a frase inteira.",
                "exemplo": "In <b>shock</b>, tachycardia compensates… (só o tema) → In <b>shock</b>, <u>tachycardia</u> holds cardiac output up while {{c1::stroke volume}} falls"}
PREV_IMG = {"gate": "", "nao_mecanizavel": "Escolher figura que mostre a relação cobrada exige olhar a figura e o card juntos; o gate de imagem mede legibilidade e repetição, não pertinência.",
            "indicacao": "Comando de imagem: recortar da lâmina da aula o painel que mostra exatamente a relação cobrada, legível a 390 px, sem repetir recorte já usado no deck; se nenhuma fonte real legível mostra a relação, registrar pendência com as fontes olhadas.",
            "exemplo": "pt65-kgf-s25 (1300×2401, alvo no fim do quadro) → coment2011-kgf-fibroblasto (fibroblasto → KGF → epiderme no centro)"}
PREV_ESCRITA = {"gate": "", "nao_mecanizavel": "Saber se a lacuna sai do próprio texto (raiz, fragmento nomeado, consequência óbvia) exige julgar o sentido; o gate só confere que a análise por ocorrência existe e está ligada ao texto final.",
                "indicacao": "Tapar a lacuna e procurar no resto da frente a raiz, a sigla do fragmento (C3a → complement) ou a consequência que entrega a resposta; se houver, mover a lacuna para o elo que só o mecanismo puxa.",
                "exemplo": "…activate {{c1::complement}}, and its fragments C3a and C5a… → …activate {{c1::complement}}, whose <u>anaphylatoxins</u> help activate the endothelium"}

SIM70 = {"busca": "inventário do deck 70 vivo (85 notas: 38 autorais, 47 AnKing) por nid, critérios: só um negrito no tema, negrito dentro da lacuna, verso com hífen/metatexto, lacuna derivável do texto",
         "nids": sorted(VIVO)}


def item(nid, **kw):
    a = antes(nid)
    d = dict(nid=nid, grupo='G1', campos={}, estado='corrigido', pendente_motivo='', comandos=[], comandos_evidencias={},
             reescrito=False, modelo={"tipo": "", "nid": ""}, familia='', similares=SIM70, causa='', prevencao=PREV_NEGRITO,
             memoria={}, midia=[])
    d.update(kw)
    for k in d['campos']:
        assert k in a, (nid, k)
    return d


def lac(resposta, pista, alternativa, porque_nao):
    return dict(resposta=resposta, pista=pista, alternativa=alternativa, porque_nao=porque_nao)


def dst(trecho, funcao):
    return dict(trecho=trecho, funcao=funcao)


IT = []

# ---------------- 65 Reparo / 69 Hemostasia (imagem) ----------------
a = antes(1793875231200)
IT.append(item(1793875231200, familia='imagem-alvo',
    campos={"Extra": "Together they form the red, moist, granular bed of a healing wound<br>Myofibroblasts contract the wound, and type III collagen is later replaced by type I<br><br>" + img('coment2011-granulacao-dia5.png') + "<br><br>"},
    comandos=['imagem'],
    comandos_evidencias={"imagem": {"motivo": "A micrografia sem rótulo não deixava ver os componentes; a nova figura da lâmina 34 rotula granulation tissue, blood vessel, fibroblast e collagen.",
                                    "inspecao": "Recorte da lâmina 34 (Reepithelialization and Neovascularization, day 5), 1200×760: tecido de granulação roxo sob o coágulo, rótulos Blood vessel, Fibroblast, Collagen e Granulation tissue legíveis a 390 px; sem título nem fonte."}},
    similares={"busca": "deck 65 vivo: figuras usadas por nota (34 arquivos) para não repetir; lâminas 30–37 da aula olhadas", "nids": [1793875231200, 1793984247875, 1793984253099], "corrigidos": [1793984247875, 1793984253099]},
    causa='A figura do organizador era uma micrografia H&E sem rótulo: o card cobra três componentes e nenhum deles era apontado, então a imagem não ajudava a recuperar a lista.',
    prevencao=PREV_IMG, midia=['coment2011-granulacao-dia5.png'],
    memoria={"como_melhorou": "A figura passa a rotular vaso, fibroblasto e colágeno no próprio tecido de granulação, os três itens do organizador.", "evidencia": {"comando:imagem": "recorte aberto e conferido; rótulos legíveis"}, "validacao_davi": "sem_validacao"}))

IT.append(item(1793984247875, familia='imagem-alvo',
    campos={"Extra": antes(1793984247875)['Extra'].replace('<img src="pt65-kgf-s25.png" style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto">', img('coment2011-kgf-fibroblasto.png'))},
    comandos=['imagem'],
    comandos_evidencias={"imagem": {"motivo": "A figura anterior era um recorte estreito e alto em que o KGF ocupava só o fim do quadro; o novo recorte centra fibroblasto, seta do KGF e epiderme.",
                                    "inspecao": "Recorte 1100×1435 do painel da lâmina 25: fibroblasto rotulado, seta KGF subindo para o broto epidérmico, PDGF e TGF-β ao lado; rótulos IGF e FGF-2 inteiros; legível a 390 px."}},
    similares={"busca": "deck 65 vivo: figuras por nota; recortes do mesmo painel da lâmina 25 conferidos para não sobrepor ao do TGF-β", "nids": [1793984247875, 1793984253099], "corrigidos": [1793984253099]},
    causa='O recorte usado deixava o alvo (seta do KGF do fibroblasto para a epiderme) espremido no fim de uma figura muito alta, com rótulos cortados na borda.',
    prevencao=PREV_IMG, midia=['coment2011-kgf-fibroblasto.png'],
    memoria={"como_melhorou": "O fibroblasto e a seta do KGF até a epiderme ficam no centro do recorte, com os rótulos inteiros.", "evidencia": {"comando:imagem": "recorte aberto; KGF, Fibroblast e epiderme visíveis"}, "validacao_davi": "sem_validacao"}))

IT.append(item(1793984253099, familia='imagem-alvo',
    campos={"Extra": antes(1793984253099)['Extra'].replace('<img src="pt65-tgfb-s25.png" style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto">', img('coment2011-tgfb-fontes.png'))},
    comandos=['imagem'],
    comandos_evidencias={"imagem": {"motivo": "A figura inteira do dia 3 (2401×2301) diluía o alvo; o recorte mostra só as duas fontes de TGF-β que o verso cita, macrófago e plaquetas.",
                                    "inspecao": "Recorte 1370×905 da lâmina 25 esquerda: Macrophage com TGF-β1, TGF-α, FGF, VEGF, PDGF BB; Platelet plug com TGF-β1 e PDGF AB; rótulos inteiros e legíveis a 390 px."}},
    similares={"busca": "deck 65 vivo: figuras por nota; recorte diferente do usado no KGF", "nids": [1793984253099, 1793984247875], "corrigidos": [1793984247875]},
    causa='A figura do dia 3 inteira tinha coágulo, vasos, gordura e oito fatores; o TGF-β cobrado não se destacava no celular.',
    prevencao=PREV_IMG, midia=['coment2011-tgfb-fontes.png'],
    memoria={"como_melhorou": "O recorte deixa à vista as duas células que liberam TGF-β1 (macrófago e plaqueta), que é o que o verso explica.", "evidencia": {"comando:imagem": "recorte aberto; TGF-β1 nas duas fontes"}, "validacao_davi": "sem_validacao"}))

a = antes(1793986733089)
IT.append(item(1793986733089, familia='imagem-alvo',
    campos={"Extra": a['Extra'].rstrip() + "<br><br>" + img('coment2011-fluxo-turbulento.png') + "<br><br>"},
    comandos=['imagem'],
    comandos_evidencias={"imagem": {"motivo": "O card não tinha figura; a lâmina 25 da aula mostra o fluxo perdendo o padrão laminar e as plaquetas indo à parede, que é a relação cobrada.",
                                    "inspecao": "Recorte 2160×835 da lâmina 25 (Alteração do fluxo sanguíneo): hemácias no centro, plaquetas soltas e um agregado plaquetário encostado no endotélio; sem logotipo nem título."}},
    similares={"busca": "deck 69 vivo: figuras por nota (lâminas 3, 6, 7, 9, 13, 18, 32, 35 já usadas); lâminas 23–28 olhadas", "nids": [1793986733089, 1793986744264], "corrigidos": [1793986744264]},
    causa='Card de relação espacial (plaquetas do centro do fluxo para a parede) entrou sem figura, apesar de a aula ter a lâmina que mostra exatamente isso.',
    prevencao=PREV_IMG, midia=['coment2011-fluxo-turbulento.png'],
    memoria={"como_melhorou": "A figura mostra as plaquetas saindo do eixo do fluxo e se acumulando na parede, o mecanismo do card.", "evidencia": {"comando:imagem": "recorte aberto e conferido"}, "validacao_davi": "sem_validacao"}))

a = antes(1793986744264)
IT.append(item(1793986744264, familia='imagem-alvo',
    campos={"Extra": a['Extra'].replace('<img src="pt69-fibrinolise-s6.png" style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto">', img('coment2011-fibrinolise-tpa.png'))},
    comandos=['imagem'],
    comandos_evidencias={"imagem": {"motivo": "A figura da lâmina 6 inteira (2401×984) ficava com letra de ~8 px no celular; o recorte fica no endotélio liberando t-PA ao lado do trombo.",
                                    "inspecao": "Recorte 1164×456 da lâmina 6: 'Release of t-PA (fibrinolysis), thrombomodulin' e a seta amarela do endotélio, com o trombo de fibrina ao lado; texto legível a 390 px, figura de origem de baixa resolução (levemente borrada)."}},
    similares={"busca": "deck 69 vivo: 93d8d85 (fibrinólise AnKing) já aparece em 5 notas, por isso não foi usada", "nids": [1793986744264, 1793986733089], "corrigidos": [1793986733089]},
    causa='A figura da lâmina 6 entrava inteira e larga; no celular o rótulo t-PA (fibrinolysis), que é o alvo, ficava ilegível.',
    prevencao=PREV_IMG, midia=['coment2011-fibrinolise-tpa.png'],
    memoria={"como_melhorou": "O recorte deixa o t-PA liberado pelo endotélio legível ao lado do trombo.", "evidencia": {"comando:imagem": "recorte aberto; legível, origem de baixa resolução"}, "validacao_davi": "sem_validacao"}))

# ---------------- 70 Choque / CIVD ----------------
T = "In <b>cardiogenic shock</b> the kidney retains salt and water that return to a heart <u>unable to pump them</u>, so {{c1::central venous}} pressure rises"
E = ("Venous congestion raises hydrostatic pressure, giving leg edema and, behind the left heart, <b>pulmonary edema</b>.<br>"
     "In the lesson table, pure pump failure starts relatively low, while volume overload and obstruction raise it.<br>"
     "Hypovolemic shock has a low central venous pressure.<br><br>" + img('coment2011-pvc-tabela.png') + "<br><br>")
IT.append(item(1794491885613, familia='imagem-alvo',
    campos={"Text": T, "Extra": E}, comandos=['imagem'], reescrito=True, modelo={"tipo": "T1", "nid": "1791625434983"},
    comandos_evidencias={"imagem": {"motivo": "O card não tinha figura; a coluna de pressão venosa central da tabela da aula mostra ↓ no hipovolêmico e ↑ no cardiogênico, a relação cobrada.",
                                    "inspecao": "Composição de duas colunas reais da lâmina 3 (Type + Pressão Venosa Central), 593×1088: setas e 'Relatively low' legíveis a 390 px; recorte diferente do usado no organizador de tipos."}},
    revisao_feedback={"lacunas": [lac("central venous", "kidney retains salt and water that return to a heart unable to pump them",
                                      "pulmonary capillary wedge", "A frente fala do volume que volta pelas veias sistêmicas ao coração; a pressão de capilar pulmonar depende do lado esquerdo e o verso a trata como edema pulmonar, não como a medida que sobe pela retenção renal.")],
                      "destaques": {"Text": [dst("cardiogenic shock", "Situa o tipo de choque; ao bater o olho separa o card do hipovolêmico, onde a mesma pressão cai.")],
                                    "Extra": [dst("pulmonary edema", "Liga a congestão venosa à consequência do lado esquerdo, o vizinho que se confunde com a pressão venosa central.")]},
                      "clareza": "Contexto (choque cardiogênico), ação (retenção renal de sal e água que volta a um coração que não bombeia) e alvo (pressão venosa central) estão em ordem natural."},
    causa='Card de relação hemodinâmica sem figura e com uma única palavra destacada; o sublinhado do mecanismo (coração que não bombeia) faltava, e o verso trazia conduta (diurético).',
    prevencao=PREV_NEGRITO, midia=['coment2011-pvc-tabela.png'],
    memoria={"como_melhorou": "Figura da tabela da aula com a coluna da PVC; sublinhado no coração que não bombeia; verso tira a conduta e explica a ressalva da tabela.", "evidencia": {"comando:imagem": "recorte aberto"}, "validacao_davi": "sem_validacao"}))

T = "In <b>shock</b>, <u>tachycardia</u> holds cardiac output up while {{c1::stroke volume}} falls, until a very fast heart no longer fills"
E = ("Cardiac output is heart rate times stroke volume, so a faster rate offsets a smaller stroke.<br>"
     "A faster rate shortens <b>diastole</b> most, so filling and stroke volume fall further.<br><br>" + img('coment2011-fc-vs-tabela.png') + "<br><br>")
IT.append(item(1794491887415, familia='lacuna-derivavel',
    campos={"Text": T, "Extra": E}, comandos=['comentario', 'escrita', 'imagem'], reescrito=True, modelo={"tipo": "T1", "nid": "1791625434983"},
    comandos_evidencias={"escrita": {"motivo": "A lacuna 'diastole' saía de 'to fill' na própria frente; agora a lacuna é o termo que se multiplica pela frequência para dar o débito."},
                         "comentario": {"motivo": "O verso repetia a frente e falava de bloqueio cardíaco; agora explica o débito como produto e por que a diástole encurta mais."},
                         "imagem": {"motivo": "Figura nova: colunas de frequência cardíaca e volume sistólico da tabela da aula, ↑ e ↓ lado a lado em cada tipo de choque.",
                                    "inspecao": "Recorte da lâmina 3 (Type, Frequência Cardíaca, Volume Sistólico), 818×1088, setas legíveis a 390 px; região distinta da usada no card da PVC e no organizador."}},
    revisao_feedback={"lacunas": [lac("stroke volume", "tachycardia holds cardiac output up while",
                                      "preload", "Pré-carga não é o fator que, multiplicado pela frequência, dá o débito, e no choque cardiogênico ela sobe; só o volume sistólico cai em todos os tipos da tabela enquanto a frequência sobe.")],
                      "destaques": {"Text": [dst("shock", "Situa o processo; é o universo do card e do deck.")],
                                    "Extra": [dst("diastole", "Aponta a fase que encurta com a taquicardia, o limite da compensação que o verso explica.")]},
                      "clareza": "Contexto (choque), ação (a taquicardia sustenta o débito) e alvo (o volume sistólico que cai) ficam visíveis; o limite fica no fim da frase."},
    causa='A lacuna era deduzível do próprio texto (enchimento → diástole), o verso só repetia a frente e o card de relação hemodinâmica não tinha figura.',
    prevencao=PREV_ESCRITA, midia=['coment2011-fc-vs-tabela.png'],
    memoria={"como_melhorou": "A lacuna passa ao volume sistólico, que obriga a lembrar débito = FC × VS; o verso dá o porquê do limite (diástole encurta mais); a tabela da aula mostra FC ↑ e VS ↓.", "evidencia": {"comando:escrita": "tapado: 'to fill' não entrega mais", "comando:comentario": "verso novo com o porquê", "comando:imagem": "recorte aberto"}, "validacao_davi": "sem_validacao"}))

T = "After a <b>high spinal cord injury</b>, interruption of <u>descending sympathetic input</u> causes distributive shock through loss of {{c1::vasomotor tone}}."
IT.append(item(1794491888167, familia='negrito-deck-70',
    campos={"Text": T}, reescrito=True, modelo={"tipo": "T1", "nid": "1791631347467"},
    revisao_feedback={"lacunas": [lac("vasomotor tone", "interruption of descending sympathetic input causes distributive shock",
                                      "venous return", "A queda de retorno venoso é consequência; o que a perda simpática tira diretamente das arteríolas e veias é o tônus vasomotor, que explica o choque distributivo.")],
                      "destaques": {"Text": [dst("high spinal cord injury", "Situa a causa do choque neurogênico, o que separa este card dos outros distributivos."),
                                             dst("descending sympathetic input", "Sublinhado no mecanismo que puxa a resposta: sem o simpático descendente, perde-se o tônus.")],
                                    "Extra": [dst("bradycardia", "Destaca o achado que diferencia o neurogênico do hipovolêmico.")]},
                      "clareza": "Contexto (lesão medular alta), mecanismo (perda do simpático descendente) e alvo (tônus vasomotor) em ordem natural."},
    causa='O deck 70 foi escrito com um só negrito por autoral, quase sempre no tema; o mecanismo que leva à resposta ficava sem destaque, ao contrário do padrão AnKing.',
    memoria={"como_melhorou": "O olho cai na lesão medular alta e no simpático descendente, os dois elos que levam à perda de tônus.", "evidencia": {"comentario": "negrito revisto no deck inteiro (similares-G1.json)"}, "validacao_davi": "sem_validacao"}))

T = "<b>Anaphylactic shock</b> is <u>distributive</u> because an {{c1::IgE}}-mediated reaction releases mediators that dilate vessels and increase permeability"
E = "Same logic as septic shock without a microbe: the container dilates and fluid leaks.<br><b>Histamine</b> from mast cells is the main mediator, as in type I hypersensitivity.<br><br>"
IT.append(item(1794491888419, familia='negrito-deck-70',
    campos={"Text": T, "Extra": E}, reescrito=True, modelo={"tipo": "T1", "nid": "1791631347467"},
    revisao_feedback={"lacunas": [lac("IgE", "Anaphylactic shock is distributive because an",
                                      "IgG", "IgG não arma mastócitos para degranulação imediata; a anafilaxia sistêmica é a reação de tipo I, mediada por IgE ligada ao mastócito.")],
                      "destaques": {"Text": [dst("Anaphylactic shock", "Objeto do card; ao bater o olho diz de que choque se trata."),
                                             dst("distributive", "Sublinhado na classe, que liga a anafilaxia ao mecanismo de vasodilatação.")],
                                    "Extra": [dst("Histamine", "Leva o olho ao mediador principal, que o verso acrescenta.")]},
                      "clareza": "Contexto (choque anafilático), classe (distributivo) e alvo (o anticorpo da reação) ficam claros; o verso tira o metatexto 'lesson 64'."},
    causa='Negrito só no tema e verso com metatexto (lesson 64); a fala pediu também análise do deck inteiro, feita na varredura AnKing e no negrito dos 38 autorais.',
    memoria={"como_melhorou": "Classe (distributivo) sublinhada, mediador em negrito no verso, sem referência à aula; deck analisado com varredura AnKing (novas-G1.json).", "evidencia": {"comentario": "varredura-G1.json com decisão por card das seções de choque, CIVD e sepse"}, "validacao_davi": "sem_validacao"}))

T = ("<b>Shock stages</b>, by what happens to the tissues:<br><br>"
     "Reflexes keep <b>heart and brain</b> perfused: {{c1::nonprogressive}}<br>"
     "Hypoxia with <b>lactic acidosis</b> reaches vital organs: {{c1::progressive}}<br>"
     "Restoring flow can no longer <b>prevent death</b>: {{c1::irreversible}}")
E = "Massive bleeding can kill before any compensation starts.<br>In a case, hypotension with rising lactate marks the progressive stage; organ failure despite treatment marks the irreversible one.<br><br>"
IT.append(item(1794491888736, familia='lacuna-derivavel',
    campos={"Text": T, "Extra": E}, comandos=['escrita'], reescrito=True, modelo={"tipo": "T4", "nid": "1793784423639"},
    pendente_motivo='imagem: nenhuma figura real legível mostra os três estágios (lâmina 4 é só texto; AnKing de choque traz desenhos Sketchy ou tabela de hemodinâmica); a tag de imagem fica.',
    comandos_evidencias={"escrita": {"motivo": "As pistas 'spreads' e 'no longer reverses' davam a resposta pela raiz (progressive, irreversible); agora cada linha traz o critério da lâmina 4 sem a raiz."}},
    revisao_feedback={"lacunas": [lac("nonprogressive", "Reflexes keep heart and brain perfused", "compensated", "Compensado é sinônimo clínico, mas a aula nomeia o estágio inicial 'não progressivo'; a lista da lâmina 4 tem esse nome, que é o cobrado."),
                                  lac("progressive", "Hypoxia with lactic acidosis reaches vital organs", "decompensated", "Descompensado descreve a hipotensão, mas a aula chama o estágio de hipóxia generalizada com acidose de 'progressivo'."),
                                  lac("irreversible", "Restoring flow can no longer prevent death", "refractory", "Refratário fala da resposta a drogas; a aula define o estágio em que a lesão celular não volta mesmo com a hemodinâmica corrigida: irreversível.")],
                      "destaques": {"Text": [dst("Shock stages", "Título com o eixo do organizador."),
                                             dst("heart and brain", "Palavra que separa a primeira linha: a perfusão ainda é preservada nas áreas privilegiadas."),
                                             dst("lactic acidosis", "Marca da segunda linha, o achado que define o estágio progressivo."),
                                             dst("prevent death", "Marca da terceira linha: mesmo corrigindo o fluxo, a morte não é evitada.")],
                                    "Extra": []},
                      "clareza": "Título com o eixo, linha vazia e um critério concreto por linha (o que acontece nos tecidos), com o nome do estágio na lacuna."},
    causa='O organizador usava como pista a própria raiz do nome (spreads → progressive, no longer reverses → irreversible), então a resposta saía do texto sem saber o estágio.',
    prevencao=PREV_ESCRITA,
    memoria={"como_melhorou": "Cada linha dá o critério da aula (perfusão de coração e cérebro, acidose lática, morte apesar do fluxo) sem a raiz do nome.", "evidencia": {"comando:escrita": "tapado: nenhuma linha contém a raiz do nome", "comando:imagem": "pendente: sem figura real legível dos estágios"}, "validacao_davi": "sem_validacao"}))

T = "During compensated <b>shock</b>, <u>coronary and cerebral</u> vessels keep their flow because they respond little to {{c1::sympathetic}} vasoconstriction"
E = "Their arterioles follow <b>local metabolites</b> (adenosine, CO₂, nitric oxide), which keep them open while sympathetic tone clamps skin, gut and kidney.<br>So the kidney is among the first organs to suffer.<br><br>"
IT.append(item(1794491889244, familia='negrito-deck-70',
    campos={"Text": T, "Extra": E}, comandos=['comentario'], reescrito=True, modelo={"tipo": "T1", "nid": "1791625434983"},
    pendente_motivo='imagem: nenhuma figura real legível mostra a preservação do fluxo coronário e cerebral (lâminas 1–34 olhadas; AnKing de autorregulação só tem cenas Sketchy); a tag de imagem fica.',
    comandos_evidencias={"comentario": {"motivo": "O verso só dizia que o sangue é redirecionado; agora explica por que coração e cérebro escapam: autorregulação por metabólitos locais."}},
    revisao_feedback={"lacunas": [lac("sympathetic", "coronary and cerebral vessels keep their flow because they respond little to",
                                      "angiotensin", "A angiotensina também contrai, mas a lâmina 4 descreve a compensação inicial como estimulação simpática e catecolaminas, e é a ela que essas áreas privilegiadas respondem pouco.")],
                      "destaques": {"Text": [dst("shock", "Situa o processo."), dst("coronary and cerebral", "Sublinhado nas áreas privilegiadas, o sujeito que a resposta explica.")],
                                    "Extra": [dst("local metabolites", "Dá o mecanismo que substitui o controle simpático nessas áreas.")]},
                      "clareza": "Contexto (choque compensado), sujeito (vasos coronários e cerebrais) e alvo (a vasoconstrição simpática a que respondem pouco) estão claros."},
    causa='O verso descrevia o redirecionamento sem dizer por que coração e cérebro escapam; o negrito do deck ficava só em shock.',
    memoria={"como_melhorou": "Verso com o porquê (autorregulação metabólica) e sublinhado nas áreas preservadas.", "evidencia": {"comentario": "negrito revisto", "comando:comentario": "verso novo", "comando:imagem": "pendente"}, "validacao_davi": "sem_validacao"}))

T = "In <b>progressive shock</b>, cells switch to <u>anaerobic glycolysis</u>, and the resulting {{c1::lactic acidosis}} blunts the vasomotor response, so arterioles dilate and blood pools"
E = "Pooled blood lowers cardiac output further and injures the endothelium, setting up <b>DIC</b>.<br>Now hypoxia reaches vital organs.<br><br>"
IT.append(item(1794491889492, familia='negrito-deck-70',
    campos={"Text": T, "Extra": E}, comandos=['escrita'], reescrito=True, modelo={"tipo": "T1", "nid": "1791631347467"},
    pendente_motivo='imagem: a lâmina 16 tem a cascata isquemia → ácido lático, mas a letra fica com ~7 px no celular mesmo recortada; nenhuma outra figura real achada; a tag de imagem fica.',
    comandos_evidencias={"escrita": {"motivo": "Frente encurtada e com o mecanismo (glicólise anaeróbia) sublinhado; o estágio vai em negrito para separar do choque compensado."}},
    revisao_feedback={"lacunas": [lac("lactic acidosis", "cells switch to anaerobic glycolysis, and the resulting",
                                      "metabolic acidosis", "Acidose metabólica é a categoria; o produto da glicólise anaeróbia que a aula liga à perda da resposta vasomotora é o lactato, e a frente pede o que resulta dessa via.")],
                      "destaques": {"Text": [dst("progressive shock", "Estágio do card; ao bater o olho separa do estágio compensado."),
                                             dst("anaerobic glycolysis", "Sublinhado no mecanismo que produz a resposta.")],
                                    "Extra": [dst("DIC", "Leva o olho à consequência que liga o choque à segunda metade da aula.")]},
                      "clareza": "Estágio, mecanismo (glicólise anaeróbia), alvo (acidose lática) e consequência (vasodilatação e estase) em ordem causal."},
    causa='Frente longa com um só negrito no tema; o mecanismo que leva à resposta não tinha destaque e o estágio não ficava evidente.',
    memoria={"como_melhorou": "Estágio em negrito, mecanismo sublinhado, frente mais curta.", "evidencia": {"comentario": "negrito revisto no deck", "comando:escrita": "frente reescrita", "comando:imagem": "pendente"}, "validacao_davi": "sem_validacao"}))

T = "In <b>cardiogenic shock</b>, the failing heart worsens itself: <u>hypotension</u> lowers {{c1::coronary}} perfusion, and ischemia weakens the myocardium further"
E = "The same fall in output lowers <b>systemic perfusion</b>, and the compensatory vasoconstriction and fluid retention add work to the failing pump.<br><br>" + img('coment2011-cardiogenico-coronaria.png') + "<br><br>"
IT.append(item(1794491892317, familia='lacuna-derivavel',
    campos={"Text": T, "Extra": E}, comandos=['comentario', 'escrita', 'imagem'], reescrito=True, modelo={"tipo": "T1", "nid": "1793984252802"},
    comandos_evidencias={"escrita": {"motivo": "A frente agora diz que o coração piora a si mesmo e a lacuna fica na palavra que fecha o ciclo (coronária), não numa expressão de duas palavras."},
                         "comentario": {"motivo": "O verso tinha conduta (revascularizar, transplante); agora dá o outro ramo da lâmina 7, perfusão sistêmica e compensação que aumentam o trabalho."},
                         "imagem": {"motivo": "Troca do ciclo da lâmina 8 (texto de 6 px, com caixas de tratamento) pela lâmina 7, que mostra hipotensão → perfusão coronária → isquemia → disfunção progressiva.",
                                    "inspecao": "Recorte da lâmina 7, 970×1261: caixas Hypotension, ↓Coronary perfusion pressure, Ischemia, Progressive myocardial dysfunction e o ramo Systemic perfusion legíveis a 390 px."}},
    revisao_feedback={"lacunas": [lac("coronary", "the failing heart worsens itself: hypotension lowers",
                                      "systemic", "A perfusão sistêmica também cai, mas leva à vasoconstrição compensatória; só a perfusão coronária faz o miocárdio isquêmico e fecha o ciclo sobre o próprio coração.")],
                      "destaques": {"Text": [dst("cardiogenic shock", "Situa o tipo de choque."), dst("hypotension", "Sublinhado no elo que dispara o ciclo.")],
                                    "Extra": [dst("systemic perfusion", "Destaca o ramo vizinho que confunde com a resposta, explicado no verso.")]},
                      "clareza": "Contexto (choque cardiogênico), ideia (o coração piora a si mesmo), elo (hipotensão → perfusão coronária) e consequência (isquemia) em ordem."},
    causa='A lacuna de duas palavras ficava num termo genérico e o verso trazia tratamento; a figura do ciclo (lâmina 8) era ilegível e misturava condutas.',
    prevencao=PREV_ESCRITA, midia=['coment2011-cardiogenico-coronaria.png'],
    memoria={"como_melhorou": "Ciclo vicioso explícito na frente, vizinho (perfusão sistêmica) no verso e figura legível da lâmina 7.", "evidencia": {"comando:escrita": "tapado e confrontado com 'systemic'", "comando:comentario": "verso sem conduta", "comando:imagem": "recorte aberto"}, "validacao_davi": "sem_validacao"}))

T = "Microbial products in <b>sepsis</b> activate {{c1::complement}}, whose <u>anaphylatoxins</u> help activate the endothelium and recruit neutrophils"
E = "C3a and C5a raise vascular permeability, and C5a strongly attracts neutrophils.<br>Complement joins TLR signaling and cytokines in the same inflammatory storm.<br><br>" + img('coment2011-complemento-sepse.png') + "<br><br>"
IT.append(item(1794491893642, familia='imagem-alvo',
    campos={"Text": T, "Extra": E}, comandos=['imagem'], reescrito=True, modelo={"tipo": "T1", "nid": "1791631347467"},
    comandos_evidencias={"imagem": {"motivo": "O card não tinha figura; o recorte da figura de Robbins da lâmina 13 mostra endotoxina → ativação do complemento → C3a → ativação endotelial.",
                                    "inspecao": "Recorte 702×470 do canto superior da lâmina 13: Endotoxin and other microbial products, Complement activation, C3 → C3a, Direct and indirect → Endothelial activation; legível a 390 px; região diferente da usada no organizador do endotélio."}},
    revisao_feedback={"lacunas": [lac("complement", "Microbial products in sepsis activate, whose anaphylatoxins",
                                      "macrophages", "Macrófagos também são ativados, mas não geram anafilatoxinas; o sistema cujos fragmentos são anafilatoxinas é o complemento.")],
                      "destaques": {"Text": [dst("sepsis", "Situa o processo."), dst("anaphylatoxins", "Sublinhado nos produtos que levam ao sistema cobrado sem dizer o nome dos fragmentos.")],
                                    "Extra": []},
                      "clareza": "Contexto (sepse), ação (ativa um sistema cujos produtos ativam o endotélio) e alvo (complemento); C3a e C5a saem da frente para não entregar a resposta."},
    causa='Além da falta de figura, a frente citava C3a e C5a, que entregam “complement” pela letra; o defeito escapou porque só o comando de imagem foi lido.',
    prevencao=PREV_ESCRITA, midia=['coment2011-complemento-sepse.png'],
    memoria={"como_melhorou": "Figura da aula com a via do complemento; C3a/C5a passam para o verso e deixam de entregar a resposta.", "evidencia": {"comando:imagem": "recorte aberto"}, "validacao_davi": "sem_validacao"}))

T = "In <b>sepsis</b>, many lymphocytes die by <u>apoptosis</u> and the survivors respond less, leaving the patient in {{c1::immunosuppression}}"
E = "Counter-regulation by <b>IL-10</b> also restrains inflammation.<br>This is why secondary infections follow the septic storm.<br><br>"
IT.append(item(1794491894709, familia='negrito-deck-70',
    campos={"Text": T, "Extra": E}, reescrito=True, modelo={"tipo": "T1", "nid": "1791631347467"},
    revisao_feedback={"lacunas": [lac("immunosuppression", "many lymphocytes die by apoptosis and the survivors respond less",
                                      "lymphopenia", "Linfopenia descreve a contagem, mas a frente inclui também a resposta reduzida dos sobreviventes; o estado do paciente que a aula nomeia é imunossupressão.")],
                      "destaques": {"Text": [dst("sepsis", "Situa o processo."), dst("apoptosis", "Sublinhado no mecanismo que esvazia os linfócitos.")],
                                    "Extra": [dst("IL-10", "Destaca o mediador contrarregulador que o verso acrescenta.")]},
                      "clareza": "Uma frase só: contexto (sepse), mecanismos (apoptose e baixa resposta) e alvo (imunossupressão)."},
    causa='Duas frases e um só negrito no tema; a fala pediu negrito no deck como um todo.',
    memoria={"como_melhorou": "Uma frase, mecanismo sublinhado, verso com o mediador e a consequência.", "evidencia": {"comentario": "negrito revisto no deck"}, "validacao_davi": "sem_validacao"}))

T = "After <b>LPS</b> enters the blood, {{c2::TNF}} and {{c2::IL-1}} peak <u>first</u> and {{c1::IL-6}} rises <u>later</u>"
E = "TNF and IL-1 <b>induce</b> IL-6, which drives the acute phase response in the liver.<br><br>" + img('pt70-curva-lps.png') + "<br><br>"
IT.append(item(1794491895218, familia='negrito-deck-70',
    campos={"Text": T, "Extra": E}, reescrito=True, modelo={"tipo": "T2", "nid": "1792786399910"},
    revisao_feedback={"lacunas": [lac("TNF", "After LPS enters the blood, peak first", "IL-8", "IL-8 vem depois e atrai neutrófilos; as citocinas que a curva da lâmina 12 mostra no primeiro pico são TNF e IL-1."),
                                  lac("IL-1", "After LPS enters the blood, peak first", "IFN-γ", "IFN-γ não é produto direto do monócito estimulado por LPS no primeiro pico; a curva da aula mostra TNF e IL-1."),
                                  lac("IL-6", "rises later", "CRP", "PCR é proteína de fase aguda do fígado, efeito da IL-6; a citocina que sobe depois na curva é a própria IL-6.")],
                      "destaques": {"Text": [dst("LPS", "Situa o estímulo."), dst("first", "Sublinhado na ordem que separa os dois índices."), dst("later", "Sublinhado na ordem que leva à IL-6.")],
                                    "Extra": [dst("induce", "Mostra a relação causal entre o primeiro e o segundo pico.")]},
                      "clareza": "Estímulo, ordem temporal e citocinas de cada pico; a figura é a curva da aula."},
    causa='Negrito só no LPS; a ordem temporal, que é o que discrimina as duas lacunas, não tinha destaque.',
    memoria={"como_melhorou": "Ordem (first/later) sublinhada e relação causal destacada no verso.", "evidencia": {"comentario": "negrito revisto"}, "validacao_davi": "sem_validacao"}))

T = ("Effect of <b>LPS</b> by the amount reaching the body:<br><br>"
     "<b>Low</b>: monocytes and endothelium cause {{c1::local inflammation}}<br>"
     "<b>Moderate</b>: TNF and IL-1 cause {{c1::fever}} and acute phase proteins<br>"
     "<b>High</b>: systemic {{c1::vasodilation}} and DIC, that is, septic shock")
E = "The same mediators protect in small amounts and kill in large ones.<br>High amounts also depress the myocardium and injure the lung.<br><br>" + img('pt70-lps-dose.png') + "<br><br>"
IT.append(item(1794491895468, familia='lacuna-derivavel',
    campos={"Text": T, "Extra": E}, comandos=['escrita'], reescrito=True, modelo={"tipo": "T4", "nid": "1793784423639"},
    comandos_evidencias={"escrita": {"motivo": "Linhas longas com listas e sem destaque da dose; agora cada linha começa pela dose em negrito e traz um efeito na lacuna."}},
    revisao_feedback={"lacunas": [lac("local inflammation", "Low: monocytes and endothelium cause", "sepsis", "Sepse é o quadro sistêmico; em baixa quantidade a lâmina 14 descreve só ativação local."),
                                  lac("fever", "Moderate: TNF and IL-1 cause and acute phase proteins", "neutrophilia", "Neutrofilia também ocorre, mas TNF e IL-1 são os pirógenos da lâmina; o efeito que a linha pede ao lado das proteínas de fase aguda é a febre."),
                                  lac("vasodilation", "High: systemic and DIC, that is, septic shock", "hypotension", "Hipotensão é a consequência; a lâmina 14 lista vasodilatação sistêmica como o efeito do LPS em grande quantidade.")],
                      "destaques": {"Text": [dst("LPS", "Título com o eixo do organizador."), dst("Low", "Dose que separa a primeira linha."), dst("Moderate", "Dose que separa a segunda linha."), dst("High", "Dose que separa a terceira linha.")],
                                    "Extra": []},
                      "clareza": "Título com o eixo (quantidade de LPS), linha vazia e uma dose por linha com o efeito na lacuna."},
    causa='O organizador listava vários efeitos por linha e escondia a dose, que é o critério; a lacuna “vasodilation” ficava no meio de uma lista longa.',
    prevencao=PREV_ESCRITA,
    memoria={"como_melhorou": "Uma dose por linha em negrito, um efeito por lacuna, o resto no verso.", "evidencia": {"comando:escrita": "tapado por linha"}, "validacao_davi": "sem_validacao"}))

T = "Coagulation factors are made in the <b>liver</b> and the {{c1::mononuclear phagocyte}} system, so production <u>cannot keep pace</u> with consumption in <b>DIC</b>"
IT.append(item(1794491899268, familia='negrito-deck-70',
    campos={"Text": T}, reescrito=True, modelo={"tipo": "T1", "nid": "1791631347467"},
    revisao_feedback={"lacunas": [lac("mononuclear phagocyte", "Coagulation factors are made in the liver and the system",
                                      "endothelium", "O endotélio faz fator de von Willebrand, mas a lâmina 24 dá fígado e sistema fagocítico mononuclear como fontes dos fatores.")],
                      "destaques": {"Text": [dst("liver", "Primeira fonte, visível, que ajuda a lembrar a segunda."),
                                             dst("cannot keep pace", "Sublinhado na consequência que liga a produção ao consumo."),
                                             dst("DIC", "Situa a doença do card.")],
                                    "Extra": []},
                      "clareza": "Fontes dos fatores, por que não acompanham o consumo e a doença: tudo na frente, em ordem."},
    causa='O único negrito ficava no fim (DIC); a fonte visível e a consequência que fazem o card ensinar não chamavam o olho.',
    memoria={"como_melhorou": "Fígado em negrito e a consequência sublinhada.", "evidencia": {"comentario": "negrito revisto"}, "validacao_davi": "sem_validacao"}))

T = ("<b>DIC</b> triggers, by mechanism:<br><br>"
     "<b>Mucin</b>, placental products, leukemic granules, endotoxin: {{c1::thromboplastic}} substances<br>"
     "Lupus <b>immune complexes</b>, burns, meningococci: diffuse {{c1::endothelial}} injury")
E = "Both routes end the same way: <b>tissue factor</b> exposed in thousands of capillaries at once.<br><br>" + img('pt70-civd-patogenese.png') + "<br><br>"
IT.append(item(1794491899516, familia='lacuna-derivavel',
    campos={"Text": T, "Extra": E}, comandos=['escrita'], reescrito=True, modelo={"tipo": "T4", "nid": "1793784423639"},
    comandos_evidencias={"escrita": {"motivo": "O título 'by how they start clotting' não nomeava o eixo e a segunda lacuna tinha duas palavras; agora o eixo é o mecanismo da lâmina 25, os exemplos são a pista e cada lacuna tem uma palavra."}},
    revisao_feedback={"lacunas": [lac("thromboplastic", "Mucin, placental products, leukemic granules, endotoxin", "procoagulant", "Pró-coagulante é genérico e vale para as duas linhas; a lâmina 25 chama este grupo de fatores tromboplásticos liberados no sangue."),
                                  lac("endothelial", "Lupus immune complexes, burns, meningococci: diffuse injury", "vascular", "Lesão vascular é ampla demais; os três exemplos lesam o revestimento interno, e a aula nomeia o grupo como lesão endotelial difusa.")],
                      "destaques": {"Text": [dst("DIC", "Título: a doença cujos gatilhos se organizam."), dst("Mucin", "Exemplo-chave da primeira linha, o que mais cai em prova."), dst("immune complexes", "Exemplo-chave da segunda linha, que separa a lesão do endotélio.")],
                                    "Extra": [dst("tissue factor", "Destino comum das duas vias, que o verso acrescenta.")]},
                      "clareza": "Eixo (mecanismo) no título, exemplos visíveis como pista e o nome do grupo na lacuna, sem tradução que entregue a resposta."},
    causa='Título vago e uma lacuna de duas palavras; a tentativa anterior entregava a lesão endotelial pela tradução do critério.',
    prevencao=PREV_ESCRITA,
    memoria={"como_melhorou": "Eixo nomeado, exemplos como pista, uma palavra por lacuna e o destino comum (fator tecidual) no verso.", "evidencia": {"comentario": "reescrito", "comando:escrita": "tapado; sem tradução do nome"}, "validacao_davi": "sem_validacao"}))

# estado/pendências: comando parcialmente cumprido mantém estado corrigido nos comandos listados
for it in IT:
    if it['pendente_motivo'] and not it['comandos']:
        it['estado'] = 'pendente'

json.dump(IT, open(P / 'propostas-G1.json', 'w'), ensure_ascii=False, indent=1)
for it in IT:
    for k, v in it['campos'].items():
        if k == 'Extra':
            print(it['nid'], 'Extra palavras', palavras(v))
        if k == 'Text':
            print(it['nid'], 'Text palavras', palavras(re.sub(r'\{\{c\d+::(.*?)(::.*?)?\}\}', r'\1', v)))
print(len(IT), 'propostas')
