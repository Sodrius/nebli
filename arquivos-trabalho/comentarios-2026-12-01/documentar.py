from pathlib import Path
import json,hashlib,shutil
R=Path(__file__).resolve().parents[2]; P=Path(__file__).resolve().parent
A=R/'arquivo/2026-12-01-comentarios'; A.mkdir(exist_ok=True)
p=R/'flashcards/projeto/MODELOS-AUTORAL.md'
if not (A/p.name).exists():
 shutil.copy2(p,A/p.name); (A/'SHA256SUMS').write_text(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n')
s=p.read_text()
s=s.replace('## §T5. Fato-chave situado','## §T5. Fato-chave situado',1)
# Aprovações explícitas atuais: texto preservado, não elogio presumido à correção nova.
novo='**Modelo 1791000307177** (Davi, 01/12: “TOPPPPPPP”). `Release of the <b>enzymatic component</b> of <u>pancreatic secretion</u> is primarily stimulated by {{c1::<b>cholecystokinin (CCK)</b>}}` · verso compara secretina e CCK nas células ductais e acinares; a figura mostra os dois compartimentos. Copiar a pista concreta (qual componente) e a comparação curta no verso.\n'
pos=s.index('Anti do tipo:',s.index('## §T5.'))
s=s[:pos]+novo+s[pos:]
novo='**Modelo 1794491899516** (Davi, 01/12: “AGORA FICOU TOP”, após críticas repetidas à escrita). `Initiating events in <b>DIC</b><br><br><u>Placental material</u> releases {{c1::<b>tissue factor</b>}} into the circulation<br><u>Severe burns</u> injure the {{c1::<b>endothelium</b>}}, reducing local anticoagulant activity` · cada exemplo é uma pista concreta para seu primeiro elo, sem tradução da própria resposta.\n'
pos=s.index('Anti do tipo:',s.index('## §T4.'));s=s[:pos]+novo+s[pos:]
# Aviso junto à família: aprovação da edição não valida um título anatomicamente amplo.
s=s.replace('## J5. Vai e volta', '**Conferência factual de 01/12:** o Modelo 1794790684914 foi elogiado pela estrutura de vai e volta; IX leva sensibilidade **e gustação** do terço posterior, enquanto XII é motor para a língua, exceto palatoglosso (X). O título do organizador deve separar território sensitivo de musculatura, sem sugerir que XII só inerva o terço posterior. Fonte e campos revistos na rodada `comentarios-2026-12-01/textos/propostas.json`.\n\n## J5. Vai e volta')
s=s.replace('zoom de 160% (`nebli.kenhub.tamanho`)','zoom de 60% (`nebli.kenhub.tamanho`; correção explícita de Davi em 28/11)')
s=s.replace('zoom de 160% e recortar a margem branca','zoom de 60% e recortar a margem branca')
s+='''

# PARTE K — Rodada 01/12: preservar o acerto e corrigir a dimensão remarcada

O pedido foi “corrige os comentários do anki com qualidade usando a skill pra isso, grava pra não ter mais esses problemas e aplica no final, porque estarei usando o anki”. Propostas e readback em `arquivos-trabalho/comentarios-2026-12-01`.

## K1. Elogio localizado não dispensa a correção pedida na mesma fala
**Modelo 1794500223206**, elogio à relação causal: “TOPPP SÓ ESPECIFICA QUE É NO PÂNCRAS”. A cadeia bicarbonato → lúmen negativo → Na⁺ paracelular deve permanecer; acrescentar `In pancreatic ducts` resolve o contexto ausente. Não reescrever a relação elogiada só para mostrar serviço.
**Anti 1792753633641**, “genérico, faltou pq on comentário”: ✗ Sabin sem explicar por que é atenuada → ✓ mutações reduzem a tradução em tecido nervoso e a neurovirulência; reversão rara explica por que não cabe afirmar que nunca atinge o sistema nervoso. Modelo estrutural HDAC 1791631347467: a intervenção tem efeito concreto.
Indicação: Comentário responde o mecanismo da resposta específica; elogio preserva o atributo aprovado e não apaga a ressalva da mesma fala.

## K2. Um Modelo pode ensinar formato sem ser fonte da anatomia
**Anti 1794790684914**, “garante que esses cards de inervação da língua tão certos / FAZ IGUAL FIZ NO OUTRO”: ✗ `Inervação do 1/3 posterior` seguido de sensibilidade IX e motricidade XII sem delimitar os eixos → ✓ título `Inervação da língua`, linha sensitiva do terço posterior (IX) e linha motora dos músculos (XII), com exceção palatoglosso/X no verso. Modelo de formato: 1793784423639 (vai e volta); a verdade de cada relação é conferida na fonte.
Indicação: Separar território sensitivo de controle motor no título e nas linhas; elogio de formato não certifica conteúdo factual.

## K3. Preservar os índices com histórico ao separar o que aparece junto
**Anti 1794828454272**, “tinha que ter 2 cards”: duas relações na frente continuam interferindo mesmo quando há c1 e c2. Separar a apresentação de cada irmão preservando os índices; não remover índice já estudado para fabricar duas notas sem histórico. Conferir as duas frentes e versos renderizados antes de aplicar.
Indicação: Separação de frente exige teste de cada irmão; preservar todos os índices estudados e verificar que nenhum ficou vazio.
'''
p.write_text(s)
f=R/'flashcards/projeto/FEEDBACKS.md'
with f.open('a') as h:h.write('''\n## F-20261201-CODEX-01 — comentários: qualidade pelos exemplares, aprendizado persistente e aplicação no final\n\nDavi, literal: “corrige os comentários do anki com qualidade usando a skill pra isso, grava pra não ter mais esses problemas e aplica no final, porque estarei usando o anki”.\n\nRodada `arquivos-trabalho/comentarios-2026-12-01`. Diagnóstico por família, propostas fora do Anki, escrita só após revisão, com nota em tela e irmãos excluídos. Aprendizado na Parte K do MODELOS-AUTORAL: elogio localizado preserva a relação aprovada; modelo de formato não valida anatomia; índices com histórico permanecem ao separar as frentes. Gate de destaques recupera deck eliminado somente quando todos os CIDs marcados apontam para um mesmo deck atual e exige inventário completo desse deck (testes `DeckOrigemMovidoTests`).\n''')
print('Modelos e feedback documentados; versão anterior arquivada com SHA256')
