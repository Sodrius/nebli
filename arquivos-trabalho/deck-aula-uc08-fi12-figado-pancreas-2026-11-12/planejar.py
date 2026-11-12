"""E3 da UC08 FI12 Função hepatobiliar (secreção pancreática e biliar): uma tabela de itens gera inventario.py,
mapa-de-profundidade.json, motivacoes.json, escopo.json e matriz-fontes.json (a LISTA DO QUE O DECK TEM QUE COBRIR, v19).
Chaves k-* são conceitos; a E4 decide AnKing (ak/sh) ou autoral."""
import json
import pathlib

H = pathlib.Path(__file__).parent
# (id, tipo, o que Davi tem de saber, fonte, termos, chave)
PASSOS = [
 ("Resposta do duodeno ao quimo: secretina e CCK", "2", [
  ("p1-1", "explicar", "O quimo ácido no duodeno estimula as células S a liberar secretina no sangue.", "lâmina 2; Aires p.930; Armando", ["secretin"], "k-secretina-celula-s"),
  ("p1-2", "explicar", "Gordura e proteína digeridas no duodeno estimulam as células I a liberar CCK no sangue.", "lâmina 2; Aires p.932; Armando", ["CCK"], "k-cck-celula-i"),
  ("p1-3", "distinguir", "Secretina age no ducto pancreático (bicarbonato); CCK age no ácino (enzimas) e na vesícula (contração).", "lâminas 2–3, 6; Aires p.933", ["secretin"], "k-secretina-x-cck"),
  ("p1-4", "explicar", "Suco pancreático e bile alcalinizam o quimo e permitem a digestão dos macronutrientes no duodeno.", "lâmina 2; Aires p.930", ["bicarbonate"], "k-alcalinizar-quimo"),
 ]),
 ("Célula acinar: enzimas", "3", [
  ("p2-1", "explicar", "CCK e acetilcolina estimulam a célula acinar por receptores Gq que elevam o Ca2+ intracelular.", "lâmina 3; Aires p.927", ["acinar"], "k-acinar-ca"),
  ("p2-2", "organizar", "Enzimas pancreáticas por substrato: α-amilase (amido), lipase e colesterol-éster-hidrolase (gordura), proteases (proteína).", "lâmina 3; Aires p.931", ["amylase"], "k-enzimas-substrato"),
  ("p2-3", "distinguir", "Amilase e lipase saem ativas; as proteases, fosfolipase A2 e colipase saem como pró-enzimas.", "lâmina 3; Aires p.931", ["inactive"], "k-zimogenios"),
  ("p2-4", "explicar", "Colipase é cofator que ancora a lipase na gotícula de gordura recoberta por sais biliares.", "lâmina 3; Aires p.931", ["colipase"], "k-colipase"),
  ("p2-5", "decorar", "Tripsina, quimotripsina e elastase são endopeptidases; carboxipeptidase é exopeptidase.", "lâmina 3; Aires p.931", ["endopeptidase"], "k-endo-exo"),
 ]),
 ("Célula ductal: bicarbonato", "3", [
  ("p3-1", "explicar", "A secretina eleva cAMP na célula ductal e abre o CFTR, liberando Cl− para o lúmen.", "lâmina 3; Aires p.929", ["CFTR"], "k-secretina-camp-cftr"),
  ("p3-2", "explicar", "O Cl− que sai pelo CFTR volta trocado por HCO3− no trocador Cl−/HCO3− da membrana apical.", "lâmina 3; Aires p.928–929", ["chloride"], "k-troca-cl-hco3"),
  ("p3-3", "explicar", "A anidrase carbônica forma o HCO3− a partir de CO2 e H2O; o H+ sai pela membrana basolateral para o sangue.", "lâmina 3; Aires p.928", ["carbonic anhydrase"], "k-anidrase-ductal"),
  ("p3-7", "explicar", "O H+ sai do ducto pelo trocador Na+/H+, movido pelo Na+ baixo que a Na+/K+-ATPase mantém; o Na+/K+/2Cl− traz o Cl− do CFTR.", "lâmina 3; apostila Aula 7 p.28; Aires p.928", ["Na+/H+"], "k-na-h-ductal"),
  ("p3-4", "explicar", "O lúmen fica negativo e Na+ e água seguem o bicarbonato pela via paracelular.", "lâmina 3; Aires p.929", ["paracellular"], "k-na-agua-paracelular"),
  ("p3-5", "e-se", "Na fibrose cística o CFTR defeituoso reduz bicarbonato e água: suco espesso obstrui os ductos.", "Aires p.934", ["cystic fibrosis"], "k-fc-pancreas"),
  ("p3-6", "decorar", "O suco pancreático é isotônico e alcalino, cerca de 1,5 L/dia, e o HCO3− sobe com o fluxo enquanto o Cl− cai.", "lâmina 3; Aires p.930", ["isotonic"], "k-suco-isotonico"),
 ]),
 ("Fases da secreção pancreática", "3", [
  ("p4-1", "organizar", "Fases cefálica, gástrica e intestinal respondem por 10%, 10% e 80% da secreção pancreática.", "lâmina 3", ["intestinal"], "k-fases-pancreas"),
  ("p4-2", "distinguir", "A fase cefálica é vagal (acetilcolina) e predominantemente enzimática; a intestinal é hormonal (secretina e CCK).", "Aires p.932–933", ["vagal"], "k-fase-cefalica"),
  ("p4-3", "explicar", "Secretina e CCK se potencializam: juntas produzem mais bicarbonato que a soma das duas separadas.", "Aires p.933", ["potentiat"], "k-potencializacao"),
 ]),
 ("Por que o pâncreas não se autodigere", "4", [
  ("p5-1", "explicar", "As proteases ficam inativas como zimogênios em grânulos de membrana impermeável.", "lâmina 4 (exercício); Aires p.935", ["zymogen"], "k-graos-zimogenio"),
  ("p5-2", "explicar", "O inibidor de tripsina, armazenado nos grânulos, bloqueia a tripsina ativada precocemente.", "lâminas 3–4; Aires p.932, 935", ["trypsin"], "k-inibidor-tripsina"),
  ("p5-3", "explicar", "A enteropeptidase da borda em escova duodenal ativa o tripsinogênio em tripsina.", "lâmina 4; Aires p.931", ["enteropeptidase"], "k-enteropeptidase"),
  ("p5-4", "explicar", "A tripsina ativa as demais pró-enzimas, numa cascata que só começa no duodeno.", "lâmina 4; Aires p.931", ["trypsin"], "k-tripsina-ativa-outras"),
  ("p5-5", "e-se", "Tripsina ativada dentro do pâncreas (álcool, cálculo no ducto) causa pancreatite aguda.", "lâmina 4; Aires p.934", ["pancreatitis"], "k-pancreatite"),
  ("p5-6", "explicar", "Uma H+-ATPase acidifica os vacúolos de condensação, e o pH baixo mantém as proteases inativas.", "lâmina 3; exercício da lâmina 4; Aires p.936", ["low pH"], "k-h-atpase"),
 ]),
 ("Bile: composição e síntese dos ácidos biliares", "6", [
  ("p6-1", "decorar", "A bile é principalmente ácidos biliares (67%), depois fosfolipídio (22%) e colesterol (4%), cerca de 900 mL/dia.", "lâmina 6; Aires p.937", ["bile acids"], "k-composicao-bile"),
  ("p6-2", "explicar", "Os ácidos biliares são feitos do colesterol pela CYP7A1 (7α-hidroxilase), o passo limitante.", "lâmina 6; Ninja Nerd; Aires p.940", ["7α-hydroxylase"], "k-cyp7a1"),
  ("p6-3", "decorar", "Os ácidos biliares primários são o cólico e o quenodesoxicólico.", "lâmina 6; Aires p.940", ["cholic"], "k-primarios"),
  ("p6-4", "explicar", "Conjugados com taurina ou glicina, os ácidos biliares ficam ionizados e solúveis (sais biliares).", "lâmina 6; Aires p.940–941", ["glycine"], "k-conjugacao"),
  ("p6-5", "explicar", "Os sais biliares formam micelas que emulsificam a gordura e a levam à borda em escova.", "Aires p.935, 941", ["micelle"], "k-micelas"),
  ("p6-6", "e-se", "Bactérias do intestino desidroxilam os primários em secundários (desoxicólico, litocólico).", "lâmina 6; Ninja Nerd; Aires p.940", ["deoxycholic"], "k-secundarios"),
 ]),
 ("Bile: transporte, vesícula e regulação", "6", [
  ("p7-1", "explicar", "A BSEP bombeia ativamente (ATP) os sais biliares do hepatócito para o canalículo.", "lâmina 6; Aires p.939", ["BSEP"], "k-bsep"),
  ("p7-2", "explicar", "A vesícula guarda a bile entre as refeições e a concentra absorvendo água e íons: de isotônica a hipertônica.", "lâmina 6; Aires p.943", ["gallbladder"], "k-vesicula-concentra"),
  ("p7-3", "distinguir", "A CCK contrai a vesícula e relaxa o esfíncter de Oddi (colagogo); a secretina aumenta o volume aquoso da bile (colerético).", "lâmina 6; Aires p.939, 942", ["cholagogue"], "k-colagogo-colerético"),
  ("p7-4", "explicar", "Os próprios sais biliares que voltam ao fígado estimulam a secreção de bile (efeito colerético dos sais).", "Aires p.940, 943", ["choleretic"], "k-sais-coleretico"),
  ("p7-5", "decorar", "O fígado secreta cerca de 900 mL de bile por dia; metade vai à vesícula, que guarda só uns 50 mL.", "lâmina 6; Aires p.939", ["900 mL"], "k-volumes-bile"),
 ]),
 ("Circulação êntero-hepática e FXR/FGF19", "6", [
  ("p8-1", "explicar", "Cerca de 95% dos sais biliares são reabsorvidos no íleo terminal pelo ASBT (cotransporte com Na+).", "lâmina 6; Aires p.941", ["ileum"], "k-asbt-ileo"),
  ("p8-2", "explicar", "Do enterócito do íleo os sais saem para o sangue portal pelo OST-α/β.", "lâmina 6", ["OST"], "k-ost"),
  ("p8-3", "explicar", "O hepatócito recapta os sais do sangue portal pelo NTCP (com Na+) e pelo OATP.", "lâmina 6; Aires p.938", ["NTCP"], "k-ntcp"),
  ("p8-4", "organizar", "Circulação êntero-hepática: fígado → BSEP → bile → duodeno → íleo (ASBT) → porta → hepatócito (NTCP).", "lâmina 6; Aires p.941–942", ["enterohepatic"], "k-entero-hepatica"),
  ("p8-7", "distinguir", "Secundários, lipossolúveis, são absorvidos por difusão simples; primários conjugados precisam do ASBT.", "apostila Aula 7 p.29", ["diffusion"], "k-secundarios-difusao"),
  ("p8-5", "e-se", "No íleo o ácido biliar ativa o FXR, que induz FGF19; o FGF19 chega ao fígado e reprime a CYP7A1.", "lâmina 6", ["FGF19"], "k-fxr-fgf19"),
  ("p8-6", "decorar", "O pool de sais biliares recircula de 4 a 12 vezes por dia; só 0,2–0,6 g/dia se perde nas fezes e é reposto.", "Aires p.941", ["recirculat"], "k-pool-ciclos"),
 ]),
 ("Sequestrante de sais biliares e colesterol", "7", [
  ("p9-1", "explicar", "Bloquear a reabsorção de sais biliares tira o freio do FGF19 e aumenta a síntese hepática pela CYP7A1.", "lâmina 7 (exercício)", ["FGF19"], "k-sequestrante-sintese"),
  ("p9-2", "e-se", "Para repor os sais perdidos o fígado consome colesterol, capta mais LDL e a colesterolemia cai.", "lâmina 7 (exercício)", ["LDL"], "k-sequestrante-colesterol"),
  ("p9-4", "explicar", "Resinas ligam os ácidos biliares no lúmen e impedem que voltem ao fígado.", "lâmina 7 (exercício)", ["resins"], "k-resinas-ligam"),
  ("p9-5", "explicar", "O hepatócito sem colesterol aumenta receptores de LDL e a HMG-CoA redutase.", "lâmina 7 (exercício)", ["LDL receptor"], "k-resinas-ldlr"),
  ("p9-3", "e-se", "Íleo terminal ressecado ou doente perde sais biliares: má absorção de gordura (esteatorreia) e diarreia.", "Aires p.943", ["steatorrhea"], "k-ileo-perda"),
 ]),
]
itens = [it for _, _, its in PASSOS for it in its]
base = "da secreção pancreática e biliar, base da P2 da UC08 e de pancreatite, fibrose cística, icterícia e litíase adiante"
comp = json.load(open(H / "compreensao-aula.json"))
mapa = {"objetivos_da_aula": comp["o_que_a_aula_ensina"],
        "cronograma": {"aulas_vizinhas": ["Fisiologia: Secreção gástrica; Digestão e absorção dos nutrientes", "Anatomia 11 Fígado, pâncreas e vias biliares", "Biologia Celular 10 Embriologia do digestório, fígado e pâncreas"],
                       "conferido": "cronograma UC08 2026 (TB 09/11, Função hepato-biliar/metabolismo/secreções); P2 em 30/11"},
        "passos": [{"passo": t, "laminas": l, "itens": [{"id": i, "tipo": tp, "o_que": o, "fonte": f, "termos": te, "cards": [k]} for i, tp, o, f, te, k in its]} for t, l, its in PASSOS],
        "fora": [{"o_que": "Metabolismo hepático (glicogênio, gliconeogênese, ureia, proteínas plasmáticas)", "porque": "outra aula", "motivo": "o título do PDF cita metabolismo, mas as 7 lâminas desta aula tratam só da secreção pancreática e biliar"},
                 {"o_que": "Bilirrubina e icterícias em detalhe", "porque": "fora das lâminas", "motivo": "a lâmina 6 cita só 0,3% de pigmento na composição; metabolismo da bilirrubina não é ensinado nesta aula"},
                 {"o_que": "Ilhotas e hormônios endócrinos do pâncreas", "porque": "outra aula", "motivo": "a aula é da porção exócrina (lâmina 2)"}],
        "extras_fora_da_aula": [], "revisao": ""}
json.dump(mapa, open(H / "mapa-de-profundidade.json", "w"), ensure_ascii=False, indent=1)
mot = {"_como": "F-20261023-CLAUDE-04: cada conceito que Davi precisa reconstruir; congelado na E3",
       "motivacoes": [{"id": f"m{n}", "item_mapa": i, "reconstruir": o, "por_que_dura": f"Passo '{t}' {base}; {f}.", "depois_de": "", "atendida_por": [k]}
                      for n, (t, (i, tp, o, f, te, k)) in enumerate(((t, it) for t, _, its in PASSOS for it in its), 1)]}
json.dump(mot, open(H / "motivacoes.json", "w"), ensure_ascii=False, indent=1)
TIT = {2: "Resposta do duodeno à entrada de quimo", 3: "Secreção pancreática: célula acinar, célula ductal, fases", 4: "Exercício: autodigestão do pâncreas",
       6: "Secreção biliar: composição, síntese, transporte, vesícula, circulação êntero-hepática", 7: "Exercício: sequestrante de sais biliares e colesterolemia"}
POR = {2: [], 3: [], 4: [], 6: [], 7: []}
for t, l, its in PASSOS:
    POR[int(l)].extend(its)
slides = [(1, "capa", "Capa: Secreção pancreática", [])]
for s in (2, 3, 4):
    slides.append((s, "conteudo", TIT[s], [(f"s{s}-{n}", it[2][:90], it[5]) for n, it in enumerate(POR[s])]))
slides.append((5, "capa", "Capa: Secreção biliar", []))
for s in (6, 7):
    slides.append((s, "conteudo", TIT[s], [(f"s{s}-{n}", it[2][:90], it[5]) for n, it in enumerate(POR[s])]))
inv = ['"""Inventário da UC08 FI12 Função hepatobiliar (secreção pancreática e biliar), gerado por planejar.py (E3)."""', 'PREFIXO = "fi12"',
       'AULA = "Função hepatobiliar e secreção pancreática (UC08 P2)"', 'EXC = "EXC: "', "SLIDES = ["]
inv += [f" {x!r}," for x in slides] + ["]", "JUSTIFICATIVAS = {}",
        f"CAPITULO = [('Aires cap. 61 pp. 924–943', {[(i[0], i[2][:80], i[5]) for i in itens if 'Aires' in i[3]]!r})]",
        f"EXERCICIOS = [('Exercícios das lâminas 4 e 7', {[(i[0], i[2][:80], i[5]) for i in itens if 'exercício' in i[3]]!r})]"]
(H / "inventario.py").write_text("\n".join(inv) + "\n")
json.dump({"ciclo": "básico", "justificativa": "Aula de fisiologia: como o duodeno coordena a secreção pancreática (enzimas e bicarbonato) e a biliar (sais biliares e circulação êntero-hepática). Clínica só onde a aula pergunta (pancreatite, sequestrante) ou o mecanismo explica (fibrose cística).",
           "clinica_lateral": [], "clinica_e_tema": False, "motivo_tema": "", "ordem_da_fala": [[1, 7]], "historia": comp["o_que_a_aula_ensina"],
           "cards_de_conexao": [], "uso_das_fontes": {}, "provas": []}, open(H / "escopo.json", "w"), ensure_ascii=False, indent=1)
L = [{"fonte": "lamina", "ref": s, "item": f"Lâmina {s}: {TIT[s]} — " + "; ".join(it[2] for it in POR[s][:2]), "cards": sorted({it[5] for it in POR[s]})} for s in (2, 3, 4, 6, 7)]
L += [{"fonte": "exercicio", "ref": "lâmina 4", "item": "Explicar por que o pâncreas não se autodigere: zimogênios em grânulos, inibidor de tripsina, ativação só no duodeno pela enteropeptidase",
       "cards": ["k-graos-zimogenio", "k-inibidor-tripsina", "k-enteropeptidase", "k-tripsina-ativa-outras", "k-pancreatite"]},
      {"fonte": "exercicio", "ref": "lâmina 7", "item": "Prever o efeito do bloqueio da reabsorção de sais biliares: síntese hepática sobe (sem FGF19) e colesterolemia cai",
       "cards": ["k-sequestrante-sintese", "k-sequestrante-colesterol", "k-fxr-fgf19", "k-cyp7a1"]}]
for i in itens:
    if "Aires" in i[3]:
        L.append({"fonte": "livro", "ref": "Aires " + i[3].split("Aires ")[1].split(";")[0], "item": i[2], "cards": [i[5]]})
L += [{"fonte": "prova", "ref": "Exercício lâmina 4 q1", "item": "Por que o pâncreas não se autodigere: zimogênios em grânulos, inibidor de tripsina, ativação só no duodeno", "cards": ["k-graos-zimogenio", "k-inibidor-tripsina", "k-enteropeptidase"]},
      {"fonte": "prova", "ref": "Exercício lâmina 7 q2", "item": "Sequestrante de sais biliares: síntese hepática sobe sem FGF19 e a colesterolemia cai pela captação de LDL", "cards": ["k-sequestrante-sintese", "k-sequestrante-colesterol", "k-fxr-fgf19"]}]
L += [{"fonte": "apostila", "ref": f"Apostila UC08 Aula 7 {r}", "item": it, **({"cards": c} if c else {"motivo": m})} for r, it, c, m in [
 ("p.28", "Secretina das células S pela acidez; CCK das células I por lipídios, proteínas e carboidratos", ["k-secretina-celula-s", "k-cck-celula-i"], ""),
 ("p.28", "Grânulos de zimogênio em pH ácido, enzimas inativas e inibidor de tripsina: três defesas contra a autodigestão", ["k-graos-zimogenio", "k-inibidor-tripsina", "k-h-atpase"], ""),
 ("p.28", "Enzimas por substrato, ativas e inativas", ["k-enzimas-substrato", "k-zimogenios"], ""),
 ("p.28", "Secretina age no ducto extralobular; anidrase carbônica, troca HCO3−/Cl−, canal de Cl−, trocador H+/Na+ e Na+/K+/2Cl−", ["k-secretina-camp-cftr", "k-anidrase-ductal", "k-na-h-ductal"], ""),
 ("p.28", "Simpático inibe a secreção exócrina; vago também estimula o bicarbonato", None, "detalhe autonômico secundário; a aula ensina a regulação hormonal e a fase cefálica vagal, que estão em k-fases-pancreas"),
 ("p.29", "Lúmen negativo atrai Na+ pela via paracelular e a água segue; suco isotônico e alcalino, 1,5 L/dia", ["k-na-agua-paracelular", "k-suco-isotonico"], ""),
 ("p.29", "Fases cefálica e gástrica 20–30%, intestinal 70–80%", ["k-fases-pancreas"], ""),
 ("p.29", "Ácidos biliares 67% da bile, feitos do colesterol; primários cólico e quenodesoxicólico", ["k-composicao-bile", "k-primarios"], ""),
 ("p.29", "Via clássica 75% e alternativa 25%; CYP7A1 inibida pelo ácido biliar", ["k-cyp7a1"], ""),
 ("p.29", "Conjugação com taurina e glicina reduz toxicidade e aumenta solubilidade", ["k-conjugacao"], ""),
 ("p.29", "95% reabsorvidos no íleo; secundários por difusão simples, primários pelo ASBT e OST-α/β", ["k-asbt-ileo", "k-secundarios-difusao", "k-ost"], ""),
 ("p.29", "Diminuir a reabsorção aumenta o uso do colesterol e baixa a colesterolemia (colestiramina)", ["k-sequestrante-sintese", "k-sequestrante-colesterol"], ""),
 ("p.30", "NTCP com Na+, OATP com Cl−; BSEP exporta do hepatócito", ["k-ntcp", "k-bsep"], ""),
 ("p.30", "FXR no ileócito induz FGF19, que reduz a CYP7A1", ["k-fxr-fgf19"], ""),
 ("p.30", "Bile 1 L/dia, 500 mL ao intestino, vesícula 15–50 mL concentra; isotônica → hipertônica", ["k-volumes-bile", "k-vesicula-concentra"], ""),
 ("p.30", "CCK colagogo e abre o esfíncter de Oddi; colerético é aumentar a produção", ["k-colagogo-colerético"], "")]]
L += [{"fonte": "video", "ref": "Ninja Nerd Bile Synthesis", "item": "CYP7A1 é o passo limitante, inibido pelos ácidos biliares; conjugação e 7α-desidroxilação bacteriana", "cards": ["k-cyp7a1", "k-secundarios"]},
      {"fonte": "video", "ref": "Armando Pancreas", "item": "Células S liberam secretina com o ácido e células I liberam CCK com gordura e proteína", "cards": ["k-secretina-celula-s", "k-cck-celula-i"]}]
json.dump({"_como": "F-20261112-CLAUDE-03 (v19): lista do que o deck tem que cobrir (E3); chaves k-* trocadas pelas reais na E5", "linhas": L},
          open(H / "matriz-fontes.json", "w"), ensure_ascii=False, indent=1)
print(len(itens), "itens;", len({i[5] for i in itens}), "chaves;", len(L), "linhas na lista")
