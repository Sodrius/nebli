import json,re,shutil,html
from pathlib import Path
from PIL import Image
P=Path(__file__).parent;OLD=P.parent/'comentarios-2026-11-09';N={n['noteId']:n for n in json.loads((P/'notas.json').read_text())};M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip());D={};R=json.loads((P/'RODADA.json').read_text());refs=[]
def fields(n):return {k:v['value']for k,v in N[n]['fields'].items()}
def put(n,changes,why,fam='verso-causal',ex=1792787231967):
 d=D.setdefault(str(n),{'antes':fields(n),'antes_tags':N[n]['tags'],'fields':{},'motivo':'','familia':fam,'exemplar':ex});d['fields'].update(changes);d['motivo']+=(why+' ');d['familia']=fam
for file in ['propostas-io.json','propostas-textos.json']:
 for k,v in json.loads((OLD/file).read_text()).items():
  if int(k)in N:put(int(k),v['fields'],v['motivo'],'anatomia-io'if file=='propostas-io.json'else'organizador',v.get('exemplar',1790981521328))
for f in (OLD/'img').iterdir():
 if f.is_file():shutil.copyfile(f,P/'img'/f.name)
def image(name):return '<img src="'+name+'" style="display:block;width:100%;max-width:1050px;height:auto;margin:18px auto">'
def get(n,k):return D.get(str(n),{}).get('fields',{}).get(k,fields(n).get(k,''))
def imgs(n,names,why='Figura focal conferida; largura disponível no celular, sem limite fixo pequeno.'):
 s=get(n,'Extra');s=re.sub(r'<img\b[^>]*>','',s,flags=re.I);s=re.sub(r'(?:<br\s*/?>\s*){3,}','<br><br>',s).rstrip('<br>');put(n,{'Extra':s+'<br><br>'+''.join(image(name)for name in names)},why,'imagem-foco')
def crop(name,box,out):
 source=P/'img'/name
 if not source.exists():source=M/name
 im=Image.open(source).convert('RGB');im.crop(box).save(P/'img'/out);refs.append({'source':name,'crop':box,'output':out});return out
def extra(n,s,why,im=None):
 names=im if im is not None else re.findall(r'src="([^"]+)"',get(n,'Extra'))
 put(n,{'Extra':s+''.join('<br><br>'+image(x)for x in names)},why)
def org(title,lines):return '<div data-nebli-organizacao="true"><b>'+title+'</b><br><br>'+'<br>'.join(lines)+'</div>'
# Revisão editorial por família, preservando as frentes explicitamente elogiadas.
put(1790999836655,{'Text':org('GI hormones: release stimuli',['Peptides and distension in the <b>stomach</b>: {{c1::gastrin}}','<b>Acid</b> in the duodenum: {{c1::secretin}}','<b>Fat and amino acids</b> in the duodenum: {{c2::CCK}}'])},'Um critério por linha, local explícito e nomes curtos; remove título artificial e abreviação longa.','organizador')
put(1791630173170,{'Text':'An <b>lncRNA</b> that binds several proteins into one complex acts as a {{c1::scaffold}}.'},'Frase singular natural com ação concreta induz scaffold, sem rótulo vago.','escrita')
extra(1791628672497,'Black grains are compact fungal colonies with pigmented hyphae. Eumycetoma produces subcutaneous swelling, sinus tracts and grains; grain color narrows the differential but does not identify one species. The organism historically called <i>Madurella grisea</i> is now <i>Trematosphaeria grisea</i>.','Explica grão e limite diagnóstico, mantendo o nome histórico da aula e indicando atualização taxonômica.')
extra(1791630175345,'Cas9 creates a targeted DNA break. During homology-directed repair, the cell copies the desired sequence from the donor DNA, whose flanking homology arms match the target. Without that template, end joining usually repairs the break with small insertions or deletions; a nickase is an optional strategy, not a requirement.','Corrige recomendação equivocada de nick simples como mecanismo ideal obrigatório; sequência quebra→molde→inserção.')
extra(1791630179020,'Long dsRNA can activate antiviral sensors and PKR. PKR phosphorylates eIF2α, inhibiting translation initiation; OAS–RNase L can also degrade RNA. Short siRNAs are used to favor sequence-specific silencing while reducing this nonspecific response; the response still depends on RNA design and delivery.','Explicação causal de interferon/PKR e distinção de siRNA, sem repetir apenas a indicação experimental.')
put(1791630179020,{'Text':'In <b>mammalian cells</b>, long dsRNA can trigger an {{c1::interferon}} response and <b>inhibit translation</b>.'},'Retira absoluto all; efeito depende de sensores e contexto.','escrita')
extra(1791983682407,'IL-4 and IL-13 favor alternative macrophage activation. These macrophages release growth factors that support fibroblast proliferation and angiogenesis. TGF-β increases collagen production and reduces matrix degradation; persistent signaling therefore promotes fibrosis. IL-10 helps restrain inflammation while repair proceeds.','Verso liga sinal de ativação a reparo e explica por que excesso produz fibrose; resposta não é repetida como definição.')
extra(1792065031181,'Polyenes bind membrane ergosterol and disrupt permeability. Azoles inhibit 14α-demethylase, reducing ergosterol synthesis. Echinocandins inhibit β-1,3-glucan synthase in the wall. Fungal cytosine deaminase converts flucytosine to 5-FU metabolites that interfere with DNA and RNA synthesis.','Uma ação molecular por classe, na ordem da frente; explica em vez de duplicar lista.')
extra(1792081484462,'Post-primary TB often involves the apical/posterior upper lobes. Their relatively high oxygen tension favors the aerobic bacillus, but oxygen is not the only determinant. Liquefied caseous material may drain into a bronchus, leaving a cavity and enabling bronchogenic spread. The arrows show a right upper-lobe cavity.','Troca metacomentário sobre imagem por mecanismo e consequência da localização.')
put(1792175888632,{'Text':org('Selected subcutaneous mycoses',['Nodular <b>lymphatic</b> spread: {{c1::sporotrichosis}}','<b>Muriform</b> bodies: {{c1::chromoblastomycosis}}','Fungal <b>grains</b>: {{c1::eumycetoma}}','Thick-walled yeasts in <b>chains</b>: {{c1::lobomycosis}}','<b>Pigmented</b> tissue hyphae: {{c1::phaeohyphomycosis}}'])},'Negrito apenas no discriminante de cada padrão; não na linha inteira.','negrito')
# Tabela pedida substitui o comentário anterior.
rows=[('I','dsDNA','Herpes, adeno, papilloma, polyoma, pox'),('II','ssDNA','Parvovirus'),('III','dsRNA','Rotavirus'),('IV','(+)ssRNA','Picorna, flavi, corona'),('V','(−)ssRNA','Influenza, rabies, measles, RSV'),('VI','(+)ssRNA → DNA','HIV'),('VII','DNA → RNA → DNA','HBV')]
table='<table class="nebli-review-table" style="width:100%;table-layout:fixed;border-collapse:collapse">'+''.join('<tr>'+''.join('<'+tag+' style="font-size:18px!important;overflow-wrap:anywhere;text-align:left;padding:6px 4px">'+v+'</'+tag+'>'for tag,v in [('th',a),('td',b),('td',c)])+'</tr>'for a,b,c in [('Group','Genome','Examples')]+rows)+'</table>'
extra(1792677734751,table,'Tabela com exemplos de todas as sete classes, substituindo a explicação anterior como pedido.',[])
extra(1792695024689,'Small DNA viruses rely on cellular DNA polymerase and therefore favor cells with available DNA-synthesis machinery. Herpesviruses, adenoviruses and poxviruses encode a viral DNA polymerase; poxviruses also encode transcription machinery because their cycle occurs in the cytoplasm.','Conserva reescrita aprovada host/virus; acrescenta dependência e exceção útil.')
extra(1792695031916,'Entry releases the poxvirus core into the cytoplasm. Its packaged RNA polymerase transcribes early mRNAs inside the core; the mRNAs leave for translation by host ribosomes. Early proteins then permit further uncoating, releasing viral DNA into cytoplasmic factories for replication and later transcription.','Responde como DNA chegou ao citoplasma e por que a polimerase vem no vírion; fonte ICTV.')
put(1792695032839,{'Text':'The ends of <b>parvovirus ssDNA</b> fold into {{c1::hairpins}}, providing a <b>3′-OH primer</b> for host DNA polymerase.'},'Alvo curto e ação química explícita.','escrita')
extra(1792695032839,'A DNA polymerase cannot start a new strand without a primer. A terminal hairpin folds one strand back on itself, base-pairing the end and exposing a 3′-OH that can be extended. Host polymerase first makes a double-stranded intermediate, which can then be transcribed.','Explica por que hairpin inicia síntese e como ssDNA se torna molde transcritível.')
put(1792695059312,{'Text':'<b>Papilloma- and polyomaviruses</b> lack a viral DNA {{c1::polymerase}} target for selective inhibition.'},'Evita afirmar que qualquer inibidor de polimerase não afeta o vírus; distingue alvo antiviral seletivo.','escrita')
extra(1792695059312,'These viruses use cellular DNA polymerase. Blocking that enzyme would also damage host DNA synthesis, reducing selectivity. Drugs directed at herpesvirus DNA polymerase or HIV reverse transcriptase exploit viral enzymes that papilloma- and polyomaviruses do not encode.','Verso explica seletividade e evita generalização farmacológica absoluta.')
extra(1792753614258,'Clinical latency describes an often asymptomatic phase, not an inactive HIV genome: replication and CD4-cell loss can continue without treatment. Herpesvirus latency instead involves a restricted gene-expression program with no productive virion production until reactivation. HIV can also establish a truly latent proviral reservoir; that is a different use of latency.','Distinção fundamental clínica×celular; retira metáfora on/off enganosa.')
put(1792756972610,{'Text':org('Rotavirus diarrhea',['NSP4 raises enterocyte <b>Ca²⁺</b>: {{c1::secretory}}','Lactase loss leaves luminal <b>lactose</b>: {{c1::osmotic}}'])},'Preserva contraste e tira negrito de frases completas.','negrito')
put(1792787430076,{'Text':org('Viral tissue injury: mechanism',['Virus damages the infected <b>cell</b>: {{c1::cytopathic injury}}','<b>Immune response</b> injures tissue: {{c1::immunopathology}}','Released mediators act on <b>neighboring cells</b>: {{c1::paracrine effects}}','Cell <b>growth control</b> is lost: {{c1::transformation}}'])},'Quatro mecanismos por agente/processo concreto; elimina disabled e deregulated vagos.','organizador')
put(1793199675147,{'Text':org('Viral diagnosis: direct vs indirect',['Detects the <b>virus or its components</b>: {{c1::direct}}','Detects the host’s <b>antibodies</b>: {{c1::indirect}}'])},'Retoma classificação direta/indireta do slide3 em vez de quatro linhas que confundiam alvo e método; versão original literal não foi recuperada, reconstrução declarada.','organizador')
extra(1793199675147,'Direct methods include culture, antigen detection and nucleic-acid amplification. Serology is indirect because it detects the immune response. Antibodies may appear after the acute phase, so a negative early serology does not exclude infection. Method choice depends on specimen and timing.','Reconstrução fiel ao slide3 e fases de coleta6–8; não chamar de restauração literal.',[])
put(1793199676758,{'Text':'In a <b>cytopathic plaque assay</b>, local loss of infected cells creates a visible {{c1::plaque}}.'},'Delimita ensaio citopático; evita falso absoluto de que nenhum vírus não lítico pode formar placa.','escrita')
extra(1793199676758,'A semisolid overlay restricts spread to neighboring cells. Infection begins at a local infectious center and expands into a visible area of cell damage or loss. Countable plaques estimate plaque-forming units (PFU), not the total number of viral particles. Noncytopathic viruses may require immunostaining or a different infectivity assay.','Explica overlay→foco localizado→PFU e limite, substituindo exclusão absoluta de vírus não líticos.')
extra(1793199677933,'Cytopathic effect is a visible change caused by infection in cultured cells. Examples include rounding and detachment, lysis, syncytia from membrane fusion, and intracellular inclusions. The pattern can suggest a virus but usually requires specific confirmation. Inclusion bodies may contain viral components or altered host material; they are not invariably virion-assembly sites.','Corrige inclusões como locais obrigatórios de montagem e esclarece valor sugestivo, não diagnóstico exclusivo.')
extra(1793199690258,'Respiratory syncytial virus (RSV) is the classic respiratory example: its F protein promotes fusion of infected cells with neighboring cells, forming syncytia. Parainfluenza and measles viruses also use fusion proteins; the mechanism is not unique to RSV.','Pedido explícito de exemplo do vírus atendido, com limite para não tornar F exclusiva do RSV.')
extra(1793301692919,'Reduced MHC I removes an inhibitory signal to NK cells. When activating signals prevail, NK cells release perforin and granzymes to induce target-cell apoptosis. This gives early cytotoxic defense before expansion of antigen-specific CD8 T cells; NK cells can also release IFN-γ.','Verso estudado contra AnKing1518053116398 e1487117295752: sinal→desinibição→efeito, sem digressão sobre bactérias.')
put(1793875226223,{'Text':org('Repair after tissue injury',['Functional cells are <b>replaced</b>: {{c1::regeneration}}','A wound is filled with <b>collagen</b>: {{c1::scar}}','Persistent injury causes <b>diffuse matrix deposition</b>: {{c1::fibrosis}}'])},'Critérios paralelos para três destinos; crescimento compensatório continua no Extra, sem linha avulsa que quebra comparação.','organizador')
extra(1793875226223,'Regeneration replaces lost cells when surviving cells or progenitors can proliferate and the supporting framework is adequate. After partial hepatectomy, remaining liver tissue grows to restore mass rather than rebuilding the excised lobes. Scar formation fills a focal defect; persistent injury can instead drive extensive fibrosis.','Preserva crescimento compensatório como explicação sem cobrar linha solta na frente.')
extra(1793984252425,'Sequence: platelets immediately → neutrophils first → monocytes/macrophages → fibroblasts and endothelial cells. These populations overlap; the graph shows successive predominance, not separate nonoverlapping phases.','Ordem concisa solicitada, distinguindo pico de primeira chegada.')
# Elogios: preservar integralmente a redação, registrar apenas aprendizado.
for n in [1791630905768,1792786399910,1792787231967]:put(n,{},'Elogio explícito; conservar frente e verso aprovados.','elogio',n)
# Imagens focais, recortadas das fontes reais locais vistas na triagem.
imgs(1790974694881,['nebli-intgrosso-puborretal.png']);imgs(1790974695006,['nebli-intgrosso-puborretal.png'])
imgs(1790999834254,[crop('nebli-uc08-fi09-p06f.png',(25,100,400,650),'nebli-1011-degluticao-oral.jpg')])
imgs(1791014719199,[crop('nebli-uc08-fi06-p11f.png',(760,120,1445,710),'nebli-1011-lps-barreira.jpg')])
imgs(1791575024195,[crop('nebli-uc08-fi09-p03f.png',(0,80,1030,475),'nebli-1011-ondas-lentas.jpg')])
imgs(1791625427907,['nebli-0811-memoria-t.png'],'Preserva negrito editado por Davi; separa legenda pequena da figura na próxima conferência a390px.')
imgs(1791629595447,['nebli-0811-opsonizacao.png'])
imgs(1791630174420,['nebli-genetica-crispr.png'])
imgs(1791716436082,['nebli-0511-tb-merck.jpg'])
imgs(1791780353397,[crop('nebli-0811-eosinofilo-efeitos.png',(0,0,807,194),'nebli-1011-eosinofilo.jpg')])
imgs(1792659599853,['langman-15-20.png'])
# O corno lateral correto e plexos Kenhub.
imgs(1792697130730,['kh-lateral-horn-of-spinal-cord.jpg'])
plexus=[]
root=Path('/Users/davisousa/NEBLI-privado/kenhub/introducao-ao-sistema-nervoso/sistema-nervoso-periferico-nervos-ganglios-e-plexos/img')
for name in ['cervical-plexus.jpg','brachial-plexus.jpg','lumbar-plexus.jpg','plexus-sacralis.jpg']:
 dest='nebli-1011-'+name;shutil.copyfile(root/name,P/'img'/dest);plexus.append(dest)
imgs(1792697128629,plexus)
imgs(1792713400703,['67b38361dac283741647b3565f25f20f.jpg'])
imgs(1792753604544,[crop('mb59-resp-sitios.png',(480,0,1367,855),'nebli-1011-respiratorio-sitios.jpg')])
# HBV: curva etária disponível na fonte59; a curva de marcadores crônicos não responde ao risco por idade.
imgs(1792753612590,['mb59-hbv-cronica.png'])
imgs(1792787418177,['mb59-disseminacao.png'])
imgs(1792788316281,[crop('nebli-0511-repressor-mascaramento.png',(0,275,875,555),'nebli-1011-mascaramento.jpg')])
imgs(1793199676008,['mb60-diluicao.png']);imgs(1793199676758,['mb60-diluicao.png'])
imgs(1793476863707,['nebli-0811-glandula-istmo.png'])
imgs(1793889229410,['nebli_openstax_ap2e_28_13_neurulation.webp'])
imgs(1793984253099,['im65-tgfb.png'])
imgs(1793984255474,[crop('im65-ferida.png',(0,0,850,814),'nebli-1011-ferida-dia4-8.jpg')])
# Histologia de Zahn da lâmina34, sem montagem de dois painéis minúsculos.
import pymupdf
d=pymupdf.open('arquivos-trabalho/deck-aula-uc03-pt69-hemostasia-trombose-v3-2026-11-06/fontes/slides.pdf');page=d[33];rect=page.rect
page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(rect.width*.467,rect.height*.536,rect.width,rect.height)).save(P/'img/nebli-1011-zahn-lamina34.png')
imgs(1793986752415,['nebli-1011-zahn-lamina34.png'],'Lâmina34 real da aula, painel histológico ampliado com laminações; retira montagem com texto minúsculo.')
# Todos os semelhantes com a mesma largura fixa pequena, sem alterar texto ou acervos originais.
small=[]
for n in N.values():
 if not any(t.startswith('NEBLI::')for t in n['tags']):continue
 if any('2026-uc03-imunologia-67' in t for t in n['tags']):continue
 f=fields(n['noteId']);s=get(n['noteId'],'Extra')
 if not re.search(r'<img\b',s):continue
 def norm(m):
  tag=m[0];wm=re.search(r'\bwidth=["\']?(\d+)',tag,re.I);sw=re.search(r'(?:^|[;"\s])(?:max-)?width\s*:\s*(\d+)px',tag,re.I)
  if not((wm and int(wm[1])<500)or(sw and int(sw[1])<500)):return tag
  tag=re.sub(r'\s+(?:width|height)=["\'][^"\']*["\']','',tag,flags=re.I);tag=re.sub(r'\s+style=["\'][^"\']*["\']','',tag,flags=re.I);return tag[:-1]+' style="display:block;width:100%;max-width:1050px;height:auto;margin:18px auto">'
 new=re.sub(r'<img\b[^>]*>',norm,s,flags=re.I)
 if new!=s:put(n['noteId'],{'Extra':new},'Similar: limite fixo menor que500px substituído por largura responsiva; arquivo e render conferidos separadamente.','imagem-foco');small.append(n['noteId'])
# Ensure all items are accounted for; unresolved images need explicit preparation below.
(P/'propostas.json').write_text(json.dumps(D,ensure_ascii=False,indent=1));(P/'fontes-recortes.json').write_text(json.dumps(refs,ensure_ascii=False,indent=1));(P/'similares-largura.json').write_text(json.dumps(small));print('Propostas',len(D),'similares largura',len(small),'faltam',[i['nid']for i in R['itens']if str(i['nid'])not in D])
