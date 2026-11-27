"""Edições factuais identificadas na primeira leitura editorial."""
import json
from pathlib import Path

p = Path(__file__).resolve().parent / "edicoes-diretas.json"
entries = {}

def add(cid, text, refs):
    entries[str(cid)] = {"texto": text.strip(), "fontes": [{"titulo": t, "url": u} for t, u in refs]}

add(1793986739114, """
As **células endoteliais** produzem o **fator de von Willebrand (vWF)** e armazenam parte dele nos **corpos de Weibel–Palade**. A liberação dessas reservas coloca multímeros grandes de vWF em contato com o sangue, onde podem capturar plaquetas numa região de lesão vascular.

O vWF recém-sintetizado forma **dímeros no retículo endoplasmático**. No **Golgi**, esses dímeros se unem em multímeros maiores. Parte do que sai do Golgi segue para secreção constitutiva, e parte se condensa nos corpos de Weibel–Palade para liberação regulada. Os **megacariócitos** são outra fonte de vWF, que fica armazenado nos grânulos alfa das plaquetas.

Na parede lesada, o vWF se prende à **matriz subendotelial**. O fluxo ajuda a estender o multímero e expõe regiões que se ligam à **glicoproteína Ibα** da plaqueta. Essa ancoragem transitória dá tempo para outros receptores da plaqueta interagirem com o colágeno e consolidarem a adesão.

A **ADAMTS13** limita a atividade dos multímeros que acabaram de ser secretados. Quando o fluxo estende a molécula, o domínio **A2** pode se desenrolar e expor o ponto que a enzima corta. Se a atividade da ADAMTS13 cai muito, multímeros ultragrandes persistem e capturam plaquetas com mais facilidade. Essa sequência explica a formação dos microtrombos na púrpura trombocitopênica trombótica.
""", [("ISTH · Multímeros do fator de von Willebrand", "https://doi.org/10.1111/j.1538-7836.2006.02146.x"),
      ("Reininger et al. · Adesão de plaquetas sob fluxo", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1895770/")])

add(1794313583505, """
Os **folículos linfoides** da tonsila palatina formam nódulos ricos em linfócitos B em meio ao tecido conjuntivo sob o epitélio. Muitos ficam ao lado das **criptas**, invaginações que levam a superfície da orofaringe para perto do tecido imune.

Num corte, siga o epitélio da superfície em direção à **luz da cripta**. Ao redor da cripta aparecem folículos com contornos mais ou menos arredondados. Um folículo ativado pode mostrar **centro germinativo mais claro**, cercado por uma faixa mais escura de linfócitos. Entre os folículos ficam as regiões interfoliculares, ricas em linfócitos T.

A **profundidade das criptas** permite que material da orofaringe chegue perto dos folículos. O epitélio criptal é atravessado por numerosas células imunes e tem aspecto mais irregular que o revestimento externo da tonsila. Essa diferença ajuda a distinguir, na lâmina, a superfície externa da interface em que o antígeno pode entrar em contato com as células imunes.

Na **microscopia eletrônica** de tonsilas humanas, pesquisadores observaram **microcriptas** na superfície do epitélio criptal, algumas ocupadas por linfócitos ou células com microvilosidades. Isso dá escala à interface: além da grande invaginação que se reconhece em pequeno aumento, o revestimento tem pequenas reentrâncias junto às células que a infiltram.
""", [("Columbia University · Histologia da tonsila palatina", "https://www.columbia.edu/itc/hs/medical/sbpm_histology_old/lab/lab09_tonsils.html"),
      ("Jović et al. · Ultraestrutura da tonsila palatina", "https://pubmed.ncbi.nlm.nih.gov/26193201/")])

add(1792240191394, """
O **NOD2** é um receptor intracelular da imunidade inata. Algumas **variantes de NOD2** aumentam a suscetibilidade à doença de Crohn, especialmente à forma que acomete o íleo. O que essas variantes afetam é a maneira como a célula responde a um componente da parede bacteriana.

O estímulo reconhecido pelo NOD2 é o **dipeptídeo muramil**, um fragmento do peptideoglicano. O reconhecimento ativa a quinase **RIPK2**, que integra a sinalização intracelular e ajuda a ativar **NF-κB**. O resultado inclui mudanças de expressão gênica em células que participam da defesa de barreira.

Algumas variantes associadas a Crohn dão uma **resposta menor ao dipeptídeo muramil** em ensaios celulares. Uma resposta aguda reduzida a esse estímulo pode coexistir com inflamação crônica da mucosa. A associação genética indica **risco aumentado**. O quadro intestinal depende também de outros genes e do ambiente.

Um dos resultados que ligaram **NOD2 à doença de Crohn** veio de um estudo com famílias e pacientes em que uma inserção mudou o **quadro de leitura** e gerou uma proteína truncada. Ao comparar a proteína truncada com a forma comum em células, os pesquisadores viram menor ativação de NF-κB em resposta a componentes bacterianos. A associação populacional e o ensaio celular sustentam dois fatos complementares: a variante ocorre mais entre pacientes e tem um efeito mensurável na sinalização.
""", [("Ogura et al. · Variante de NOD2 e suscetibilidade a Crohn", "https://www.nature.com/articles/35079114"),
      ("Tanabe et al. · Reconhecimento de dipeptídeo muramil por NOD2", "https://pmc.ncbi.nlm.nih.gov/articles/PMC391079/")])

p.write_text(json.dumps(entries, ensure_ascii=False, indent=2))
