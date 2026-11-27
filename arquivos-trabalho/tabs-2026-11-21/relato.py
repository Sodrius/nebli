"""Fecha o relato da rodada com os números da auditoria viva."""
from collections import Counter

from publicar import folder, read

r = read(folder / "resultado.json")
proof = r["antigos_por_prova"]
refinement = read(folder / "refinamentos.json")
refined = len(refinement.get("publicados", []))
sample_count = r["pares_na_amostra_consultiva"]
applied_sample_count = r["pares_publicados_na_amostra_consultiva"]
fmt = lambda number: f"{number:,}".replace(",", ".")
status = f"{fmt(r['pendencias_auditadas'])} pendências geráveis"
body = f"""# Tabs do NEBLI em 21/11/2026

Foram publicados **{fmt(r['publicados'])} Tabs** na base usada pelo complemento do Anki. A fila de pendências teve **{fmt(r['faltantes_publicados'])}** publicações. Na auditoria de abertura, havia 755 cards sem texto utilizável e 408 cujos campos tinham mudado desde a geração do Tab.

Foram substituídos **{fmt(r['antigos_substituidos'])} Tabs antigos válidos**, começando por {proof.get('P4', 0)} da P4 da UC03 e seguindo para {proof.get('P3', 0)} da P3. Os Tabs desatualizados da P4 entraram na fila de pendências.

## Conferência

- A auditoria final cobriu **{fmt(r['total_vivo_auditado'])} cards** e encontrou **{status}**. Há {r['irmaos_sem_cloze']} irmãos sem lacuna própria.
- A base viva confirmou {fmt(r['confirmados_na_base'])} versões publicadas e {fmt(r['com_fontes'])} rodapés com referências. {r['com_figura']} Tabs têm figura vinculada ao hash atual.
- A revisão independente julgou {sample_count} pares de card e Tab, dos quais {applied_sample_count} foram publicados. A leitura foi por amostra e por casos com problema identificado. A validação estrutural e o readback cobriram o lote inteiro.
- A verificação final refinou {refined} Tabs já contabilizados, com referências mais específicas e correções de formulação nos exemplos e em cards relacionados.
- Passaram 27 testes existentes de explicações, contexto do Tab e rótulos de deck.

A geração usou o padrão aprovado de 20/11, com abertura na resposta exata, desenvolvimento do mecanismo ou da relação concreta, negritos curtos e um aprofundamento lateral no último parágrafo. A rodada gravou a base local do complemento do Anki. A cópia inicial está em `backup-antes.sqlite`.

[Exemplos sorteados](EXEMPLOS.md) · [Métricas auditadas](resultado.json) · [Recibo de publicação](publicados.json) · [Recibo dos refinamentos](refinamentos.json) · [Parecer da amostra](revisor-mestre-parecer.json)
"""
(folder / "RESULTADO.md").write_text(body)
