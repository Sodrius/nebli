"""Escreve os quatro Tabs que precisaram de uma fonte selecionada à mão."""
import json
from pathlib import Path

p = Path(__file__).resolve().parent / "edicoes-diretas.json"
edits = json.loads(p.read_text())
pharm = ("NCBI Bookshelf · Farmacodinâmica", "https://www.ncbi.nlm.nih.gov/books/NBK507791/")

def edit(cid, body, *links):
    edits[str(cid)] = {"texto": body.strip(), "fontes": [{"titulo": title, "url": url} for title, url in links]}

edit(1794897598259, """
A **capacidade intrínseca** é o quanto cada unidade de tecido ainda funcional consegue depurar. Se parte do rim se perde, os **néfrons remanescentes** podem aumentar sua contribuição individual. A depuração do órgão depende de quantas unidades continuam funcionando e de quanto cada uma consegue processar.

No glomérulo, o ajuste pode aparecer como **aumento da filtração por néfron**. Mudanças no fluxo plasmático que chega ao glomérulo e na diferença de pressão através dos capilares glomerulares podem elevar a filtração unitária. Mesmo assim, a **taxa de filtração glomerular total** pode cair se o número de néfrons perdidos superar o ganho dos que restaram.

Na **lesão renal aguda**, a capacidade de depuração pode cair em pouco tempo, antes que se estabeleçam adaptações sustentadas no tecido remanescente. A comparação é entre a **escala de tempo da perda** e a escala de tempo da resposta. O aumento da atividade por unidade, quando ocorre, tende a compensar só parte do que foi perdido.

A **hiperfiltração persistente** pode ter um custo para os néfrons restantes. Em um estudo com ratos, a filtração por néfron aumentou após perda de massa renal, acompanhada de pressão capilar glomerular mais alta e de alterações nos **pedicelos dos podócitos**. O experimento ajuda a entender como o aumento da filtração em cada unidade pode coexistir com lesão do filtro.
""", ("Hostetter et al. · Hiperfiltração nos néfrons remanescentes", "https://pubmed.ncbi.nlm.nih.gov/7246778/"))

edit(1795172566984, """
O **alvo farmacológico** é a molécula com que o fármaco interage diretamente. Pode ser um receptor, uma enzima, um canal iônico ou um transportador. A interação muda uma atividade celular e, em seguida, pode produzir um **efeito no tecido ou no organismo**.

Em um receptor, a ligação pode mudar sua conformação e disparar uma **via de sinalização**. Em uma enzima, o fármaco pode reduzir a taxa de uma reação. Se o alvo é um canal ou um transportador, a mudança aparece no **fluxo de íons ou de outras moléculas** através da membrana.

Entre a **dose** e a interação com o alvo existe uma etapa de exposição: o fármaco precisa chegar ao compartimento em que pode agir. Depois da ligação, a resposta depende de quanto o tecido consegue fazer com aquele sinal. Assim, duas pessoas podem receber a mesma dose e ter **efeitos diferentes** por diferenças na exposição ou na sensibilidade celular.

A **ocupação do receptor** e a intensidade do efeito são grandezas distintas. A primeira descreve a fração de receptores ligados. A segunda depende também da **eficiência do acoplamento** entre o receptor e o efetor intracelular. Se a via amplifica o sinal, ocupar parte dos receptores já pode produzir uma resposta perto do máximo. Isso ajuda a explicar por que a quantidade de fármaco ligada nem sempre acompanha proporcionalmente o efeito.
""", pharm, ("Cooper · Funções dos receptores celulares", "https://www.ncbi.nlm.nih.gov/books/NBK9866/"))

edit(1795172567488, """
As **interações não covalentes** mantêm muitos fármacos ligados ao alvo. Cada contato é relativamente fraco, mas vários contatos simultâneos dão **afinidade** ao conjunto. Como o ligante pode se dissociar, a ocupação do alvo muda conforme a concentração livre ao redor dele.

Uma **ligação de hidrogênio** favorece uma orientação específica entre certos grupos químicos. A atração iônica aproxima cargas opostas, e os **contatos de van der Waals** ganham importância quando as superfícies encostam com boa complementaridade. Grupos hidrofóbicos também podem contribuir ao se acomodarem em uma região do alvo pouco exposta à água.

Para unir muitos desses contatos, a molécula precisa se ajustar à **geometria do sítio de ligação**. Alterar a orientação de um único grupo pode desfazer alguns contatos sem impedir completamente o encaixe. Por isso a afinidade pode mudar mesmo entre duas moléculas de tamanho muito parecido.

A **aspirina** ilustra o que muda quando a interação deixa uma **modificação covalente**. Ela transfere um grupo acetila à ciclo-oxigenase. A molécula de aspirina pode sair da região, mas a enzima permanece acetilada. O contraste ajuda a entender a diferença entre manter uma proteína ocupada por um ligante e mudar quimicamente a própria proteína.
""", ("Alberts et al. · Interações fracas e função proteica", "https://www.ncbi.nlm.nih.gov/books/NBK26911/"),
     ("Roth, Stanford e Majerus · Acetilação da ciclo-oxigenase", "https://pubmed.ncbi.nlm.nih.gov/810797/"))

edit(1795172569364, """
A **janela terapêutica** é a faixa de exposição em que se espera efeito suficiente com risco aceitável de toxicidade. No esquema de concentração ao longo do tempo, ela fica entre a **concentração mínima eficaz** e a concentração a partir da qual a toxicidade se torna preocupante.

Abaixo do limite inferior, o fármaco pode ter pouco efeito para o objetivo escolhido. Acima do limite superior, cresce o risco de **efeitos tóxicos**. Esses limites são referências para uma população e um desfecho. Em uma pessoa específica, a sensibilidade, as comorbidades e as interações com outros fármacos podem deslocar a faixa útil.

Quando a **janela é estreita**, pequenas mudanças de exposição podem mudar muito o resultado. O risco aumenta, por exemplo, se a **depuração cai** e a mesma dose passa a produzir concentrações mais altas. É por isso que alguns desses fármacos exigem acompanhamento por uma medida de concentração ou por uma medida de resposta.

Uma concentração medida em **um único horário** precisa ser interpretada em relação à tomada do fármaco. O pico responde à pergunta sobre a exposição máxima entre duas doses, enquanto o **vale** indica quanto resta pouco antes da dose seguinte. Um mesmo valor pode ter significados diferentes nesses dois momentos, sobretudo quando há pouca distância entre a concentração eficaz e a tóxica.
""", ("FDA · Fármacos com índice terapêutico estreito", "https://www.fda.gov/drugs/cder-conversations/setting-and-implementing-standards-narrow-therapeutic-index-drugs"), pharm)

p.write_text(json.dumps(edits, ensure_ascii=False, indent=1))
