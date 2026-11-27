# UC07 completa com profundidade — ponto de retomada (22/10/2026, interrompido por limite de uso)

## Feito
- Fontes lidas por inteiro: apostila guia (7 aulas), 4 transcrições (tronco, nervos cranianos, cerebelo, medula),
  slides do Drive (Gerson aula 1 e 2, Comunicação celular, Base do encéfalo prática, Monitoria coluna/medula).
  Texto extraído em `fontes/` (inclui `machado.txt` 340 p., `gaka.txt` = resumo manuscrito OCR ruim; `monitoria.txt` = mesma apostila guia).
  `UC07-NEUROANATO-*.txt` é só imagem: não conta como menção textual.
- Export do deck vivo: `uc07-vivo.json` (366 notas, TODAS suspensas: dá para reorganizar sem perder estudo).
- Acervos para busca local: `anking-neuro.json` (5.911), `anking-extra.json` (6.968 embrio/histo/fisio), `referencias.json` (25.396; inclui
  Kenhub 7.604 e “Neuroanatomia Funcional - Machado” 443 notas Q/A de baixa qualidade).
- Ferramentas: `busca.py "rótulo=termo|alt&e"` e `cobertura.py termos.json` (termo citado × texto dos cards da aula).
- Aula 01: só 18/54 termos citados têm card (`termos-aula01.json`). AnKing tem: neurulação (notocorda→placa neural 1479351739996,
  crista 1479351752030), vesículas (1479351764606/781052/788638/830944/815852), derivados das cavidades (1479351825915/805802),
  glia (Schwann 1479430497815, oligo 1479430428553, micróglia 1479430563185), Ranvier/saltatória 1479430507738.

## Decisões já tomadas
- “Mencionado” = texto da apostila guia + transcrições + slides do Drive. Machado = bibliografia (profundidade/Extra e extras
  “extremamente importantes”). GaKa só onde não há outra fonte (irrigação, límbico).
- Medula: seguir a regra da aula/apostila (+2 de C2/C3 a T10; T11–T12 → lombares; L1 → sacrais; L2 → coccígeo), não a tabela da monitoria.
- Dermátomos/miótomos da aula 02 não aparecem nas fontes: avaliar (marcos C4/C6/T4/T10/L4/L5/S1 = extremamente importante; miótomos → reserva com motivo).
- Nomes de deck têm contagem no nome “(n|n|n)”: resolver o deck-alvo pelo deckName de um card existente da aula.
- Gate: reaproveitar `gates.profundidade/revisao_raciocinio/autorais_com_motivo` com plano montado (entries = novas, compartilhados = notas mantidas).
- Formato UC07 (MEMORY §15): `NEBLI UC07 AnKing v1`, PT, sujeito em negrito + resposta em negrito, figura Kenhub no Extra, AnKing traduzido com as mesmas lacunas.

## Comentários UC07 pendentes (9)
1792328896320 (ramo lateral do ramo posterior “mt zuado”), 1792339386764 (função do I “mt bobo”), 1792344677325 (falta organizador do córtex
cerebelar), 1792588686986 (imagem errada dorsiflexão), 1792588687006 (gânglio vestibular “mt ruim”), 1792588687018/019/021/023 (imagens do cerebelo).

## Próximo passo
Aula 01 → 13: lista de itens textuais por aula (estimativa ~250 cards novos), busca AnKing → Kenhub → autoral PT, mapa-de-profundidade
por aula, instalar suspenso num lote por aula, renderizar (`python -m nebli.kenhub.render`), corrigir os 9 comentários, revisão com raciocínio.
