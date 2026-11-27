# Especificação curada — UC19 03 Farmacocinética II: via oral, biodisponibilidade, primeira passagem, alimento, formulação, tipos de medicamento e bioequivalência
# (Prof. Gilberto De Nucci; lâminas em sequência: via oral 1–46, tipos de medicamentos 47–107, Clearance II 108–153 já coberta no FC02).
# Pipeline v9 (29/10): o deck nasce de compreensao-aula.json (24 blocos) e segue a ordem das lâminas. Cada autoral vem de uma motivação congelada na E3 (m1–m24).
# História: o fármaco oral passa pela luz, pela parede intestinal e pelo fígado antes do sangue, e a biodisponibilidade (F) mede a fração que chega comparando as ASC;
# alimento, dissolução e permeabilidade mudam velocidade e extensão da absorção, e o ciclo êntero-hepático devolve parte ao fígado. Para comparar produtos com o mesmo
# princípio ativo há referência, similar e genérico, provados intercambiáveis por equivalência farmacêutica (in vitro) e bioequivalência (humanos, ASC e Cmax, IC 90% de 0,80 a 1,25).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 9
SECOES_MOTIVO = ""
SECOES_DA_AULA = [l for l in (HERE / "busca" / "secoes-da-aula.txt").read_text(encoding="utf-8").split() if l]
AUTORAL_EXCECAO = ("A aula é de farmacocinética oral e de regulação de medicamentos brasileira (curva oral e ASC, F absoluta e relativa, F = FL·FP·FF, alimento, dissolução, "
                   "ciclo êntero-hepático, referência × similar × genérico, equivalência farmacêutica, bioequivalência e IC 90% de 0,80 a 1,25) e o AnKing, centrado nos EUA, só tem a fórmula de F, "
                   "a primeira passagem e a via sublingual, a quelação da tetraciclina, os antiácidos e as fases clínicas; a busca nos três caminhos (seções, palavra-chave e significado, "
                   "em AnKing, MCAT, Ankisthesia, Histology, Kenhub e NEBLI vivo) não achou o resto. Todo autoral está ligado a uma motivação e a um item do mapa-de-profundidade.")
PIPELINE = "anking-primeiro"
RUN_ID = "uc19-fc03-20261029a"
SHORT = "fc03"
LESSON = "2026-uc19-farmacologia-03-farmacocinetica-ii"
DECK = "NEBLI::UC19::P1::Farmacologia::Farmacocinética II"
CRITERIOS = "MEMORY.md + pipeline v9 (EXECUCAO-DECK-AULA) + FEEDBACKS até F-20261028-CLAUDE-02 + GUIA_CARDS.md de 29/10 + deck de referência UC08-BC10"
_IMGS = ("curva-amox", "curva-amlo", "asc", "rota-oral", "alim-paracetamol", "nano", "dissol-glib", "perm-ranit", "ph-tabela", "salicilico", "ciclo", "sertralina", "asc-cmax")
MEDIA = {f"fc03-{n}.png": f"img/fc03-{n}.png" for n in _IMGS}
IMG = lambda n, w=460: f'<img src="fc03-{n}.png" width="{w}">'
BUSCA = ("Três caminhos (29/10): seções de recurso do AnKing (SketchyPharm Absorption, Bootcamp Drug Delivery; busca/secoes); palavra-chave em AnKing e Referências Externas "
         "(busca/anking.txt); significado em AnKing, nos acervos externos e no NEBLI vivo, uma consulta por conceito do mapa (busca/semantica.jsonl). ")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


EXCLUIDOS = [
    (1524255593454, "retal e sublingual evitam a circulação porta: repete o card da nitroglicerina sublingual e a lâmina 10 só fala de via oral"),
    (1486771359798, "drenagem do reto acima da linha pectínea: anatomia, não ensinada na aula"),
    (1486771390217, "drenagem do reto abaixo da linha dentada: anatomia, não ensinada na aula"),
]
FORA_DO_RECORTE = [
    "Contato do professor e capa (lâminas 1 e 47) e divisórias sem texto (61 e 65): sem conteúdo.",
    "Infarto do miocárdio e veias do pescoço e do tronco (lâminas 11–15): imagens sem texto; o nexo vem da fala do professor, que não temos (a leitura de via sublingual é hipótese).",
    "Nifedipina, posaconazol, captopril, lovastatina, isotretinoína, acitretina e irbesartana com alimento (20–26, 30, 44): exemplos do mesmo princípio do paracetamol, da quelação e da pravastatina; fármaco por nome é fora do ciclo básico.",
    "Fenofibrato, meloxicam, megestrol, cetoprofeno e compostos A e B em nanoformulação (33–39): exemplos do princípio de dissolução, coberto pelo card de superfície.",
    "Micofenolato (45) e sertralina Zoloft × Tolrest (86–87): exemplos de curvas sobrepostas e da aplicação do IC 90%, cobertos nos cards de bioequivalência e de IC 90%.",
    "Dados econômicos, vendas, descontos de marcas e recortes de jornal (48–54, 76–80, 88–92): motivação e contexto, sem objetivo cobrável.",
    "Artigos sobre genéricos em epilepsia e percepção de pacientes (93–103): evidência clínica lateral; o raciocínio entra pelos cards do FDA e do nocebo.",
    "Clearance II (108–153): é a mesma aula das lâminas 141–186 do deck FC02; os cards dela entram como associados (sh) e não são repetidos.",
    "Cortados pelo teto de 30% de autoral do pipeline v9 (a aula tem pouco AnKing): pravastatina e relevância clínica do alimento (27), determinantes da permeabilidade (40–41), ácido fraco e pKa (questão 3 da apostila), organizador referência × similar × genérico com a fluoxetina (55, 64), efeito nocebo (103–107) e razão média dos estudos do FDA (104–105).",
]
J_ = "J-clearance-ii-associado"
A_, B_, C_, D_, E_, F_, G_, H_, I_ = ("A-curva-oral", "B-biodisponibilidade", "C-rota-primeira-passagem", "D-alimento", "E-formulacao-permeabilidade",
                                      "F-ph-ciclo-enterohepatico", "G-tipos-de-medicamento", "H-equivalencia-bioequivalencia", "I-evidencia")

CARDS = [
 # ---------- Curva oral e ASC (lâminas 2–5) ----------
 au("au-curva-oral", "At the peak (<b>Cmax</b>) of an oral concentration curve, the rate of absorption equals the rate of {{c1::elimination}}",
    "A-aula", A_, "Pico da curva oral", 2, "lâminas 2–4; amoxicilina, venlafaxina e amlodipina", motivacao="m9",
    extra="Before the peak absorption exceeds elimination, so the concentration rises.<br>After the peak elimination exceeds absorption, so it falls.<br>The curve shape depends on the drug, as the two examples show.<br>" + IMG("curva-amox", 300) + IMG("curva-amlo", 300)),
 au("au-asc-cmax", "In an oral curve, the <b>area under the curve (AUC)</b> reflects the {{c1::extent}} of absorption, and the <b>peak (Cmax)</b> reflects its {{c1::rate}}",
    "V-pilar", A_, "ASC é extensão; Cmax e tmax, velocidade", 5, "lâminas 5, 82 e 83; Rang cap. 8", motivacao="m1",
    extra="AUC is the area under the concentration-time curve and shows how much of the dose reached the blood.<br>Cmax is the peak concentration and tmax the time to reach it.<br>A faster absorption gives a higher and earlier peak with the same AUC.<br>" + IMG("asc", 300) + IMG("asc-cmax", 460)),
 # ---------- Biodisponibilidade (6–9) ----------
 K(1520710751756, "V-pilar", B_, "F absoluta: ASC oral sobre ASC endovenosa", 6, "lâminas 6–7 (F = ASC VO / ASC EV, mesma dose)"),
 au("au-f-rel", "<b>Relative bioavailability</b> divides the area under the curve (AUC) of a test formulation by that of the {{c1::reference}} formulation, by the same route",
    "A-aula", B_, "Biodisponibilidade relativa", 8, "lâmina 8; Rang cap. 8 (bioequivalência)", motivacao="m2",
    extra="It needs no intravenous dose, so it asks whether a new tablet absorbs as much as the reference tablet.<br>Absolute bioavailability, by contrast, divides the oral AUC by the intravenous AUC of the same dose."),
 au("au-f-def", "<b>Bioavailability (F)</b> is the fraction of the dose that reaches the systemic circulation {{c1::unchanged}}",
    "V-pilar", B_, "Definição de biodisponibilidade", 9, "lâmina 9; apostila aula 2; Rang cap. 8", motivacao="m10",
    extra="By the intravenous route the whole dose enters the blood, so F is 100%.<br>By mouth, F falls with incomplete absorption and with metabolism in the gut wall and liver before the blood.<br>So F is not the same as the fraction absorbed."),
 # ---------- Rota oral e primeira passagem (10–16) ----------
 au("au-rota-oral", "An oral drug reaches the systemic circulation only after the intestinal wall, the {{c1::portal vein}} and the <b>liver</b>",
    "A-aula", C_, "Rota oral: luz, parede, porta, fígado", 10, "lâmina 10 (diagrama da administração oral)", motivacao="m11",
    extra="On the way the drug can be lost in the lumen (feces), metabolized in the gut wall and metabolized in the liver.<br>That is why the liver sees an oral drug before the rest of the body does.<br>" + IMG("rota-oral", 360)),
 K(1518398899725, "R-detalhe", C_, "Glicoproteína P no epitélio intestinal", 10, "lâmina 10 (parede intestinal) e questão orientadora 7 da apostila (loperamida e P-gp)",
   extra="P-glycoprotein pumps drug back from the enterocyte into the lumen, so it lowers absorption; an inhibitor raises it."),
 K(1472747837737, "A-step", C_, "Nitratos orais exigem dose grande pela primeira passagem", 10, "lâmina 10 (primeira passagem)", extra="The liver extracts much of an oral nitrate before it reaches the blood, so the oral dose has to be larger."),
 K(1472747814325, "A-step", C_, "Nitroglicerina sublingual evita a primeira passagem", 11, "lâminas 11–15 (hipótese: infarto e via sublingual) e Rang cap. 8", extra="Under the tongue the drug enters veins that bypass the portal circulation, so it reaches the blood without first pass in the liver."),
 K(1610986379331, "R-detalhe", C_, "Sublingual drena para a veia cava superior", 15, "lâminas 14–15 (veias do pescoço; hipótese)", extra="Sublingual veins drain to the superior vena cava, so the drug reaches the heart before the liver."),
 au("au-f-total", "<b>Oral bioavailability</b> is the {{c1::product}} of the fractions of drug that survive the gut lumen, the gut wall and the liver",
    "A-aula", C_, "F total = FL × FP × FF", 16, "lâmina 16 (biodisponibilidade total)", motivacao="m3",
    extra="F = FL × FP × FF: lumen (luz), gut wall (parede), liver (fígado).<br>The barriers are in series, so losing half in the gut wall and half of the rest in the liver leaves F = 0.25.<br>An enzyme inhibitor in the gut wall or liver raises F."),
 # ---------- Alimento (17–30) ----------
 au("au-alim-paracetamol", "A meal lowers the <b>peak (Cmax)</b> of paracetamol and delays it, but leaves the extent of absorption, the area under the curve ({{c1::AUC}}), unchanged",
    "V-pilar", D_, "Alimento muda velocidade, não extensão (paracetamol)", 17, "lâminas 17–19 (Cmax, tmax e AUC com jejum e dois cafés da manhã)", motivacao="m4",
    extra="Food slows gastric emptying, so the drug reaches the intestine later and the peak is lower and later.<br>The same total dose is absorbed, so only the rate changes, not the extent.<br>A fatty meal can instead raise absorption of lipophilic drugs (posaconazole, isotretinoin).<br>" + IMG("alim-paracetamol", 460)),
 K(1482022155210, "A-step", D_, "Gordura e H+ no duodeno reduzem o esvaziamento gástrico", 17, "seção Sketchy Oral Drug Absorption (como o alimento atrasa o pico)"),
 K(1472673178024, "R-detalhe", D_, "Resina de ácido biliar reduz a absorção de estatinas", 28, "lâminas 24–29 (interação na luz reduz a extensão da absorção)",
   extra="The resin binds the drug in the gut lumen, like milk with tetracycline, so less is absorbed; spacing the doses avoids it."),
 K(1489531590482, "V-hy", D_, "Tetraciclina e leite: quelação", 24, "lâminas 24 e 29 (tetraciclina com alimento, laticínios e ferro)"),
 au("au-alim-relevancia", "Food lowers <b>pravastatin</b> bioavailability without changing its {{c1::lipid-lowering effect}}, so the interaction is not clinically important",
    "A-aula", D_, "Interação com alimento só importa se muda a eficácia", 27, "lâmina 27 (pravastatina)", motivacao="m13",
    extra="A change in bioavailability matters only if it changes the drug effect."),
 au("au-toranja", "<b>Grapefruit juice</b> increases the bioavailability of lovastatin and simvastatin by inhibiting {{c1::CYP3A4}}",
    "V-prova", D_, "Toranja inibe CYP3A4", 28, "lâmina 28; questão 30 das orientadoras (toranja e goldenseal)", motivacao="m12",
    extra="CYP3A4 is cytochrome P450 3A4; compounds in the juice (furanocoumarins) inactivate it in the gut wall, so less drug is metabolized before the blood.<br>Lovastatin rises about 1400% and simvastatin about 1500%."),
 # ---------- Formulação, permeabilidade (31–41) ----------
 au("au-dissolucao", "<b>Nanoformulations</b> raise the bioavailability of poorly soluble drugs because their larger surface area speeds {{c1::dissolution}}",
    "A-aula", E_, "Dissolução e área de superfície", 32, "lâminas 31–32 (nano × micronizada)", motivacao="m14",
    extra="A solid is absorbed only after it dissolves, so when dissolution is the slow step it limits bioavailability.<br>Smaller particles give a larger total surface area, so a nanoformulation beats a micronized one of the same drug.<br>" + IMG("nano", 420)),
 K(1479430633468, "R-detalhe", E_, "Lipossolúvel atravessa membrana por difusão", 40, "lâmina 40 (lipofilicidade)",
   extra="Lipid-soluble, nonpolar molecules dissolve in the membrane, so they cross by simple diffusion; this is the same rule for gut absorption."),
 K(1602446075383, "A-step", E_, "Forma não ionizada atravessa a membrana", 41, "lâmina 41 (carga)",
   extra="The charged form cannot enter the lipid membrane, so only the nonionized fraction crosses; pH sets that fraction."),
 K(1557920463799, "A-step", E_, "pKa: metade desprotonada", 43, "lâmina 43 (ácido salicílico pKa 3) e questão 3 da apostila",
   extra="At pH = pKa half of a weak acid is ionized; below the pKa most is nonionized and crosses membranes."),
 K(1464478447015, "R-detalhe", E_, "Antiácidos mudam o pH e a biodisponibilidade", 42, "lâmina 42 (pH gástrico e urinário)"),
 au("au-permeabilidade", ORG("<b>Membrane permeability</b> of a drug depends on:<br>{{c1::Molecular weight::M…}}<br>{{c1::Lipophilicity::L…}}<br>{{c1::Charge::C…}}<br>Membrane {{c1::thickness::t…}}"),
    "R-org", E_, "Determinantes da permeabilidade", 40, "lâminas 40–41", motivacao="m15", organizador=True,
    extra="Small, lipophilic, uncharged molecules cross a thin membrane most easily.<br>Charge depends on the drug pKa and the local pH, which is why pH matters next."),
 au("au-salicilico", "<b>Salicylic acid</b> (pKa 3) is absorbed faster in the intestine (pH 6) than in the stomach (pH 3) because of the intestinal {{c1::surface area}}",
    "A-aula", F_, "Ácido salicílico: intestino × estômago", 43, "lâminas 42–43 (pH e área de absorção)", motivacao="m17",
    extra="At pH 3, equal to its pKa, half of the acid is non-ionized, more than at pH 6, but the stomach absorbs over only 0.11 m².<br>The duodenum, jejunum and ileum each offer about 60 m², so area outweighs pH.<br>" + IMG("ph-tabela", 460) + IMG("salicilico", 340)),
 au("au-ciclo-eh", "In <b>enterohepatic cycling</b>, a drug excreted in the bile is reabsorbed in the intestine and returns to the liver through the {{c1::portal vein}}",
    "A-aula", F_, "Ciclo êntero-hepático", 46, "lâmina 46 (D e M entre fígado, bile, intestino e veia porta)", motivacao="m18",
    extra="In the gut the excreted metabolite can be turned back into the drug, which is reabsorbed.<br>So the drug stays in the body longer; what is not reabsorbed leaves in the feces.<br>" + IMG("ciclo", 300)),
 # ---------- Tipos de medicamentos (55–70) ----------
 K(1485913672021, "A-step", G_, "Fase I: poucos voluntários sadios", 56, "lâmina 56 (fase I em voluntários sadios)"),
 K(1485913680153, "A-step", G_, "Fase II: número moderado de pacientes", 56, "lâmina 56 (fase II em poucos pacientes)"),
 K(1485913683821, "A-step", G_, "Fase III: muitos pacientes randomizados", 56, "lâmina 56 (fase III em muitos pacientes)"),
 K(1485913693324, "A-step", G_, "Fase IV: vigilância pós-mercado", 56, "lâmina 56 (fase IV na população)"),
 K(1485913667420, "A-step", G_, "Fase I: segurança em voluntários sadios", 56, "lâmina 56 (fases 0 a IV)"),
 K(1485913675748, "A-step", G_, "Fase II: dose e eficácia em poucos pacientes", 56, "lâmina 56"),
 K(1485913688921, "A-step", G_, "Fase III: eficácia em muitos pacientes", 56, "lâmina 56"),
 K(1485913697186, "A-step", G_, "Fase IV: vigilância pós-mercado", 56, "lâmina 56"),
 au("au-tipos-org", ORG("<b>Medicine types in Brazil</b> (fluoxetine)<br>Reference: innovator brand under patent (Prozac)<br>{{c1::Similar}}, after the patent: same drug and dose, own brand (Psiquial)<br>{{c1::Generic}}, after the patent: same drug, dose and form, sold by active ingredient name"),
    "V-pilar", G_, "Referência, similar e genérico", 62, "lâminas 55, 58, 60, 62 e 64", motivacao="m6", organizador=True,
    extra="The patent gives the innovator a monopoly for a set time, so a drug still under patent, such as Helleva, has no similar or generic.<br>Similar and generic must prove pharmaceutical equivalence and bioequivalence to the reference."),
 au("au-equiv-farm", "<b>Pharmaceutical equivalence</b> tests content, physical characteristics and dissolution {{c1::in vitro}}",
    "A-aula", H_, "Equivalência farmacêutica", 68, "lâmina 68", motivacao="m21",
    extra="It does not show that the two products give the same blood levels.<br>That needs a bioequivalence study in humans."),
 au("au-dissolucao-x-permeacao", "In vitro dissolution predicts bioavailability for <b>glibenclamide</b>, limited by {{c1::dissolution}}, but not for <b>ranitidine</b>, limited by {{c1::permeation}}",
    "A-aula", H_, "Dissolução × permeação como etapa limitante", 69, "lâminas 69–70 (glibenclamida e ranitidina)", motivacao="m5",
    extra="If dissolution is the slow step, formulations that dissolve differently also differ in humans.<br>If permeation is the slow step, in vitro dissolution differences do not change the curve.<br>So the in vitro test predicts bioavailability only for dissolution-limited drugs.<br>" + IMG("dissol-glib", 460) + IMG("perm-ranit", 460)),
 # ---------- Bioequivalência (71–87) ----------
 au("au-bioeq-def", "If two medicines are <b>bioequivalent</b> in human tests, they have the same efficacy and are {{c1::interchangeable}}",
    "V-pilar", H_, "Bioequivalência e intercambialidade", 71, "lâminas 71–72", motivacao="m22",
    extra="The test is open, randomized and crossover in healthy volunteers, and in 99.9% of studies measures the unchanged drug or its metabolite in plasma over time.<br>The premise is that equal blood exposure gives equal effect."),
 K(1523210794789, "R-detalhe", H_, "Estudo cruzado elimina confundimento", 73, "lâmina 73 (cada voluntário toma as duas formulações)",
   extra="Each subject receives both formulations, so differences between people cannot confound the comparison."),
 K(1489633107993, "R-detalhe", H_, "Estudo cruzado: o sujeito é o próprio controle", 73, "lâmina 73 (cruzado)"),
 au("au-bioeq-ic90", "<b>Bioequivalence</b> requires the 90% confidence interval of the test/reference ratios of area under the curve and peak concentration to lie within {{c1::0.80 to 1.25}}",
    "V-prova", H_, "Critério de bioequivalência", 85, "lâminas 81–87; Rang cap. 8 (80–125%)", motivacao="m8",
    extra="The AUC and Cmax ratios (test over reference) are log-transformed, which makes the limits symmetric, about 20% each way.<br>Sertraline (Tolrest, TOL, versus Zoloft, ZOL) gave 89.3 to 100.3 for AUC and 91.7 to 108.8 for Cmax, both inside the limits.<br>" + IMG("sertralina", 340)),
 # ---------- Evidência (104–107) ----------

 au("au-nocebo", "When a patient rejects a bioequivalent <b>generic</b> from negative expectation rather than from pharmacology, it is a {{c1::nocebo}} effect",
    "A-aula", I_, "Efeito nocebo e genéricos", 103, "lâminas 103 a 107", motivacao="m24",
    extra="It is likelier when the drug is promoted only for its low price, the information is wrong, or the pill looks different.<br>In 2,070 US Food and Drug Administration (FDA) studies, the mean generic-to-reference ratio of area under the curve and peak concentration was 1.00."),
 # ---------- Clearance II (108–153): associado do deck FC02, não repetido ----------
 K(1488765303577, "A-aula", J_, "Varfarina é metabolizada pelo CYP450", 112, "lâmina 112 (Clearance II, já coberta no deck FC02)"),
 K(1488765308661, "V-hy", J_, "Varfarina: polimorfismos de CYP2C9 e VKORC1", 114, "lâmina 114 (Clearance II, já coberta no deck FC02)"),
 K(1503259126424, "V-hy", J_, "Rifampicina induz o citocromo P450", 115, "lâmina 115 (Clearance II, já coberta no deck FC02)"),
 sh(1792624473125, "azul", J_, "Rifampicina induz o CYP e reduz o efeito da varfarina", 115, "lâmina 115 (Clearance II; cópia NEBLI viva do deck FC02)"),
 K(1490137917396, "V-hy", J_, "Álcool agudo inibe o CYP450", 117, "lâmina 117 (Clearance II, já coberta no deck FC02)"),
 K(1485127406267, "V-hy", J_, "Fenitoína induz o citocromo P450", 118, "lâmina 118 (Clearance II, já coberta no deck FC02)"),
 K(1484778245242, "V-hy", J_, "Barbitúricos induzem o citocromo P450", 119, "lâmina 119 (Clearance II, já coberta no deck FC02)"),
 K(1490137911734, "V-hy", J_, "Álcool crônico induz o CYP450", 119, "lâmina 119 (Clearance II, já coberta no deck FC02)"),
 K(1505265548040, "R-detalhe", J_, "Imipenem é degradado pela dipeptidase renal I", 121, "lâmina 121 (Clearance II, já coberta no deck FC02)"),
 K(1505265624884, "R-detalhe", J_, "Cilastatina inibe a dipeptidase renal I", 121, "lâmina 121 (Clearance II, já coberta no deck FC02)"),
 K(1490066261471, "V-hy", J_, "Fase I: redução, oxidação e hidrólise", 122, "lâmina 122 (Clearance II, já coberta no deck FC02)"),
 K(1490066263554, "V-hy", J_, "Fase I: metabólito pouco polar, em geral ainda ativo", 122, "lâmina 122 (Clearance II, já coberta no deck FC02)"),
 K(1490066265387, "V-hy", J_, "Fase II: metilação, glicuronidação, acetilação e sulfatação", 122, "lâmina 122 (Clearance II, já coberta no deck FC02)"),
 K(1490066268966, "V-hy", J_, "Fase II: metabólito muito polar, em geral inativo", 122, "lâmina 122 (Clearance II, já coberta no deck FC02)"),
 sh(1792624476548, "verde", J_, "Clopidogrel: pró-fármaco ativado pelo CYP2C19", 126, "lâmina 126 (Clearance II; cópia NEBLI viva do deck FC02)"),
 K(1525889378661, "R-detalhe", J_, "Codeína em si não é bioativa", 126, "lâmina 126 (Clearance II, já coberta no deck FC02)"),
 K(1505674844706, "V-hy", J_, "Claritromicina e eritromicina inibem o CYP450", 140, "lâmina 140 (Clearance II, já coberta no deck FC02)"),
 K(1472668562134, "V-hy", J_, "Estatinas, exceto pravastatina, são metabolizadas pelo CYP450", 142, "lâmina 142 (Clearance II, já coberta no deck FC02)"),
 K(1503257887579, "V-hy", J_, "Isoniazida é metabolizada pela NAT2", 144, "lâmina 144 (Clearance II, já coberta no deck FC02)"),
 K(1490066271518, "V-hy", J_, "Acetiladores lentos têm mais efeitos adversos", 144, "lâmina 144 (Clearance II, já coberta no deck FC02)"),
 K(1503257926878, "A-aula", J_, "Acetilador lento: risco maior com isoniazida", 145, "lâmina 145 (Clearance II, já coberta no deck FC02)"),
 K(1490066273472, "A-aula", J_, "A fase I se perde primeiro no idoso", 149, "lâmina 149 (Clearance II, já coberta no deck FC02)"),
 K(1520906706487, "A-aula", J_, "A função renal diminui com a idade", 149, "lâmina 149 (Clearance II, já coberta no deck FC02)"),
]
CARDS = [c for c in CARDS if c]

for _c in CARDS:  # sem <br> solto no fim do verso
    if _c["kind"] == "autoral" and _c.get("extra"):
        _c["extra"] = _re.sub(r"(<br>\s*)+$", "", _c["extra"])


def _t(pdf, n, ini, tam=170):
    """Trecho literal da lâmina n do texto extraído (fontes/<pdf>.txt): começa em `ini` e segue por até `tam` caracteres."""
    pag = [p for p in (HERE / "fontes" / f"{pdf}.txt").read_text(encoding="utf-8").split("\n") if p.startswith(f"[lâmina {n}] ")][0]
    i = pag.index(ini)
    return pag[i:i + tam]


ORG_FONTES = {
 "au-permeabilidade": ("fontes/oral.txt", _t("oral", 40, "Peso molecular", 80)),
 "au-tipos-org": ("fontes/tipos.txt", _t("tipos", 18, "Referência - Prozac", 80)),
 "au-f-total": ("fontes/oral.txt", _t("oral", 16, "FL = luz intestinal", 70)),
 "au-tipos-org": ("fontes/tipos.txt", _t("tipos", 18, "Referência - Prozac", 80)),
}
for c in CARDS:
    if c["key"] in ORG_FONTES:
        c["organizacao_fonte"], c["organizacao_trecho"] = ORG_FONTES[c["key"]]

FONTES = {
 "au-curva-oral": [("oral lâmina 2", _t("oral", 2, "Administração de um comprimido de 500 mg", 90)), ("oral lâmina 4", _t("oral", 4, "Administração de um comprimido de 5 mg", 80))],
 "au-asc-cmax": [("tipos lâmina 35 (seq. 81)", _t("tipos", 35, "ASC - extensão da absorção", 60))],
 "au-f-total": [("oral lâmina 16", _t("oral", 16, "F = FL . FP. FF", 90))],
 "au-tipos-org": [("tipos lâmina 14 (seq. 60)", _t("tipos", 14, "É aquele que contém o mesmo fármaco", 200)), ("tipos lâmina 16 (seq. 62)", _t("tipos", 16, "É aquele que contém o mesmo fármaco", 200))],
 "au-permeabilidade": [("oral lâmina 40", _t("oral", 40, "Peso molecular", 80))],
 "au-f-rel": [("oral lâmina 8", _t("oral", 8, "Biodisponibilidade relativa", 90))],
 "au-f-def": [("oral lâmina 9", _t("oral", 9, "A fração do fármaco não modificado", 120))],
 "au-rota-oral": [("oral lâmina 10", _t("oral", 10, "Administração Oral", 110))],
 "au-alim-paracetamol": [("oral lâmina 44", _t("oral", 44, "The bioavailability of the anti-acne agent isotretinoin", 120)), ("oral lâmina 23", _t("oral", 23, "Efeito do tipo de alimentação", 80)), ("oral lâmina 17", _t("oral", 17, "Influência da alimentação no Cmax do Paracetamol", 70)), ("oral lâmina 18", _t("oral", 18, "Influência da alimentação no Tmax do Paracetamol", 70)), ("oral lâmina 19", _t("oral", 19, "Influência da alimentação no AUC0-inf do Paracetamol", 70))],
 "au-alim-relevancia": [("oral lâmina 27", _t("oral", 27, "The bioavailability of pravastatin", 200))],
 "au-toranja": [("oral lâmina 28", _t("oral", 28, "Excessive ingestion of grapefruit juice", 160)), ("provas Q30 (gabarito B)", "Ambos contêm substâncias capazes de inibir de forma potente e baseada no mecanismo a atividade catalítica da CYP3A4.")],
 "au-dissolucao": [("oral lâmina 32", _t("oral", 32, "Since dissolution rate is a function of surface", 170))],
 "au-acido-fraco": [("apostila, questão 3 e gabarito A", "A clorotiazida é um ácido fraco com pKa de 6,5. Em qual dos seguintes locais de absorção ela consegue passar facilmen-"), ("oral lâmina 42", _t("oral", 42, "Gastric juice", 60))],
 "au-salicilico": [("oral lâmina 43", _t("oral", 43, "Estômago, pH3", 60)), ("oral lâmina 42", _t("oral", 42, "Gastric juice", 60)), ("oral lâmina 42", _t("oral", 42, "Duodenal fluid", 40))],
 "au-ciclo-eh": [("oral lâmina 46", _t("oral", 46, "Ciclo êntero-hepático", 110))],
 "au-referencia": [("tipos lâmina 12 (seq. 58)", _t("tipos", 12, "É aquele produzido pelo laboratório inovador", 170)), ("tipos lâmina 20 (seq. 66)", _t("tipos", 20, "Referência - Helleva", 100))],
 "au-equiv-farm": [("tipos lâmina 22 (seq. 68)", _t("tipos", 22, "São testes in vitro que avaliam", 140))],
 "au-dissolucao-x-permeacao": [("tipos lâmina 23 (seq. 69)", _t("tipos", 23, "Dissolution determined bioavailability", 120)), ("tipos lâmina 24 (seq. 70)", _t("tipos", 24, "Permeation determined bioavailability", 120))],
 "au-bioeq-def": [("tipos lâmina 25 (seq. 71)", _t("tipos", 25, "Bioequivalência São testes realizados em humanos", 120)), ("tipos lâmina 26 (seq. 72)", _t("tipos", 26, "Se dois medicamentos são bioequivalentes", 140))],
 "au-bioeq-desenho": [("tipos lâmina 27 (seq. 73)", _t("tipos", 27, "Em uma ocasião o voluntário ou o paciente", 150)), ("tipos lâmina 29 (seq. 75)", _t("tipos", 29, "Em 99.9% dos casos", 230))],
 "au-bioeq-ic90": [("tipos lâmina 39 (seq. 85)", _t("tipos", 39, "Calcular intervalos de confiança (90%).", 120)), ("tipos lâmina 41 (seq. 87)", _t("tipos", 41, "AUC(0-inf) 94.6 89.3 – 100.3", 60))],
 "au-nocebo": [("fontes/rotulos-imagens.txt, tipos 57 (seq. 103)", "A nocebo effect may occur as a result of any intervention, even of a generic substitution. This effect is more likely if: drugs are primarily advocated for their low price"), ("fontes/rotulos-imagens.txt, tipos 59 (seq. 105)", "The mean ± SD of the GMRs from the 2070 studies was 1.00 ± 0.06 for Cmax and 1.00 ± 0.04 for AUC.")],
 "au-fda-12anos": [("fontes/rotulos-imagens.txt, tipos 59 (seq. 105)", "The mean ± SD of the GMRs from the 2070 studies was 1.00 ± 0.06 for Cmax and 1.00 ± 0.04 for AUC.")],
}
for c in CARDS:
    if c["key"] in FONTES and FONTES[c["key"]]:
        c["fontes"] = [{"localizador": a, "trecho": b} for a, b in FONTES[c["key"]]]

finalizar(CARDS, HERE, BUSCA)

VERSO = {
 "ak1472747837737": "The liver extracts much of an oral nitrate before it reaches the blood, so the oral dose has to be larger.",
 "ak1472747814325": "Under the tongue the drug enters veins that bypass the portal circulation, so it reaches the blood without first pass in the liver.",
 "ak1610986379331": "Sublingual veins drain to the superior vena cava, so the drug reaches the heart before the liver.",
}
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "fc03-curva-amox.png": "lâmina 2: curva de concentração plasmática da amoxicilina 500 mg em voluntário sadio, pico perto de 1 h e queda até 12 h",
 "fc03-curva-amlo.png": "lâmina 4: curva da amlodipina 5 mg, pico perto de 4 h e queda lenta até 144 h",
 "fc03-asc.png": "lâmina 5: curva da amlodipina com a área sob a curva (ASC) pintada",
 "fc03-asc-cmax.png": "lâminas 82 e 83: curva oral com a ASC 0–12 h pintada e com Cmax e tmax marcados no pico",
 "fc03-rota-oral.png": "lâmina 10: diagrama da administração oral com luz intestinal, parede intestinal, veia porta, fígado, metabolismo e fezes",
 "fc03-alim-paracetamol.png": "lâminas 17 a 19: barras de Cmax, tmax e ASC do paracetamol em jejum, café continental e café inglês",
 "fc03-nano.png": "lâmina 31: gráfico de área de superfície por tamanho de partícula, nano × micronizada",
 "fc03-dissol-glib.png": "lâmina 69: glibenclamida, dissolução e biodisponibilidade em formulações diferentes",
 "fc03-perm-ranit.png": "lâmina 70: ranitidina, dissolução e biodisponibilidade em formulações diferentes",
 "fc03-ph-tabela.png": "lâmina 42: tabela de pH e área de absorção por fluido biológico",
 "fc03-salicilico.png": "lâmina 43: percentual de ácido salicílico por absorver no estômago (pH 3) e no intestino (pH 6) ao longo de 80 min",
 "fc03-ciclo.png": "lâmina 46: ciclo êntero-hepático com D e M entre veia porta, fígado, bile e intestino",
 "fc03-sertralina.png": "lâmina 87: tabela de análise estatística de bioequivalência da sertralina (média geométrica e IC 90% de ASC e Cmax)",
}
REVISAO = {}
ESCOPO = {"objetivo": "Entender o caminho do fármaco oral até o sangue e o que muda a biodisponibilidade (primeira passagem, alimento, dissolução, permeabilidade, ciclo êntero-hepático) e como se prova que referência, similar e genérico são intercambiáveis (bioequivalência).",
          "centrais": [
           ["curva oral, ASC e Cmax", "au-curva-oral", "au-asc-cmax"],
           ["biodisponibilidade absoluta e relativa", "ak1520710751756", "au-f-rel", "au-f-def"],
           ["rota oral e primeira passagem", "au-rota-oral", "au-f-total", "ak1472747837737"],
           ["alimento", "au-alim-paracetamol", "au-toranja", "ak1489531590482"],
           ["dissolução e formulação", "au-dissolucao", "au-permeabilidade"],
           ["pH e área de absorção", "au-salicilico"],
           ["referência, similar e genérico", "au-tipos-org"],
           ["equivalência farmacêutica e bioequivalência", "au-equiv-farm", "au-bioeq-def", "au-bioeq-desenho", "au-bioeq-ic90"]],
          "exemplos": ["au-toranja", "au-alim-relevancia", "au-nocebo"],
          "outras_aulas": ["UC19 Farmacocinética I (bôlus, clearance)", "UC19 Farmacocinética III (doses repetidas e interações)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
