# Retomada da 85 — complemento pela busca ampla (27/11, parado antes de instalar)

Davi fechou o computador. Nada foi escrito no Anki nesta rodada. O deck vivo continua o da refação de 27/11 de manhã.

## Feito
- Leitura obrigatória refeita e registrada (`nebli.leitura registrar`).
- `nebli.semantica sugerir`: 91 seções; as 70 que faltavam foram lidas com `secoes` e declaradas em `busca/varredura-anking.json` (gate s1 verde).
- `busca/decisoes.json`: 800 achados exigidos, todos decididos (backup em `decisoes.antes-ampliar.json`). As 42 “outra-aula” com sim ≥ 0,78 foram revistas.
- 79 achados entram (2 saíram depois como Only_Step_2): `AMPLIAR` no `spec.py` (backup `spec.antes-ampliar.py`). São 41 cópias novas `ak-amp-*` e 38 associadas `sh()` puxadas. Os ajustes de forma e figura e os motivos do relatório AnKing estão em `ampliar-ajustes.json`.
- Varredura espelhada para o gate 5. O material de trabalho (tabela, regras de motivo, lista de entrada) está em `busca/ampliar-27b/`.
- Gate 13 verde. No último build os gates 7/8/9 e o relatório AnKing estavam sendo corrigidos. Último build rodando: conferir de novo.

## Próximo passo
1. `cd <corrida> && python3 build.py`; `/usr/bin/python3 -m nebli.layout_imagens <corrida>`; `python3 -m nebli.gates <corrida> --sem-anki`. Fechar o que restar dos gates 5/7/8/9 e do relatório AnKing.
2. Revisor único, passada 6 (Sonnet, `config/revisor-unico.md`): só os cards novos e alterados. Conferir se algum autoral passou a repetir AnKing novo; se repetir, retirar com `NEBLI::retirado::*`. Depois atualizar `revisao.json` com o `plan_hash_final`.
3. Instalar com `python3 apply.py`, numa janela curta, com Davi ocioso. Depois: gates com Anki, `conferencia-final.json`, RELATO e ESTADO-ATUAL.

## Problema da trava nova (relatar a Davi)
- **Falso positivo em `outra-aula` ≥ 0,78.** Cards fora do tema achados por item da aula, sem motivo fechado que os deixe fora, entram à força como rosa. Exemplos: telófase (1554046202726, 0,81), A-T com 2 pontes de H (1554350082068), BRCA1 no cromossomo 17 e BRCA2 no 13, carcinoma anaplásico de tireoide (1585400293499), p53 no endométrio (1463172506951), SSB (1467771793359), 2 Osler clínicos. Estão marcados “forçado pela trava ≥0,78” no `alvo` do spec.
- **`nao-relacionado` quase nunca passa.** O texto da aula é enorme, então qualquer card divide ≥ 2 radicais com ele (ex.: “Type I error = false positive”). Para card sem relação sobra só `outra-aula:<deck da mesma disciplina>`, o que é um rótulo aproximado.
- **O `sugerir` puxa seções laterais.** Exemplos: Bootcamp Apoptotic_Pathways com corpos de psamoma, Breast/Endometrial cancer, lúpus por fármaco. Isso gera centenas de decisões sem ganho.
