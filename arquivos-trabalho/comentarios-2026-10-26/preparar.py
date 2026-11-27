"""Reconciliação editorial offline; não escreve na coleção."""
import json,re,hashlib,copy
from pathlib import Path
R=Path(__file__).resolve().parent
OLD=R.parent/'qualidade-2026-10-25'
notes={n['noteId']:n for n in json.loads((R/'snapshot/notes.json').read_text())}
changes={c['nid']:c for c in json.loads((OLD/'correcoes-fechamento.json').read_text())}
def fields(nid):return {k:v['value'] for k,v in notes[nid]['fields'].items()}
for nid,c in changes.items():
    live=fields(nid)
    conflicts=[k for k in c['after'] if k!='NEBLI_Comentario' and live[k]!=c['before'][k]]
    assert not conflicts,(nid,conflicts)
    c['before']=live;c['after'].pop('NEBLI_Comentario',None)
def item(nid):
    return changes.setdefault(nid,{'nid':nid,'before':fields(nid),'after':{},'motivos':[],'fontes':[],'comentario_resolvido':False})
def fix(nid,text=None,extra=None,why='',source='',resolved=True):
    c=item(nid)
    if text is not None:c['after']['Text']=text
    if extra is not None:c['after']['Extra']=extra
    if why:c['motivos'].append(why)
    if source:c['fontes'].append(source)
    c['comentario_resolvido']=resolved or c['comentario_resolvido']
def images(nid):return ''.join(re.findall(r'<img\b[^>]*>',item(nid)['after'].get('Extra',fields(nid).get('Extra',''))))
alberts='Alberts, Biologia Molecular da Célula, cap. 7; textos locais BM52/BM54'
fix(1791630174420,'In <b>type II CRISPR</b>, {{c1::tracrRNA}} pairs with crRNA to form the <b>Cas9 guide complex</b>.','The crRNA contains the sequence complementary to the invading DNA. The trans-activating CRISPR RNA (tracrRNA) pairs with the repeat-derived part of crRNA and helps form the RNA scaffold recognized by Cas9. In genome editing, these two RNAs can be fused into a single-guide RNA. This two-RNA mechanism describes Cas9 systems, not every CRISPR family.',why='Delimita sistema tipo II e explica a contribuição do RNA, evitando coleção de siglas sem relação.',source='https://doi.org/10.1126/science.1225829')
fix(1791630905518,extra='Histoplasma grows in soil enriched with bird or bat droppings. Disturbing contaminated material in caves or roosts releases airborne microconidia, which reach the lungs when inhaled. Bats can harbor the fungus and shed it in guano; the usual human exposure is environmental inhalation, not a bat bite. Cryptococcus can also enter by inhalation, so this route is not exclusive to dimorphic fungi.',why='Atende associação com morcegos e corrige falsa exclusão de Cryptococcus do contágio respiratório.',source='https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/index.html')
fix(1791631347092,extra='After DNA replication, a CpG site can be methylated on the parental strand but not yet on the new strand. DNMT1 preferentially restores methylation at these hemimethylated sites, with targeting factors such as UHRF1. Histone reader–writer systems act on a different substrate: they recognize a histone modification and help place that mark on nearby new histones. Both help maintain epigenetic patterns, but one modifies DNA bases and the other modifies histone proteins.',why='Preserva o cloze editado por Davi; distingue substrato e mecanismo de DNMT1 e reader–writer.',source=alberts)
fix(1792082183634,'<div data-nebli-organizacao="true"><b>Histone-mark propagation</b> after replication:<br>Recognizes a parental histone mark: {{c1::reader}}<br>Adds the mark to nearby new histones: {{c1::writer}}</div>','Parental histones are distributed between daughter DNA molecules and mixed with newly synthesized histones. A reader can bind a retained mark and recruit or stimulate a writer, helping rebuild the local chromatin state. This is not base-by-base copying of DNA methylation by DNMT1; histone propagation also depends on recruitment and chromatin context.'+images(1792082183634),why='Recupera funções complementares juntas e distingue herança das histonas de cópia de CpG.',source=alberts)
fix(1791716418424,extra='After engulfment, the phagosome normally acidifies and acquires lysosomal enzymes that help kill its contents. M. tuberculosis interferes with this maturation, limiting delivery of the acidic, degradative environment. Persistent intracellular bacilli sustain antigen presentation and T-cell signals, helping maintain the granuloma. IFN-γ enhances macrophage antimicrobial activity, but activation does not guarantee sterilization.',why='Aprofunda o passo bloqueado, a vantagem para o bacilo e o vínculo com persistência do granuloma.',source='Robbins, cap. 3, inflamação granulomatosa; Abbas, imunidade celular')
fix(1792624459224,'After an <b>IV bolus of a highly lipid-soluble drug</b>, the <b>brain</b> receives drug rapidly because of its high {{c1::perfusion}}.','Blood flow delivers drug rapidly to vessel-rich organs. Muscle equilibrates more slowly but has a large capacity, while adipose tissue is poorly perfused and may accumulate lipid-soluble drugs over time. Redistribution can therefore end an early brain effect before elimination removes most of the dose. The timing depends on both perfusion and drug/tissue partitioning; it is not a universal three-step sequence for every drug.',why='Substitui classificação arbitrária por relação causal delimitada; preserva distribuição e redistribuição no verso.',source='Farmacocinética I: perfusão e redistribuição; Rang, farmacocinética')
fix(1792695036313,'<div data-nebli-organizacao="true"><b>Retroviral replication</b>:<br>A host {{c2::tRNA}} primes reverse transcription<br>Viral DNA enters the chromosome through {{c1::integrase}}<br>Host RNA polymerase II makes viral {{c2::RNA}}<br>Unspliced viral RNA serves as genome and {{c1::mRNA}}</div>','The incoming RNA genome is first reverse-transcribed into DNA. Once integrated, the provirus is transcribed by host RNA polymerase II. Some transcripts are spliced for protein production; unspliced RNA can be translated or packaged into new particles. Stable integration and long-lived infected cells help explain persistence, rather than integration alone constituting a complete explanation.',why='Corrige a negação absoluta do RNA retroviral como mRNA e deixa a sequência temporal explícita.',source='Aula MB58; Retroviruses, NCBI Bookshelf')
fix(1792695053893,extra='Reassortment occurs when viruses with segmented genomes coinfect one cell and progeny receive a new combination of whole segments. In influenza A, replacement of an HA or NA segment can produce a major antigenic change, called shift. This differs from drift, the gradual accumulation of mutations within segments. A new combination is not automatically fit for sustained transmission.'+images(1792695053893),why='Explicação passa a reconstruir coinfecção, segmentos e consequência antigênica; Tab será atualizado.',source='Aula MB58, variação genética dos vírus')
fix(1792786400257,'With extensive <b>siRNA–target complementarity</b>, {{c1::Argonaute}} cleaves the target mRNA.','The guide RNA positions a complementary transcript in the Argonaute-containing RISC complex. Catalytically competent Argonaute then cuts the target, which is degraded. The guide can remain in the complex to recognize another matching molecule. Dicer acts earlier, processing the double-stranded precursor; it does not perform this target-mRNA cut.',why='Cloze passa de uma oração para a enzima específica, distinguida de Dicer pelo substrato e etapa.',source=alberts)
fix(1792786403546,'A <b>miRNA that represses a tumor-suppressor mRNA</b> can act as an {{c1::oncogene}} when overexpressed.','A miRNA lowers the expression of particular targets through sequence-guided silencing. Reducing a tumor suppressor can release a brake on growth or survival. A different miRNA that represses an oncogene may instead protect against tumor development, so the effect depends on which targets dominate in that cell.',why='Troca destino genérico malignancies por relação alvo–efeito recuperável, sem exigir decorar exemplo isolado.',source=alberts)
fix(1792787428653,'Failure of the <b>host immune response</b> to clear a viral infection favors {{c1::persistence}}.','The outcome reflects interactions between viral replication, tissue tropism and host defenses. Failure to eliminate infected cells can allow prolonged infection. For hepatitis B, infection around birth is much more likely to become chronic than adult infection; age and the developing immune response matter, so the route alone does not explain the difference.',why='Troca lista incompleta com dicas pelo mecanismo que distingue eliminação de persistência.',source='Aula MB59 patogênese; resposta imune e persistência do HBV')
fix(1792787433622,'A viral variant that causes <b>more severe disease under comparable conditions</b> has greater {{c1::virulence}}.','Virulence describes the degree of pathogenicity of a virus or strain. Observed disease also depends on inoculum, entry route and host susceptibility. Comparing variants requires considering those conditions; a different outcome after perinatal versus adult HBV acquisition does not by itself prove a difference in viral virulence.',why='Separa propriedade do agente de condições de exposição e do hospedeiro, sem inventar uma classificação.',source='Aula MB59; definição de virulência')
fix(1792695033589,'Most <b>RNA viruses without a DNA intermediate</b> copy their genome using a viral {{c1::RNA-dependent RNA polymerase}}.','The enzyme makes RNA from an RNA template. Retroviruses instead reverse-transcribe their RNA into DNA and use host RNA polymerase II to make new viral RNA. Hepatitis delta virus is another exception: its RNA replication uses redirected cellular polymerases, rather than an encoded viral RNA-dependent RNA polymerase.',why='Retira universalidade que excluía a exceção HDV detectada na segunda leitura.',source='https://pubmed.ncbi.nlm.nih.gov/11581384/',resolved=True)
fix(1791625430332,extra='IFN-γ increases MHC II expression and antigen-processing capacity in responsive antigen-presenting cells, strengthening recognition by CD4+ T cells. This is distinct from type I interferons, which enhance antiviral defenses and MHC I expression. MHC I supports CD8+ recognition but normally delivers an inhibitory signal to NK cells.',why='Corrige também o verso semelhante que confundia MHC I com estímulo de NK.',source='Abbas Básica, apresentação e ativação de macrófagos',resolved=False)
fix(1792487516279,'<div data-nebli-organizacao="true"><b>B-cell maturation</b><br><u>Bone marrow</u><br>{{c1::Pro-B::P…}}: no complete μ chain or surface Ig<br>{{c1::Pre-B::P…}}: cytoplasmic μ and pre-BCR, no conventional light chain<br>{{c1::Immature B::I…}}: surface IgM, no IgD<br><u>Peripheral cells</u><br>Mature naive B: surface {{c2::IgM and IgD::I…}}<br>{{c2::Plasma cells::P…}}: abundant cytoplasmic Ig and antibody secretion<br>{{c2::Memory B cells::M…}}: surface BCR, with IgM or a switched isotype</div>',why='Conserva recuperação dos nomes antes cobrados pelos avulsos, além dos isotipos do B naive; não transforma todos os nomes em texto visível.',source='Abbas Básica, desenvolvimento e ativação B')
# O mesmo fato já é cobrado na aula de inflamação crônica. Reuso mantém acesso nas duas aulas.
c=item(1791716410077);c['retirar_por_duplicacao']='monocitos-20261026';c['comentario_resolvido']=True;c['coorte_atomica']=[1791716410077,1791983680358];c['motivos'].append('Mesmo alvo monócitos → macrófagos já coberto por 1791983680358; associação reutilizada sem perder histórico.')
c=item(1791983680358);c['add_tags']=['NEBLI::2026-uc03-patologia-47-inflamacao-granulomatosa'];c['coorte_atomica']=[1791716410077,1791983680358];c['motivos'].append('Reuso da nota AnKing já existente nas duas aulas; sem nova cópia.')
fix(1792081125765,'Cells of the <b>monocyte/macrophage lineage</b> can fuse into bone-resorbing {{c1::osteoclasts}}.','Osteoclast formation involves fusion of myeloid precursors under signals including M-CSF and RANKL. Microglia have a distinct embryonic origin and normally self-renew in the CNS; they should not be listed as routinely derived from circulating adult monocytes.',why='Busca dos similares encontrou generalização incorreta sobre microglia; corrige sem alterar o alvo osteoclastos.',source='Abbas, origem e renovação de macrófagos',resolved=False)
# Casos que já estavam integralmente corrigidos na proposta, mas sem status de fechamento.
for nid in (1791627547475,1791631345113,1791762425575,1792588686981,1792677734151,1792695018289,1792786396836):item(nid)['comentario_resolvido']=True
# Tradução da frente de toda a aula AN11; fontes, figura e Extra em inglês preservados.
translations={
1792713387977:'O <b>fígado adulto</b> pesa aproximadamente {{c1::1.500}} g.',
1792713388228:'<div data-nebli-organizacao="true"><b>Lobos anatômicos do fígado</b>:<br>{{c1::Direito}}<br>{{c2::Esquerdo}}<br>{{c3::Caudado}}<br>{{c4::Quadrado}}</div>',
1792713388840:'O <b>fígado</b> ocupa principalmente o {{c1::hipocôndrio}} direito e o epigástrio, estendendo-se ao hipocôndrio esquerdo.',
1792713389855:'Na <b>face diafragmática</b>, o ligamento falciforme separa os lobos anatômicos {{c1::direito}} e {{c1::esquerdo}} do fígado.',
1792713390354:'O {{c1::ligamento redondo}} do <b>fígado</b> é remanescente da {{c2::veia umbilical}} obliterada.',
1792713390702:'A <b>vesícula biliar</b> armazena aproximadamente {{c1::30–50}} mL de bile.',
1792713391529:'Na <b>face visceral do fígado</b>, o lobo quadrado fica entre a fossa da vesícula biliar e a fissura do {{c1::ligamento redondo}}.',
1792713391778:'Na <b>face visceral do fígado</b>, o lobo caudado fica entre o sulco da veia cava inferior e a fissura do {{c1::ligamento venoso}}.',
1792713392280:'O <b>ducto venoso</b> fetal deixa como remanescente o {{c1::ligamento venoso}}.',
1792713392838:'Pela <b>porta do fígado</b>, entram a {{c1::veia porta}} e a {{c1::artéria hepática própria}}, enquanto saem os {{c2::ductos hepáticos}}.',
1792713394204:'Após atravessar o <b>fígado</b>, o sangue sai pelas {{c1::veias hepáticas}} e alcança a {{c2::veia cava inferior}}.',
1792713394868:'<div data-nebli-organizacao="true"><b>Impressões da face visceral do fígado</b>:<br>{{c1::Gástrica}}<br>{{c2::Duodenal}}<br>{{c3::Cólica}}<br>{{c4::Renal}} e suprarrenal</div>',
1792713395706:'O <b>ligamento coronário</b> fixa o fígado ao {{c1::diafragma}} e suas lâminas delimitam a {{c2::área nua}}.',
1792713396304:'Nas extremidades, as lâminas do <b>ligamento coronário</b> se unem e formam os ligamentos {{c1::triangulares}}.',
1792713397381:'O <b>omento menor</b> une o fígado à curvatura menor do estômago e à porção proximal do {{c1::duodeno}}.',
1792713397879:'Quais <b>artérias</b> percorrem o <b>ligamento hepatogástrico</b>? {{c1::Artérias gástricas}} direita e esquerda.',
1792713398378:'Qual <b>ligamento</b> une o <b>fígado ao duodeno</b>? {{c1::Ligamento hepatoduodenal}}.',
1792713398630:'O <b>pâncreas</b> fica posterior ao {{c1::estômago}}, aproximadamente em L1–L2, entre o duodeno e o baço.',
1792713399455:'Os {{c1::vasos mesentéricos superiores}} passam <u>anteriormente</u> ao <b>processo uncinado do pâncreas</b>.',
1792713400453:'A <b>cauda do pâncreas</b> passa pelo ligamento {{c1::esplenorrenal}} para alcançar o hilo do baço.',
1792713400703:'O <b>ligamento esplenorrenal</b> contém a {{c1::artéria e veia esplênicas}} e a {{c2::cauda do pâncreas}}.',
1792713401129:'O <b>pâncreas</b> é principalmente {{c1::retroperitoneal}}, com exceção da cauda no ligamento esplenorrenal.',
1792713402127:'O <b>fundo da vesícula biliar</b> projeta-se na extremidade da {{c1::9ª}} cartilagem costal direita.',
1792713403703:'<div data-nebli-organizacao="true"><b>Trajeto da bile</b>:<br>Ductos hepáticos direito e esquerdo<br>Ducto {{c1::hepático comum}} + ducto {{c2::cístico}}<br>Ducto colédoco<br>{{c3::Ampola}} hepatopancreática<br>Papila duodenal maior</div>',
1792713404156:'O <b>ducto colédoco</b> resulta da união do {{c1::ducto cístico}} com o {{c2::ducto hepático comum}}.',
1792713404505:'Após passar atrás da primeira parte do duodeno, o <b>colédoco</b> percorre um sulco na {{c1::cabeça do pâncreas}}.',
1792713405053:'Quando o <b>esfíncter do colédoco</b> se contrai, a bile pode seguir pelo {{c1::ducto cístico}} até a vesícula biliar.',
1792713405305:'A <b>prega espiral</b> ajuda a manter o ducto cístico {{c1::aberto}}, permitindo a passagem da bile.',
1792713406870:'Qual <b>órgão armazena e concentra a bile</b>? {{c1::Vesícula biliar}}.',
1792713407129:'A <b>bile</b> auxilia a digestão e a absorção de {{c1::lipídios}}.',
1792713407379:'O <b>triângulo cisto-hepático</b> é delimitado pelo {{c1::ducto cístico}}, pelo {{c1::ducto hepático comum}} e pela face inferior do fígado.',
1792713407879:'A <b>artéria cística</b> geralmente nasce da artéria {{c1::hepática direita}}, no triângulo cisto-hepático.',
1792713408627:'A <b>margem superior do baço</b> apresenta {{c1::incisuras}}.',
1792713409204:'O <b>pedículo esplênico</b> contém {{c1::artéria e veia esplênicas}}, nervos e vasos linfáticos.',
1792713409455:'As <b>anastomoses portossistêmicas</b> conectam tributárias da veia porta a tributárias das {{c1::veias cavas}}.',
1792713409702:'Na <b>hipertensão portal</b>, o fluxo em tributárias portais pode {{c1::inverter-se}}, desviando sangue para anastomoses portossistêmicas.',
1792713409954:'<div data-nebli-organizacao="true"><b>Principais regiões de anastomoses portossistêmicas</b>:<br>{{c1::Gastroesofágica::G…}}<br>{{c1::Anorretal::A…}}<br>{{c1::Paraumbilical::P…}}<br>{{c1::Retroperitoneal::R…}}</div>',
1792713410206:'{{c2::Varizes gástricas}} podem envolver anastomoses entre as {{c1::veias gástricas curtas}} (portais) e a veia {{c1::frênica inferior}} (sistêmica).',
1792713410554:'Das <b>veias paraumbilicais</b>, o sangue pode alcançar a cava superior pela veia {{c1::epigástrica superior}} ou a cava inferior pela {{c2::epigástrica inferior}}.',
1792713410955:'{{c2::Varizes do cólon descendente}} podem envolver anastomoses entre a {{c1::veia cólica esquerda}} e veias {{c1::retroperitoneais}} sistêmicas.',
1792713411304:'Cada <b>metade funcional do fígado</b> tem ramos próprios da veia porta, da artéria hepática e do {{c1::ducto hepático}}.',
1792713411555:'O plano entre as <b>metades funcionais do fígado</b> vai da fossa da vesícula biliar à {{c1::veia cava inferior}} (linha de Cantlie).',
1792713411804:'O <b>lobo caudado</b> corresponde ao segmento {{c1::I}} e recebe ramos dos pedículos portais direito e esquerdo.',
1792713412056:'O <b>segmento IV</b> pertence à metade funcional {{c1::esquerda}}, embora fique à direita do ligamento falciforme.',
1792713412304:'O <b>fígado</b> tem {{c1::oito}} segmentos cirúrgicos, cada um com ramo próprio da tríade portal.',
}
for nid,text in translations.items():
    fix(nid,text,why='Pedido de idioma para a aula AN11 inteira: frente em português e Extra em inglês; mesmos índices e história.',source='Moore, anatomia do abdome; nomenclatura da aula AN11',resolved=nid==1792713392280)
    item(nid)['traducao_semantica']=True
# Correções de absolutos encontradas ao ler a família de anatomia.
fix(1792713395706,extra='The coronary ligament is a reflection of peritoneum between liver and diaphragm. Its two layers delimit the bare area, where the liver contacts the diaphragm without intervening peritoneum. Other small regions, such as the porta hepatis and gallbladder attachment, also lack a peritoneal covering.'+images(1792713395706),why='Área nua não é o único local do fígado sem peritônio.',source='Moore, fígado',resolved=False)
fix(1792713401129,extra='Most of the pancreas becomes secondarily retroperitoneal during development. Its tail extends toward the splenic hilum within the splenorenal ligament and is the important exception. Acini deliver pancreatic juice to the duodenum, while endocrine islets release hormones into blood.'+images(1792713401129),why='Qualifica posição peritoneal e explica exceção da cauda.',source='Moore, pâncreas',resolved=False)
for nid,c in changes.items():
    c['before_sha256']=hashlib.sha256(json.dumps(c['before'],sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    c['revisao']='leitura editorial; conferência final pendente'
(R/'propostas.json').write_text(json.dumps(list(changes.values()),ensure_ascii=False,indent=2))
(R/'traducao-an11.json').write_text(json.dumps(translations,ensure_ascii=False,indent=2))
print(len(changes),'notas propostas;',len(translations),'frentes traduzidas; nenhuma escrita no Anki.')
