# UC03 P4 · Radiologia 84 Princípios da radioterapia: relato (26–27/11/2026)

**Instalado e disponível** (aula nova da P4), em `NEBLI::Primeiro ano::Segundo semestre::UC03::P4::Radiologia::84 Princípios da radioterapia`. Pipeline v21, 16/16 gates antes da instalação.

## Números lidos do Anki vivo
- 89 notas com a tag da aula, 106 cards: 80 notas novas (94 cards) e 9 associadas de outras aulas.
- Notas novas: 72 autorais, 5 AnKing, 2 MCAT e 1 Ankisthesia. Cores dos cards novos: 43 verdes, 33 azuis e 18 rosas.
- Autorais com média de 39,9 palavras (frente + verso), todos com 45 ou menos.
- Clínica: 3% (exemplos que a aula usa: colo uterino anêmico, ovoides, metástase de melanoma).
- 26 notas com figura real: 23 recortes das lâminas e 3 figuras do Robbins (Fig. 9-17, 9-18 e 9-22). Todas foram vistas a 390 px.
- 11 cards suspensos entre as associadas. Vêm de decks antigos em fase suspensa (UC02 BM 12 e UC03 BM 18) e não foram mexidos.

## Por que tantos autorais
O AnKing não tem seção de radioterapia. Foram 106 consultas por item em todos os acervos, mais 6 seções do tema e 29 buscas por palavra-chave (AnKing e Referências Externas). Mesmo assim, só entrou o que ensina algo da aula:
- radiólise da água → •OH;
- •OH como o radical mais danoso;
- reparo da quebra dupla: NHEJ (propensa a erro, ocorre em todo o ciclo) × recombinação homóloga (fiel, depois da fase S);
- linfócito como o leucócito mais radiossensível, e a linfopenia;
- fibrose e pneumonite depois de radiação torácica;
- anemia → hipóxia;
- 1/r²;
- energia de ionização e partícula alfa;
- "do no harm" = não maleficência.

O resto de cada item da aula é autoral, filho de um Modelo, com o REVISAO-AUTORAIS escrito card a card. Por isso a proporção fica longe da régua do Choque e CIVD (51% de AnKing).

## Fontes e planejamento
- **Lâminas:** 137, lidas e vistas uma a uma.
- **Transcrição:** a videoaula assíncrona da turma (66 min) foi transcrita nesta corrida com o Whisper local, em 33 páginas de 2 min.
- **Compilado de veteranos UC3**, p. 582–583. Ele traz um erro: diz que o tumor hipóxico é mais sensível. O deck ensina o certo (o O₂ fixa o dano e a hipóxia dá radiorresistência, ~2,7×).
- **Provas:** a P4 2024 1.9 tem gabarito (radioterapia adjuvante). A P4 2019 2.12 (formas de radioterapia para metástases) não tem gabarito e foi respondida pelas lâminas. A questão de radioproteção da P4 2017 é de outra aula e já está coberta.
- **Bibliografia:** Robbins cap. 9, Lesões produzidas por radiação, p. 431–434, página a página.
- **Resumo de veterano "Tudo de RD":** lido, só cobre imagem.
- **Planejamento:** 174 itens, 107 com card, em [PLANEJAMENTO.md](PLANEJAMENTO.md). Todas as lâminas com conteúdo e todas as páginas da fala têm item ou "repete".

## Busca
- 386 achados decididos:
  - 15 entram;
  - 196 são de outra aula (onde o assunto mora);
  - 107 são clínica;
  - 58 não têm relação com a aula.
- 30 HY das seções decididos.
- Cinco consultas foram reformuladas e a busca semântica foi refeita inteira (nunca editada), porque as primeiras puxavam só ruído sem casa (anatomia de próstata e colo, química do MCAT).

## Revisão
O revisor único (Sonnet) fez três passadas:
- **4 faltas**, todas resolvidas:
  - GTV → PTV;
  - o salto de 5% para 50% (nervo óptico, 50 → 65 Gy);
  - D0 = 37%;
  - morfologia da célula irradiada, que imita câncer: este é item novo na lista, que foi recongelada.
- **51 correções** (22 graves) aplicadas com o texto dele. Entre elas:
  - uma contradição interna (o au-btv dizia que tecido proliferativo resiste);
  - TD "whole organ" × um terço do encéfalo;
  - lacunas com sinônimos;
  - 6 figuras recortadas de novo.
- 64 autorais julgados "explica", com o trecho literal do porquê.
- **Formatação final:** conferente independente aprovou 72/72 depois de a figura do tecido de origem ganhar rótulos nas curvas; 17/17 gates com o Anki.

## Mudanças no pipeline (com teste)
- **Gate 10:** a dose (Gy) não conta como clínica em aula de radioterapia, como já valia para a farmacologia. Tratamento e paciente continuam contando. Teste em `test_gates_v20`.
- **Gate 13, motivo "clinica":** passou a reconhecer vocabulário clínico em português, porque o Osler é todo em PT, além de "disease", "indications" e "exam". Teste em `test_gates_v21`.
- **Gate 13, nota de acervo só com imagem:** deixou de ser tratada como "fora do índice". Teste em `test_gates_v21`.

## Pendências
- Tabs pausados (F-20261119-CLAUDE-01).
- Cores do Drive: pendente, porque falta autorizar a API do Google Drive com a conta pessoal.
- Sync não feito.
- Revisor Mestre F01 não rodado (é consultivo).
- Mantive três cópias de acervo que o revisor sugeriu suspender (energia de ionização, alfa = hélio, 1/r²). Ficam rosa e servem de base física; é decisão de Davi se quer suspender.
