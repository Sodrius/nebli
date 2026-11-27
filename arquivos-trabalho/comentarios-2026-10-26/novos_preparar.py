"""Prepara os cinco comentários surgidos durante a primeira aplicação."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parent
snap=json.loads((R/'novos-snapshot.json').read_text())
by={n['noteId']:n for n in snap['notes']}
fix={
1792695018715:{
 'after':{'Extra':'A productive infection generally passes through attachment and entry, uncoating, synthesis of viral components, assembly/maturation and release. The exact entry, synthesis and exit mechanisms differ by virus. Antivirals act on particular viral or host-dependent steps; no single drug acts on every step.<br><img src="mb58-ciclo-geral-20261027.svg" style="width:100%;max-width:900px;height:auto;display:block;margin:18px auto">'},
 'motivo':'Amplia o esquema até a resolução nativa, substitui figura de influenza que não representava o ciclo geral e explica o limite da sequência. Frente elogiada foi preservada.',
 'fonte':'Aula MB58, lâmina 8 (ordem das etapas); diagrama derivado e conferido visualmente.'},
1792695024423:{
 'after':{'Text':'<b>Small DNA viruses</b> may use the host DNA polymerase, but viral {{c1::initiator proteins}} recognize their genome’s replication origin and help recruit the replication machinery.',
          'Extra':'Small DNA viruses often borrow host DNA synthesis machinery rather than encoding a complete system. Viral initiators give the viral origin a starting point: examples include papillomavirus E1 and polyomavirus large T antigen. The exact proteins and degree of host dependence differ by family.'},
 'motivo':'Troca o cloze genérico em origin pela função viral específica e sua consequência, sem afirmar que todos os vírus usam a mesma proteína.',
 'fonte':'Aula MB58, lâminas 28–30; exemplos de iniciadores nos materiais de virologia.'},
1792695026035:{
 'after':{'Extra':'In fork replication, an RNA primer can supply the 3′-OH for DNA synthesis. In strand displacement, adenoviruses use a terminal protein primer; parvoviruses use a DNA hairpin. The figure compares these architectures and lists examples from the lecture.<br><img src="mb58-mecanismos.png" style="width:100%;max-width:1300px;height:auto;display:block;margin:18px auto">'},
 'motivo':'Remove o limite fixo de 460 px e dá legenda que liga a imagem aos dois mecanismos sem trocar os clozes.',
 'fonte':'Aula MB58, lâminas 29–30 e figura original mb58-mecanismos.png, 1300×488 px.'},
1792695052637:{
 'after':{'Text':'<b>Two RNA products of viral replication</b>:<br>For protein synthesis, a virus needs {{c1::mRNA}}.<br>For new particles, it needs full-length {{c1::genome copies}}.',
          'Extra':'An RNA-dependent RNA polymerase can synthesize RNA for translation and full-length RNA for progeny genomes, but how those products are made varies by virus. In many positive-sense RNA viruses, the genome itself can also serve as mRNA; in negative-sense viruses, the incoming genome must first be transcribed. This card asks the purpose of each output, while the separate negative-sense cycle card covers the intermediate and polymerase sequence.'},
 'motivo':'A ideia central vira contraste funcional entre dois produtos, com qualificação para genomas de sentido positivo; evita repetir o mecanismo específico já cobrado no card 1792695035363.',
 'fonte':'Aula MB58, lâmina 82 e lâminas 224–226.'},
1792695057292:{
 'after':{'Text':'<div data-nebli-organizacao="true"><b>Barriers to antiviral therapy</b><br><u>Drug design</u><br>{{c1::Host dependence::H…}} leaves few virus-specific targets<br>{{c1::Viral diversity::V…}} limits broad coverage<br><u>Treatment</u><br>{{c2::Latency::L…}} can hide infected cells from replication-dependent drugs<br>{{c2::Late initiation::L…}} may follow substantial viral damage</div>',
          'Extra':'Viruses use host pathways, so a drug must inhibit replication while sparing the patient. Viral families differ, making broad-spectrum targets scarce. Latent reservoirs matter for viruses that establish latency; antiviral treatment is often most effective before replication and tissue injury are advanced. These are barriers to design and use, not a claim that every antiviral must be given early or every virus is latent.'},
 'motivo':'Título agora diz o que o conjunto organiza. Dois motivos de desenho ficam no c1 e dois de tratamento no c2, exatamente dois clozes por face; versos qualificam as exceções.',
 'fonte':'Aula MB58, seção de antivirais, lâminas 165–169; limites gerais de terapia antiviral.'}
}
retire={
1791629587148:'A sequência B detalhada foi concentrada na nota 1792487516279, com pró-B, pré-B, imatura, madura, plasmócito e memória. Esta nota avulsa foi suspensa sem apagar o histórico.',
1791716410077:'O mesmo alvo monócito → macrófago já é recuperado na nota 1791983680358, associada também à aula de granuloma. Esta repetição foi suspensa, preservando o histórico.',
1792695018289:'A necessidade era distinguir suscetibilidade de permissividade. A nota 1792753617439 cobre esse alvo e foi associada às aulas 58/59; esta lista não acrescentava recuperação. Suspensa sem apagar. Critério para novo autoral: declarar a lacuna antes e justificar o formato contra os cards existentes.',
1792787428653:'A lista ampla foi retirada porque o organizador 1792787420154 e os cards específicos já cobrem os fatores úteis; a redação alternativa era paráfrase da definição de persistência. Suspensa sem apagar o histórico.'}
rows=[]
for nid,item in fix.items():
 n=by[nid];before={k:v['value'] for k,v in n['fields'].items()}
 after=dict(item['after']);after['NEBLI_Comentario']=before['NEBLI_Comentario']+'<br>CORRIGIDO, 27, 10, 26.'
 rows.append({'nid':nid,'before':before,'after':after,'motivo':item['motivo'],'fonte':item['fonte'],'sha256':hashlib.sha256(json.dumps(before,sort_keys=True,ensure_ascii=False).encode()).hexdigest()})
(R/'novos-propostas.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
(R/'aposentados-respostas.json').write_text(json.dumps(retire,ensure_ascii=False,indent=2))
print('cinco notas corrigidas, quatro comentários de notas aposentadas explicados')
