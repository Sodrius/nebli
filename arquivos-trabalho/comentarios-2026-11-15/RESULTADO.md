# Rodada de comentários 15–16/11 — resultado

Pedido de Davi (15/11): “roda corrigindo todos os comentários / Observa bem os exemplares anteriores e cadastra esses como novos, o que for bom e ruim / quero qualidade / ajusta o que falei dos comentários no kenhub também, é importante”. Em 16/11: “os de imuno da p4 pode deixar, tem outra conversa arrumando”.

## Contagens
- 114 pendências (108 na abertura + 6 da Imunologia 67 que chegaram depois).
- **84 corrigidas no Anki**, com backup (`backup-antes-escrita.json`) e a rodada marcada nos comentários (CORRIGIDO/VISTO 16/11).
- **17 da Imunologia** (45, 49, 64, 67, mais o pedido de card de citocinas feito num card da 60): deixadas para a outra conversa, como Davi pediu.
- **13 com figura pendente** (texto corrigido quando havia o que corrigir): embolia gasosa, circulação colateral, organizador dos espaços meníngeos, HPV (a figura já mostra o alvo; perguntar o que faltou) e nove da UC08 (papilas valadas, mioepitelial, mesotélio, lácteo, ligamento esplenorrenal, fundo da vesícula, somatostatina, LPS, ácino hepático). **O card do ácino hepático tem erro de conteúdo** (“drained by a bile duct”): conferir antes.
- 4 notas novas pedidas em comentário, com a anterior preservada: organizador de componentes do CRISPR, organizador do CRISPR passo a passo (aula 54), fissuras do cerebelo (AN03) e H1 × H2 (UC08 Secreção gástrica).
- Aula 06 (UC07): 12 IO do Kenhub trazidos da referência para o deck (seios occipital, cavernoso, petrosos, esfenoparietal, veia cerebral magna, veias cerebrais superiores, abertura lateral, cisternas quiasmática, interpeduncular, quadrigeminal e pré-pontina), mais a artéria meníngea média associada; ordem da aula refeita (93 posições). Os seis cards de percurso dos seios deixaram de repetir a mesma figura.
- **Similares:** hífen no início das linhas do verso tirado de 1.287 cards autorais (fora a Imunologia); backup em `hifen-backup.json`.
- **Comentário embaixo dos IO (Kenhub):** 639 IO do NEBLI gravados e conferidos (`io_comentario verificar --escopo nebli`: 0 fora do padrão). Os 448 IO da referência do Kenhub e os 217 IO Enhanced do NEBLI estão gerados e esperando o Anki liberar (outra sessão escrevendo). Os 5.665 cards de identificação da referência do Kenhub estão em geração.

## Aprendizados (positivos e negativos), já no MODELOS-AUTORAL
- **Positivo (edição de Davi):** 1793784423639 e 1794245993191 mostram o negrito que ele quer. Fica só na palavra que discrimina, e essa palavra pode ser a lacuna c2, o que faz o organizador ser cobrado nos dois sentidos. Viraram Modelo §T4 e regra C1.
- **Positivo:** 1793984255474 (“explica processo e lembra nome importante”) virou Modelo §T1. O HBV 1792753611767 virou exemplar de verso que explica o porquê do número.
- **Negativo:** verso com hífen (C3, gate `verso_com_hifen`). Organizador com o critério inteiro em negrito (gate `excesso_negrito` por linha). Figura repetida entre cards da aula. Imagem errada por nome de arquivo. IO sem comentário (C3b novo). Em IO, comando de escrita = trocar pelo Kenhub.

## Gates e código
- `qualidade_comentarios.excesso_negrito`: agora também reprova a linha de organizador em negrito. `qualidade_comentarios.verso_com_hifen`: novo, ligado ao gate 7 do v20. Os dois têm teste em `nebli/tests/test_qualidade_comentarios.py`.
- `nebli/io_comentario.py`: gera, aplica e verifica o comentário AnKing dos IO, com gate de forma `problemas()` testado.

## Pendências reais
- Gravar os IO do Kenhub (referência) e os IO Enhanced quando o Anki liberar (`arquivos-trabalho/io-comentario-2026-11-16/tentar.sh` tenta a cada 3 min).
- Gerar e gravar o comentário dos 5.665 cards de identificação da referência do Kenhub (`--escopo referencia`).
- Tabs dos cards reescritos: a geração de Tabs em massa de outra sessão está rodando. Depois que ela terminar, rodar `nebli.explicacoes gerar 'tag:NEBLI::comentarios-2026-11-15' --pendentes`.
- Sync com Davi ocioso; depois `nebli.rodada_comentarios verificar`.
- O deck `UC03::P3::Biologia Molecular (230|84|26)_ok` tem o nome quebrado por uma escrita antiga (contagem dentro do nome). Não mexi; precisa renomear com cuidado.
