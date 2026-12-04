# -*- coding: utf-8 -*-
"""Gera REVISAO-AUTORAIS.md da 55: uma linha por autoral, semelhanca/adaptacao escritas card a card; os trechos literais saem do MODELOS-AUTORAL."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H)); sys.path.insert(0, str(H.parents[1]))
from plan import s3_autorais as S3, s3b_organizadores as S3B
txt = (H.parents[1] / "flashcards/projeto/MODELOS-AUTORAL.md").read_text(encoding="utf-8")
flat = re.sub(r"\s+", " ", txt)

def trecho(rotulo, nid):
    m = re.search(r"\*\*" + rotulo + r" " + nid + r"[^*]*\*\*\s*", flat) or re.search(r"\*\*" + rotulo + r" " + nid + r"\b", flat)
    t = flat[m.end(): m.end() + 110].split('"')[0].strip()
    assert len(t) >= 30 and t in flat, (rotulo, nid, t)
    return t

SA = {
 "org-fatores-oportunista": ("organizador de fluxo com pista concreta por linha (fases da cicatrizacao)", "oito fatores do hospedeiro agrupados por indice, cada um com o que remove da defesa"),
 "org-candidiase-cutaneomucosa": ("organizador com a pista concreta por linha (antifungicos por alvo)", "quatro apresentacoes da candidiase por sitio"),
 "org-candidiase-oral-formas": ("organizador com o criterio visivel por linha (antifungicos por alvo)", "quatro formas clinicas da candidiase oral por aspecto"),
 "org-identificacao-leveduras": ("comparacao por criterio comum em linhas (antifungicos por alvo)", "prova -> especie de levedura, em quatro linhas"),
 "org-classes-antifungicos": ("antifungicos por alvo, o proprio modelo", "seis classes do antifungigrama, com alilamina e griseofulvina que faltavam"),
 "org-fungo-antagonismo": ("organizador com a forma de cada interacao como pista (antifungicos por alvo)", "quatro modos de antagonismo entre fungos"),
 "org-metabolito-antibiotico-enzima": ("classe do metabolito como pista e o nome na lacuna (RNAs reguladores)", "antibiotico, antifungico, enzima e vitamina fungicos"),
 "org-metabolito-pigmento-toxina": ("classe do produto como pista e o nome na lacuna (RNAs reguladores)", "pigmento, acido, micetismo e micotoxina"),
 "org-alvo-por-classe": ("antifungicos por alvo, o proprio modelo", "alvo celular de seis classes, com um indice por metade"),
 "org-micelio-tres-tipos": ("dois grupos de tres (efeito citopatico)", "tres formas de crescimento e quatro subdivisoes por esporo"),
 "org-dermatofitos-grupos": ("vai e volta com criterio de cada linha visivel (lingua)", "habitat dos tres grupos e as cinco tinhas por regiao"),
 "org-conidios-tipos": ("dois grupos de tres (efeito citopatico)", "seis tipos de conidio pelo modo de formacao"),
 "org-tecnicas-dermatofitose": ("vai e volta com o criterio de cada linha (lingua)", "tecnica pelo que entrega e agente pelo sinal da bancada"),
 "org-micose-por-tecido-agentes": ("micoses por tecido (micoses sistemicas)", "agente tipico de cada grupo de tecido"),
 "au-sequencia-diagnostica": ("o ciclo em ordem com o passo que vem antes ligado ao seguinte (viral cycle)", "passos do laboratorio e o porque da ordem: o exame direto responde em minutos e escolhe o meio"),
 "au-koh-queratina": ("intervencao -> efeito sobre o substrato -> consequencia visivel (HDAC)", "o KOH digere queratina e detrito e deixa a parede fungica, que e o que se le ao microscopio"),
 "au-nanquim-contraste": ("agente que bloqueia um passo e a consequencia curta no verso (azois)", "a tinta nao entra na capsula, entao o halo claro e o negativo da coloracao"),
 "au-sabouraud-mycosel": ("dois lados na mesma frente com o criterio visivel (levedura por brotamento x fissao)", "meio simples x meio com antibacteriano e cicloheximida, e a consequencia para o Cryptococcus"),
 "au-microcultivo": ("cadeia curta com o resultado nomeado na lacuna (HDAC)", "o microcultivo preserva a estrutura reprodutiva que o raspado destruiria"),
 "au-urease-indicador": ("mecanismo ate o efeito observavel, lacuna no que se le", "a urease alcaliniza o meio e o que se le e a cor do indicador, nao o fungo"),
 "org-auxanograma-zimograma": ("vai e volta: criterio por linha e nome na lacuna (inervacao da lingua)", "tres provas bioquimicas de levedura por substrato, oxigenio e leitura"),
 "au-tubo-germinativo": ("fato-chave com contexto que torna a resposta unica (IL-4 e IgE)", "serum a 37 C e hifa verdadeira sem constricao identificam C. albicans"),
 "au-clamidoconidio-fuba": ("causa -> estrutura nomeada (queratinase dos dermatofitos)", "o meio pobre forca o clamidosporo, so da C. albicans"),
 "org-onde-colher": ("organizador de fluxo com a pista concreta por linha (fases da cicatrizacao)", "uma linha por tipo de lesao com o sitio da coleta, porque o centro da lesao ja esta eliminando"),
 "org-parasitismo-pelo": ("vai e volta com critério espacial em sublinhado (inervacao da lingua)", "ectothrix x endothrix por posicao, fluorescencia e genero"),
 "au-septo-filo": ("contraste de dois lados na mesma frente (ectothrix x endothrix)", "hifa septada x pouco septada separa ascomiceto de Mucorales e muda a droga"),
 "org-esporo-subdivisao": ("organizador cujo eixo vem da fonte e cujo criterio fica visivel (efeito citopatico)", "posicao do esporo nomeia a subdivisao, quatro linhas"),
 "au-pseudohifa": ("explicacao de estrutura pelo modo de formacao (hifas crescem pela ponta)", "pseudo-hifa e cadeia de brotos que nao se separaram, e indica invasao"),
 "au-artroconidio": ("causa -> estrutura nomeada (queratinase)", "artroconidio vem da fragmentacao da hifa, por isso o raspado nao mostra conidioforo"),
 "org-dimorfismo-termico": ("organizador de dois estados com o criterio visivel (yeast/mold)", "25 C bolor infectante x 37 C levedura parasitaria, provado por duas estufas"),
 "au-aspergillus-vesicula": ("pista concreta que situa a resposta e figura que mostra o traco cobrado (nervos no sulco bulbo-pontino)", "vesicula com fialides separa Aspergillus de Penicillium"),
 "au-penicillium-pincel": ("pista concreta que situa a resposta e figura que mostra so o traco cobrado (pincel de conidios)", "conidioforo ramificado em pincel, sem vesicula"),
 "au-rhizopus-rizoide": ("figura que mostra os tres tracos cobrados juntos", "hifa sem septo, rizoides e esporangio juntos sugerem Mucorales"),
 "org-candida-x-cryptococcus": ("comparacao por criterio comum em linhas (antifungicos por alvo)", "tres provas, cada uma aponta uma levedura"),
 "au-niger-melanina": ("causa -> efeito observavel na cultura", "o substrato fenolico gera melanina e a colonia fica marrom"),
 "au-mucicarmim": ("fato-chave situado: a coloracao que responde a pergunta", "HE deixa so o halo e o mucicarmim cora a capsula de vermelho"),
 "au-malassezia-lipofilica": ("causa da exigencia -> condicao de cultura e achado no exame direto", "dependencia de lipidio explica azeite no meio e cacho de uva no direto"),
 "org-microsporum-canis-gypseum": ("duas linhas em que so o fragmento que separa uma da outra recebe destaque (memory x lymph-node)", "macroconidio, parede e colonia separam M. canis de M. gypseum"),
 "org-trichophyton-duas-especies": ("vai e volta por criterio visivel na bancada", "hifa, microconidio, reverso e urease separam T. mentagrophytes de T. rubrum"),
 "au-sporothrix-margarida": ("pista concreta que situa a resposta e figura focal no traco cobrado (margarida a 25 C)", "conidios em margarida a 25 C e levedura em charuto a 37 C"),
 "au-histoplasma-estalagmosporo": ("fato-chave com a figura do traco cobrado", "macroconidio tuberculado em cultura e levedura no macrofago em tecido, ligando as duas fases a temperatura"),
 "au-paracoccidioides-roda": ("fato-chave com a figura do traco cobrado", "brotamento multiplo explica a roda de leme no Grocott"),
 "au-malassezia-boliche": ("fato-chave com a figura do traco cobrado", "broto de base larga que nao se estreita da a forma de garrafa de boliche, na foto da pagina 10"),
 "au-cim-cfm": ("dois conceitos que se confundem no mesmo card com o criterio de cada lado (adaptativa x inata)", "CIM para e a CFM mata, e por isso o fungistatico deixa o fungo voltar"),
 "au-controle-positivo": ("intervencao -> consequencia para a leitura", "o tubo sem droga prova que o inoculo estava vivo, sem ele a CIM nao se le"),
 "org-alvo-antifungico": ("antifungicos por alvo, o proprio modelo", "quatro linhas por mecanismo com a pista curta e a classe na lacuna"),
 "au-alvo-limitado": ("explicacao do porque da lista curta antes do nome", "fungo e hospedeiro sao eucariotos, so parede, ergosterol e DNA diferem"),
 "au-biofilme-resistencia": ("causa -> consequencia clinica em uma frase", "matriz e fenotipo alterado explicam a resistencia e a retirada do cateter"),
 "au-colonizacao-x-invasao": ("contraste com o criterio que decide o caso", "Candida comensal so conta como patogeno se repetida, abundante e filamentosa"),
 "au-perfil-nao-albicans": ("contraste por criterio entre especies com o efeito na droga", "especie de Candida muda o antifungico (krusei, glabrata)"),
 "au-onicomicose-proximal": ("contraste de dois lados que se separam pelo ponto de partida", "prega proximal x borda livre distal"),
 "au-chromagar": ("mecanismo ate o achado observavel", "cada especie cliva o substrato com uma enzima e da cor propria"),
 "au-identificacao-automatizada": ("lista curta e fechada com o ganho no verso (tres ramos da mesenterica inferior)", "kits repetem as provas em painel padronizado e removem a variacao entre operadores"),
 "org-micose-por-tecido": ("organizador com classificacao da fonte e criterio visivel por linha (endemico x oportunista)", "micoses por tecido atingido em quatro linhas"),
 "au-carga-micoses": ("numero situado na lacuna, com o grupo que o carrega (75% em 3 meses)", "1,7 bilhao infectados, poucos invasivos, e e esse grupo que mata"),
 "au-balanca-hospedeiro-fungo": ("duas condicoes e um desfecho num card normal", "hospedeiro e virulencia decidem, por isso corrige-se o fator predisponente"),
 "au-cryptococcus-nao-dimorfico": ("contraste com o grupo que se confunde (micoses sistemicas)", "Cryptococcus e levedura nos dois ambientes, ao contrario dos tres dimorficos"),
 "au-vni-vgii": ("duas informacoes conjugadas num card, uma por regiao (jejuno e ileo)", "tipo molecular por regiao do Brasil e hospedeiro"),
 "au-antagonismo-meio-seletivo": ("causa -> exigencia de cultura", "competicao fungica explica o meio seletivo na cultura clinica"),
 "org-metabolito-fungico": ("organizador com classificacao da fonte, uma palavra por linha", "classe do metabolito como pista e o nome na lacuna"),
 "org-sensibilidade-tecnicas": ("vai e volta com o criterio de cada linha visivel e o nome na lacuna (lingua)", "KOH, cultura, microcultivo e biologia molecular pelo que entregam"),
 "au-endemico-x-oportunista": ("contraste que muda a leitura do resultado (autoimune x autoinflamatoria)", "endemico adoece quem e saudavel, oportunista exige hospedeiro falho"),
}
out = ["# Revisão dos autorais — UC03 P3 Microbiologia 55 Prática de micologia (refação de 01/12)", "",
       "Uma linha por autoral: o par do MODELOS-AUTORAL que ele herda (§Tn), o Anti que ele evita, os trechos literais dos dois, o que foi herdado (semelhança) e o que mudou (adaptação). Gate 6 (`modelos_citados`).", ""]
falt = []
for a in S3.A + S3B.O:
    k = a["key"]
    if k not in SA:
        falt.append(k); continue
    se, ad = SA[k]
    out.append(f"- {k} — par: §{a['tipo']} — tipo: {a['tipo']} — MODELO {a['modelo']} — ANTI {a['anti']} — modelo: \"{trecho('Modelo', a['modelo'])}\" — anti: \"{trecho('Anti', a['anti'])}\" — semelhança: {se} — adaptação: {ad}")
assert not falt, falt
(H / "REVISAO-AUTORAIS.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 4, "linhas")
