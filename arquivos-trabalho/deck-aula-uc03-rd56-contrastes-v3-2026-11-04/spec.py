# Especificação curada — <AULA> (<UC> <Pn>, <componente>; <professor>; <N> lâminas). Gerada a partir de inventario.py (escrito antes).
# Ordem = slides. AnKing → externos → autoral SÓ para lacuna provada em busca/cobertura.tsv (gate duro), último do último caso.
# Modelo vivo: arquivos-trabalho/deck-aula-uc03-rd02-diagnostico-radiologico-v2-2026-10-16/spec.py (16/10).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 14  # 14 = E7 antes de instalar, instalar por último (F-20261104-CLAUDE-02); 13 = auditoria de cobertura em dois sentidos no E7 (F-20261103-CODEX-02); 12 = tipos.tsv + verificador por casos que deram certo (F-20261101-CLAUDE-01); 11 = modo prova disponível; 10 = leitura obrigatória inteira e exemplo do professor como exemplo; 9 = revisor independente; 8 = motivação congelada na E3; 7 = passo a passo registrado
SECOES_MOTIVO = "Nenhuma seção de recurso do AnKing (FirstAid, Bootcamp, B&B, Physeo, OME, Pixorize) trata de meios de contraste: buscas por Contrast, Gadolinium, Barium, Nephrogenic e Iodinated só acharam diabetes insípido nefrogênico; o Step entra pela palavra-chave e pelo significado."  # v7: se a aula é de princípio geral e nenhuma seção de recurso é do seu assunto, SECOES_DA_AULA = [] e o motivo aqui (≥ 60 caracteres)
SECOES_DA_AULA = []  # arquivos de busca/secoes/ cujo assunto É o da aula (F-20261016-CLAUDE-06: todo AnKing do conteúdo entra, sem limite)
AUTORAL_EXCECAO = ("Meios de contraste quase não existem no AnKing e nas Referências Externas: não há card de positivo × negativo, bário × iodo na perfuração, duplo contraste, colangio-RM sem injeção, microbolhas, saturação de gordura pós-gadolínio, angio-RM por fluxo, clearance de corte nem reação prévia. "
                   "Todo AnKing/Step que existe (nefropatia, Jod-Basedow, anafilaxia, VCUG, HSG, urografia por TC, CPRM, esofagograma) entra; cada autoral está num item do mapa e numa motivação.")  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
from nebli.spec_lib import acervo
RUN_ID = "uc03-rd56-20261104a"
SHORT = "ct56"
LESSON = "2026-uc03-radiologia-56-contrastes"
DECK = "NEBLI::UC03::P3::Radiologia::56 Contrastes radiológicos"
CRITERIOS = "MEMORY.md + pipeline v14 + FEEDBACKS até F-20261104-CODEX-03 + GUIA-1 a GUIA-4 relidos em 04/11/2026"
_IMGS = ("duplo-slide10", "enema-slide10", "eed-slide9", "tc-vo-slide12", "colangiorm-slide13", "urografia-slide15", "hsg-slide17", "arteriografia-slide23",
         "fases-tc-slide24", "microbolhas-slide26", "gado-abdome-slide29", "angiorm-slide31", "gravidade-slide33", "angioedema-slide35")
MEDIA = {f"rd56-{n}.png": f"img/rd56-{n}.png" for n in _IMGS}
IMG = lambda n: f'<br><br><img src="rd56-{n}.png" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (04/11): seções de recurso do AnKing (busca/secoes: nenhuma de contraste); palavra-chave com sinônimos em AnKing e Referências Externas "
         "(busca/anking.txt, 19 rótulos); significado em todos os acervos e no NEBLI vivo, uma consulta por card planejado (busca/semantica.jsonl). ")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


def F(loc, trecho):
    return [{"localizador": loc, "trecho": trecho}]


_CLIN = "conduta/diagnóstico clínico de outra aula; não ensina o meio de contraste"
_OUTRA = "conteúdo de outra aula (GI, nefro, gineco ou imuno), sem o princípio do contraste"
EXCLUIDOS = [
 (1532616085999, "nota original; a cópia NEBLI 1792239681846 entra por sh"), (1535195599425, "nota original; a cópia NEBLI 1792239676998 entra por sh"),
 (1555536756446, "repete sh-1792239676998 (TC sem contraste no cálculo)"), (1481771888224, "nota original; a cópia NEBLI 1792239682098 entra por sh"),
 (1610251695474, "lista perioperatória de nefrotóxicos: repete a nefropatia por contraste"), (1545616272032, _CLIN), (1556463033619, _CLIN),
 (1511123850582, _CLIN), (1493676070875, "iodo como fármaco antitireoidiano: farmacologia endócrina"), (1532541092056, _CLIN), (1532045099100, _CLIN),
 (1475453274131, _OUTRA), (1475453308606, _OUTRA), (1475453229159, _OUTRA), (1520726640112, "colangiografia por punção: a aula a deixa fora"),
 (1511127127979, _CLIN), (1539707606733, _CLIN), (1583351567202, _CLIN), (1674596117305, _CLIN), (1474581002805, _OUTRA), (1489971265225, _OUTRA),
 (1792141775786, "reconhecer arteriografia em imagem: aula 02 de diagnóstico radiológico"), (1791022169824, "hemangioma hepático: correlação patológica"),
 (1792240899592, "gordura × água em T1/T2: aula 12 de RM"), (1792241003542, _OUTRA), (1791780348682, _OUTRA), (1792240900941, _CLIN),
 (1482959782912, _OUTRA), (1520633387249, _OUTRA), (1495565956265, _OUTRA), (1511205253316, _OUTRA), (1511205563067, _CLIN), (1512663071135, _OUTRA),
 (1521259541608, _OUTRA), (1521920237746, _CLIN), (1532103472176, _CLIN), (1556622691399, _CLIN), (1537213312930, _CLIN), (1581195198910, _OUTRA),
 (1537210521847, _OUTRA), (1519786357173, "repete ak1519711198292 (Jod-Basedow após iodo)"), (1584821150636, _OUTRA), (1475353563417, _OUTRA),
 (1553433857925, _OUTRA), (1473628105781, "mecanismo do tipo I: aula 64"), (1474580620228, "IgE no FcεRI: aula 64"), (1487206917325, "aula 64"),
 (1487640136892, "crosslink da IgE: aula 64"), (1793784422463, "aula 64"), (1793784422715, "aula 64"), (1791629596497, "aula 37"),
 (1581438958736, _OUTRA), (1578963423620, "lista de causas de NTA: patologia renal"), (1550709687046, _CLIN), (1609287218067, _OUTRA), (1703731583636, _OUTRA),
 (1463172301905, _OUTRA), (1580096626389, _OUTRA), (1575566451799, _OUTRA), (1475290653474, _OUTRA),
 (1461985501857, "tireoglobulina iodada: fisiologia da tireoide"), (1461985573952, "fisiologia da tireoide"), (1461985599113, "fisiologia da tireoide"),
 (1461985625347, "fisiologia da tireoide"), (1461985640145, "fisiologia da tireoide"), (1482203812587, _OUTRA),
]
FORA_DO_RECORTE = [
 "Capas, roteiros e encerramentos (1, 3–4, 19, 32, 42–43, 85).",
 "Dacriocistografia, sialografia, videodeglutograma e videodefecografia (8, 18): citados de passagem.",
 "Segunda parte (46–56, 60–64, 67–73, 84): repete radiografia contrastada, fases e RM da primeira; o princípio está nos cards do bloco.",
 "Artigo e fotos de FSN (78–80): ilustração; FSN entra por sh-1792240901193.",
]
A0, B, C, D, E, F_, G, H, I, J, L = ("A-motivos", "B-intracav", "C-tgi", "D-gu", "E-iv", "F-reacoes", "G-contra", "H-intrinseco", "I-tc-fases", "J-tempo", "L-casos")

CARDS = [
 au("c0-motivos", "A <b>contrast medium</b> is given when two structures have similar {{c1::density}} or signal, creating the difference, or enhancement, that outlines cavities, vessels and lesions",
    "V-pilar", A0, "Por que contrastar", 2, "lâmina 2; transcrição p.2", motivacao="m1",
    fontes=F("transcrição p.2", "não têm uma diferença de imagem muito grande entre elas"),
    sem_imagem="princípio geral, sem figura focal na aula",
    extra="Without the agent, neighbours of similar density look alike.<br>The agent fills or enhances one of them, and the difference becomes visible."),
 au("c1-intracav-org", ORG("<b>Intracavitary contrast</b> by method:<br>- X-ray: air, barium or iodine<br>- CT: iodine or {{c1::water}}, barium only in special dilute forms<br>- MRI: the body's own {{c1::fluid}}, with no injection"),
    "A-aula", B, "Intracavitário por método", 5, "lâminas 5, 11 e 13; transcrição p.30", motivacao="m4", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="Via retal: iodo ou água * Bário não se utiliza",
    fontes=F("lâmina 13", "Líquido natural ou água"), sem_imagem="quadro de texto; as figuras estão nos cards de cada exame",
    extra="Barium stays mainly in the X-ray studies of the gut; ultrasound also uses water.<br>On MRI, fluid is already bright on T2, so nothing needs to be injected into the cavity."),
 au("c1-pos-neg", "In <b>intracavitary studies</b>, barium and iodine are {{c1::positive}} contrast because they raise attenuation, while air and CO2 are {{c1::negative}}",
    "V-pilar", B, "Positivo × negativo", 6, "lâmina 6; e-Book cap. 11", motivacao="m3",
    fontes=F("lâmina 6", "MEIOS DE CONTRASTE POSITIVOS"), sem_imagem="definição; a figura do duplo contraste mostra os dois juntos em c1-duplo",
    extra="Positive agents look white on X-ray and negative ones black.<br>Water, close to soft tissue, works as a neutral agent."),
 au("c1-bario", "<b>Barium</b> is insoluble, so it is never given IV and is avoided whenever bowel {{c1::perforation}} is suspected",
    "V-pilar", B, "Bário: nunca na perfuração", 7, "lâmina 7; transcrição p.27; prova", motivacao="m5",
    fontes=F("transcrição p.27", "Se você tiver suspeita até de perfuração de alça, você nunca vai usar o bário"),
    sem_imagem="contraindicação, sem figura na aula",
    extra="Barium that leaks is not absorbed and causes peritonitis or mediastinitis.<br>Water-soluble iodine is absorbed, so it is the agent when perforation is possible."),
 K(1511206455074, "A-step", B, "Step: esofagograma hidrossolúvel na perfuração", 7, "Step: aplica bário × iodo na perfuração (lâmina 7)",
   text="In suspected <b>esophageal perforation</b>, the first contrast study is an esophagram with {{c1::water-soluble}} contrast, not barium"),
 au("c1-duplo", "In a <b>double-contrast</b> barium study, barium coats the mucosa and {{c1::air}} distends the lumen",
    "A-aula", C, "Duplo contraste", 8, "lâminas 8 e 10; transcrição p.28", motivacao="m7",
    fontes=F("transcrição p.28", "a gente pode usar o ar também, para que é um duplo contraste"),
    extra="The thin white coat outlines the folds while the black air keeps the lumen open." + IMG("duplo-slide10")),
 au("c1-eed-enema", "The <b>upper GI series</b> follows swallowed contrast from the esophagus to the {{c1::duodenum}}, while the <b>barium enema</b> fills the {{c1::colon}} from the rectum",
    "A-aula", C, "EED × enema opaco", 9, "lâminas 9–10; transcrição p.28; prova 2018 P3 2.1", motivacao="m8",
    fontes=F("transcrição p.28", "o EED, que é o estudo de esôfago, estômago e duodeno, o enema opaco"),
    extra="The route sets what is filled: swallowed contrast shows the upper gut, rectal contrast the colon." + IMG("eed-slide9") + IMG("enema-slide10")),
 au("c1-tc-agua", "On <b>CT</b>, oral water distends the bowel as a near-{{c1::neutral}} contrast, so the bowel wall stands out",
    "A-aula", C, "Água oral na TC", 12, "lâminas 11–12; transcrição p.30", motivacao="m9",
    fontes=F("transcrição p.30", "A água me ajuda a distender essas alças sem necessariamente ﬁcar muito hi"),
    extra="Iodine makes the lumen white; water keeps it grey, so wall thickening and enhancement are easier to see." + IMG("tc-vo-slide12")),
 au("c1-colangiorm", "<b>MR cholangiopancreatography</b> needs no injection, because heavily {{c1::T2}}-weighted images make the bile itself bright",
    "A-aula", C, "Colangio-RM sem injeção", 13, "lâmina 13; transcrição p.31", motivacao="m10",
    fontes=F("transcrição p.31", "é como se eu apagasse todas as estruturas do abdômen e acendesse tudo que tem líquido"),
    extra="Still fluid is bright on T2, so bile and pancreatic ducts light up against a dark abdomen." + IMG("colangiorm-slide13")),
 K(1536666750645, "A-step", C, "Step: CPRM na estenose biliar", 13, "Step: aplicação da colangio-RM (lâmina 13)",
   text="The diagnostic test for <b>biliary strictures</b> is magnetic resonance {{c1::cholangiopancreatography}}",
   extra="It maps the ducts without injecting contrast or entering the papilla."),
 au("c1-urografia", "In <b>excretory urography</b>, IV iodine is filmed as the kidneys excrete it, outlining the {{c1::collecting system}}",
    "A-aula", D, "Urografia excretora", 15, "lâminas 14–15; transcrição p.36", motivacao="m11",
    fontes=F("transcrição p.36", "espero esse contraste iodado ser eliminado pelos rins"),
    extra="Films are taken minutes after the injection, when the iodine reaches calyces, pelvis, ureters and bladder." + IMG("urografia-slide15")),
 K(1532614691597, "A-step", D, "Step: urografia por TC", 15, "Step: a TC com fase excretora substituiu a urografia (lâmina 15)",
   text="<b>CT urography</b> replaced excretory urography as the imaging of choice for the {{c1::entire urinary tract}}",
   extra="It adds an excretory phase to the CT, showing the collecting system and the parenchyma together."),
 K(1539251487780, "A-step", D, "Step: refluxo vesicoureteral", 16, "Step: uretrocistografia miccional lê o refluxo (lâmina 16)",
   text="The test of choice for <b>vesicoureteral reflux</b> is the voiding {{c1::cystourethrogram}}, in which bladder contrast rises into the ureter",
   extra="Iodine is instilled through the urethra; contrast seen in a ureter during voiding is reflux."),
 K(1525534447417, "A-step", D, "Step: HSG avalia perviedade tubária", 17, "lâmina 17; transcrição p.42",
   extra="Iodine injected through the cervix should fill both tubes and spill into the peritoneum." + IMG("hsg-slide17")),
 K(1550020337671, "A-step", D, "Step: HSG após doença inflamatória pélvica", 17, "Step: aplicação da HSG (lâmina 17)",
   text="After <b>pelvic inflammatory disease</b>, the first-line study for infertility is the {{c1::hysterosalpingogram}}",
   extra="Scarred tubes block the contrast, which then does not spill into the peritoneum."),
 sh(1792141769157, "verde", E, "Intravascular por método", 21, "lâmina 21: iodo, gadolínio e microbolhas por método (cópia viva da aula 01)"),
 au("c2-arteriografia", "In <b>arteriography</b>, intra-arterial iodine is injected through a catheter, whereas CT angiography injects a peripheral {{c1::vein}}",
    "A-aula", E, "Arteriografia × angio-TC", 22, "lâminas 20–23; transcrição p.8", motivacao="m15",
    fontes=F("transcrição p.8", "existem alguns casos que a gente pode utilizar por via intra-arterial nas angiograﬁas"),
    extra="CT sees the arteries by timing the scan to the arterial phase.<br>The catheter also allows treatment in the same procedure." + IMG("arteriografia-slide23")),
 sh(1792141766909, "azul", E, "Arteriografia trata pelo cateter", 23, "lâmina 23: arteriografia por cateter (cópia viva da aula 02)"),
 sh(1792239680174, "verde", E, "Fases arterial e portal", 24, "lâmina 24: fases da TC por tempo (cópia viva da aula 05)"),
 au("c2-microbolhas", "Ultrasound <b>microbubbles</b>, 1–3 µm and smaller than a red cell, stay inside the {{c1::vessels}} and echo strongly",
    "A-aula", E, "Microbolhas ficam no vaso", 26, "lâminas 25–26; transcrição p.51", motivacao="m18",
    fontes=F("lâmina 26", "Diâmetro da microbolha atual: 1 a 3 micra ( hemácia: 6 micra)"),
    extra="Because they never leave the vascular bed, they show perfusion, not the interstitium." + IMG("microbolhas-slide26")),
 sh(1792240900691, "verde", E, "Gadolínio encurta T1", 28, "lâmina 28: gadolínio brilha em T1 (cópia viva da aula 12)"),
 au("c2-gado-t1", "<b>Post-contrast MRI</b> uses T1 with {{c1::fat}} saturation, because that tissue is also bright on T1 and would mimic gadolinium enhancement",
    "A-aula", E, "T1 pós-contraste com saturação", 29, "lâminas 28–30; transcrição p.62", motivacao="m19",
    fontes=F("transcrição p.62", "essa é uma sequência em T1, porque eu não vejo líquido, e com saturação de gordura"),
    extra="Suppressing the fat signal leaves bright only the tissue that took up gadolinium." + IMG("gado-abdome-slide29")),
 au("c2-angiorm", "<b>MR angiography</b> can image vessels without contrast, using the {{c1::flow}} of blood (time-of-flight or phase contrast)",
    "A-aula", E, "Angio-RM por fluxo", 31, "lâminas 20 e 31", motivacao="m20",
    fontes=F("lâmina 20", "Intrínsecos: velocidade fluxo"),
    extra="Moving blood gives its own signal, so gadolinium is optional." + IMG("angiorm-slide31")),
 au("c3-gravidade", "<b>Severe reactions</b> to modern contrast media, such as laryngeal edema or anaphylaxis with shock, follow fewer than {{c1::1%}} of injections",
    "A-aula", F_, "Graves são raras", 33, "lâminas 33–37; transcrição p.70", motivacao="m21",
    fontes=F("transcrição p.70", "Menos de 1% para reações graves"),
    extra="Severity rises from urticaria to angioedema, bronchospasm, laryngeal edema, shock and arrest." + IMG("gravidade-slide33")),
 au("c3-osmolalidade", "<b>Modern iodinated agents</b>, {{c1::nonionic}} and low-osmolality, cause far fewer reactions than older agents",
    "A-step", F_, "Não iônico reduziu reações", 33, "e-Book cap. 11; vídeo HRW; transcrição p.70", motivacao="m25",
    fontes=F("e-Book cap. 11, fig. 7", "MCR monomérico não iônico de baixa osmolalidade"),
    sem_imagem="propriedade química, sem figura na aula",
    extra="Lower osmolality draws less water out of cells and vessels, so fewer physiologic reactions."),
 K(1496354910705, "A-step", F_, "Step: adrenalina IM na anafilaxia", 37, "lâminas 35–37: angioedema e edema de glote tratados com adrenalina",
   text="In <b>anaphylaxis</b>, including laryngeal edema after contrast, the first treatment is intramuscular {{c1::epinephrine}}",
   extra="Facial angioedema or laryngeal edema after contrast is treated at once, before the airway closes." + IMG("angioedema-slide35")),
 au("c3-clcr", ORG("<b>IV contrast</b> by creatinine clearance:<br>- above 45 mL/min: safe<br>- in between: weigh the benefit<br>- below {{c1::30}}: contraindicated unless {{c1::dialysis}} follows the exam"),
    "A-aula", G, "Clearance de corte", 38, "lâminas 38 e 74; transcrição p.75; prova 2016 P3 2.6", motivacao="m26", organizador=True,
    organizacao_fonte="fontes/transcricao.txt", organizacao_trecho="Exceto se após a realização do exame o paciente for submetido à diálise",
    fontes=F("transcrição p.75", "Exceto se após a realização do exame o paciente for submetido à diálise"),
    sem_imagem="tabela de números, sem figura",
    extra="Dialysis removes the agent, so a dialysis patient can still receive it."),
 K(1532616196814, "A-step", G, "Step: creatinina sobe 1–2 dias após contraste", 39, "lâmina 39: iodo piora transitoriamente a função renal"),
 sh(1792239681846, "verde", G, "Hidratação previne nefropatia", 39, "lâmina 39 (cópia viva da aula 05)"),
 K(1536438712655, "A-step", G, "Step: risco na lesão renal prévia", 39, "lâmina 38–39: o rim prévio define o risco",
   text="The patients at greatest risk of contrast-induced kidney injury have preexisting {{c1::renal}} damage, as in diabetes"),
 K(1578963423619, "R-detalhe", G, "Step: preparo no renal", 39, "Step: conduta antes do contraste no renal",
   text="Before contrast in a patient with renal damage, give IV fluids, hold nephrotoxic drugs and also hold {{c1::metformin}}, which accumulates if kidney injury follows"),
 sh(1792239681599, "azul", G, "Contraste causa NTA", 39, "lâmina 39 (cópia viva da aula 05)"),
 sh(1792240901193, "verde", G, "Gadolínio e FSN", 40, "lâminas 40 e 77; prova 2016 P3 2.7 (cópia viva da aula 12)"),
 au("c3-reacao-previa", "After a <b>previous severe contrast reaction</b>, such as laryngeal edema, repeating the same agent is {{c1::contraindicated}}",
    "A-aula", G, "Reação prévia grave", 40, "lâminas 38 e 76; transcrição p.76", motivacao="m28",
    fontes=F("transcrição p.76", "uma outra contraindicação é se o paciente tiver tido uma reação prévia grave"),
    sem_imagem="conduta, sem figura",
    extra="The radiologist changes the method: ultrasound or an unenhanced study often answers the question."),
 au("c0-intrinseco", ORG("<b>Intrinsic contrast</b> each method reads:<br>- X-ray and CT: {{c1::attenuation}}<br>- ultrasound: {{c1::echogenicity}}<br>- MRI: signal on T1 and T2"),
    "A-aula", H, "Contraste intrínseco por método", 44, "lâmina 44", motivacao="m2", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="CONTRASTE INTRINSECO DOS MEIOS DE CONTRASTE RX e TC",
    fontes=F("lâmina 44", "CONTRASTE INTRINSECO DOS MEIOS DE CONTRASTE"), sem_imagem="quadro de texto",
    extra="Each agent works by changing that same property: iodine raises attenuation, microbubbles echo, gadolinium shortens T1."),
 sh(1792141768903, "azul", H, "Intrínseco × exógeno", 44, "lâmina 44 (cópia viva da aula 02)"),
 au("c2-tc-sem", "<b>CT</b> is first acquired {{c1::without contrast}}, because stones, calcifications and fresh blood are already dense and iodine would mask them",
    "A-aula", I, "TC sem contraste", 58, "lâminas 24 e 58; transcrição parte II", motivacao="m17",
    fontes=F("monitoria P1, contraste", "Tomografia sem contraste: vantajosa na visualização de ossos, calcificações e cálculos"),
    extra="Dense findings must be seen before the iodine raises the density of everything around them." + IMG("fases-tc-slide24")),
 sh(1792239682098, "azul", I, "TC sem contraste no AVC", 58, "lâmina 58: sangramento na TC sem contraste (cópia viva da aula 05)"),
 au("c2-fases-tc", "In the <b>CT</b> {{c1::excretory}} phase, minutes after injection, iodine outlines the collecting system, ureters and bladder",
    "A-aula", I, "Fase excretora", 66, "lâminas 24, 65–66", motivacao="m16",
    fontes=F("lâmina 24", "COM CONTRASTE IV (EXCRETORA)"),
    extra="Arterial, portal venous and equilibrium phases come first, as the iodine moves from arteries to veins and parenchyma." + IMG("fases-tc-slide24")),
 au("c3-tempo", "<b>Acute contrast reactions</b> begin within {{c1::1 hour}}, while late ones appear from 9 hours to a week and are mostly {{c2::cutaneous}}",
    "A-aula", J, "Agudas × tardias", 75, "lâmina 75", motivacao="m23",
    fontes=F("lâmina 75", "Tardias (9h a 1 semana): geralmente cutâneas"),
    sem_imagem="tabela de tempos, sem figura",
    extra="Acute reactions are physiologic or anaphylactoid.<br>Very late ones are thyrotoxicosis with iodine and nephrogenic systemic fibrosis with gadolinium."),
 K(1582068541475, "A-step", J, "Step: contraste degranula mastócito sem IgE", 75, "lâmina 75: reação anafilactoide; liga à aula 64"),
 K(1695594827489, "A-step", J, "Step: anafilaxia × anafilactoide", 75, "lâmina 75: anafilactoide; Ankisthesia",
   text="<b>Anaphylaxis</b> activates mast cells through {{c1::IgE}}, whereas an <b>anaphylactoid</b> reaction activates them {{c1::directly}}",
   extra="The clinical picture is the same, so it is treated the same way."),
 K(1698336097741, "R-detalhe", J, "Step: anafilaxia não depende da dose", 75, "Ankisthesia: distinção clínica",
   text="Unlike an anaphylactoid reaction, true anaphylaxis is not {{c1::dose}}-dependent",
   extra="Once IgE is present, a trace of antigen is enough."),
 K(1462220285179, "A-step", J, "Step: Jod-Basedow", 75, "lâmina 75: tireotoxicose muito tardia pelo iodo",
   text="The {{c1::Jod-Basedow}} phenomenon is {{c3::thyrotoxicosis}} in an iodine-deficient patient who is made iodine replete",
   extra="An autonomous gland, as in uncontrolled Graves or a toxic nodule, turns the iodine load into hormone."),
 K(1519711198292, "A-step", J, "Step: iodo EV precipita Jod-Basedow", 75, "lâmina 75: muito tardia, Graves não controlado",
   extra="This is why uncontrolled Graves is a relative contraindication to iodinated contrast."),
 sh(1792239676998, "verde", L, "Cálculo: TC sem contraste", 81, "lâmina 81: caso de cálculo urinário (cópia viva da aula 05)"),
]

finalizar(CARDS, HERE, BUSCA)

VERSO = {"ak1532616196814": "Iodine is filtered and can injure the tubules; creatinine peaks in 1–2 days and usually returns to baseline.",
         "ak1536438712655": "Less nephron reserve means the same iodine dose injures more.",
         "ak1578963423619": "Fluids dilute the iodine in the tubule; metformin is not nephrotoxic but accumulates in renal failure, with lactic acidosis."}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
REVISAO = {}
IMAGENS_VISTAS = {
 "rd56-duplo-slide10.png": "lâmina 10: cólon com bário na parede e ar na luz, o duplo contraste",
 "rd56-enema-slide10.png": "lâmina 10: enema opaco do cólon inteiro",
 "rd56-eed-slide9.png": "lâmina 9: EED com esôfago, estômago e duodeno contrastados",
 "rd56-tc-vo-slide12.png": "lâmina 12: TC sem contraste, com iodo VO, com iodo VR e com água VO",
 "rd56-colangiorm-slide13.png": "lâmina 13: colangio-RM, vias biliares brilhantes sem injeção",
 "rd56-urografia-slide15.png": "lâmina 15: urografia excretora com sistema coletor contrastado",
 "rd56-hsg-slide17.png": "lâmina 17: histerossalpingografia com útero e tubas contrastados",
 "rd56-arteriografia-slide23.png": "lâmina 23: arteriografias cerebral, aórtica, renal, coronária e de membros",
 "rd56-fases-tc-slide24.png": "lâmina 24: TC de abdome sem contraste e nas fases arterial, venosa, equilíbrio e excretora",
 "rd56-microbolhas-slide26.png": "lâmina 26: microbolhas entre hemácias no vaso, 1–3 micra × 6 da hemácia",
 "rd56-gado-abdome-slide29.png": "lâmina 29: RM T1 do abdome com saturação de gordura, sem e com gadolínio nas fases",
 "rd56-angiorm-slide31.png": "lâmina 31: angio-RM arterial e venosa, com e sem contraste",
 "rd56-gravidade-slide33.png": "lâmina 33: escada de gravidade das reações (urticária → parada)",
 "rd56-angioedema-slide35.png": "lâmina 35: angioedema de pálpebra e lábio",
}
ESCOPO = {"objetivo": "Escolher o meio e a via de contraste pelo método e pela cavidade, ler as fases e prever reações e contraindicações.",
          "centrais": [["Por que contrastar", "c0-motivos"], ["Positivo × negativo", "c1-pos-neg"], ["Bário na perfuração", "c1-bario"],
                       ["Intravascular por método", "sh-1792141769157"], ["Fases da TC", "sh-1792239680174", "c2-fases-tc"], ["Gadolínio T1", "sh-1792240900691"],
                       ["Reações", "c3-gravidade", "c3-tempo"], ["Clearance", "c3-clcr"], ["FSN", "sh-1792240901193"]],
          "exemplos": ["sh-1792239676998", "ak1550020337671"],
          "outras_aulas": ["sh-1792141768903", "sh-1792141766909", "sh-1792239682098", "sh-1792239681599"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
