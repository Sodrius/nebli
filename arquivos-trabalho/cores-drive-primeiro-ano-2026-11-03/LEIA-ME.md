# Pastas das aulas do primeiro ano — 03/11/2026

`aulas.csv` contém as 179 pastas de aula encontradas sob `A - Primeiro ano (2026)`, com link, identificador, presença de deck próprio no Anki, cor solicitada e data conhecida da Turma B.

Critério: preto = há deck identificável para a aula na árvore `NEBLI`; vermelho = não há deck próprio. Cards relacionados em decks temáticos ou de prova não mudam a classificação, pois não comprovam um deck da aula. Unidades sem pasta de aula na raiz não podem ser coloridas por este inventário; a UC16 é um caso e tem oito aulas no cronograma, sem deck vivo correspondente.

O conector atual do Google Drive não expõe a alteração de cor de pastas. Nenhuma cor foi modificada. `aplicar_cores.gs` é um lote preparado para rodar na conta Google que tem acesso de edição às pastas. Ele consulta a paleta de cores do Drive, escolhe as cores suportadas mais próximas de preto e vermelho, atualiza as 179 pastas, confere a resposta da API e registra falhas. O arquivo `appsscript.json` contém os escopos necessários. A execução exige criar um projeto em script.google.com, colar os dois arquivos (habilitando a visualização do manifesto nas configurações) e executar `aplicarCoresPrimeiroAno`.

Fontes das datas: cronogramas da UC01/UC02, `banco/aulas_uc03.yml` (P3/P4 provisórias), PDF oficial da UC07 Turma B no Drive, `cronogramas/digestorio-uc8-med5043-2026.md` e PDF oficial da UC19 Turma B. Uma data agendada não prova presença individual.
