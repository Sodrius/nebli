# Gera lista.json (versão 2) da aula UC02 Biologia Celular — Diferenciação celular (56 lâminas).
import json
from pathlib import Path

R = Path(__file__).parent
itens = []


def it(id, fonte, ref, bloco, tipo, saber, porque="", arquivo=None, fora="", paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "tipo": tipo, "saber": saber, "porque": porque, "fora": fora}
    if arquivo:
        d["arquivo"] = arquivo
    if paginas:
        d["paginas"] = paginas
    itens.append(d)


def L(n, b, t, s, q):
    it(f"L{n}", "lamina", str(n), b, t, s, q)


blocos = [
    {"id": "B1", "laminas": [3, 8], "papel": "principio", "titulo": "Especialização, sinais e diferenciação × potencialidade"},
    {"id": "B2", "laminas": [9, 19], "papel": "principio", "titulo": "Células-tronco e seus tipos"},
    {"id": "B3", "laminas": [20, 36], "papel": "principio", "titulo": "Expressão gênica e herança epigenética"},
    {"id": "B4", "laminas": [37, 49], "papel": "principio", "titulo": "Controle extracelular, nicho e células-tronco teciduais"},
    {"id": "B5", "laminas": [50, 56], "papel": "principio", "titulo": "Reversão, transdiferenciação e iPS"},
]
SEM = {"1": "capa", "2": "bibliografia", "16": "imagem ilustrativa sem conteúdo", "17": "charge ilustrativa sem conteúdo", "11": "repete a lâmina 8", "18": "repete a lâmina 8",
       "35": "repete a lâmina 23", "26": "repete o título da lâmina 24", "30": "repete o título da lâmina 24", "38": "repete o título da lâmina 37", "40": "repete o título da lâmina 37", "43": "repete a lâmina 19", "44": "repete a lâmina 39"}

L(3, "B1", "T4", "Toda célula vem de outra célula (Virchow, 1858)", "Base da ideia de linhagem celular")
L(4, "B1", "T2", "Diferenciação: especialização da célula, que passa a exercer funções específicas com grande eficiência", "Explica por que tecidos diferentes têm células diferentes")
L(5, "B1", "T3", "Células animais precisam de sinais extracelulares: mitógenos (divisão), fatores de crescimento (crescimento), fatores de sobrevivência (inibem a apoptose)", "Sem sinal a célula não divide, não cresce e morre")
L(6, "B1", "T2", "Morte, divisão e diferenciação mantêm a homeostase", "O equilíbrio entre os três mantém o tecido")
L(7, "B1", "T2", "Nos animais a diferenciação começa na gástrula, estudada pela biologia do desenvolvimento", "Cada folheto já tem destino restrito")
L(8, "B1", "T2", "Diferenciação (grau de especialização) e potencialidade (capacidade de originar outros tipos) variam em sentido inverso, do zigoto aos folhetos", "Quanto mais especializada, menos tipos a célula pode gerar")
L(9, "B2", "T2", "Célula-tronco: não está no estágio final de diferenciação, divide-se sem limite, e as filhas podem continuar tronco ou diferenciar", "Autorrenovação mantém o estoque")
L(10, "B2", "T3", "Autorrenovação e diferenciação a partir da célula-tronco", "Dois destinos possíveis para as filhas")
L(12, "B2", "T3", "Três níveis: totipotentes, pluripotentes e multipotentes", "O nível diz quantos tipos a célula gera")
L(13, "B2", "T3", "Totipotentes geram o embrião e os anexos embrionários", "Só o zigoto e as primeiras células")
L(14, "B2", "T3", "Pluripotentes geram células dos três folhetos, todas as especializadas do organismo; as mais conhecidas são as embrionárias", "Não geram os anexos, por isso são menos potentes que o zigoto")
L(15, "B2", "T3", "Multipotentes geram um número limitado de tipos; são as adultas ou teciduais", "Ficam restritas às células do próprio tecido")
L(19, "B2", "T2", "Processos de diferenciação e manutenção da população de células-tronco", "Equilíbrio entre autorrenovar e diferenciar")
L(20, "B3", "T2", "A diferenciação resulta de expressão gênica controlada: genes ativados e outros inativados", "Todas as células têm o mesmo DNA, mas usam genes diferentes")
L(21, "B3", "T4", "Herança epigenética: tema que explica a memória da célula", "Explica como a célula-filha mantém a identidade")
L(22, "B3", "T2", "Epigenética: a célula-filha retém a memória do padrão de expressão gênica da célula parental", "Memória sem mudar a sequência do DNA")
L(23, "B3", "T2", "Herança genética muda a sequência do DNA; herança epigenética muda a cromatina", "Duas formas de passar informação às filhas")
L(24, "B3", "T3", "Quatro mecanismos de herança epigenética: retroalimentação positiva, conformação proteica, modificação de histonas e metilação do DNA", "Cada um mantém o padrão por um caminho")
L(25, "B3", "T2", "Retroalimentação positiva: uma proteína necessária à própria transcrição faz o efeito de um sinal transitório ser lembrado nas descendentes", "O sinal some, mas o padrão fica")
L(27, "B3", "T2", "Eucromatina (frouxa, ativa) e heterocromatina (condensada, silenciosa) no controle da expressão gênica", "A condensação desliga os genes")
L(28, "B3", "T3", "Inativação do cromossomo X: cromatina sexual (corpúsculo de Barr) nos neutrófilos femininos", "Exemplo visível de heterocromatina")
L(29, "B3", "T2", "A condensação de um X escolhido ao acaso é herdada pelas descendentes: a mulher é um mosaico", "Herança direta do padrão de condensação")
L(31, "B3", "T2", "Os padrões de metilação do DNA são herdados fielmente", "A metiltransferase de manutenção copia a marca")
L(32, "B3", "T2", "A metilação do DNA impede a ligação de proteínas reguladoras e inibe a expressão", "Silencia o gene sem mudar a sequência")
L(33, "B3", "T2", "Modificações do DNA e das histonas podem inibir ou induzir a expressão", "O mesmo gene pode ser ligado ou desligado")
L(34, "B3", "T3", "Marcas epigenéticas mudam com o ambiente e podem passar aos descendentes (sobreviventes de fome)", "O ambiente deixa uma marca que pode ser herdada")
L(36, "B3", "T3", "microRNA entre os mecanismos epigenéticos", "O microRNA é outro modo de silenciar genes")
L(37, "B4", "T2", "A diferenciação é controlada por fatores intra e extracelulares, com intensa comunicação célula-célula e célula-ambiente", "O ambiente e os vizinhos decidem o destino da célula")
L(39, "B4", "T2", "Contato direto e assimetria do ambiente: na divisão, uma filha fica indiferenciada e a outra diferencia", "A assimetria do ambiente explica a divisão assimétrica")
L(41, "B4", "T3", "Hipótese da fita de DNA imortal: a célula-tronco guarda a fita molde original", "Protege a célula-tronco de mutações")
L(42, "B4", "T2", "Combinações de poucos reguladores transcricionais geram muitos tipos celulares", "Poucos fatores, muitas combinações")
L(45, "B4", "T2", "Células-tronco teciduais (raras, dividem-se pouco, alta potência) geram progenitores comprometidos (amplificadores transitórios, dividem-se rápido) que dão as especializadas (não dividem)", "Hierarquia de renovação dos tecidos")
L(46, "B4", "T2", "A diferenciação continua no organismo adulto", "Os tecidos se renovam a vida toda")
L(47, "B4", "T3", "Angiogênese pelo VEGF (fator de crescimento do endotélio vascular)", "Exemplo de diferenciação no adulto")
L(48, "B4", "T6", "Imagem de angiogênese, vasos novos brotando", "Vasos novos a partir dos existentes")
L(49, "B4", "T3", "Hematopoese: célula-tronco hematopoética multipotente dá os progenitores mieloide e linfoide", "Exemplo clássico de multipotência")
L(50, "B5", "T2", "A diferenciação não é irreversível, mas é muito difícil reverter", "A memória epigenética resiste à reversão")
L(51, "B5", "T3", "Regeneração de membros em outros animais, até de células musculares", "Mostra que a reversão é possível")
L(52, "B5", "T3", "Células beta pancreáticas produzem insulina", "Alvo de terapia no diabetes tipo 1")
L(53, "B5", "T3", "Tratamento do diabetes tipo 1: um único gene (Pax4) converte células das ilhotas em células beta", "Um único fator de transcrição pode mudar o destino da célula")
L(54, "B5", "T2", "Transdiferenciação nas ilhotas: uma célula diferenciada vira outro tipo diferenciado", "Reversão sem voltar a ser tronco")
L(55, "B5", "T3", "Tipos celulares diferenciados produzidos de células-tronco em cultura (sinais como Wnt)", "Sinais certos dirigem o destino")
L(56, "B5", "T2", "iPS: célula somática reprogramada pela adição de genes (Oct3/4, Sox2, c-Myc, Klf4) comporta-se como célula-tronco embrionária, sem precisar de embriões", "Vantagem ética e prática: não precisa de embriões")

RES = {8: ("B2", "Resumo P1: diferenciação começa na gástrula; potencialidade inversa à diferenciação; filhas da célula-tronco por modelo estocástico e indutivo"),
       9: ("B3", "Resumo P1: nicho; tipos de célula-tronco; iPS; herança epigenética e seus quatro mecanismos; retroalimentação positiva"),
       10: ("B3", "Resumo P1: príons; metilação de citosina mantida pela metiltransferase de manutenção nos CG; heterocromatina e eucromatina; histonas")}
for p, (b, s) in RES.items():
    it(f"F3p{p}", "resumo", f"Resumo UC02 P1, p. {p}", b, "T3", s, "Resumo da prova confirma o que cai", arquivo="F3", paginas=[p])
for p, (b, sb) in {42: ("B1", "Junqueira: diferenciação é especialização com síntese de proteínas próprias antes da forma; células-tronco em todos os tecidos repõem as que morrem"),
                 73: ("B3", "Junqueira: heterocromatina compacta e inativa, eucromatina frouxa e ativa, mais abundante em células que fazem muita proteína"),
                 74: ("B3", "Junqueira: cromatina sexual é o X condensado; aparece como raquete nos neutrófilos e permite ver o sexo genético"),
                 259: ("B4", "Junqueira: a medula óssea tem células-tronco que geram outros tecidos, sem rejeição, sem conflito ético")}.items():
    it(f"F38p{p}", "livro", f"Junqueira, pdf {p}", b, "T2", sb, "O livro explica o mecanismo que a lâmina só nomeia", arquivo="F38", paginas=[p])
it("F4p3", "prova", "UC02 P1 composta 2022, p. 3", "B2", "T3", "P1: totipotentes têm maior potencialidade que as que originam os três folhetos; diferenciação não ocorre só no desenvolvimento; não é proporcional à potencialidade", "Prova antiga cobra exatamente este ponto", arquivo="F4", paginas=[3])

lista = {
    "versao": 2, "revisao_feedback": 1,
    "o_que_a_aula_ensina": "Diferenciação celular: especialização e sinais extracelulares; relação inversa entre diferenciação e potencialidade; células-tronco totipotentes, pluripotentes e multipotentes; controle por expressão gênica e herança epigenética (retroalimentação, histonas, metilação, inativação do X); nicho e divisão assimétrica; células-tronco teciduais e progenitores; reversão, transdiferenciação e iPS.",
    "onde_se_encaixa": "Primeira aula de Biologia Celular da UC02; base para histologia (renovação dos tecidos) e para hematopoese.",
    "o_que_lembrar": "Diferenciação inversa à potencialidade; totipotente × pluripotente × multipotente; epigenética como memória sem mudar o DNA; metilação e heterocromatina silenciam; nicho decide o destino; iPS por quatro genes.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM, "paginas_sem_conteudo": {},
    "trechos": {"F3": "8-10", "F4": "3", "F38": "42,73-74,259"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
