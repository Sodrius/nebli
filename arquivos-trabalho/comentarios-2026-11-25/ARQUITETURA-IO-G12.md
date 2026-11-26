# Arquitetura do IO com nome completo e contexto (G12, 25/11)

Pedidos de Davi: 1792696998307 (plexo corioide do quarto ventrículo) e 1792572870679 (qualificador de volta em todos os clozes do Kenhub).

**O que mudou**
- `nebli/kenhub/mascara.py`: `overlays(..., contexto="do quarto ventrículo")`. `nome_pt` é o nome completo. Verso: caixa com o nome completo. Frente: na caixa da seta, `_____ do quarto ventrículo` (lacuna + qualificador visível). Sem `contexto` nada muda (frente só com seta, saída idêntica). Ponta dada é mantida; se as duas caixas não couberem na cauda dada, `replanejar_mantendo_ponta` gira/alonga a cauda sem mover a ponta. Funções novas: `texto_frente`, `nucleo_de`.
- `nebli/kenhub/io_contexto.py` e `io_contexto.json` (73 nids: núcleo, contexto, nome completo, ponta/cauda): `gerar(campos, midia_dir, nome, contexto)` devolve Nome PT, MascaraP, MascaraR (arquivos `coment2511-io-<slug>-<hash>-q|r.png`), com o nome antigo em Sinonimos; lê a seta da máscara anterior (`seta_da_mascara`, confere com a ponta de `meta` ao pixel). Esquema do modelo intacto (sem campo novo, sem sync completo).
- `nebli/nomes_anatomicos.py`: `nome_minimo` não encurta nome registrado no JSON (senão o gate de nomenclatura reprovaria o nome completo). `renomear.renomear` aceita `contexto`.

**Como o próximo deck usa**: decidir núcleo/contexto só quando o qualificador desambigua; acrescentar a entrada em `io_contexto.json`; chamar `io_contexto.gerar` (ou `renomear(..., contexto=)`); gravar os três campos pelo caminho normal de escrita.

**Teste**: `python3 -m unittest nebli.tests.test_kenhub_io_contexto nebli.tests.test_nomes_anatomicos` (11 testes, passam): espia `_rotulo` e confere que a frente tem o contexto e não o núcleo, o verso tem o nome completo, ponta mantida, seta relida, registro consistente.

**Limitações**
- 3 IO (1794421451776, 1794421452012, 1794421452013) têm figura-base já composta sem verde: só Nome PT em similares; máscara nova exige a figura Kenhub original.
- Texto da caixa tem a fonte de sempre (≈13 px a 390 px de largura); caixas de contexto quebram em 2 linhas.
- Cards de TEXTO do Kenhub (clozes não IO, AnKing traduzido) com o mesmo problema não foram varridos: tarefa do principal.
- Funículo anterior (1792329755437, 1792697132916): a ponta herdada cai na fissura/topo do verde, não no funículo; conferir se a seta antiga estava errada antes de aplicar.
- Fora de escopo e não inventariado por falta de fonte do qualificador: núcleos talâmicos sem sinônimo oficial (ventral lateral, mediodorsal etc.).
