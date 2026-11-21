"""Lista v2 do Caso 01 (UC21, Insuficiência respiratória: pneumonia pneumocócica que evolui para insuficiência respiratória), 21/11, Claude.
Davi (F-20261121-CLAUDE-01/02): visão geral do mecanismo, comparativos, toda pergunta do caso com card, prova como modelo."""
import json
from pathlib import Path

R = Path(__file__).parent
BLOCOS = [
    {"id": "B1", "titulo": "O caso: Catarina, pneumonia comunitária subestimada que evolui em 48 h para insuficiência respiratória", "papel": "exemplo", "ilustra": "B4"},
    {"id": "B2", "titulo": "O pulmão normal: árvore, membrana alvéolo-capilar, pneumócitos, surfactante e defesas", "papel": "principio"},
    {"id": "B3", "titulo": "Física da troca: Fick, La Place, V/Q, shunt × espaço morto, O₂ × CO₂, curva da hemoglobina", "papel": "principio"},
    {"id": "B4", "titulo": "Pneumonia: causa, predisposição, exsudato e achados (semiologia, RX, histologia, lavado, hemograma)", "papel": "principio"},
    {"id": "B5", "titulo": "Ácido-base: os quatro distúrbios, tampões, sistema aberto × fechado e as três gasometrias", "papel": "principio"},
    {"id": "B6", "titulo": "Insuficiência respiratória: hipoxêmica × hipercápnica, fadiga, hipóxia celular e sinais de alarme", "papel": "principio"},
    {"id": "B7", "titulo": "Gravidade e nível de atenção", "papel": "principio"},
    {"id": "B8", "titulo": "Comunicação, autonomia, atestado e ouvidoria", "papel": "principio"},
]
L, A, P, LV = "lamina", "apostila", "prova", "livro"
F3 = "Caso 01 - slides do grupo 11.pdf"; F4 = "Insuficiência respiratória - Etapas 1 a 3 - múltiplos professores.pdf"

I = [
 ("L1a", L, "1", None, "B6", "T4", "Visão geral: a infecção enche o alvéolo, a troca falha, vem hipoxemia, depois retenção de CO₂ e falência celular",
  "o objetivo do caso é ligar a hipóxia e a inflamação aos sinais e aos exames, do alvéolo à célula"),
 ("L2a", L, "2", None, "B6", "T4", "Competências: hipóxia, ácido-base, membrana alvéolo-capilar, V/Q, germes da pneumonia, mucociliar, sinais de alarme, RX de preenchimento",
  "cada competência é um elo da cadeia que leva da pneumonia à insuficiência respiratória"),
 ("L3a", L, "3", None, "B4", "T1", "Febre, tosse com expectoração que fica amarela e mal-estar há 1 semana: infecção bacteriana do trato respiratório baixo",
  "a expectoração purulenta é feita de neutrófilos que chegaram contra bactéria"),
 ("L3b", L, "3", None, "B4", "T1", "Predisposição: ex-tabagista 10 anos-maço e diabetes",
  "o tabaco deixa o elevador mucociliar lento e o diabetes piora a fagocitose, e a bactéria chega ao alvéolo"),
 ("L3c", L, "3", None, "B4", "T3", "Consolidação no ápice direito: macicez, murmúrio diminuído, estertores crepitantes e broncofonia aumentada (pectorilóquia)",
  "alvéolo cheio de líquido conduz melhor o som da voz e não deixa o ar entrar; a percussão fica maciça"),
 ("L4a", L, "4", None, "B8", "T1", "Médico não ouve a queixa da paciente que diz não estar bem para ir para casa",
  "a queixa do paciente é dado clínico; ignorar foi falha clínica antes de ser ética"),
 ("L4b", L, "4", None, "B8", "T1", "A filha pede atestado; o médico diz que só o médico do trabalho pode dar",
  "qualquer médico pode atestar incapacidade para o trabalho; a recusa estava errada"),
 ("L4c", L, "4", None, "B6", "T1", "Dois dias depois: dispneia, ortopneia, cianose, confusão, FR 28, batimento de asa de nariz e tiragem: insuficiência respiratória",
  "o esforço respiratório aumenta e o cérebro sofre com a hipoxemia"),
 ("L4d", L, "4", None, "B4", "T1", "Amoxicilina tomada uma vez ao dia em vez de 8/8 h: dose insuficiente",
  "a concentração do antibiótico fica abaixo do necessário boa parte do dia e a bactéria avança"),
 ("L4e", L, "4", None, "B4", "T1", "Macicez em todo o hemitórax direito e metade inferior do esquerdo: consolidação extensa bilateral",
  "o exsudato se espalhou por vários lobos em 48 h"),
 ("L5a", L, "5", None, "B5", "T3", "Gasometria 1 (pH 7,50, pCO₂ 26): alcalose respiratória por hiperventilação",
  "febre, dor e receptores pulmonares aceleram a respiração e lavam o CO₂"),
 ("L5b", L, "5", None, "B5", "T1", "Gasometria 2 (pH 7,35, pCO₂ 40, Sat 88%): pseudonormal; a compensação se perdeu",
  "o pH normal esconde que o pulmão já não elimina CO₂ como antes e o bicarbonato começou a cair"),
 ("L5c", L, "5", None, "B5", "T1", "Gasometria 3 (pH 7,14, pCO₂ 62, HCO₃⁻ 15, pO₂ 55): acidose mista grave",
  "CO₂ retido pelo pulmão consolidado e cansado, e lactato da hipóxia consumindo bicarbonato"),
 ("L5d", L, "5", None, "B6", "T1", "FR 17 na UTI com pCO₂ 62 não é melhora: é fadiga respiratória",
  "o músculo respiratório exausto deixa de responder, e a ventilação cai antes da parada"),
 ("L5e", L, "5", None, "B4", "T1", "Lavado broncoalveolar: neutrófilos e cocos gram-positivos em cadeia",
  "cocos gram-positivos em cadeia no pulmão apontam o pneumococo, a causa mais comum de pneumonia comunitária"),
 ("L6a", L, "6", None, "B4", "T1", "Hemograma: leucocitose com neutrofilia crescente",
  "a medula libera neutrófilos contra a bactéria, e a proporção sobe com a piora"),
 ("L6b", L, "6", None, "B4", "T6", "RX: opacidade de preenchimento alveolar no ápice direito que vira consolidação bilateral em 48 h",
  "o ar (preto) é substituído por exsudato (branco) no parênquima"),
 ("L7a", L, "7", None, "B4", "T6", "Lavado ao Gram: cocos gram-positivos em cadeia e polimorfonucleares",
  "a imagem identifica o germe e a resposta neutrofílica"),
 ("L7b", L, "7", None, "B2", "T6", "Histologia do pulmão normal: alvéolos com septos finos e ar",
  "comparar o normal é o que torna visível o alvéolo cheio da pneumonia"),
 ("L8a", L, "8", None, "B4", "T6", "Histologia da paciente: exsudato de neutrófilos, edema e fibrina preenchendo os alvéolos",
  "o alvéolo deixa de ter ar e passa a ter pus, e a troca para nesse ponto"),
 ("L8b", L, "8", None, "B4", "T1", "Pergunta 1: pneumonia comunitária pneumocócica, com melhora após UTI e tratamento adequado",
  "sinais de consolidação, RX, lavado e histologia convergem no diagnóstico"),
 ("L8c", L, "8", None, "B5", "T4", "Pergunta 2: acidose e alcalose respiratória × metabólica pelo distúrbio primário",
  "respiratório mexe no CO₂, metabólico mexe no bicarbonato; o outro sistema compensa"),
 ("L9a", L, "9", None, "B5", "T5", "Pergunta 3: [H⁺] 31,6 nmol/L no dia 16 e 72,4 no dia 18; aumento de cerca de 130%",
  "pH é logaritmo, então uma queda de 0,36 no pH mais que dobra o H⁺"),
 ("L9b", L, "9", None, "B3", "T2", "Pergunta 4: membrana alvéolo-capilar inflamada fica permeável, o exsudato invade interstício e alvéolo",
  "o endotélio ativado deixa sair proteína e células, e o caminho do O₂ engrossa"),
 ("L9c", L, "9", None, "B3", "T3", "Pergunta 5: V/Q normal, shunt (perfundido sem ventilação) e espaço morto (ventilado sem perfusão)",
  "na pneumonia o alvéolo cheio recebe sangue sem ar: shunt"),
 ("L9d", L, "9", None, "B3", "T1", "Lei de Fick: troca = área × gradiente × constante / espessura",
  "a pneumonia diminui a área e o gradiente e aumenta a espessura ao mesmo tempo"),
 ("L9e", L, "9", None, "B2", "T4", "Pergunta 6: defesas pulmonares (tosse, mucociliar, macrófago, IgA) e fatores predisponentes",
  "quando a defesa cai, a bactéria aspirada chega ao alvéolo e se multiplica"),
 ("L10a", L, "10", None, "B5", "T4", "Pergunta 7: tampões intravasculares (bicarbonato, hemoglobina, proteínas), intersticiais e intracelulares",
  "o bicarbonato é o mais eficaz porque é sistema aberto, ligado ao pulmão"),
 ("L10b", L, "10", None, "B5", "T3", "Bicarbonato em sistema aberto (pulmão elimina CO₂) × fechado (pulmão falha)",
  "sem eliminar CO₂, o tampão satura e a acidose explode"),
 ("L10c", L, "10", None, "B6", "T2", "Pergunta 8: hipóxia → glicólise anaeróbica (2 ATP) → falha da Na⁺/K⁺-ATPase → edema celular e lactato",
  "sem oxigênio a célula perde energia, as bombas param e o ácido lático se acumula"),
 ("L10d", L, "10", None, "B5", "T1", "Acidose altera a carga das proteínas e o tampão delas depende do pKa",
  "grupos com pKa perto do pH (histidina) aceitam H⁺, e a proteína muda de função"),
 ("L10e", L, "10", None, "B3", "T2", "Pergunta 9: surfactante do pneumócito II reduz a tensão superficial; na pneumonia cai e o alvéolo pequeno colapsa (La Place)",
  "P = 2T/r: sem surfactante o alvéolo pequeno precisa de pressão enorme e fecha"),
 ("L10f", L, "10", None, "B4", "T1", "Pergunta 10: biópsia com exsudato fibrinopurulento explica consolidação, hipoxemia e expectoração",
  "o que se vê no microscópio é o que se ouve no tórax e se vê no RX"),
 ("L10g", L, "10", None, "B7", "T3", "Pergunta 11: 1ª fase já pedia atenção secundária; 2ª fase, terciária (UTI)",
  "sinais de gravidade e risco social mudam o nível de atenção"),
 ("L10h", L, "10", None, "B8", "T1", "Pergunta 12: comunicação sem escuta fere a autonomia; atestado e ouvidoria são direitos",
  "a filha pode pedir pela mãe, e a ouvidoria é canal legítimo do SUS"),
 # apostila NEBLI do caso
 ("F4p4", A, F4 + ", p. 4-6", "F4", "B2", "T1", "Árvore: traqueia, brônquio com cartilagem, bronquíolo sem cartilagem, bronquíolo respiratório, alvéolo",
  "a ramificação multiplica a área de troca; o bronquíolo sem cartilagem fecha fácil"),
 ("F4p7", A, F4 + ", p. 7-9", "F4", "B2", "T3", "Pneumócito I (cobre 95%, troca) × pneumócito II (produz surfactante, repõe o I)",
  "um forma a barreira fina, o outro produz e regenera"),
 ("F4p8", A, F4 + ", p. 8", "F4", "B2", "T4", "Membrana alvéolo-capilar: surfactante, pneumócito I, membrana basal, endotélio (0,3 µm)",
  "é a parede mais fina do corpo, e por isso a troca é rápida no normal"),
 ("F4p10", A, F4 + ", p. 10-12", "F4", "B2", "T2", "Elevador mucociliar: camada gel captura, camada sol deixa o cílio bater; o cigarro paralisa e faz metaplasia escamosa",
  "o muco parado vira meio de cultura para bactéria"),
 ("F4p14", A, F4 + ", p. 14", "F4", "B3", "T3", "Hipoxemia aparece antes da hipercapnia porque o CO₂ difunde ~20 vezes mais rápido que o O₂",
  "a solubilidade do CO₂ compensa o peso maior; só a falência grave retém CO₂"),
 ("F4p15", A, F4 + ", p. 15", "F4", "B3", "T1", "Sem surfactante, alvéolos pequenos colabam: membrana hialina do prematuro e SDRA",
  "a mesma física de La Place aparece em outras doenças"),
 ("F4p17", A, F4 + ", p. 16-17", "F4", "B3", "T3", "Shunt não melhora com O₂ suplementar; espaço morto melhora",
  "no shunt o O₂ extra não chega ao alvéolo cheio onde o sangue passa"),
 ("F4p18", A, F4 + ", p. 18", "F4", "B5", "T1", "O bicarbonato tampona bem a pH 7,4 apesar do pKa 6,1 porque o sistema é aberto",
  "o pulmão retira o CO₂ produzido, então a reação continua"),
 ("F4p19", A, F4 + ", p. 19", "F4", "B5", "T1", "Na acidose o H⁺ entra na célula trocado por K⁺: hipercalemia",
  "o tampão intracelular recebe metade da carga ácida aguda"),
 ("F4p21", A, F4 + ", p. 20-21", "F4", "B5", "T1", "Sat 95% no dia 16 tranquiliza falsamente: o pulmão são e a hiperventilação compensam",
  "o sistema já estava no limite e qualquer piora derruba a troca"),
 ("F4p22", A, F4 + ", p. 22", "F4", "B4", "T1", "Virulência do pneumococo: cápsula antifagocítica e pneumolisina",
  "a cápsula exige anticorpo opsonizante, e a toxina perfura a membrana alveolar"),
 ("F4p25", A, F4 + ", p. 25", "F4", "B5", "T1", "Comparar a gasometria 2 com a 1: a pCO₂ subiu de 26 para 40, então a compensação acabou",
  "um pH normal só é tranquilizador se a pCO₂ estiver como esperado para a doença"),
 ("F4p26", A, F4 + ", p. 26", "F4", "B6", "T1", "Sat 88% corresponde a pO₂ perto de 55, na parte íngreme da curva da hemoglobina",
  "abaixo disso pequenas quedas de pO₂ derrubam muito a saturação"),
 ("F4p28", A, F4 + ", p. 28", "F4", "B8", "T4", "Medicina centrada na pessoa: explorar a experiência, entender o contexto, decidir junto, orientar sinais de alarme",
  "a alta sem orientação nem escuta violou os quatro componentes"),
 # slides do grupo
 ("F3p5", A, F3 + ", p. 5", "F3", "B5", "T6", "Diagrama de interpretação da gasometria (American Thoracic Society)",
  "a sequência pH → pCO₂ → HCO₃⁻ decide o distúrbio primário"),
 ("F3p13", A, F3 + ", p. 13-14", "F3", "B3", "T6", "Esquema V/Q: shunt (V/Q → 0) e espaço morto (V/Q → ∞)",
  "os dois extremos da relação explicam a hipoxemia"),
 ("F3p20", A, F3 + ", p. 20", "F3", "B6", "T1", "Anaerobiose: de ~36 para 2 ATP por glicose, déficit acima de 90%",
  "a falta de ATP explica a falência de bombas e a acidose lática"),
 # prova única (modelo do que é cobrado)
 ("PRp6", P, "p. 6", "F5", "B6", "T1", "Questão 1 da prova: cianose e agitação são sinais de maior gravidade na pneumonia",
  "indicam hipoxemia que já afeta o cérebro, não só esforço respiratório"),
 ("PRp6b", P, "p. 6", "F5", "B3", "T3", "Questão 2 da prova: exsudato (pneumonia, rico em proteína) × transudato (edema cardiogênico, pobre em proteína)",
  "na inflamação a parede fica permeável; na congestão é só pressão"),
 ("PRp7", P, "p. 7", "F5", "B8", "T1", "Questão 4 da prova: atestado e autonomia do paciente diante do pedido do acompanhante",
  "quem decide sobre o próprio afastamento é o paciente capaz"),
 ("PRp8", P, "p. 8", "F5", "B3", "T1", "Questão 7 da prova: hipoxemia da pneumonia por shunt intrapulmonar e membrana espessada (Fick)",
  "o alvéolo cheio é perfundido sem ventilar e a difusão cai"),
 ("PRp8b", P, "p. 8", "F5", "B4", "T1", "Questões 8 e 9 da prova: leucocitose com desvio à esquerda; disfagia pós-AVC predispõe à aspiração",
  "a perda da proteção da via aérea leva conteúdo da boca e do estômago ao pulmão"),
 ("PRp9", P, "p. 9", "F5", "B2", "T1", "Questões 12 e 13 da prova: clearance mucociliar e histologia alveolar com La Place",
  "o alvéolo sem surfactante colapsa na expiração, quando o raio é menor"),
 ("PRp10", P, "p. 10", "F5", "B6", "T1", "Questão 18 da prova: hipóxia grave com extremidades frias leva a metabolismo anaeróbico e lactato",
  "o tecido sem oxigênio faz ácido lático e acidose metabólica"),
 ("PRp11", P, "p. 11", "F5", "B5", "T1", "Questão 21 da prova: acidose mista respiratória e metabólica em sistema fechado",
  "pulmão que falha não elimina CO₂ e o lactato consome bicarbonato"),
 ("PRp12", P, "p. 12", "F5", "B3", "T1", "Questão 23 da prova: efeito Bohr, acidose e CO₂ reduzem a afinidade da hemoglobina pelo O₂",
  "a curva desvia à direita e a hemoglobina solta O₂ no tecido, mas capta pior no pulmão"),
 ("PRp13", P, "p. 13", "F5", "B5", "T1", "Questão 25 da prova: gasometria alterada por ocupação alveolar e fadiga respiratória",
  "o alvéolo ocupado não troca e o músculo cansado não ventila"),
]
LIVRO = [
 ("LV1", LV, "Robbins p. 720", None, "B4", "T3", "Broncopneumonia (consolidação em placas) × pneumonia lobar (lobo inteiro)",
  "o mesmo germe pode dar os dois padrões conforme a defesa do paciente"),
 ("LV2", LV, "Robbins p. 720-721", None, "B4", "T4", "Estágios da pneumonia lobar: congestão, hepatização vermelha, hepatização cinza, resolução",
  "o exsudato muda de hemácias e neutrófilos para fibrina e depois é reabsorvido"),
 ("LV3", LV, "Robbins p. 719", None, "B2", "T1", "Defesas locais derrubadas por perda da tosse, lesão mucociliar, macrófago prejudicado e congestão",
  "cada falha deixa a bactéria chegar ao alvéolo"),
]
itens = []
for t in I + LIVRO:
    rid, fonte, ref, arq, bloco, tipo, saber, porque = t
    it = {"id": rid, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": "", "porque": porque}
    if arq:
        it["arquivo"] = arq
    itens.append(it)
F3_SEM = {str(i): "repete a resposta do relatório do grupo à mesma pergunta, já na lista pela pergunta do caso" for i in range(1, 32) if i not in (5, 13, 14, 20)}
for i in (29, 30, 31):
    F3_SEM[str(i)] = "só referências bibliográficas"
F3_SEM["1"] = "capa com nomes do grupo"
F4_SEM = {"1": "capa da apostila", "2": "sumário da apostila", "3": "resumo do caso, já nas páginas do texto oficial", "5": "continuação da árvore (p. 4)", "6": "figura da árvore (p. 4)",
          "9": "continuação da membrana (p. 8)", "11": "figura do elevador (p. 10)", "12": "continuação do elevador (p. 10)", "13": "Fick, já na pergunta 5 (L9d)",
          "16": "figura de shunt e espaço morto (p. 17)", "20": "dia 16 já nas lâminas 3 e 5", "23": "figura do RX já na lâmina 6", "24": "histologia já na lâmina 8",
          "27": "cálculo de H⁺ já na pergunta 3 (L9a)", "29": "infográfico que resume os itens já listados", "30": "resumo dos itens já listados", "31": "resumo dos itens já listados"}
for i in range(32, 51):
    F4_SEM[str(i)] = "Etapas 2 e 3 (questões e gabarito) que cobram os itens já listados"
PR_SEM = {"1": "história da prova (paciente com disfagia pós-AVC), usada na questão 9", "2": "exame físico da prova", "3": "tabela de exames da prova", "4": "exames da prova (cardiologia)",
          "5": "exames da prova (rim)", "14": "questões de coração e rim, Casos 02 e 03", "15": "sem conteúdo"}
d = {"versao": 2, "revisao_feedback": 1,
     "o_que_a_aula_ensina": ("O caso 01 ensina a insuficiência respiratória a partir de uma pneumonia pneumocócica: o pulmão normal (árvore, membrana alvéolo-capilar, pneumócitos, "
                             "surfactante, elevador mucociliar), a física da troca (Fick, La Place, V/Q, shunt × espaço morto, por que o O₂ falha antes do CO₂), como a defesa derrubada "
                             "deixa a bactéria encher o alvéolo de exsudato, e a evolução das três gasometrias (alcalose respiratória → pseudonormal → acidose mista) com tampões, "
                             "sistema aberto × fechado, hipóxia celular e fadiga. Fecha com nível de atenção e ética da comunicação."),
     "onde_se_encaixa": "Primeiro caso do módulo Grandes Insuficiências (DIC I, UC21, 1º semestre de 2026); usa fisiologia respiratória e ácido-base da UC01/UC02 e inflamação da UC03.",
     "o_que_lembrar": ("Que a pneumonia enche o alvéolo e transforma-o em shunt: a hipoxemia vem primeiro e o CO₂ só se acumula quando o pulmão e o músculo falham, levando "
                       "de alcalose respiratória a acidose mista; e que um pH normal no meio do caminho pode ser só compensação perdida."),
     "clinica_e_tema": True, "motivo_clinica": "UC21 é discussão de caso clínico: a insuficiência respiratória é o tema; conduta só em uma linha do organizador (F-20261121-CLAUDE-02).",
     "blocos": BLOCOS, "itens": itens,
     "laminas_sem_conteudo": {"11": "só bibliografia", "12": "página vazia"},
     "paginas_sem_conteudo": {"F2": {"1": "repete as perguntas orientadoras do texto oficial (p. 8–11)", "2": "repete as perguntas orientadoras do texto oficial (p. 8–11)"},
                              "F3": F3_SEM, "F4": F4_SEM, "F5": PR_SEM},
     "trechos": {"F5": "1-15"}}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
