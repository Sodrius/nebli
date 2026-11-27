"""Propostas para o lote de comentários de 27/10 à tarde; somente leitura do snapshot."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = Path(__file__).resolve().parent
SNAP = RUN / "snapshot"
notes = {n["noteId"]: n for n in json.loads((SNAP / "notes.json").read_text())}
media = '<br><img src="{}" style="width:100%;max-width:{}px;height:auto;display:block;margin:18px auto">'
fix = {}


def add(nid, family, why, source, **fields):
    fix[nid] = {"family": family, "why": why, "source": source, "fields": fields}


add(1791627549652, "experimento sem ganho", "O card isolava um domínio de um híbrido sem ensinar o princípio de modularidade; passa a cobrar a função de ativação.", "Aula BM46, experimento LexA–Gal4; Alberts cap. 7.",
    Text='A <b>LexA–Gal4 hybrid</b> binds DNA through LexA; Gal4 supplies the {{c1::activation domain}} that recruits transcription machinery.',
    Extra='DNA binding and activation are separable functions. The hybrid turns on a LexA-controlled reporter only when its Gal4 activation domain is present.')
add(1791630173920, "lacuna previsível", "‘Transcription and translation are coupled’ entregava translation; agora o card recupera a consequência do ribossomo no operon trp.", "Aula BM54, atenuação do operon trp.",
    Text='In <b>trp attenuation</b>, abundant tryptophan lets the leader ribosome advance, allowing the {{c1::terminator}} hairpin to form.',
    Extra='The ribosome covers the region needed for the antiterminator. RNA polymerase then stops before the structural genes.')
add(1791630174545, "jargão solto", "A frente agora define o RNA híbrido pelo que foi fundido e pelo papel experimental, sem ‘in the lab’ vago.", "Jinek et al., Science 2012; aula BM54.",
    Text='The engineered RNA that combines <b>crRNA</b> and <b>tracrRNA</b> to direct Cas9 is a {{c1::single-guide RNA (sgRNA)}}.',
    Extra='In natural type II CRISPR, the two RNAs are separate. A fused guide preserves their targeting and Cas9-binding functions.')
add(1792082183634, "verso longo", "Encurta o comentário para três passos com a função de reader e writer, sem comparação lateral com DNMT1.", "Aula BM52, propagação de marcas de histonas.",
    Extra='<b>Parental nucleosomes</b> remain near daughter DNA.<br><b>Reader</b> recognizes a retained mark.<br><b>Writer</b> deposits that mark on neighboring new histones.')
add(1792328914296, "organizador e figura", "Três pistas espaciais em linhas; a figura de corno lateral é direcionada à distinção T1–L2.", "Aula UC07 medula; figuras Kenhub existentes na coleção.",
    Text='<div data-nebli-organizacao="true"><b>Spinal cord levels in cross-section</b><br><b>Sympathetic lateral horn:</b> {{c1::T1–L2}}<br><b>Cervical enlargement:</b> {{c2::C5–T1}}<br><b>Lumbosacral enlargement:</b> {{c2::L2–S2}}</div>',
    Extra='The <b>lateral horn</b> identifies the thoracolumbar sympathetic region.<br>Enlargements have larger anterior horns for limb motor neurons.' + media.format('kh-cornu-laterale-medullae-spinalis.jpg', 780))
add(1792328913378, "figura similar", "O card próximo também usava o esquema pequeno; recebe a figura focada do corno lateral.", "Kenhub, corno lateral da medula.",
    Extra='O corno lateral contém neurônios simpáticos pré-ganglionares nos segmentos toracolombares.' + media.format('kh-cornu-laterale-medullae-spinalis.jpg', 780))
for nid in (1792624457762, 1792624457454):
    add(nid, "gráfico ausente", "O gráfico de concentração versus tempo mostra a queda exponencial real e as metades sucessivas; o gráfico semilogarítmico antigo não responderia a esta frente.", "Esquema vetorial baseado na cinética de primeira ordem; ASHP Concepts in Clinical Pharmacokinetics, cap. 2.",
        Extra='A constant <b>fraction</b> is removed per unit time, so concentration falls exponentially. On a semilog plot, the same data form a straight line.' + media.format('nebli-first-order-20261027.svg', 720))
add(1792624477502, "fragmentação CYP", "Substitui um exemplo isolado por organizador único de indutores e inibidores; outros cards de mera lista serão suspensos.", "NCBI Bookshelf NBK567736, tabela de CYP3A4/2C9; aula UC19 Farmacocinética I.",
    Text='<div data-nebli-organizacao="true"><b>CYP450 interactions — common examples</b><br><b>Inducers:</b> {{c1::rifampin, phenytoin, phenobarbital}}<br><b>Inhibitors:</b> {{c1::clarithromycin, erythromycin}}</div>',
    Extra='Induction can lower exposure to an active substrate; inhibition can raise it. The effect depends on the enzyme, drug and time course; these lists are examples, not every CYP isoform.')
add(1792657548581, "três irmãos triviais", "Uma equação funcional reúne os três processos e evita três lacunas em palavras entregues pela frase.", "Clinical Pharmacokinetics in Kidney Disease, PMC6032582.",
    Text='<b>Renal drug clearance:</b> urinary excretion reflects glomerular {{c1::filtration}} + tubular {{c1::secretion}} − tubular {{c1::reabsorption}}.',
    Extra='Filtration and secretion move drug toward urine; reabsorption returns it to blood. Only unbound drug is freely filtered.')
add(1792659592302, "imagem sem relação causal", "Troca histologia adulta por esquema da migração embrionária da crista neural até os gânglios mioentéricos.", "Building a brain in the gut, PMC3721665; aula BC10.",
    Extra='Neural crest cells migrate into the developing gut and become enteric neurons and glia. The myenteric plexus lies between the two muscle layers.' + media.format('nebli-neural-crest-enteric-20261027.svg', 760))
add(1792659604802, "verso sem escaneabilidade", "Ordena os três tipos de capilar em linhas curtas e explica por que o sinusoide permite maior troca.", "Aula BC10, Junqueira fígado e pâncreas.",
    Extra='<b>Increasing permeability:</b><br>1. Continuous: uninterrupted endothelium.<br>2. Fenestrated: endothelial pores.<br>3. Sinusoidal: large gaps and discontinuous basement membrane.<br>Hepatic sinusoids are sinusoidal/discontinuous capillaries; their fenestrations face the space of Disse.')
add(1792677733803, "classificação inventada", "Retira antibiótico e interferon de um suposto conjunto estrutural; mantém duas propriedades definidoras.", "Aula MB57; Murray Medical Microbiology, estrutura e replicação viral.",
    Text='<b>Viruses versus cells:</b> a virion packages a {{c1::DNA or RNA}} genome, and new virions form by {{c1::assembly}}, not cell division.',
    Extra='A viral particle contains one genome type. Host cells contain both DNA and RNA; bacteria divide rather than assemble progeny from separately made components.')
add(1792677737476, "acerto por contexto", "Troca pares com alternativa visível por duas distinções que podem ser confundidas: segmentos e fitas.", "Aula MB57, arquitetura dos genomas virais.",
    Text='A viral genome in <b>separate nucleic-acid molecules</b> is {{c1::segmented}}; one with <b>two complementary strands</b> is {{c2::double-stranded}}.',
    Extra='Segmentation and strand number are independent. Genome topology, circular versus linear, is a third property.')
add(1792695019665, "dois clozes que se entregam", "Foca na proteína que executa a fusão; gp120 fica visível como etapa de reconhecimento, sem irmão redundante.", "HIV-1 envelope glycoprotein, PMC7111665; aula MB58.",
    Text='After <b>HIV gp120</b> binds CD4 and CCR5/CXCR4, {{c1::gp41}} drives fusion of viral and cell membranes.',
    Extra='Receptor binding exposes gp41. Its fusion peptide enters the cell membrane; folding back pulls the two membranes together.')
add(1792695024423, "generalização redundante", "A regra genérica já é demonstrada pelos cards específicos de SV40 large T e HPV E1/E2; aposentar sem apagar história.", "Aula MB58; notas 1792695027415 e 1792695027916.",
    Extra='See the specific SV40 large T and HPV E1/E2 cards for how viral proteins initiate host-dependent DNA replication.')
add(1792695027165, "contraste precoce/tardio mal escrito", "Alinha fase, produto e função sem acrescentar detalhe molecular além da aula.", "Polyomavirus T Antigens, PMC110152; aula MB58.",
    Text='In <b>polyomaviruses</b>, early genes encode {{c1::T antigens}} for replication; late genes encode {{c1::capsid proteins VP1–VP3}}.',
    Extra='The early proteins prepare and drive viral DNA replication; the late proteins build the virion after genomes are made.')
add(1792695027415, "ação mal induzida", "Ação da helicase colocada como mecanismo e não como título genérico; figura da origem usada no verso.", "Polyomavirus T Antigens, PMC110152; aula MB58.",
    Text='At the <b>SV40 replication origin</b>, large T antigen {{c1::unwinds the DNA}} before host DNA polymerases copy it.',
    Extra='Large T binds the viral origin and acts as a helicase; cellular replication proteins synthesize the new DNA.' + media.format('mb58-t-antigen.png', 630))
add(1792695027916, "duas siglas sem papel claro", "E2 é a proteína que recruta; E1 é a helicase. Uma lacuna para a relação evita dois irmãos abstratos.", "Cellular factors required for papillomavirus DNA replication, PMC189730; aula MB58.",
    Text='At the <b>HPV replication origin</b>, viral E2 recruits {{c1::E1}}, the helicase that opens DNA for host polymerases.',
    Extra='E2 helps position E1 at the origin; E1 unwinds DNA. The host supplies the DNA synthesis machinery.')
add(1792695036313, "organizador retroviral denso", "Reduz a frente à sequência causal de três passos, com figura focada e sem quarto item lateral.", "Aula MB58; mecanismo retroviral em PMC3588166.",
    Text='<div data-nebli-organizacao="true"><b>Retroviral replication</b><br>Viral RNA → DNA: host {{c1::tRNA}} primes reverse transcription.<br>Integrated provirus → viral RNA: host {{c1::RNA polymerase II}} transcribes it.</div>',
    Extra='Reverse transcriptase makes DNA before integrase inserts it into the host genome. Host Pol II then transcribes the provirus.' + media.format('nebli-retrovirus-cycle-20261027.svg', 900))
add(1792695054492, "mesma palavra duas vezes", "Mantém a ideia positiva do acúmulo intracelular, mas remove duas respostas idênticas e a inferência forte de sítio de montagem.", "Aula MB58, corpos de inclusão virais.",
    Text='<b>Viral inclusion bodies</b> are intracellular aggregates of {{c1::viral material}} visible by microscopy.',
    Extra='They may contain proteins or nucleic acids. Their nuclear or cytoplasmic position can help narrow the diagnosis, but does not always prove the assembly site.')
add(1792695057693, "lista de etapas sem relação", "Substitui lista genérica por dois pares etapa–alvo que permitem localizar a ação do antiviral no ciclo.", "Aula MB58, alvos da terapia antiviral.",
    Text='<b>Antiviral targets in the life cycle:</b> polymerase inhibitors block genome {{c1::replication}}; protease inhibitors block virion {{c1::maturation}}.',
    Extra='Entry inhibitors act before genome delivery. A polymerase prevents new genomes; a viral protease processes proteins needed for infectious progeny.')
for nid in (1792696993158, 1792588686971):
    add(nid, "figura sem foco", "Troca esquema autonômico carregado por visão anatômica das três partes do tronco encefálico.", "Kenhub, imagem kh-cap-3490 já presente na coleção.",
        Extra='O tronco encefálico reúne bulbo, ponte e mesencéfalo. A transição inferior é com a medula espinal; superiormente continua no diencéfalo.' + media.format('kh-cap-3490.jpg', 950))
add(1792588686968, "figura sem foco", "Troca esquema autonômico por visão sagital que mostra cérebro, cerebelo e tronco encefálico no mesmo quadro.", "Kenhub, imagem kh-mesencephalon-2 já presente na coleção.",
    Extra='Cérebro, cerebelo e tronco encefálico formam as três divisões principais do encéfalo.' + media.format('kh-mesencephalon-2.jpg', 950))
add(1792713407879, "imagem sem mostrar a origem", "Substitui figura que rotula a artéria cística mas não a origem por esquema simples artéria hepática direita → cística.", "Aula AN11, triângulo cisto-hepático; esquema anatômico vetorial.",
    Extra='A origem mais frequente é a artéria hepática direita; variações são comuns e exigem identificação antes da ligadura.' + media.format('nebli-cystic-artery-20261027.svg', 700))
add(1792713410554, "anatomia lateral desnecessária", "Troca duas rotas venosas profundas fáceis de confundir por manifestação clínica da anastomose paraumbilical.", "Aula AN11, anastomoses portossistêmicas; Moore.",
    Text='Na <b>hipertensão portal</b>, veias paraumbilicais dilatadas comunicam-se com veias superficiais da parede abdominal e produzem {{c1::cabeça de medusa}}.',
    Extra='O desvio liga a circulação portal à sistêmica ao redor do umbigo. A direção e o trajeto variam; o achado visível é a rede de veias dilatadas.')
add(1792753617695, "explicação telegráfica", "Define suscetível, permissiva e acessível na ordem, sem sugerir que hemácias replicam vírus.", "Aula MB59, suscetibilidade, permissividade e acesso.",
    Extra='<b>Accessible:</b> the virus reaches the cell.<br><b>Susceptible:</b> the cell has an entry route.<br><b>Permissive:</b> it can complete replication and produce progeny.<br>An erythrocyte may bind a virus yet cannot support a complete viral replication cycle.')
add(1792753617940, "exemplo absoluto", "Retira ‘harmless’ e explicita que a picada ultrapassa a barreira; o alvo é acesso, distinto de receptor/permissividade.", "Aula MB59, acesso à célula-alvo; febre amarela por inoculação vetorial.",
    Text='A mosquito bite bypasses the <b>intact skin barrier</b>, giving yellow fever virus {{c1::access}} to target cells.',
    Extra='Access asks whether a virus can reach a target. Susceptibility asks whether it can enter that cell; permissiveness asks whether it can finish replication there.')
add(1792786396836, "resumo CRISPR redundante", "Suspende organizador vago; espaçador, guia e Cas9 já têm cards específicos no mesmo conjunto.", "Aula BM54; notas 1791730478484, 1791630174420, 1792786397230.",
    Extra='CRISPR defense is covered by separate cards on spacer acquisition, guide RNA and target cleavage. In type II systems, crRNA plus tracrRNA guide Cas9.')
add(1792786400608, "dois clozes óbvios", "Cobra o que permanece no RISC após clivagem; consequência de reuso fica explícita, sem irmão de resposta longa.", "Aula BM54, via siRNA e Argonaute.",
    Text='After <b>Argonaute</b> cleaves a target mRNA, RISC retains the {{c1::siRNA guide}} and can cleave another matching transcript.',
    Extra='Cleaved mRNA fragments leave the complex. The guide remains bound, so one RISC can act repeatedly.')
add(1792786405574, "segundo cloze evidente", "Foca no recrutamento de Polycomb por Xist; silenciamento vira consequência visível.", "Aula BM54, Xist e cromatina do X inativo.",
    Text='<b>Xist</b> stays on the X chromosome that produces it and recruits {{c1::Polycomb}} complexes, contributing to silencing of that chromosome.',
    Extra='Xist acts in cis as a long noncoding RNA scaffold. It coats its chromosome and helps establish repressive chromatin; it does not use siRNA-like base pairing to a target mRNA.')

# Comentários sobre o complemento; estado descrito sem fingir que o Anki já reiniciou.
for nid in (1790974690103, 1791630905957, 1791983680358):
    add(nid, "atalho e bandeira", "Código do complemento atualizado; mudanças de atalho exigem reinício do Anki para carregar.", "anki-addon/nebli_atalhos/__init__.py",
        NEBLI_Resposta='Atalhos e legenda das bandeiras atualizados no complemento local em 27/10/2026; entram em vigor após reiniciar o Anki. As bandeiras já existentes serão preservadas.')

# Próximos por defeito: listas de indutores/inibidores já cobertas pelo organizador;
# duas regras genéricas duplicam cards mecanísticos específicos.
retire = {1792695024423, 1792786396836}
retire.update({1792624472874, 1792624473375, 1792624473627, 1792624474025, 1792624474375})

new_ids = [json.loads(line)["nid"] for line in (ROOT / 'flashcards/projeto/comentarios-cards.jsonl').read_text().splitlines()
           if json.loads(line)['visto_em'] > '2026-10-27T17:']
new_ids = sorted(set(new_ids))
for nid in new_ids:
    if nid not in fix and nid != 1791826286795:
        raise SystemExit(f'Comentário novo sem análise: {nid}')

rows = []
for nid, proposal in fix.items():
    note = notes[nid]
    before = {k: v['value'] for k, v in note['fields'].items()}
    after = dict(proposal['fields'])
    if nid not in (1790974690103, 1791630905957, 1791983680358):
        if nid in new_ids:
            after['NEBLI_Comentario'] = before['NEBLI_Comentario'] + '<br><br>CORRIGIDO, 27, 10, 26.'
    rows.append({"nid": nid, "before": before, "after": after,
                 "family": proposal['family'], "why": proposal['why'], "source": proposal['source'],
                 "sha256": hashlib.sha256(json.dumps(before, sort_keys=True, ensure_ascii=False).encode()).hexdigest()})

(RUN / 'propostas.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2))
(RUN / 'retirar.json').write_text(json.dumps(sorted(retire), indent=2))
print(json.dumps({"novos": len(new_ids), "propostas": len(rows), "aposentar": len(retire),
                  "positivos_sem_edicao": [1791826286795]}, ensure_ascii=False))
