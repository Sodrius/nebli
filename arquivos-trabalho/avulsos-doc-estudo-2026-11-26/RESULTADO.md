# Docs de estudo — 26/11: qualidade da leva de 25/11, pedidos novos e imagens

Docs exportado em `docs/` (texto + 11 imagens), comparado com `../avulsos-doc-estudo-2026-11-25/docs` pelo `diff` e pelo md5 das imagens. Novo desde 25/11 na parte de baixo: “montar card de: fases do choque” e a imagem da IA sobre caquexia tumoral (image6). Escrita numa janela; diário `instalacao.jsonl`; revisão card a card em `REVISAO-AUTORAIS.md`; sync feito.

## Leva de 25/11 auditada (28 autorais lidos no vivo)

26 notas editadas, conferidas por releitura:
- **21 com a resposta em negrito dentro do cloze** (regra v21 de 26/11, posterior à leva).
- **5 figuras reais acrescentadas** a conceito visual sem figura: Robbins 7-8 (anaplasia: pleomorfismo, hipercromasia, célula gigante) em 1795667016323; Kenhub oligodendrócito (1795667020020), sistema simpático com os três esplâncnicos e os gânglios (1795667023771), recesso subfrênico (1795667020896), bolsa omental aberta com o forame (1795667021369).
- **3 reescritas:** 1795667016745 (abstração “favor proliferating over producing” → fato do Robbins: perda de diferenciação = anaplasia, marca de malignidade); 1795667026971 (a pista “a surface receptor” entregava “receptor blockade”); 1795667022921 (verso sem “;”).
- 1792141769157 (organizador de contrastes): tabela agente × método × mecanismo no verso, a partir do print da IA (image11).

## Pedidos e imagens, um a um

| Pedido / imagem | Resultado |
|---|---|
| Fases do choque: compensado, progressivo, irreversível | **novo** 1795746079525 (70, verde). O organizador antigo 1794491888736 (nonprogressive…) está suspenso e foi preservado |
| image6 — caquexia tumoral (IA) | 3 dos 4 mecanismos já estavam no organizador 1795724929179; **novo** 1795746080766 (BQ83): ciclo de Cori como gasto de energia |
| Fim do slide da 78 (pendente de 25/11) | quase tudo já coberto (15–20%, grupo 1, não virais, anos de latência, vacina); **novo** 1795746081224: grupos IARC 1 × 2A × 2B (slide p. 47) |
| image3 — Burnet × Prehn × Schreiber (IA, francês) | vigilância e imunoedição já cobertas em 81; **novo** 1795746082140: imunoestimulação de Prehn (lâmina “Immunomodulation of Tumor Growth”) |
| image4 — B7–CD28 × CD40–CD40L | já coberto: o verso de 1791625431258 separa os dois pares |
| image11 — tabela de contrastes | tabela no verso de 1792141769157 (deck 56, suspenso) |
| image2 — estreptococos; image7 — pregas umbilicais | já incorporadas em 25/11 (1792065944376; 1795667021746) |
| image5, image8, image9 — lóbulo clássico/portal/ácino | **pendente**: todas as notas do fígado na aula BC10 estão na rodada de comentários do Codex (aberta 26/11). Destino previsto: image8 (zonas) em 1792659607326 no lugar da figura repetida do organizador; image5 no organizador 1795111511021; image9 em 1795111511372 |
| Pregas × fossas em ordem (1795667022121) | **pendente de figura**: a figura do Docs já está no card das origens e o acervo Kenhub não tem as fossas rotuladas |
| 81 Imunologia dos tumores, reescrever o deck | **não feito**: é rodada própria de deck inteiro, e o Codex tem 48 itens abertos nesse deck |

## Skills

- `correcao-de-comentarios` reescrita (16 → 9 KB) em torno do exemplar por família: diagnóstico escrito uma vez por família (`familias.json` + `python3 -m nebli.rodada_comentarios familias`, com teste), card corrigido copiando a estrutura do Modelo e conferido lado a lado, erro vira Anti da família no MODELOS, orçamento de token explícito. Mesma versão em `skills/` e no Codex.
- `complementar-deck`: diff com a rodada anterior, destino obrigatório de cada imagem (figura → card; print de IA → conteúdo; organizativa → motivo), aula de destino pela nota-âncora, nota nova permitida em deck com rodada alheia (só as notas dela ficam intocadas), auditoria da leva anterior pelo lint v21, molde `aplicar.py`.
