# Corpus da UC07 e critério do guia de longo prazo

## O que foi processado

- Quatro aulas locais, 2 h 44 min no total, transcritas integralmente pelo Whisper local `large-v3-turbo` em português. Cada aula tem TXT, JSON com timestamps e palavras, SRT, VTT e TSV em `aulas UC07/transcricoes/`.
- `Cópia de UC07 - Apostila Guia de Neuroanatomia.pdf`, 46 páginas e 11.905 palavras extraídas com marcação de página.
- `UC07_-_NEUROANATO_251031_213902[2].pdf`, 34 páginas digitalizadas e 5.293 palavras recuperadas por OCR local em português e inglês.
- As duas apostilas vieram da pasta de Drive indicada por Davi. Os PDFs originais foram preservados localmente; não houve edição do conteúdo.

## Leitura temática

1. **Topografia do tronco encefálico**: limites e partes do tronco, bulbo, ponte e mesencéfalo; faces anterior e posterior; fissuras e sulcos; pirâmides e decussação; olivas; fascículos e tubérculos grácil/cuneiforme; fossa romboide e quarto ventrículo; pedúnculos cerebrais e cerebelares; emergência aparente dos nervos cranianos.
2. **Nervos cranianos**: identificação I–XII, natureza sensitiva/motora/mista, territórios e funções principais, emergência no tronco, passagens cranianas, ramos do trigêmeo, gustação, motricidade ocular, inervação da face, língua, faringe e laringe e componentes parassimpáticos essenciais.
3. **Cerebelo**: posição e relações, hemisférios e vermis, córtex e suas camadas, células de Purkinje, núcleos profundos, pedúnculos e organização funcional necessária para compreender coordenação e equilíbrio.
4. **Medula espinal**: limites, intumescências, cone medular, filamento terminal e cauda equina; segmentos versus níveis vertebrais; numeração dos nervos cervicais; raízes, gânglio espinal e nervo misto; substâncias cinzenta/branca, cornos e funículos; meninges, espaços e relações no canal vertebral; dermátomos e miótomos em nível de marcos úteis.
5. **Apostila-guia**: amplia o eixo das aulas para organização do sistema nervoso, vias, diencéfalo, SNA, telencéfalo, núcleos da base, meninges, ventrículos, líquor e vascularização. É a principal fonte de continuidade entre os módulos do Kenhub.
6. **Resumo digitalizado**: funciona como atlas esquemático de revisão, com cortes, rótulos e mapas de tronco, nervos cranianos, diencéfalo, SNA, telencéfalo, meninges, vascularização e ventrículos. O OCR foi usado para localizar evidência; os cartões visuais continuam usando as figuras já revisadas do Kenhub/AnKing, não a imagem degradada pelo OCR.

## Regra aplicada aos cards

- A cobertura completa dos 51 quizzes permanece instalada. Nada foi apagado.
- Um card só entra no conjunto ativo se o manifesto registrar uma aula, página de apostila ou relação anatômico-funcional imediata que o sustente.
- Estrutura central pode ter o melhor card visual e até dois complementos de ganho próprio; estrutura secundária fica com no máximo o melhor visual e um complemento; estrutura rosa fica em regra com um card.
- Órgãos-alvo periféricos do SNA não viram uma coleção de identificações anatômicas. Mantêm-se os cards funcionais de inervação/autonomia que ensinam o conceito.
- Áreas de Brodmann foram reduzidas às áreas canônicas explicitamente resumidas; dermátomos e miótomos foram reduzidos a definições e marcos clínicos duráveis.
- Step/AnKing entra apenas quando o assunto é o mesmo, com preferência pelas marcações High Yield. Cards laterais ou redundantes continuam na reserva suspensa.

O arquivo `selecao.json` registra por nota e card ID: decisão, tipo, cor, prioridade HY, fonte, página/timestamp, trecho de evidência, motivo e decks relacionados. O gate `F-20261020-CODEX-02` reprova seleção vazia, card ativo sem evidência, IDs duplicados e divergência entre o manifesto e o Anki vivo.
