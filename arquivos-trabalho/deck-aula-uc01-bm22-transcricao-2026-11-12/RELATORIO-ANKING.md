# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## fita-molde — fonte 1467833332774

**Extra** — Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); quando há extra_add, uma linha da aula acrescentada sem apagar o original

Antes:
```html
AKA antisense strand<br><br><img src="19c962147822b57d1ebdef756d8fc1dd.jpg"><br><div><span style="font-size: 10pt;"><em>Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Gene_structure_eukaryote_2_annotated.svg">Thomas Shafee</a>, <a href="https://creativecommons.org/licenses/by/4.0">CC BY 4.0</a>, via Wikimedia Commons</em></span></div>
```
Depois:
```html
AKA antisense strand<br><br><img style="width:100%;max-width:700px;height:auto" src="19c962147822b57d1ebdef756d8fc1dd.jpg">
```

## fita-codificadora — fonte 1467833342686

**Extra** — Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); quando há extra_add, uma linha da aula acrescentada sem apagar o original

Antes:
```html
AKA the sense strand<br><br><img src="19c962147822b57d1ebdef756d8fc1dd.jpg"><br><div><span style="font-size: 10pt;"><em>Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Gene_structure_eukaryote_2_annotated.svg">Thomas Shafee</a>, <a href="https://creativecommons.org/licenses/by/4.0">CC BY 4.0</a>, via Wikimedia Commons</em></span></div>
```
Depois:
```html
AKA the sense strand<br><br><img style="width:100%;max-width:700px;height:auto" src="19c962147822b57d1ebdef756d8fc1dd.jpg">
```

## rpe-le-3-5 — fonte 1467771862566

**Extra** — Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); quando há extra_add, uma linha da aula acrescentada sem apagar o original

Antes:
```html
<div><img alt="Illustration shows RNA synthesis by RNA polymerase. The RNA strand is synthesized in the 5' to 3' direction." src="c22ee8bbd629946002099277c665e850.webp"></div><div><div class="centeredbox"><div class="leftalign"><i><span style="font-size: 10pt;">Photo credit: <a href="https://openstax.org/books/concepts-biology/pages/9-3-transcription">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i><br></div></div></div>
```
Depois:
```html
<div><img style="width:100%;max-width:700px;height:auto" alt="Illustration shows RNA synthesis by RNA polymerase. The RNA strand is synthesized in the 5' to 3' direction." src="c22ee8bbd629946002099277c665e850.webp"></div>
```

## primer-promoter — fonte 1467833327674

**Text** — negrito/sublinhado tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual

Antes:
```html
<div>While <b>DNA polymerase</b> binds to a {{c1::<b>primer</b>::primer/promoter}}, <b>RNA polymerase</b> binds to a {{c1::<b>promoter</b>::primer/promoter}}</div>
```
Depois:
```html
<div>While <b>DNA polymerase</b> binds to a {{c1::primer::primer/promoter}}, <b>RNA polymerase</b> binds to a {{c1::promoter::primer/promoter}}</div>
```

## rpe-baixa-fidelidade — fonte 1467771938275

Sem alteração nos campos de conteúdo.

## rpe-utr — fonte 1467833390571

**Extra** — revisão pós-entrega: linha da aula acrescentada ao Extra sem apagar o original

Antes:
```html
<div><div>Every RNA contains a <b>5' </b>and <b>3' UTR</b></div></div><br><div><img src="8cbbe1774dd7133fc3069cdad8df704f.jpg"></div><div><span style="font-size: 10pt;"><i>Photo credit: <a href="https://commons.wikimedia.org/wiki/File:MRNA_structure.svg">Daylite</a>, Public domain, via Wikimedia Commons</i></span></div>
```
Depois:
```html
<div><div>Every RNA contains a <b>5' </b>and <b>3' UTR</b></div></div><br><div><img style="width:100%;max-width:700px;height:auto" src="8cbbe1774dd7133fc3069cdad8df704f.jpg"></div><br><br>The mature mRNA keeps both UTRs around its coding region, between the cap and the poly(A) tail.
```

## cap5 — fonte 1467927076561

**Text** — negrito/sublinhado tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual

Antes:
```html
<div><div><div>One <i>co-transcriptional modification</i> is the addition of a(n) {{c1::<b>7-methylguanosine cap</b>}} at the {{c2::<b>5</b>}}<b>' end</b> </div></div></div>
```
Depois:
```html
<div><div><div>One <i>co-transcriptional modification</i> is the addition of a(n) {{c1::7-methylguanosine cap}} at the {{c2::5}}<b>' end</b> </div></div></div>
```

**Extra** — Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); quando há extra_add, uma linha da aula acrescentada sem apagar o original

Antes:
```html
<div>- Occurs in 2 stages, adding GTP, then methylation</div><br><div>- Capping occurs in the nucleus as RNA is being transcribed; functions as protection against degradation by cellular exonucleases, and allows it to exit the nucleus</div><br><div><img src="176f24005fb3de8beb99c3579760d3bf.webp"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://bio.libretexts.org/Courses/Prince_Georges_Community_College/PGCC_Microbiology/09%3A_Microbial_Genetics/9.03%3A_RNA_Transcription/9.3A%3A_mRNA_Processing">Libretexts</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY-SA 4.0</a></span></i><br></div>
```
Depois:
```html
<div>- Occurs in 2 stages, adding GTP, then methylation</div><br><div>- Capping occurs in the nucleus as RNA is being transcribed; functions as protection against degradation by cellular exonucleases, and allows it to exit the nucleus</div><br><div><img style="width:100%;max-width:700px;height:auto" src="176f24005fb3de8beb99c3579760d3bf.webp">
```

## polya — fonte 1467927083137

**Text** — negrito/sublinhado tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual

Antes:
```html
<div><div><div>One <i>post-transcriptional modification</i> of mRNA is the addition of a(n) {{c1::<b>poly-A tail</b>}} at the <b>3' end</b> </div></div></div>
```
Depois:
```html
<div><div><div>One <i>post-transcriptional modification</i> of mRNA is the addition of a(n) {{c1::poly-A tail}} at the <b>3' end</b> </div></div></div>
```

**Extra** — Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); quando há extra_add, uma linha da aula acrescentada sem apagar o original

Antes:
```html
<div>- Synthesized by poly-A polymerase in the nucleus</div><div> </div><div>- <b>Protects mRNA from degradation within the cytoplasm</b> after it exits the nucleus</div><div> </div><div><img src="5fdc88ff93e546b8a0e495668704e941.webp"></div><div><i><span style="font-size: 10pt;">Photo credit: <a href="https://openstax.org/books/biology-2e/pages/15-4-rna-processing-in-eukaryotes">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i><br></div>
```
Depois:
```html
<div>- Synthesized by poly-A polymerase in the nucleus</div><div> </div><div>- <b>Protects mRNA from degradation within the cytoplasm</b> after it exits the nucleus</div><div> </div><div><img style="width:100%;max-width:700px;height:auto" src="5fdc88ff93e546b8a0e495668704e941.webp"></div>
```

## aauaaa — fonte 1467927099760

**Extra** — Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); quando há extra_add, uma linha da aula acrescentada sem apagar o original

Antes:
```html
This sequence is recognized by endonucleases, which leads to cleavage of RNA at that site; Poly(A) polymerase then binds to this cleavage site and adds ~50-250 nucleotides<br><br>Telomeres are TTAGGG
```
Depois:
```html
This sequence is recognized by endonucleases, which leads to cleavage of RNA at that site; Poly(A) polymerase then binds to this cleavage site and adds ~50-250 nucleotides<br><br>Telomeres are TTAGGG<br><br><img src="bm22-s33.png" style="width:100%;max-width:700px;height:auto">
```

## polya-semmolde — fonte 1467927092663

Sem alteração nos campos de conteúdo.

## doador-aceptor — fonte 1467927145086

**Extra** — Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); quando há extra_add, uma linha da aula acrescentada sem apagar o original

Antes:
```html
<img src="c5c06b904b1fd8185cc5f758e3ec8b9e.webp" width="666"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1158965/full">Hussain et al.</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, via Frontiers in Plant Science</span></i>
```
Depois:
```html
<img style="width:100%;max-width:700px;height:auto" src="c5c06b904b1fd8185cc5f758e3ec8b9e.webp">
```

## alternativo — fonte 1467927153960

**Extra** — Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); quando há extra_add, uma linha da aula acrescentada sem apagar o original

Antes:
```html
<div>Allows for <b>multiple, different proteins</b> to be generated from a <b>single gene</b></div><div><b> </b></div><div><img src="8b6307722287a1c6b0854f8539e98433.webp" width="772"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://en.wikipedia.org/wiki/File:DNA_alternative_splicing.gif">National Human Genome Research Institute</a>, <a href="https://creativecommons.org/licenses/by/3.0">CC BY 3.0</a>, via Wikimedia Commons</span></i><br></div>
```
Depois:
```html
<div>Allows for <b>multiple, different proteins</b> to be generated from a <b>single gene</b></div><div><b> </b></div><div><img style="width:100%;max-width:700px;height:auto" src="8b6307722287a1c6b0854f8539e98433.webp"><br><br>α-tropomyosin differs between striated and smooth muscle.
```

## sh-1792082056911 — fonte 1467833832000

Sem alteração nos campos de conteúdo.

## sh-1792082056485 — fonte 1467833839824

Sem alteração nos campos de conteúdo.

## sh-1792082057314 — fonte 1467833846822

Sem alteração nos campos de conteúdo.

## sh-1794534570706 — fonte 1467771928859

**Text** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
<div><div><div><div>{{c1::<b>RNA</b>}}<b> polymerase</b> <u>does not have to</u> see a <b>RNA primer</b> to bind</div><div></div></div></div></div>
```
Depois:
```html
<div><div><div><div>{{c1::RNA}}<b> polymerase</b> <u>does not have to</u> see a <b>RNA primer</b> to bind</div><div></div></div></div></div>
```

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
Binds to promoter regions and requires transcription factors<br><br><div><img src="d639fd185ff75795aa8b3607a0e6b7e8.jpg"><br></div><div><span style="font-size: 10pt;"><em>Photo credit: pixabay [<a href="https://pixabay.com/vectors/diagram-dna-biology-labeled-41531/">Diagram Dna Biology - Free vector graphic on Pixabay</a>]</em></span></div>
```
Depois:
```html
Binds to promoter regions and requires transcription factors<br><br><div><img style="width:100%;max-width:700px;height:auto" src="d639fd185ff75795aa8b3607a0e6b7e8.jpg"><br></div>
```

## sh-1791627547602 — fonte 1467833651277

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
<img src="bed5603ace0425e3af14f71f2049e93e.webp"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://openstax.org/books/biology-2e/pages/16-4-eukaryotic-transcription-gene-regulation">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i>
```
Depois:
```html
<img src="bed5603ace0425e3af14f71f2049e93e.webp"><br><br>- RNA polymerase II cannot recognize the promoter by itself
```

## sh-1791627548153 — fonte 1467833654903

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
<div>- TATA (Hogness) is located approximately 25 bases upstream, CAAT is located 70-80 bases upstream</div><div> </div><div>- These regions of weak A::T bonds are where RNA polymerase binds (easy to open up vs stronger G:::C bonds)</div><br><div><img alt="File:TATA box description.png" src="e93ff6c84d5e616c0078dcc0a3c6e8f4.webp"></div><div><img src="197d2a50cc2b0c8f39bf6395537f2b9d.webp"><br></div><div><span style="font-size: 10pt;"><i>Photo credit: <a href="https://commons.wikimedia.org/wiki/File:TATA_box_description.png">Luttysar</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons</i></span></div><div><span style="font-size: 10pt;"><i>(TBP = TATA Binding Protein)</i></span></div><div> </div>
```
Depois:
```html
<div>- TATA (Hogness) is located approximately 25 bases upstream, CAAT is located 70-80 bases upstream</div><div> </div><div>- These regions of weak A::T bonds are where RNA polymerase binds (easy to open up vs stronger G:::C bonds)</div><br><div><img alt="File:TATA box description.png" src="e93ff6c84d5e616c0078dcc0a3c6e8f4.webp"></div><div><img src="197d2a50cc2b0c8f39bf6395537f2b9d.webp"><br></div>
```

## sh-1794534572283 — fonte 1467771934972

Sem alteração nos campos de conteúdo.

## sh-1792786395007 — fonte 1467833424428

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
Also called <b>hairpin loop</b> or <b>hairpin<br></b><br><img src="82d703231c170be8755e4b7085e6de81.webp" width="440"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://en.wikipedia.org/wiki/Stem-loop#/media/File:Stem-loop.svg">Sakurambo</a>, <a href="https://creativecommons.org/licenses/by/4.0">CC BY 4.0</a>, via Wikimedia Commons</span></i>
```
Depois:
```html
Also called <b>hairpin loop</b> or <b>hairpin<br></b><br><img src="82d703231c170be8755e4b7085e6de81.webp" style="display:block;width:100%;max-width:1050px;height:auto!important;max-height:none!important;margin:18px auto"><br><br>In attenuation this hairpin sits in the leader RNA, and with high tryptophan it ends transcription before the trp genes.
```

## sh-1791664580289 — fonte 1520972924816

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
Example is bacterial lac operon (<i>E. coli</i> lactose metabolism machinery)
```
Depois:
```html
Example is bacterial lac operon (<i>E. coli</i> lactose metabolism machinery)<br><br>- Each coding region has its own start and stop codons
```
