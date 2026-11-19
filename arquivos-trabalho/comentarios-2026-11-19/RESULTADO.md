# Comentários e oclusões de imagem — 19/11/2026

**87 notas tiveram todas as marcações resolvidas e 63 continuam em aberto.** A corrida abriu com 148 notas e incorporou mais duas marcações encontradas durante a conferência. Foram tratadas 93 notas, incluindo seis com correção parcial. Foram instalados seis cards e acrescentadas duas associações. O Anki confirmou a sincronização.

## Oclusões de imagem

- O inventário de 10.514 cards encontrou 322 arquivos ausentes que afetavam 206 cards. As 322 máscaras foram recuperadas após comparação SHA-256 entre lixeira e artefato de origem. Outras 1.951 referências tinham maiúsculas diferentes do nome real. A escrita de referências alcançou 1.195 notas.
- A auditoria final identificou **zero referência de imagem ou máscara ausente** nos campos de IO. Oito cards de reconhecimento por imagem e enunciado têm 16 campos de máscara intencionalmente vazios.
- A amostra de sete cards produziu 28 renders das frentes e versos a 390 e 1280 px. O revisor conferiu as 412 máscaras dos 206 cards com ausência real contra as dimensões da respectiva base e abriu os IOs do oculomotor, seio petroso superior e seio transverso.
- A correção anatômica moveu a ponta da seta do núcleo espinal do acessório para a estrutura em verde e melhorou o rótulo da área vestibular. O ligamento gastrocólico passou a usar a peça da lâmina 11, com seu alfinete verde. O recesso subfrênico ganhou o lado direito e a relação entre fígado e diafragma.
- O instalador do Kenhub usa nomes em minúsculas para máscaras novas e confere o nome devolvido pelo Anki. O renderizador local rejeita referências que só resolvem por diferença de caixa. A remoção das máscaras foi comprovada. A operação que ocasionou a remoção permanece indeterminada.

## Correção dos comentários

- 71 comandos foram removidos após conferência das respectivas dimensões. Foram registradas 15 alterações em cópias AnKing, com os campos vivos de antes e depois em `RELATORIO-ANKING-CORRECOES.json`.
- Junqueira sustentou a tabela das glândulas salivares. Abbas sustentou o card separado de Tfh. Os três modelos hepáticos ganharam comparação por fluxo e frentes próprias. O avulso existente sobre a zona 3 continuou cobrindo o ácino. Os novos cards de ELISA recuperam o anticorpo primário do formato direto e o secundário do indireto. O formato sanduíche e a conversão do substrato já tinham frentes.
- A busca por GLUT encontrou os cinco transportadores em frentes vivas. Anatomia dos ductos pancreáticos ganhou as associações do principal e do acessório à embriologia, sem copiar as notas.
- A varredura mecânica cobriu 4.844 CIDs, com irmãos, suspensos e notas associadas. Avaliou referências de mídia, presença de destaque visível, hífen no início do Extra e ocorrência do índice de cloze. Os sinais indicam candidatos à revisão editorial.
- O Revisor Mestre fez um parecer independente de oclusão e três pareceres editoriais. Os 49 achados editoriais e suas decisões estão nos fechos dos lotes. Quatro casos rotulados foram registrados. Três eventos de X de 18/11 conferem pelo hash com a versão corrigida em 17/11. O conjunto cego segue sem nova medição.
- Foram conferidos 1.316 cartões preexistentes. Todos conservaram identificador, nota, deck, índice, bandeira e estado de agendamento. Testes de mídia, comentários e revisão de feedback passaram (12). O gate da rodada marcou 10/11; faltam diagnósticos concluídos em parte das notas ainda abertas.
- Tabs seguem com geração pausada a pedido de Davi. A abertura não apontou Tab ruim ativo.

## Pendências

Das 63 notas, 30 têm comando de imagem ativo e 13 estão em frentes registradas com outro executor. Entre as demais solicitações há auditorias editoriais de deck inteiro, respostas ainda ambíguas e propostas que precisam de fonte ou render mais preciso. A bandeira vermelha remanescente continua registrada por ausência de histórico confiável da cor anterior. A relação completa, com o motivo de cada item, está em `pendencias-reais.json`.

Os campos reapurados por nota estão em `RODADA.json`. Os pareceres e métricas estão na pasta desta rodada. [Memória de aprendizado](../../flashcards/projeto/APRENDIZADO-COMENTARIOS.md)
