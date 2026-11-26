# Passo único de imagens (rodada 25/11, modo econômico)

Entrada: `img-lote-<X>.json` (nid, fala, campos já propostos). Saída: `propostas-Z-<X>.json` com **uma proposta completa por nid**: copie a proposta existente do arquivo indicado em `arquivo_proposta` (mesmos campos, revisao_feedback, causa etc.) e só acrescente/troque a figura em `campos` (Extra, ou Imagem/MascaraP/MascaraR em IO), ponha "imagem" em `comandos`, `comandos_evidencias.imagem = {"motivo": ≥30 car., "inspecao": "o que vi na figura aberta: alvo, rótulos, legível a 390 px", "layout_alterado": bool}` e ajuste `estado` (corrigido, ou pendente com as fontes olhadas). Não escreva no Anki. Regras em CARTILHA.md (seção Imagem e IO) — não leia mais nada longo.

Fontes, nesta ordem, gastando pouco:
1. AnKing original da mesma nota (campo de imagem do original: `A('findNotes', query='"deck:Referências*" ankihub_id:<id>')` ou mesmo texto) e figuras já na coleção (`~/Library/Application Support/Anki2/User 1/collection.media`) que outro card do mesmo tema usa.
2. Kenhub: `python3 -m nebli.kenhub.atlas_rotulado buscar <termo>`, `~/NEBLI-privado/kenhub/`.
3. Livros em PDF: `/Users/davisousa/NEBLI/.cache/fontes/UC03/30758e5a225f-Robbins - Bases Patológicas das Doenças.pdf`, `.../UC03/102921360d27-Abbas - Imunologia Básica.pdf`, `.../UC08/88289e49f6f8-Moore - Anatomia Orientada para a Clínica.pdf`; ache a legenda com PyMuPDF (`/usr/bin/python3`, page.search_for) e renderize só o painel (clip) a 300 dpi para `img/coment2511-<slug>.png`.
4. Lâminas das corridas `arquivos-trabalho/deck-aula-*` (png/pdf).
Abra com Read só a figura que vai propor (≤ 2 tentativas por card). “Aumentar imagem” = recorte mais focal ou arquivo maior; “uma do lado da outra” = tabela 2 colunas a 50%. IO “seta errada”: regenere com `nebli.kenhub.mascara`/`nebli/kenhub/io_contexto.py` com a ponta dentro da área verde e abra a montagem. Bandeira vermelha sem fala (1792345648666): procure o defeito visível (figura/máscara/comentário) e corrija.
Ao fim: `python3 arquivos-trabalho/comentarios-2026-11-25/conferir_rf.py Z-<X>` (da raiz /Users/davisousa/NEBLI) = ok. Resposta em 4 linhas: corrigidos, pendentes, figuras novas.
