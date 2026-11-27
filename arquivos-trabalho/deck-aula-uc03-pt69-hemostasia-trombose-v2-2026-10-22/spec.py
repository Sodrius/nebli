# Especificação curada — Hemostasia, trombose, embolia e infarto (UC03 P4, Patologia; Luiz Fernando Ferraz da Silva; 60 lâminas; transcrição lida inteira).
# Ciclo básico: mecanismo da hemostasia, da trombose, da embolia e do infarto; doença e droga só como exemplo do mecanismo.
# História do deck: a lesão do endotélio dispara quatro fases (vasoconstrição, plug de plaquetas, cascata de coagulação, fibrinólise com anticoagulação fisiológica) → quando o equilíbrio falha por dano endotelial, fluxo ou hipercoagulabilidade há trombose → o trombo pode se soltar e vira embolia → quem fica sem sangue infarta.
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 4
SECOES_DA_AULA = [l for l in (HERE / "busca" / "secoes-da-aula.txt").read_text(encoding="utf-8").split() if l]
AUTORAL_EXCECAO = ("A aula é uma sequência causal (endotélio e plaquetas, cascata, equilíbrio antitrombótico, tríade de Virchow, destino do trombo, embolia e infarto) "
                   "e o AnKing traz fatos soltos do First Aid e do Pathoma; Robbins e a aula trazem o processo; busca nos três caminhos não achou esses cards.")
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt69-20261022a"
SHORT = "pt69"
LESSON = "2026-uc03-patologia-69-hemostasia-trombose-embolia-infarto"
DECK = "NEBLI::UC03::P4::Patologia::Hemostasia, trombose, embolia e infarto"
CRITERIOS = "MEMORY.md §3/§5/§6/§7/§8 + FEEDBACKS até F-20261022-CLAUDE-02 + ANTI-EXEMPLARES §1–16, 22/10/2026"
MEDIA = {}
BUSCA = ("Três caminhos (22/10): seções de recurso do AnKing (hemostasia, trombose, embolia e infarto: First Aid, Pathoma, B&B; busca/secoes); palavra-chave e significado "
         "em AnKing, Referências Externas e NEBLI vivo (busca/semantica.jsonl, uma consulta por conceito). ")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


A_, B_, C_, D_, E_, F_ = "A-hemostasia", "B-coagulacao", "C-antitrombotico", "D-trombose", "E-embolia", "F-infarto"
EXCLUIDOS = []
FORA_DO_RECORTE = [
    "Doenças hemorrágicas e da coagulação (hemofilias, vWD em detalhe, DIC, PTT, SHU), drogas anticoagulantes, antiplaquetárias e trombolíticas, e conduta clínica da TVP e da embolia pulmonar: são de Hematologia, Farmacologia e Clínica.",
    "Imagens de TC, exames de imagem e escalas clínicas (Homans, Wells, ultrassom): ilustram, sem cobrança nesta aula.",
    "Hipercoagulabilidade por homocisteína, nefrótica e síndrome de Heyde em detalhe: a aula só nomeia as causas adquiridas.",
    "Cadeia completa dos fatores com números (lâminas 12–14): a aula diz que não precisa decorar; entram a lógica das vias e os fatores que o professor cita.",
]

CARDS = [
    # Bloco A — hemostasia: vasoconstrição e plug de plaquetas (lâminas 2–10)
    au("au-fases", ORG("<b>Hemostasis</b> in four steps:<br>- reflex {{c1::vasoconstriction}}<br>- platelet plug: {{c2::primary}} hemostasis<br>- fibrin mesh: {{c3::secondary}} hemostasis<br>- balance with fibrinolysis"),
       "V-pilar", A_, "As quatro fases da hemostasia", 3, "lâminas 3–6 (vasoconstrição, hemostasia primária, secundária e equilíbrio)",
       extra="- Too much hemostasis causes thrombosis, too little causes bleeding"),
    K(1473985997545, "V-pilar", A_, "A vasoconstrição inicial é reflexa e por endotelina-1", 3, "lâmina 3 (vasoconstrição por endotelina)"),
    au("au-turbilhao", "Vasoconstriction makes the flow turbulent and pushes platelets from the center toward the {{c1::vessel wall}}",
       "A-aula", A_, "A vasoconstrição joga as plaquetas contra a parede", 3, "lâminas 3 e 7–8 (turbilhonamento e contato da plaqueta com a matriz)",
       extra="- Platelets ignore intact endothelium and stick to exposed matrix"),
    K(1473986015897, "V-pilar", A_, "O fator de von Willebrand liga o colágeno subendotelial", 4, "lâmina 4 (adesão de plaquetas à MEC pelo fator de von Willebrand)"),
    K(1473986020742, "V-pilar", A_, "A plaqueta adere ao vWF pelo receptor GPIb", 4, "lâmina 4 e 9"),
    K(1473985980516, "A-aula", A_, "Hemostasia primária: plaquetas e parede do vaso", 4, "lâmina 4"),
    K(1473986031590, "A-aula", A_, "Depois da adesão há degranulação das plaquetas", 9, "lâmina 9 (ativação plaquetária)"),
    K(1474059949481, "A-aula", A_, "Os grânulos densos têm Ca2+, ADP, serotonina e histamina", 9, "lâmina 9"),
    K(1473986043060, "R-detalhe", A_, "O íon liberado pelos grânulos densos é o Ca2+", 9, "lâmina 9"),
    K(1488847654792, "V-pilar", A_, "O ADP se liga ao P2Y12 e agrega as plaquetas", 9, "lâminas 4 e 9 (ADP na ativação)"),
    K(1473986036899, "A-aula", A_, "O ADP no P2Y12 expõe o GPIIb/IIIa", 9, "lâmina 9"),
    K(1473986001040, "V-pilar", A_, "A agregação equilibra TXA2 contra PGI2 e NO", 4, "lâminas 4 e 8 (TXA2 pró e PGI2 e NO anti-agregantes)"),
    K(1473986059652, "A-aula", A_, "O tromboxano A2 promove a agregação", 4, "lâmina 4 (ADP e TXA2)"),
    K(1473986052600, "R-detalhe", A_, "O TXA2 é sintetizado pela COX-1 da plaqueta", 10, "lâmina 10 (antiplaquetários e via do ácido araquidônico)"),
    K(1473986065214, "V-pilar", A_, "O GPIIb/IIIa liga o fibrinogênio e agrega as plaquetas", 9, "lâminas 9 e 10 (agregação)"),
    K(1473986117229, "A-aula", A_, "A ligação GPIIb/IIIa-fibrinogênio dá um plug fraco", 9, "lâmina 9"),
    au("au-adesao-agregacao", ORG("<b>Platelets</b> stick in two ways:<br>- adhesion: platelet to {{c1::matrix}}, with GPIb and vWF<br>- aggregation: platelet to {{c2::platelet}}, with GPIIb/IIIa and fibrinogen"),
       "V-pilar", A_, "Adesão é à matriz, agregação é plaqueta com plaqueta", 9, "lâminas 4 e 9 (adesão e agregação; GPIb e GPIIb/IIIa)",
       extra="- A defect at each step is a different bleeding disease"),
    au("au-defeitos", ORG("<b>Defects of primary hemostasis</b>:<br>- no vWF: {{c1::von Willebrand}} disease<br>- no GPIb: {{c2::Bernard-Soulier}}<br>- no GPIIb/IIIa: {{c3::Glanzmann}}"),
       "R-detalhe", A_, "Cada defeito da hemostasia primária dá uma doença", 9, "lâmina 9 e transcrição (os nomes são pontos do mesmo processo)",
       extra="- In the first two the adhesion fails, in Glanzmann the aggregation fails"),
    K(1473982141617, "A-aula", A_, "A hemostasia primária forma um plug fraco", 4, "lâmina 4"),
    K(1473986004354, "A-aula", A_, "O plug da hemostasia primária não é estável", 4, "lâmina 4"),
    K(1473986174744, "A-aula", A_, "O tempo de sangramento normal fica entre 2 e 7 minutos", 16, "lâmina 16 (tempo de sangramento avalia a plaqueta)"),
    K(1488847733019, "A-aula", A_, "Inibidores do receptor de ADP impedem o GPIIb/IIIa na plaqueta", 10, "lâmina 10 (clopidogrel bloqueia o receptor de ADP)"),
    # Bloco B — hemostasia secundária: cascata (lâminas 5, 11–14)
    K(1473985984856, "V-pilar", B_, "A hemostasia secundária estabiliza o plug", 5, "lâmina 5"),
    K(1473985992028, "V-pilar", B_, "A hemostasia secundária é a cascata de coagulação", 5, "lâmina 5"),
    au("au-fator-tecidual", ORG("<b>The cascade starts</b> from two triggers:<br>- extrinsic: {{c1::tissue factor}} of the endothelium<br>- intrinsic: {{c1::platelet phospholipids}} on factor XII"),
       "V-pilar", B_, "Fator tecidual e fosfolipídios de plaqueta disparam a cascata", 11, "lâminas 11–14 (via extrínseca e via intrínseca)",
       extra="- The endothelium makes tissue factor when it senses platelets<br>- Inflammation favors the extrinsic pathway"),
    K(1473995568285, "A-aula", B_, "O fator tecidual ativa o fator VII (via extrínseca)", 12, "lâmina 12"),
    K(1473995572360, "A-aula", B_, "O colágeno subendotelial ativa o fator XII (via intrínseca)", 12, "lâmina 12"),
    K(1473995504794, "A-aula", B_, "Via extrínseca: fator VII", 12, "lâmina 12"),
    K(1473995508259, "A-aula", B_, "Via intrínseca: fatores XII, XI, IX e VIII", 12, "lâmina 12"),
    K(1473995525861, "A-aula", B_, "Via comum: fatores X, V, II e I", 12, "lâmina 12"),
    K(1473995466091, "R-detalhe", B_, "A cascata precisa da superfície de fosfolipídios das plaquetas", 11, "lâmina 11"),
    K(1473995468409, "R-detalhe", B_, "A cascata precisa de Ca2+ dos grânulos densos", 11, "lâmina 11 (cálcio como cofator)"),
    K(1473995463276, "A-aula", B_, "Os fatores de coagulação são produzidos inativos pelo fígado", 11, "lâmina 11 (pró-enzimas)"),
    K(1473995163159, "V-pilar", B_, "A trombina converte o fibrinogênio em fibrina", 13, "lâminas 13–14"),
    K(1473995444571, "A-aula", B_, "O fator XIIIa liga as fibras de fibrina entre si", 14, "lâmina 14 (fibrina estável)"),
    K(1473995557603, "A-aula", B_, "A trombina ativa o fator V", 14, "lâmina 14 (retroalimentação)"),
    au("au-retroalimentacao", "Thrombin activates factors V and VIII, which {{c1::amplify}} the earlier steps of the cascade",
       "V-pilar", B_, "A trombina retroalimenta a cascata", 14, "lâmina 14 e transcrição (a trombina ativa V e VIII)",
       extra="- This loop never stops by itself, so the endothelium blocks thrombin"),
    au("au-via-comum", "Thrombin belongs to the {{c1::common}} pathway, so blocking it stops the whole cascade",
       "A-aula", B_, "Bloquear a trombina é bloquear a via comum", 14, "lâmina 14 e transcrição (via final comum)",
       extra="- That is why anticoagulants act at this point"),
    K(1473995480416, "A-aula", B_, "O TP mede as vias extrínseca e comum", 16, "lâmina 16 (TPA e INR)"),
    K(1473995492923, "A-aula", B_, "O INR é calculado a partir do TP", 16, "lâmina 16"),
    K(1473995486704, "A-aula", B_, "O TTPA mede as vias intrínseca e comum", 16, "lâmina 16"),
    # Bloco C — equilíbrio: endotélio antitrombótico, anticoagulação e fibrinólise (lâminas 7–8, 15)
    au("au-endotelio-troca", "In the balance phase the endothelium stops making tissue factor and vWF and makes {{c1::tPA}} and {{c2::thrombomodulin}}",
       "V-pilar", C_, "O endotélio muda de pró para antitrombótico", 8, "lâminas 7–8 (o endotélio em todas as fases)",
       extra="- It senses platelets and fibrin and starts to brake the process"),
    au("au-inflamacao-trombo", "Inflammation is prothrombotic because the activated endothelium makes {{c1::vWF}} and tissue factor",
       "A-aula", C_, "Inflamação favorece a trombose", 8, "lâmina 8 e transcrição (inflamação ativa o endotélio)",
       extra="- Cytokines keep the endothelium in the prothrombotic mode"),
    K(1474340549347, "A-aula", C_, "O endotélio evita a trombose escondendo o colágeno e o fator tecidual", 8, "lâmina 8"),
    K(1474340552038, "V-pilar", C_, "O endotélio faz PGI2 e NO contra a trombose", 8, "lâmina 8 (fatores antiplaquetários)"),
    K(1474340554238, "A-aula", C_, "PGI2 e NO causam vasodilatação", 8, "lâmina 8"),
    K(1474340559882, "V-pilar", C_, "Moléculas heparina-like do endotélio aumentam a antitrombina III", 8, "lâminas 8 e 15"),
    K(1474340567887, "V-pilar", C_, "A antitrombina III inativa a trombina e fatores", 15, "lâmina 15"),
    K(1474340700648, "A-aula", C_, "A antitrombina inibe IIa, VIIa, IXa, Xa, XIa e XIIa", 15, "lâmina 15"),
    K(1474340580166, "V-pilar", C_, "A trombomodulina redireciona a trombina para ativar a proteína C", 8, "lâminas 8 e 15"),
    K(1474340632913, "V-pilar", C_, "As proteínas C e S inativam os fatores Va e VIIIa", 15, "lâmina 15"),
    K(1474340571288, "V-pilar", C_, "O endotélio secreta tPA para converter plasminogênio em plasmina", 8, "lâmina 8"),
    K(1474060034604, "A-aula", C_, "A fibrinólise normal remove o trombo depois que o vaso cicatriza", 8, "lâmina 8 e transcrição"),
    K(1474060036899, "V-pilar", C_, "O tPA converte o plasminogênio em plasmina", 8, "lâmina 8"),
    K(1474060042847, "V-pilar", C_, "A plasmina quebra a fibrina e o fibrinogênio", 8, "lâmina 8"),
    K(1474340754145, "A-aula", C_, "O D-dímero alto sugere trombose", 8, "transcrição (produtos de degradação da fibrina)"),
    # Bloco D — trombose (lâminas 18–35)
    K(1474333732502, "V-pilar", D_, "Trombose: coágulo intravascular patológico", 18, "lâmina 18"),
    K(1474340536548, "V-pilar", D_, "Tríade de Virchow: estase, dano endotelial e hipercoagulabilidade", 18, "lâmina 18"),
    au("au-virchow-soma", "The factors of Virchow's triad {{c1::potentiate}} each other: one raises the risk, more than one raises it further",
       "A-aula", D_, "Os fatores da tríade se potencializam", 18, "lâmina 18 e transcrição (um fator aumenta o risco, mais de um aumenta mais)",
       extra="- Atherosclerosis damages the endothelium and also disturbs the flow"),
    au("au-disfuncao", "Endothelial {{c1::dysfunction}} can trigger thrombosis without the endothelium being torn away",
       "A-aula", D_, "Disfunção endotelial basta para trombose", 19, "lâminas 19–23 (lesão direta ou disfunção endotelial)",
       extra="- An atheroma only occupies space and creates turbulence over its cap"),
    K(1474340539643, "V-pilar", D_, "Estase e turbulência aumentam o risco de trombose", 24, "lâmina 24"),
    K(1474340546188, "A-aula", D_, "Imobilização, disfunção da parede cardíaca e aneurisma alteram o fluxo", 24, "lâminas 24–30"),
    au("au-aneurisma-estase", "In a saccular aneurysm the blood at the edges {{c1::stagnates}}, so mediators are not washed away and thrombus forms",
       "A-aula", D_, "Estase no aneurisma", 28, "lâminas 28–30 (aneurisma e redução da eliminação de mediadores)",
       extra="- Slow flow also keeps platelets in contact with the wall"),
    K(1474340615751, "A-aula", D_, "Hipercoagulabilidade: excesso de pró-coagulante ou defeito anticoagulante", 31, "lâmina 31"),
    K(1474340658912, "V-pilar", D_, "O fator V de Leiden resiste à proteína C ativada", 31, "lâmina 31 (mutação do fator V)"),
    K(1474340675609, "A-aula", D_, "O fator V de Leiden é a causa herdada mais comum", 31, "lâmina 31"),
    K(1474340678804, "A-aula", D_, "A mutação da protrombina G20210A aumenta a expressão do gene", 31, "lâmina 31 (mutação da protrombina)"),
    K(1474340622747, "A-aula", D_, "Hipercoagulabilidade: TVP recorrente ou em jovem", 31, "lâmina 31 (atenção nos pacientes jovens)"),
    K(1474340712036, "A-aula", D_, "Anticoncepcionais orais aumentam a coagulabilidade", 31, "lâmina 31 (causas adquiridas)"),
    K(1487815398186, "R-detalhe", D_, "A síndrome antifosfolípide pode ser primária ou secundária", 31, "lâmina 31 (síndrome antifosfolípide)"),
    K(1474340515044, "A-aula", D_, "A trombose ocorre em artérias e em veias", 32, "lâmina 32"),
    au("au-arterial-venoso", ORG("<b>Thrombus</b> by vessel:<br>- arterial: endothelial damage and turbulence, grows {{c1::retrograde}}<br>- venous: stasis, grows {{c2::anterograde}}, redder with more red cells"),
       "V-pilar", D_, "Trombo arterial e trombo venoso", 32, "lâmina 32",
       extra="- Arterial thrombi sit in coronary, cerebral and femoral arteries<br>- Venous ones in the deep veins and venous plexuses"),
    K(1474340518305, "A-aula", D_, "A trombose é mais comum nas veias profundas da perna", 32, "lâmina 32"),
    K(1474340521075, "V-pilar", D_, "As linhas de Zahn alternam plaquetas/fibrina e hemácias", 34, "lâmina 34"),
    K(1474340529919, "A-aula", D_, "O trombo fica preso à parede do vaso", 34, "lâmina 34 (trombo × coágulo)"),
    K(1474426422178, "A-aula", D_, "Trombo em vida tem linhas de Zahn e adere à parede", 34, "lâmina 34 (trombo × coágulo pós-morte)"),
    au("au-destino", ORG("<b>Fate of a thrombus</b>:<br>- {{c1::resolution}} by fibrinolysis<br>- {{c2::embolization}} to a distant vessel<br>- {{c3::recanalization}} with new channels"),
       "V-pilar", D_, "Destino do trombo", 35, "lâmina 35 e transcrição (resolve, embolizar, endotelizar ou recanalizar)",
       extra="- A thrombus covered by new endothelium keeps the flow turbulent<br>- New channels open through metalloproteinases"),
    # Bloco E — embolia (lâminas 37–51)
    au("au-embolo", "An embolus is any solid, liquid or gaseous mass carried by the blood to a {{c1::distant}} site",
       "V-pilar", E_, "Definição de embolia", 37, "lâmina 37",
       extra="- A thromboembolus is an embolus made of thrombus"),
    K(1474423006579, "V-pilar", E_, "O tromboêmbolo é o êmbolo mais comum", 38, "lâmina 38 (tromboembolismo)"),
    K(1474426211966, "V-pilar", E_, "O tromboembolismo pulmonar vem de veias profundas da perna", 39, "lâminas 39–41"),
    au("au-tep-origem", "A thrombus of the aorta cannot embolize to the lung because it would have to cross the {{c1::capillary}} bed",
       "A-aula", E_, "Origem dos êmbolos pulmonares", 39, "lâminas 39–41 e transcrição (veias sistêmicas ou coração direito)",
       extra="- It goes to the brain, kidney or gut instead<br>- A right-heart thrombus can reach the pulmonary artery"),
    K(1474426229341, "A-aula", E_, "A embolia pulmonar costuma ser silenciosa", 39, "lâmina 39"),
    K(1474426236322, "A-aula", E_, "É silenciosa pela dupla irrigação do pulmão", 39, "lâmina 39 e transcrição"),
    au("au-60pct", "Pulmonary embolism overloads the right heart when more than {{c1::60%}} of the pulmonary circulation is obstructed",
       "A-aula", E_, "Obstrução maior que 60% e cor pulmonale", 39, "lâmina 39 (mais de 60% de obstrução)",
       extra="- The lung has large functional reserve, so small emboli pass unnoticed"),
    K(1474426241278, "A-aula", E_, "Infarto pulmonar na embolia exige cardiopulmonar comprometido", 39, "lâmina 39 (impacto na causa de infarto pulmonar)"),
    K(1474426314905, "A-aula", E_, "O infarto pulmonar da embolia é hemorrágico e em cunha", 40, "lâmina 40"),
    K(1474426331306, "R-detalhe", E_, "O êmbolo em sela pode causar morte súbita", 39, "lâminas 39–41"),
    K(1474426199614, "V-pilar", E_, "O tromboembolismo sistêmico vem do coração esquerdo", 48, "lâmina 48 (80% das cavidades cardíacas)"),
    K(1474426163014, "V-pilar", E_, "Na embolia gasosa o nitrogênio vira bolhas na subida rápida", 49, "lâmina 49 (doença da descompressão)"),
    K(1474426159910, "A-aula", E_, "A embolia gasosa clássica é a doença da descompressão", 49, "lâmina 49"),
    K(1474426165519, "R-detalhe", E_, "A embolia gasosa dá dor em músculos e articulações", 49, "lâmina 49 (dor em músculos e articulações)"),
    K(1474426144108, "V-pilar", E_, "A embolia gordurosa vem de fraturas de ossos longos", 50, "lâmina 50"),
    K(1474426151822, "A-aula", E_, "Tríade da embolia gordurosa: hipoxemia, neurológico e petéquias", 50, "lâmina 50 (insuficiência respiratória e sintomas neurológicos)"),
    K(1474426179963, "V-pilar", E_, "O líquido amniótico entra na circulação materna no parto", 51, "lâmina 51"),
    K(1474426192275, "A-aula", E_, "O êmbolo amniótico tem células escamosas e queratina", 51, "lâmina 51 e transcrição (queratina da pele do bebê)"),
    K(1474426134617, "R-detalhe", E_, "O êmbolo aterosclerótico tem fendas de colesterol", 38, "transcrição (placa que se rompe)"),
    # Bloco F — infarto (lâminas 52–59)
    au("au-infarto-causas", "Besides thrombosis and embolism, an infarct can follow vasospasm, vascular {{c1::compression}} and {{c2::torsion}}",
       "V-pilar", F_, "Mecanismos de infarto", 52, "lâminas 52–54 (trombose, embolia, vasoespasmo, compressão e torção)",
       extra="- Testicular torsion is an example of vascular torsion"),
    K(1487469835042, "V-pilar", F_, "Infarto pálido: suprimento arterial único", 57, "lâmina 57"),
    K(1487469843369, "V-pilar", F_, "Infarto vermelho: obstrução venosa, dupla circulação ou reperfusão", 55, "lâmina 55"),
    au("au-vermelho-mecanismo", "In a red infarct blood pools upstream of a venous block or floods the dead tissue from the second {{c1::circulation}}",
       "A-aula", F_, "Por que o infarto vermelho fica cheio de sangue", 55, "lâminas 55–56 e transcrição (obstrução venosa, artéria brônquica)",
       extra="- In the lung the bronchial artery floods the infarcted parenchyma"),
    au("au-branco-evolucao", "A white infarct turns yellow with inflammatory cells and is finally replaced by {{c1::fibrosis}}",
       "A-aula", F_, "Evolução do infarto branco", 58, "lâmina 58 e transcrição",
       extra="- The white infarct is typical of end-circulation and solid organs"),
    au("au-fatores-infarto", ORG("<b>Infarct outcome</b> depends on:<br>- single or dual {{c1::supply}}<br>- {{c2::speed}} of the occlusion<br>- tissue {{c3::vulnerability}} to hypoxia"),
       "A-aula", F_, "O que define o infarto", 59, "lâmina 59 e transcrição (suprimento, tempo e vulnerabilidade)",
       extra="- Also vessel size, blood oxygenation and access to treatment"),
]


_CZ = _re.compile(r"\{\{c(\d+)::((?:(?!\}\}).)*?)(::(?:(?!\}\}).)*?)?\}\}", _re.S)
def _bold_cloze(t):
    def sub(m):
        corpo = m.group(2)
        if "<b>" not in corpo and "<strong>" not in corpo:
            corpo = f"<b>{corpo}</b>"
        return "{{c%s::%s%s}}" % (m.group(1), corpo, m.group(3) or "")
    return _CZ.sub(sub, t)
for _c in CARDS:
    if _c["kind"] == "autoral":
        _c["text"] = _bold_cloze(_c["text"])

exec((HERE / "exclusoes.py").read_text(encoding="utf-8")) if (HERE / "exclusoes.py").exists() else None
_CENTRAIS = [("pilares", *[c["key"] for c in CARDS if c.get("cod") == "V-pilar"])]
finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
SEM_IMAGEM = "fato ou conjunto sem estrutura a reconhecer; as figuras que ensinam (cascata, trombo, infartos) estão nos cards do AnKing com imagem"
for c in CARDS:
    blob = c.get("text", "") + c.get("extra", "") + c.get("extra_add", "")
    if c["kind"] in ("text", "autoral") and "<img" not in blob:
        c["sem_imagem"] = SEM_IMAGEM
IMAGENS_VISTAS = {}
STRIP_IMG = {}
REVISAO = {}
ESCOPO = {"objetivo": "Explicar como a hemostasia se equilibra, como o desequilíbrio forma o trombo, como ele embolia e como a falta de sangue causa infarto.",
          "centrais": _CENTRAIS, "exemplos": [], "outras_aulas": []}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
