# UC07 preparação para a prova — retomar aqui (parado em 16/11 por limite de uso)

Regra: REGRAS-UC07 § "Preparação para a prova" (F-20261116-CLAUDE-02). Nada foi escrito no Anki ainda.

Feito:
- Decisões de Davi registradas (FEEDBACKS, REGRAS-UC07, ESTADO reservado, memória).
- `inventario.json`: snapshot de todas as notas Kenhub neuro (ref 1.806, UC07 1.125, reserva 610). Ref IO: 255 novas para a UC07, 130 já com cópia, 4 mesma estrutura com outra figura; reserva 27 novas. Frases do Kenhub: ~1.350 a trazer (68 já na UC07).
- Fontes em `fontes/` (provas 2023, com gabarito, antiga, P1 2025 comentada, exercícios OCR, apostila guia, manuscrita, GaKa, monitorias, base do encéfalo; `extrair_vet.py` extraindo Monitoria Resumo Geral, Resumos Sis Nervoso, Neuroanato_251109, Monitoria 2 — conferir `extrair_vet.log`).
- `lista-provas-exercicios.md`: todas as questões lidas, com o que exigem e aula dona, mais as estruturas das mesas da prática.

Próximos passos:
1. Cruzamento nome de estrutura (Nome PT + Sinonimos) × fontes → conjunto "cobrado".
2. Migrar (mover nota, como a AN06 em 16/11) IO e frases do Kenhub neuro para a UC07: 01 Intro→A01; Medula/Dermátomos/Vias→03::01; Tronco→03::02; Nervos cranianos/gustação→03::03; Cerebelo→03::04; Diencéfalo/hipófise→04::01; Telencéfalo/hipocampo→04::02; NB→04::03; Vascularização→04::04; Meninges/seios→06::01; Ventrículos→06::03; Líquor→06::04; Cortes→novo 07 Cortes seriados; SNA→novo Fisiologia::05 Sistemas neurovegetativos.
3. Liberar o cobrado (sem tocar suspensões pessoais de Davi nem `retirado`); suspender o resto; cores IO verde / AnKing azul / autoral e frase rosa.
4. Cards para itens da lista sem card (AnKing primeiro; autoral filho de modelo); F02/F05 via AnKing + associação aos decks UC01 Fisio 19/23.
5. Organizadores com > 3 lacunas → várias notas (antiga suspensa).
6. Comentário PT em todo IO da UC07 (fato que nenhum card cobre; adaptar `nebli/io_comentario.py` com prompt PT) — substitui o EN.
7. Template do `NEBLI Kenhub IO v1`: verso só imagem grande + comentário, sem rolar.
8. Revisor, render, gates, escrita em janelas curtas por `escrita()`, relatório fonte→card.
Atenção: outra sessão roda `io_comentario aplicar --escopo kenhub` e Tabs em massa; não escrever em paralelo.

## Feito em 16/11 (segunda parte)
Passos 1–7 aplicados (ver ESTADO-ATUAL). Falta: bandeira dos 6 cards flag:0 (AnKing independente 1794491811142/239/342/343 azul; 594/643 rosa), sync, Tabs dos 28 novos e dos 47 organizadores (`nebli.explicacoes gerar 'tag:NEBLI::uc07::novo-2026-11-16' --pendentes` e `tag:NEBLI::uc07::organizador-dividido-2026-11-16`), busca por significado (`nebli.semantica`) como conferência depois da reindexação.
