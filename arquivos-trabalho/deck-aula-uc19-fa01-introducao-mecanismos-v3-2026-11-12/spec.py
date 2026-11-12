# Especificação curada — UC19 01 Introdução à farmacologia e mecanismos de ação dos fármacos (UC19 P1, Farmacologia; Emer S. Ferro; 69 lâminas).
# Ordem = lâminas. AnKing das seções do assunto (decididas nota a nota) → NEBLI vivo → autoral SÓ para lacuna provada (busca/cobertura.tsv), filho de Modelo elogiado.
import json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 19
REESCRITA_MOTIVOS = {"ak1499356681502": {"Text": "negrito retirado de dentro das lacunas (cGMP, smooth muscle); o template já destaca a resposta (MODELOS C1, gate forma das lacunas); texto igual"},
 "ak1509225955344": {"Extra": "crédito da foto retirado (sem crédito visível no card, MEMORY §7); texto e figura do AnKing mantidos"}, "ak1484768430296": {"Extra": "crédito da foto retirado (sem crédito visível no card, MEMORY §7); texto e figura do AnKing mantidos"}, "ak1484768435794": {"Extra": "crédito da foto retirado (sem crédito visível no card, MEMORY §7); texto e figura do AnKing mantidos"},
 "ak1484768467897": {"Extra": "crédito da foto retirado (sem crédito visível no card, MEMORY §7); texto e figura do AnKing mantidos"}, "ak1484768461819": {"Extra": "crédito da foto retirado (sem crédito visível no card, MEMORY §7); texto e figura do AnKing mantidos"}, "ak1484950518844": {"Extra": "crédito da foto retirado (sem crédito visível no card, MEMORY §7); texto e figura do AnKing mantidos"},
 "ak1472265265781": {"Extra": "acrescentada uma linha com o mecanismo da arritmia por hipercalemia (lâmina 34, q38); o AnKing não tinha Extra"},
 "ak1490066300391": {"Extra": "acrescentado o exemplo do propranolol (lâmina 56, q36) para a prova recuperar o antagonista competitivo β"},
 "sh-1791743345958": {"Extra": "Extra já editado na corrida da UC03 37/38 (nota NEBLI viva); esta corrida não muda o texto"},
 "sh-1792241258898": {"Extra": "linha sobre psicose acrescentada na corrida do Grand Round 1 (nota NEBLI viva); esta corrida não muda o texto"},
 "sh-1791668521339": {"Extra": "nota NEBLI viva da UC03 32; esta corrida não muda o texto", "Text": "lacuna do nome retirada numa correção anterior da UC03 32 (nota viva, histórico preservado); esta corrida não muda o texto"},
 "ak1472500374903": {"Extra": "mesmo texto do AnKing; retirada a figura de músculo estriado × liso, genérica, que não mostra o canal de Ca²⁺ cobrado (MODELOS C5: imagem direcionada)"}, "ak1461624498591": {"Extra": "mesmo texto e mesma figura do AnKing; só a largura fixa de 400 px virou responsiva (gate de figura legível no celular, F-20261110-CODEX-01)"}}
SECOES_MOTIVO = ""
SECOES_DA_AULA = [l for l in (HERE / "busca" / "secoes-da-aula.txt").read_text(encoding="utf-8").split() if l]
AUTORAL_EXCECAO = ("Aula de princípios gerais de farmacodinâmica: fármaco × medicamento, classes de alvo, afinidade × atividade intrínseca, modelo dos dois estados, "
                   "agonismo inverso/tendencioso, tipos de antagonismo e janela terapêutica não têm card em AnKing nem nas Referências Externas (três caminhos, busca/); "
                   "cada autoral responde a item da lista congelada e várias recriam cards que Davi já elogiou.")
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc19-fa01-20261112a"
SHORT = "u19fa01"
LESSON = "2026-uc19-farmacologia-01-introducao-mecanismos"
DECK = "NEBLI::UC19::P1::Farmacologia::01 Introdução à farmacologia e mecanismos de ação"
CRITERIOS = "MEMORY.md + pipeline v19 + MODELOS-AUTORAL + FEEDBACKS até F-20261112-CLAUDE-04 + PLANO-FARMACO-2026-11-12, lidos em 12/11/2026"
_IMGS = {"s40": "u19fa01-s40-curvas-abc.png", "s42": "u19fa01-s42-agonismo-constitutivo.png", "s44": "u19fa01-s44-dois-estados.png",
         "s54": "u19fa01-s54-competitivo-naocompetitivo.png", "s60": "u19fa01-s60-curvas-quantais.png"}
MEDIA = {v: f"img/{v}" for v in _IMGS.values()}
IMG = lambda k: f'<img src="{_IMGS[k]}" style="width:100%;max-width:850px;height:auto">'
IMGX = lambda k: "<br><br>" + IMG(k)
BUSCA = ("Três caminhos (12/11): seções FirstAid 07–09, Physeo 04, Sketchy 06 e Bootcamp 09 do assunto (busca/secoes), Bootcamp 08 e OME lidos como apoio; "
         "palavra-chave com sinônimos em AnKing e Referências Externas (busca/anking.txt); significado em todos os acervos e no NEBLI vivo, uma consulta por item "
         "(busca/semantica.jsonl). ")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


def F(loc, trecho):
    return [{"localizador": loc, "trecho": trecho}]


A_, B_, C_, D_, E_, G_, H_, I_, J_, L_ = ("A-farmaco", "B-fk-fd", "C-alvos", "D-sem-alvo", "E-especificidade", "G-afinidade-potencia",
                                          "H-agonismo", "I-antagonismo", "J-seguranca", "L-extras-alvos")
EXCLUIDOS = [
 (1490066326803, "repete 1490066326802: só a frase mnemônica, sem os fármacos de índice terapêutico estreito"),
 (1472426609949, "outro assunto: semelhança estrutural de inibidor reversível com o substrato é enzimologia (UC01), sem princípio desta aula"),
 (1472426614133, "outro assunto: semelhança estrutural de inibidor irreversível com o substrato é enzimologia (UC01)"),
 (1472426616871, "outro assunto: semelhança estrutural de inibidor não competitivo é enzimologia (UC01)"),
 (1472426626716, "repete o sítio ativo de 1472426631686 (o contraste que importa é o não competitivo fora do sítio)"),
 (1472426629660, "repete o sítio ativo de 1472426631686"),
 (1484950460397, "fármaco específico (butorfanol κ/μ): destino no extra 07 de mecanismos; o princípio de agonista parcial já está em 1484950415236"),
 (1484950499429, "fármaco específico (pentazocina/nalbufina): destino no extra 07; LowerYield"),
 (1490066280055, "repete a resposta de 1490066276769 (eficácia = efeito máximo); Vmax é a leitura enzimológica do mesmo fato"),
 (1490066290359, "repete a resposta de 1490066293330 (EC50 indica potência), que é a forma cobrada na prova (Stephen e3)"),
 (1472426621969, "repete a resposta 'No' de 1472426631686; o irreversível já está no organizador c-antagonismo-tipos (ligação covalente)"),
 (1472426624361, "repete a resposta 'No' de 1472426631686; o não competitivo insuperável está em 1490066311609"),
 (1509226354814, "clínica lateral (F-20261112-CLAUDE-06): conduta de hidratação na cisplatina; a nefrotoxicidade fica em 1509225955344"),
 (1472747945251, "clínica lateral (F-20261112-CLAUDE-06): contraindicação nitrato + PDE5; a cadeia NO → GMPc → PDE5 já está nos cards da lâmina 30"),
 (1484768435794, "revisor 12/11: resposta binária (enhance) e repete 1484768467897, que já cobra o efeito do benzodiazepínico no GABA-A"),
 (1490066286562, "revisor 12/11: repete 1490066314616 (parcial reduz a eficácia)"),
 (1472426619514, "revisor 12/11: Yes/No de enzimologia; o superável está em 1490066305390 e no organizador c-antagonismo-tipos"),
 (1472426631686, "revisor 12/11: Yes/No de enzimologia; o não competitivo fora do sítio está no organizador c-antagonismo-tipos"),
 (1484950533308, "revisor 12/11: exemplo odontológico do professor (lâmina 59) sem questão que cobre; o princípio farmacocinético está no organizador"),
 (1472500374903, "revisor 12/11: lacuna de uma letra (L); di-hidropiridinas têm destino no extra 07"),
 (1472265265781, "clínica ≤ 5% (MEMORY v20 §2): a arritmia por hipercalemia já está no autoral c-hiperk com o mecanismo; a lacuna deste saía pelo contexto (revisor 12/11)"),
 (1791780347127, "outro assunto: vasodilatação arteriolar na inflamação aguda (UC03 38), sem princípio de farmacodinâmica"),
 (1475704571141, "fonte Only_Step_2; a arritmia por hipercalemia entra por 1472265265781 (Step 1&2)"),
]
FORA_DO_RECORTE = []

CARDS = [
 au("c-dose-veneno", "The Greek <b>phármakon</b>, root of the word drug, meant both {{c1::remedy}} and {{c1::poison}}",
    "A-aula", A_, "phármakon e a dose (Paracelso)", 4, "lâminas 4, 5 e 9; orientadoras FD q1–q2", motivacao="m1",
    extra="Paracelsus (16th century): the <b>dose</b> separates a medicine from a poison.<br>The therapeutic index puts a number on this distance.",
    fontes=F("lâmina 9", "a diferença entre um medicamento e um veneno está na dose")),
 au("c-farmaco-medicamento", ORG("<b>Three terms</b> for what treats a patient:<br><br>- <b>known structure</b>, alters cell function: {{c1::drug}}<br>- active ingredient plus {{c2::excipients}}, ready <b>for the patient</b>: {{c1::medication}}<br>- <b>any resource</b> given for relief: {{c1::remedy}}"),
    "V-pilar", A_, "Fármaco × medicamento × remédio", 18, "lâminas 16–18; resumo p.2; q3, q7, q9, q10", motivacao="m3", organizador=True,
    organizacao_preferencia_davi="MODELOS-AUTORAL 0§4 e C4: o que se recupera junto no mesmo índice; o excipiente é um segundo alvo (q7), em c2",
    organizacao_fonte="fontes/resumo-aula1.txt", organizacao_trecho="Medicamento é um fármaco manipulado para administração ao paciente",
    extra="The drug is also called the active ingredient.<br>Drugs range from small molecules (aspirin) to biologics such as monoclonal antibodies and vaccines.",
    fontes=F("lâmina 18", "Remédio é qualquer substância ou recurso com\nefeito benéfico")),
 sh(1791668521339, "azul", A_, "Clavulanato + amoxicilina", 19, "A-step: lâmina 19; nota NEBLI da UC03 32 (cópia de 1503672347649) suspensa por Davi, puxada para ele reavaliar", reavaliar=True),
 sh(1791668521464, "azul", A_, "Inibidor de β-lactamase protege o parceiro", 19, "A-step: lâmina 19; q8, q35: associação em que um fármaco protege o outro (nota NEBLI da UC03 32 suspensa por Davi, puxada para ele reavaliar)", reavaliar=True),
 au("c-principio-ativo", "Sixteenth-century <b>alchemists</b> sought the quintessence, the purest form of a substance, which pharmacology now calls the {{c1::active ingredient}} of a drug",
    "R-detalhe", A_, "Quintessência = princípio ativo; química medicinal", 9, "lâminas 9–11; q9; resumo p.2", motivacao="m2",
    extra="Medicinal chemistry later isolated and characterized active principles and learned to synthesize them.<br>That replaced unstandardized plant extracts.",
    fontes=F("lâmina 9", "o que na farmacologia denominamos")),
 K(1565120487647, "V-pilar", B_, "PK × PD", 21, "lâminas 20–22; q4, q5; objetivo FD 1", origin="Ankisthesia",
   extra_add="Pharmacokinetics = ADME: absorption, distribution, metabolism, excretion.<br>Toxicology, the study of adverse effects, is a subarea of pharmacology."),
 au("c-fases-acao", ORG("<b>From tablet to effect</b>, in order:<br><br>- tablet <b>disintegrates and dissolves</b>: {{c1::biopharmaceutical}} phase<br>- <b>absorption to excretion</b> (ADME) carries the drug to its site: pharmacokinetic phase<br>- drug and target <b>interact</b> at the {{c2::biophase}}: pharmacodynamic phase"),
    "A-aula", B_, "Fase biofarmacêutica antes da FC e da FD", 23, "lâmina 23; resumo p.3", motivacao="m8", organizador=True,
    organizacao_fonte="fontes/resumo-aula1.txt", organizacao_trecho="Biofarmacêutica: após administrado o fármaco",
    organizacao_preferencia_davi="MODELOS-AUTORAL 0§4: dois alvos que se recuperam separados (fase e local de ação), índices c1/c2 como nas edições de Davi (1792753605841)",
    extra="Only dissolved drug can be absorbed, so a tablet that never dissolves never reaches ADME.<br>The cell response at the biophase becomes the therapeutic effect.",
    fontes=F("resumo p.3", "Biofarmacêutica: após administrado o fármaco, o princípio ativo é liberado")),
 au("c-alvos-classes", ORG("<b>Drug targets</b>:<br><br>- <b>ionotropic</b>, G-protein, kinase-linked or nuclear: {{c1::receptor}}<br>- <b>lidocaine</b> blocks Na⁺ flow through it: {{c1::ion channel}}<br>- <b>cocaine</b> blocks reuptake by it: {{c2::transporter}}<br>- <b>sildenafil</b> and aspirin inhibit it: {{c2::enzyme}}<br>- cross-linked by <b>cisplatin</b>: {{c2::nucleic acid}}"),
    "V-pilar", C_, "Classes de alvos farmacológicos", 25, "lâminas 24–26, 35; q6, q11; objetivo FD 2; Emer e4", motivacao="m10", organizador=True,
    organizacao_preferencia_davi="MODELOS-AUTORAL 0§4: 2–4 lacunas por índice, dividir em c1/c2 quando passa disso (edições de Davi em 1793199677933 e 1792753605841); cinco alvos = proteínas de membrana (c1) e alvos intracelulares (c2)",
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="Os principais alvos farmacológicos são:",
    extra="A drug acts only where its target is expressed, so it does not need to know where it hurts.<br>About 3,000 of the ~30,000 human genes are druggable.",
    fontes=F("lâmina 25", "Os principais alvos farmacológicos são:")),
 au("c-receptores-tipos", ORG("<b>Receptor</b> families by how they signal:<br><br>- ligand opens a <b>pore</b> in the receptor: {{c1::ionotropic}}<br>- activates a <b>GTP-binding</b> trimer: {{c1::G-protein-coupled}}<br>- <b>autophosphorylates</b> on binding: {{c1::kinase-linked}}<br>- binds <b>DNA</b> to change transcription: {{c1::nuclear}}"),
    "A-aula", C_, "Famílias de receptores", 25, "lâmina 25; resumo p.3; Emer e2, e3", motivacao="m11", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="- Ionotrópicos;\n- GPCRs;\n- ligados a quinases;\n- nucleares.",
    extra="Nuclear receptors sit inside the cell, so their ligands must cross the membrane (steroids, thyroid hormone).",
    fontes=F("lâmina 25", "A) Receptores")),
 K(1461867085192, "A-step", C_, "Receptor extracelular × intracelular", 25, "lâmina 25 (receptores nucleares); objetivo FD 3: natureza química define onde o ligante age"),
 K(1509274655517, "A-aula", C_, "Platina faz ligação cruzada no DNA", 27, "lâmina 27; q14: ácido nucleico como alvo"),
 K(1509235473720, "A-aula", C_, "Antraciclina é cardiotóxica", 28, "lâmina 28; q20, q33: alvo no DNA atinge tecido normal"),
 K(1509225955344, "A-aula", C_, "Cisplatina é nefrotóxica", 28, "lâmina 28; q20, q34",
   extra="<div>Acute tubular necrosis → granular, muddy brown casts</div>"),
 K(1472743774495, "A-aula", C_, "Nitrato libera NO", 29, "lâminas 29–30; q15, q31: pró-fármaco"),
 sh(1790999269982, "azul", C_, "NO ativa guanilato ciclase → GMPc", 30, "A-aula: lâmina 30; q15, q31: enzima como alvo (nota NEBLI da UC08 suspensa por Davi, puxada para ele reavaliar)", reavaliar=True),
 K(1499356681502, "A-aula", C_, "Inibidor da PDE5 impede a degradação do GMPc", 30, "lâmina 30; q16",
   text="<div><b>PDE-5</b> inhibitors work by <b>preventing breakdown of </b>{{c1::cGMP}} to produce prolonged {{c2::smooth muscle}} relaxation</div>"),
 au("c-sem-alvo", ORG("Drugs acting <b>without a target</b>, by physical chemistry:<br><br>- <b>mannitol</b> stays in the tubule and holds water by {{c1::osmosis}}<br>- <b>antacids</b> react with gastric acid by {{c1::neutralization}}<br>- <b>dimercaprol</b> grips arsenic and mercury by {{c1::chelation}}<br>- <b>resins</b> trade another cation for potassium in the gut by {{c1::ion exchange}}"),
    "A-aula", D_, "Fármacos sem alvo farmacológico", 32, "lâminas 32–34, 57, 65; q10, q17–q19, q32", motivacao="m17", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="Alguns fármacos exercem seus efeitos sem interagir \ncom alvos farmacológicos",
    extra="No receptor or enzyme is involved: the effect comes from osmolarity, an acid-base reaction or ion binding.<br>Hyperkalemia is treated this way because the resin removes K⁺ before it reaches the heart.",
    fontes=F("lâmina 32", "Alguns fármacos exercem seus efeitos sem interagir")),
 K(1475636907165, "A-aula", D_, "Manitol é diurético osmótico", 32, "lâmina 32; q17"),
 K(1475636911457, "A-aula", D_, "Manitol reduz pressão intracraniana", 32, "lâmina 32 (redução de edema cerebral); q32"),
 au("c-hiperk", "Severe <b>hyperkalemia</b> depolarizes cardiomyocytes and inactivates voltage-gated {{c1::Na⁺ channels}}, slowing cardiac conduction",
    "A-aula", D_, "Mecanismo da arritmia na hipercalemia", 34, "lâmina 34; q38", motivacao="m20",
    extra="Lost Na⁺ channel availability slows conduction and favors malignant ventricular arrhythmias.<br>Gut resins lower K⁺ without acting on any receptor.",
    fontes=F("lâmina 34", "inativa progressivamente os canais de sódio voltagem-dependentes")),
 au("c-estereo", "<b>Mirror-image</b> forms of one drug, called {{c1::enantiomers}}, fit a chiral target <u>differently</u>, so one may treat while the other is toxic",
    "A-aula", E_, "Enantiômeros", 37, "lâmina 37; q30; objetivo FD 3", motivacao="m22",
    extra="Same formula, different 3D arrangement of the atoms.<br>One enantiomer can even antagonize the other.",
    fontes=F("lâmina 37", "Isomerismo - mesma fórmula molecular diferentes estruturas")),
 au("c-alosterico", "A ligand at the <b>agonist's own site</b> is {{c1::orthosteric}}, whereas one at a <u>separate site</u> that tunes the response is {{c1::allosteric}}",
    "A-aula", E_, "Sítio ortostérico × alostérico", 38, "lâmina 38; resumo p.4; q29; objetivo FD 8", motivacao="m23",
    extra="Positive allosteric modulators boost the agonist; negative ones dampen it without competing for its site.",
    fontes=F("lâmina 38", "sítio\northostérico\ne\nsitio(s) alostérico(s)")),
 K(1484768430296, "A-aula", E_, "Benzodiazepínico em sítio alostérico do GABA-A", 38, "lâmina 38; objetivo FD 8 (uso terapêutico de alostérico)"),
 K(1484768467897, "A-step", E_, "Benzodiazepínico aumenta frequência de abertura", 38, "seção Sketchy 06"),
 au("c-afinidade-eficacia", "<b>Affinity</b> is the ability to bind the target, whereas {{c1::intrinsic activity}} is the ability to activate it once bound",
    "V-pilar", G_, "Afinidade × atividade intrínseca", 39, "lâminas 39, 64; q21, q22; objetivo FD 6", motivacao="m24",
    extra="An antagonist has affinity but zero intrinsic activity.<br>A partial agonist has affinity and low intrinsic activity.",
    fontes=F("lâmina 39", "Capacidade do fármaco \numa vez ligado, ativar")),
 K(1490066276769, "A-aula", G_, "Eficácia = efeito máximo", 39, "lâmina 39; seção FirstAid 07"),
 K(1490066293330, "V-pilar", G_, "EC50 indica potência", 39, "lâmina 39; q23; Stephen e3"),
 au("c-curva-leitura", IMG("s40") + "<br><br>On these <b>dose-response curves</b>, which two reach the same maximal efficacy? {{c1::Red and orange}}<br>Which one is the most potent? {{c2::Red}}",
    "V-pilar", G_, "Leitura da curva: potência × eficácia", 40, "lâmina 40; q23, q24", motivacao="m26", visual=True,
    extra="Red is drug A, orange B and pink C.<br>Efficacy is the plateau height (Emax); potency is the horizontal position (EC50), so pink is less potent and less efficacious.",
    fontes=F("lâmina 40", "O fármaco A é mais potente do que o fármaco B, mas tem a mesma eficácia")),
 au("c-agonismo-tipos", ORG("<b>Agonist types</b> by what the receptor does:<br><br>- <b>maximal</b> response, like the endogenous mediator: {{c1::full}}<br>- <b>submaximal</b> response even with every receptor bound: {{c1::partial}}<br>- activity pushed <b>below basal</b>: {{c2::inverse}}<br>- favors <b>one signaling pathway</b>: {{c2::biased}}"),
    "A-aula", H_, "Tipos de agonismo", 43, "lâminas 41–43; objetivo FD 5", motivacao="m28", organizador=True,
    organizacao_fonte="fontes/resumo-aula1.txt", organizacao_trecho="Agonista Parcial: Ativa o receptor mas produz uma resposta submáxima",
    organizacao_preferencia_davi="MODELOS-AUTORAL 0§4: 2–4 lacunas por índice; ativam (c1) × deslocam abaixo do basal ou para uma via (c2)",
    extra="Full and partial agonists stabilize the active receptor to different degrees.<br>Inverse agonists need constitutive activity to show their effect.",
    fontes=F("lâmina 43", "Agonismo farmacológico")),
 au("c-dois-estados", "In the <b>two-state receptor model</b>, agonists stabilize the {{c1::active (R*)}} conformation and inverse agonists the {{c1::inactive (R)}} conformation",
    "V-pilar", H_, "Modelo dos dois estados", 44, "lâminas 44–45; resumo p.6; Rang p.13; q25, q26", motivacao="m29", visual=True,
    extra="A neutral antagonist binds R and R* equally, so alone it changes nothing but blocks other ligands." + IMGX("s44"),
    fontes=F("lâmina 44", "Agonistas: estabilizam o receptor em R*")),
 au("c-curva-ligantes", IMG("s42") + "<br><br>On a receptor with <b>constitutive activity</b>, which ligand leaves the basal response unchanged? {{c1::Neutral antagonist}}",
    "A-aula", H_, "Curva com atividade constitutiva", 42, "lâminas 42, 46; q26; Stephen e1", motivacao="m30", visual=True,
    extra="Full and partial agonists rise above basal; inverse agonists fall below it.<br>H1 antihistamines such as loratadine act as inverse agonists.",
    duplicacao_ok="ganho: leitura da curva da lâmina 42 e o antagonista neutro, que nenhum outro card cobra",
    fontes=F("lâmina 42", "Agonistas inversos exercem o efeito \noposto aos agonistas")),
 K(1490066314616, "V-pilar", H_, "Agonista parcial reduz a eficácia", 49, "lâmina 49; seção FirstAid 08"),
 K(1484950415236, "V-pilar", H_, "Parcial + pleno precipita abstinência", 50, "lâmina 50; q37"),
 K(1484950383414, "A-aula", H_, "Buprenorfina é agonista μ parcial", 50, "lâmina 50; resumo p.6"),
 au("c-tendencioso", "A {{c1::biased}} agonist stabilizes a receptor shape that favors one pathway, such as <b>G-protein</b> signaling over {{c2::β-arrestin}}",
    "A-aula", H_, "Agonista tendencioso", 51, "lâminas 51–52; resumo p.6; q28", motivacao="m35",
    extra="At the μ-opioid receptor, β-arrestin is linked to respiratory depression and constipation.<br>Oliceridine favors G protein to keep analgesia with fewer adverse effects.",
    fontes=F("resumo p.6", "Oliceridina direciona a sinalização prioritariamente para a via da Proteína G")),
 au("c-antagonismo-tipos", ORG("<b>Antagonism</b> by where the block happens:<br><br>- <b>same site</b>, beaten by more agonist: {{c1::competitive}}<br>- <b>covalent</b> bond to the target: {{c1::irreversible}}<br>- <b>other site</b> or downstream: {{c1::noncompetitive}}<br>- drugs <b>combine</b> in solution: {{c2::chemical}}<br>- lowers the agonist's <b>level at its site</b>: {{c2::pharmacokinetic}}<br>- opposite effect through <b>another receptor</b>: {{c2::physiological}}"),
    "V-pilar", I_, "Tipos de antagonismo", 54, "lâminas 53–59; resumo p.7–8; Rang p.15; q19, q27; objetivo FD 7", motivacao="m36", organizador=True,
    organizacao_preferencia_davi="MODELOS-AUTORAL 0§4: 2–4 lacunas por índice (edições de Davi em 1793199677933); no receptor (c1) × fora dele (c2), divisão do Rang p.15",
    organizacao_fonte="livros/rang-cap2.txt", organizacao_trecho="antagonismoquiri-rico antagonismofarmacocinetico bloqueio da relação receptor-efetuador",
    extra="Phenobarbital induces cytochrome P450 (CYP) and lowers warfarin (pharmacokinetic).<br>Dimercaprol binds metals and infliximab binds TNF-α (chemical).<br>Epinephrine reverses histamine bronchoconstriction through β2 (physiological)." + IMGX("s54"),
    fontes=F("lâmina 54", "Irreversível: ligações covalentes (aspirina, omeoprazol, iMOA)")),
 K(1490066300391, "V-hy", I_, "Competitivo reduz potência", 54, "lâmina 54; q27",
   extra_add="Example: propranolol competes with catecholamines at β receptors."),
 K(1490066305390, "V-hy", I_, "Competitivo não muda eficácia", 54, "lâmina 54; q27"),
 K(1490066308677, "V-hy", I_, "Não competitivo não muda potência", 54, "lâmina 54"),
 K(1490066311609, "V-hy", I_, "Não competitivo reduz eficácia", 54, "lâmina 54"),
 K(1488847696894, "A-aula", I_, "Aspirina: inibição covalente irreversível", 54, "lâmina 54; objetivo FD 7"),
 sh(1791743345958, "azul", I_, "Aspirina é inibidor irreversível da COX", 54, "A-aula: lâmina 54; objetivo FD 7 (nota NEBLI da UC03 37/38 suspensa por Davi, puxada para ele reavaliar)", reavaliar=True),
 K(1461624498591, "A-aula", I_, "IBP inibe a bomba irreversivelmente", 54, "lâmina 54 (omeprazol); objetivo FD 7",
   extra='<div>- e.g., ome<b>prazole</b>, lanso<b>prazole</b>, esome<b>prazole</b>, panto<b>prazole</b>, dexlanso<b>prazole</b><br></div><br><div>- Patients on proton pump inhibitors have an <u>increased</u> risk of <b>pneumonia </b>and <b><i>C. difficile</i></b><b> infection</b></div><br><img src="f826f724045847ea9be8a5b2c440a5d4.png" style="width:100%;max-width:850px;height:auto">'),
 K(1485048808436, "A-aula", I_, "IMAO irreversível", 54, "lâmina 54 (iMAO); objetivo FD 7"),
 K(1485382377464, "A-aula", I_, "Tubocurarina: antagonista competitivo nicotínico", 55, "lâmina 55"),
 K(1484768629105, "A-step", I_, "Flumazenil: competitivo no sítio benzodiazepínico", 55, "lâmina 55: competição pelo mesmo sítio; Step ligado"),
 K(1484950422509, "A-aula", I_, "Naloxona: antagonista μ precipita abstinência", 55, "seção Bootcamp 09; Stephen e2"),
 K(1490137896605, "A-aula", I_, "Dimercaprol quela metais", 57, "lâmina 57; q19"),
 K(1489968442057, "A-aula", I_, "Infliximabe contra TNF-α", 57, "lâmina 57"),
 K(1484778245242, "A-aula", I_, "Barbitúrico induz P450", 58, "lâminas 58–59: o indutor reduz a concentração do outro fármaco (antagonismo farmacocinético); q39"),
 K(1490066320396, "V-pilar", J_, "IT = TD50/ED50", 60, "lâmina 60; objetivo FD 4"),
 K(1490066323578, "A-aula", J_, "IT alto = mais seguro", 60, "lâmina 60"),
 K(1490066326802, "A-aula", J_, "Fármacos de IT estreito", 60, "lâmina 60; q40"),
 au("c-janela", "The range of concentrations between the <b>minimum effective</b> and the <b>minimum toxic</b> level is the {{c1::therapeutic window}}",
    "V-pilar", J_, "Janela terapêutica", 60, "lâmina 60; resumo p.8; objetivo FD 4", motivacao="m46", visual=True,
    extra="Each effect has its own dose-response curve: therapeutic (ED50), toxic (TD50) and lethal (LD50); the window is the gap between the first two.<br>Narrow-index drugs such as digoxin, warfarin and lithium have a narrow window, so small changes cause toxicity." + IMGX("s60"),
    fontes=F("lâmina 60", "O termo relacionado janela \nterapêutica se refere à faixa de \nvalores de doses")),
 K(1477089745741, "A-aula", L_, "Cocaína inibe NET/DAT", 66, "lâmina 66; q12: transportador inibido"),
 K(1477089800068, "A-aula", L_, "Anfetamina desloca catecolaminas", 66, "lâmina 66: falso substrato"),
 K(1484950518844, "V-hy", L_, "Anestésico local bloqueia canal de Na⁺", 67, "lâmina 67; q13"),
 K(1484768461819, "A-aula", L_, "GABA-A é canal de Cl⁻ controlado por ligante", 67, "lâmina 67; lâmina 25 (canal por ligante)"),
 K(1485382222368, "A-aula", L_, "Atropina no organofosforado", 67, "Emer e5: antagonista muscarínico reverte excesso de ACh"),
]

# Forma das lacunas nos AnKing (precheck E5c, 12/11): negrito fora da lacuna e lacuna curta, sem mudar o conteúdo.
from nebli.spec_lib import _call as _A
_LIMPA = [1484768467897, 1490066276769, 1490066293330, 1484950415236, 1484950383414, 1485382377464, 1484950422509, 1489968442057,
          1484778245242, 1490066320396, 1490066323578, 1490066326802, 1484950518844, 1485382222368, 1461624498591, 1484768629105,
          1475636907165, 1475636911457, 1484768430296, 1484768435794]
_TXT = {n["noteId"]: n["fields"]["Text"]["value"] for n in _A("notesInfo", notes=_LIMPA + [1490066300391, 1490066311609, 1490066314616])}
def _sem_negrito_na_lacuna(t):
    return _re.sub(r"\{\{c(\d+)::(.*?)(::.*?)?\}\}", lambda m: "{{c%s::%s%s}}" % (m.group(1), _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)), m.group(3) or ""), t)
_NOVO = {n: _sem_negrito_na_lacuna(t) for n, t in _TXT.items()}
_NOVO[1490066293330] = _NOVO[1490066293330].replace("::<b>potency or efficacy</b>}}", "::drug property}}").replace("::potency or efficacy}}", "::drug property}}")
_NOVO[1461624498591] = _re.sub(r"\{\{c2::.*?\}\}", "{{c2::H⁺/K⁺-ATPase}}", _NOVO[1461624498591])
_NOVO[1484768629105] = _re.sub(r"\{\{c2::benzodiazepines AND nonbenzodiazepine hypnotics::.*?\}\}", "benzodiazepines and nonbenzodiazepine hypnotics", _NOVO[1484768629105])
for _n, _d in ((1490066300391, "right"), (1490066311609, "down"), (1490066314616, "down")):
    _NOVO[_n] = _re.sub(r"\{\{c1::(?:<b>)?Decrease(?:</b>)?\s*\(curve shifts %s\)\}\}" % _d, "{{c1::Decrease}}", _TXT[_n])
_NOVO[1475636907165] = _NOVO[1475636907165].replace("{{c3::descending limb (of Henle)::location}}", "{{c3::descending limb::location}} (of Henle)")
_NOVO[1490137896605] = '<div>Which <b>chelator</b>, given intramuscularly, treats <b>arsenic</b> and <b>mercury</b> poisoning? {{c1::Dimercaprol}}</div>'
_NOVO[1485048808436] = '<div><b>MAO inhibitors</b> inactivate monoamine oxidase {{c1::irreversibly}}, so their effect outlasts the drug in plasma</div>'
_MOT = {n: "negrito retirado de dentro da lacuna (o template já destaca a resposta; MODELOS C1, precheck E5c); conteúdo igual" for n in _LIMPA}
_MOT[1490066293330] = "negrito retirado da lacuna e dica 'potency or efficacy' trocada por 'drug property' (CALIBRACAO Q6: alternativas facilitam demais)"
_MOT[1461624498591] = "negrito retirado e a bomba escrita como H⁺/K⁺-ATPase, lacuna de 1 termo em vez de 5 tokens (MODELOS B4)"
_MOT[1484768629105] = "negrito retirado e a 4ª lacuna (benzodiazepínicos E não benzodiazepínicos, 5 palavras) virou texto visível: lacuna longa (MODELOS B4)"
for _n, _d in ((1490066300391, "right"), (1490066311609, "down"), (1490066314616, "down")):
    _MOT[_n] = f"lacuna encurtada para 'Decrease' (MODELOS B4); '(curve shifts {_d})' foi para o verso"
_MOT[1475636907165] = "negrito retirado da lacuna e '(of Henle)' fora dela: lacuna de 2 palavras (MODELOS B4)"
_MOT[1490137896605] = "pergunta com duas respostas (dimercaprol e succimer) reescrita para uma só: o quelante IM; succimer oral no verso (MODELOS B2)"
_MOT[1485048808436] = "a pergunta 'reversible or irreversible?' mostrava a resposta; reescrita como afirmação com a consequência (MODELOS B3)"
_EXTRA_NOVO = {1490066300391: "The curve shifts right.", 1490066311609: "The curve shifts down.", 1490066314616: "The curve shifts down.",
               1490137896605: "Succimer (DMSA) is the oral alternative."}
for c in CARDS:
    if c["kind"] == "text" and c["src"] in _NOVO:
        c["text"] = _NOVO[c["src"]]
        REESCRITA_MOTIVOS.setdefault(c["key"], {})["Text"] = _MOT[c["src"]]
        if c["src"] in _EXTRA_NOVO:
            c["extra_add"] = _EXTRA_NOVO[c["src"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
            REESCRITA_MOTIVOS[c["key"]]["Extra"] = REESCRITA_MOTIVOS[c["key"]].get("Extra") or "o detalhe que saiu da lacuna foi para o verso"

finalizar(CARDS, HERE, BUSCA)

VERSO = {
 "ak1509235473720": "Anthracyclines generate free radicals in cardiomyocytes, so damage builds with the cumulative dose.",
 "ak1472743774495": "Nitrates are prodrugs: the effect comes from the NO they release, not from the nitrate itself.",
 "ak1499356681502": "PDE-5 normally degrades cGMP, so blocking it prolongs the NO signal.",
 "ak1484768430296": "The allosteric site is separate from the GABA site, so benzodiazepines boost GABA without replacing it.",
 "ak1490066276769": "Efficacy is the plateau of the curve (Emax), set by intrinsic activity, not by dose.",
 "ak1490066286562": "Even at full occupancy a partial agonist activates less, so its plateau stays lower.",
 "ak1490066305390": "More agonist outcompetes a reversible competitive antagonist, so the plateau is reached again.",
 "ak1490066311609": "Blocking outside the agonist site removes response that no amount of agonist can restore.",
 "ak1472426619514": "Reversible binding to the same site means more substrate or agonist wins the competition.",
 "ak1472426631686": "A noncompetitive inhibitor binds elsewhere, so substrate cannot displace it.",
 "ak1485048808436": "Irreversible inhibition lasts until new enzyme is synthesized, about two weeks for MAO.",
 "ak1490137896605": "Chelators bind the metal in solution and carry it out, without acting on any receptor.",
 "ak1489968442057": "Binding soluble TNF-α neutralizes it before it reaches its receptor (chemical antagonism).",
 "ak1484778245242": "More CYP activity speeds metabolism of other drugs such as warfarin, lowering their levels.",
 "ak1490066323578": "A higher TD50/ED50 ratio means more room between the effective and the toxic dose.",
 "ak1490066326802": "Small changes in dose or clearance push these drugs into the toxic range, so levels are monitored.",
 "ak1477089745741": "Blocking reuptake leaves more norepinephrine and dopamine in the synapse.",
 "ak1484950518844": "Without Na⁺ influx the action potential cannot propagate, so the nerve stops conducting pain.",
 "ak1484768461819": "Cl⁻ entry hyperpolarizes the neuron, which is why GABA-A activation inhibits firing."
}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
for _k in VERSO:
    REESCRITA_MOTIVOS.setdefault(_k, {})["Extra"] = REESCRITA_MOTIVOS.get(_k, {}).get("Extra") or "acrescentada uma linha de porquê ou consequência: o AnKing não tinha Extra explicativo (MODELOS-AUTORAL C3; verso com o porquê)"
DUPLICACAO = {"ak1490066300391": "ganho: competitivo reduz a potência (curva à direita); 1490066314616 pergunta o agonista parcial, que reduz o platô; ligante e eixo diferentes com a mesma palavra",
              "ak1490066314616": "ganho: agonista parcial derruba o platô; 1490066300391 pergunta a potência no competitivo, ligante e eixo diferentes",
              "ak1490066308677": "ganho: potência no não competitivo; 1490066305390 pergunta a eficácia no competitivo, mesma palavra de resposta",
              "c-sem-alvo": "ganho: o organizador junta os quatro modos sem alvo; o AnKing do manitol cobra o local de ação",
              "c-antagonismo-tipos": "ganho: o organizador classifica por onde o bloqueio acontece; os AnKing cobram o efeito na curva",
              "sh-1791668521339": "ganho: nota já estudada; Davi decide entre ela e 1791668521464 na reavaliação",
              "ak1490066305390": "ganho: competitivo não muda a eficácia; o par 1490066308677 pergunta a potência no não competitivo, efeito diferente com a mesma palavra de resposta",
              "ak1490066311609": "ganho: não competitivo derruba o platô; 1490066314616 pergunta o agonista parcial, outro ligante com a mesma resposta"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "paste-e1bcc19442e66ec5b97afffb265ef975cf927ee1.jpg": "diagrama do Ankisthesia: absorção → circulação → distribuição/eliminação (PK) → local de ação → efeito e toxicidade (PD); mostra a divisão que o card cobra",
 "u19fa01-s40-curvas-abc.png": "lâmina 40 recortada sem os balões que entregam a resposta; curvas A, B, C com CE50 e platô visíveis",
 "u19fa01-s42-agonismo-constitutivo.png": "lâmina 42: pleno, parcial, antagonista neutro, inverso parcial e pleno em receptor com atividade constitutiva",
 "u19fa01-s44-dois-estados.png": "lâmina 44: receptor R e R*, agonista desloca para R*",
 "u19fa01-s54-competitivo-naocompetitivo.png": "lâmina 54: curva deslocada à direita (competitivo) × platô reduzido (não competitivo)",
 "u19fa01-s60-curvas-quantais.png": "lâmina 60: curvas quantais de efeito terapêutico, tóxico e letal com ED50, TD50 e LD50",
}
REVISAO = {}
ESCOPO = {"objetivo": "Farmacodinâmica geral: fármaco, alvos, afinidade/eficácia/potência, agonismo, antagonismo e segurança",
          "centrais": [("fármaco × medicamento", "c-farmaco-medicamento"), ("PK × PD", "ak1565120487647"), ("classes de alvo", "c-alvos-classes"),
                       ("afinidade × atividade intrínseca", "c-afinidade-eficacia"), ("leitura da curva", "c-curva-leitura"),
                       ("parcial", "ak1490066286562"), ("dois estados", "c-dois-estados"), ("tipos de antagonismo", "c-antagonismo-tipos"),
                       ("janela terapêutica", "c-janela")],
          "exemplos": ["ak1509274655517", "ak1509235473720", "ak1509225955344", "ak1472743774495", "ak1499356681502"],
          "outras_aulas": ["perda de resposta: aula 04", "descoberta de fármacos: aula 05", "mecanismos específicos: extra 07"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
