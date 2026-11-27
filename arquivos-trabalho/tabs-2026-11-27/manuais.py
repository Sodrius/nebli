"""Explicações conceituais escritas e lidas pelo executor para casos individuais.

Não inclui protocolos de cultivo, condições experimentais nem desenho molecular.
"""
import json,re
from pathlib import Path
from nebli import explicacoes as e
P=Path(__file__).resolve().parent
TEXTOS={}

def add(cid,text,*sources):
    TEXTOS[str(cid)]={'texto':text.strip(),'fontes':[{'titulo':t,'url':u} for t,u in sources]}

STREP=('Baron · Streptococcus','https://www.ncbi.nlm.nih.gov/sites/books/NBK7611/')
HISTO=('CDC · Diagnóstico da histoplasmose','https://www.cdc.gov/histoplasmosis/hcp/clinical-overview/')
CRYPTO=('CDC · Criptococose','https://www.cdc.gov/cryptococcosis/hcp/clinical-overview/index.html')
WARBURG=('Vander Heiden et al. · Metabolismo e proliferação','https://pmc.ncbi.nlm.nih.gov/articles/PMC2849637/')
DNA=('Alberts · Reparo do DNA','https://www.ncbi.nlm.nih.gov/books/NBK26879/')
TELO=('de Lange · Proteção telomérica pela shelterina','https://doi.org/10.1146/annurev-genet-032918-021921')
HIF=('Palazon et al. · HIF, inflamação e imunidade','https://pmc.ncbi.nlm.nih.gov/articles/PMC4346319/')

add(1795524920761,"""
As **clamídias** são bactérias que dependem de células hospedeiras para completar seu ciclo. A forma infecciosa, o **corpo elementar**, difere da forma que cresce dentro da célula, o **corpo reticulado**. Sua envoltória tem organização incomum, mas a ideia de ausência completa de peptidoglicano foi superada: esse polímero foi demonstrado junto à região de divisão.

O **peptidoglicano** é uma rede de açúcares e pequenos peptídeos que participa da resistência mecânica e da divisão bacteriana. Nas clamídias patogênicas estudadas, ele não constitui o saco contínuo e abundante típico de muitas bactérias. Sua distribuição restrita ajudou a tornar difícil a detecção pelos métodos antigos.

Também é impreciso concluir que todos os **betalactâmicos sejam biologicamente ineficazes** por falta de alvo. Essas bactérias possuem componentes da síntese de peptidoglicano, e a interferência nessa síntese pode alterar sua divisão. Efeito sobre uma bactéria e escolha de tratamento clínico são perguntas diferentes; o esquema terapêutico depende da infecção e das evidências próprias daquele contexto.

O contraste útil é com o **Mycoplasma**. Esse gênero realmente não possui parede de peptidoglicano, e sua membrana contém esteróis. Clamídia e micoplasma podem ser agrupados como bactérias atípicas em certos contextos clínicos, mas isso **não implica a mesma estrutura celular** nem a mesma razão para o comportamento diante de antibióticos.
""",('Liechti et al. · Peptidoglicano em Chlamydia','https://www.nature.com/articles/nature12892'))

add(1795667019646,"""
A **baixa sensibilidade** significa que um exame deixa de reconhecer parte das pessoas que realmente têm a infecção. Na microscopia para histoplasmose, o problema depende da quantidade de fungos na amostra, do tecido examinado e da qualidade da visualização. Um resultado negativo, portanto, pode coexistir com doença verdadeira.

O **Histoplasma** pode aparecer no tecido como pequenas leveduras, frequentemente dentro de macrófagos. Quando a carga é baixa, o fragmento ou líquido examinado pode não conter organismos suficientes para serem encontrados. A localização intracelular ajuda a reconhecer a espécie, mas não é, sozinha, uma explicação universal para a sensibilidade limitada.

O raciocínio diagnóstico combina métodos que observam coisas diferentes. A microscopia procura o organismo; a **detecção de antígeno** procura componentes fúngicos em líquidos corporais; a sorologia procura a resposta do hospedeiro. O desempenho muda entre doença pulmonar localizada e doença disseminada e também com o estado imunológico.

A **probabilidade anterior ao exame** muda o significado de um resultado negativo. Em alguém com forte suspeita clínica, uma técnica pouco sensível reduz pouco essa suspeita. Em alguém com probabilidade inicial muito baixa, o mesmo negativo tem outro peso. Sensibilidade é propriedade do desempenho do teste numa população; a chance de um paciente ainda estar doente exige considerar **teste e contexto juntos**.
""",HISTO)

add(1795667019265,"""
O **Cryptococcus** é uma levedura que pode apresentar uma cápsula espessa de polissacarídeos. Os agentes mais conhecidos pertencem aos complexos **C. neoformans** e **C. gattii**. A infecção costuma começar nos pulmões e pode alcançar o sistema nervoso central, onde causa meningite ou meningoencefalite.

A atividade de **urease** indica capacidade de hidrolisar ureia, formando amônia e dióxido de carbono. A amônia tende a elevar o pH. Essa característica faz parte do conjunto de propriedades usado para reconhecer a levedura, mas não constitui identificação definitiva quando considerada isoladamente.

A **cápsula** pode ser percebida na microscopia como um halo em torno da célula. Outro recurso importante é detectar antígeno criptocócico em sangue ou líquor. A utilidade de cada método depende da amostra e da situação clínica; uma característica bioquímica não substitui a integração dessas evidências.

A cápsula também participa da interação com a defesa do hospedeiro. Seus polissacarídeos dificultam a **fagocitose eficiente** e modificam a resposta inflamatória. Detectar antígeno capsular permite reconhecer componentes do fungo mesmo quando não se observa uma célula inteira no campo microscópico: o exame procura **material liberado**, e não apenas organismos visíveis.
""",CRYPTO)

add(1795667018344,"""
A **coleta** é a obtenção de material que represente o local suspeito da infecção; o **exame direto** é a observação desse material sem depender de crescimento prévio do fungo. Eles respondem a perguntas distintas: de onde veio a amostra e o que já está presente nela. O valor do resultado começa, portanto, antes da leitura microscópica.

Uma amostra de uma superfície colonizada pode conter fungos que não causam a lesão. Já uma amostra de tecido profundo tem outra interpretação. O laboratório precisa conhecer o local e a suspeita clínica para relacionar **achado morfológico e doença**, sem tratar todo fungo encontrado como agente causal.

O exame direto pode mostrar leveduras, hifas ou estruturas características, fornecendo uma resposta relativamente rápida. Entretanto, a ausência de estruturas visíveis não exclui micose. A quantidade de organismos e as características do material limitam a **sensibilidade** desse primeiro olhar.

A **invasão tecidual** acrescenta uma informação que a simples presença superficial não oferece. Quando uma estrutura fúngica é vista atravessando ou ocupando tecido lesionado, existe uma relação espacial entre organismo e dano. Essa relação ajuda a distinguir colonização de infecção, embora a identificação da espécie possa continuar exigindo outras evidências.
""",HISTO,CRYPTO)

add(1795667018345,"""
A **cultura** busca demonstrar fungos viáveis a partir de uma amostra clínica; os **testes bioquímicos** descrevem capacidades metabólicas do organismo identificado. São dimensões diferentes: viabilidade informa que havia células capazes de se multiplicar, enquanto o perfil metabólico ajuda a distinguir organismos com aparência semelhante.

Um resultado deve ser relacionado ao local de origem da amostra. Encontrar uma levedura em superfície normalmente colonizada não tem o mesmo significado de encontrá-la num local normalmente estéril. A identificação laboratorial esclarece **quem está presente**, mas a atribuição de causalidade também exige contexto clínico e tecidual.

O perfil bioquímico pode incluir utilização de nutrientes ou atividade de enzimas. Nenhuma reação isolada deve ser tomada como identidade universal da espécie. Hoje, métodos de análise de proteínas e de ácidos nucleicos também podem participar da identificação, conforme o organismo e os recursos do laboratório.

A diferença entre **viabilidade e material residual** é especialmente útil. Um exame que reconhece DNA ou antígeno pode continuar positivo quando há componentes do fungo na amostra, sem demonstrar por si só células vivas. Por outro lado, viabilidade não garante doença invasiva. Cada método observa uma propriedade, e a interpretação melhora quando se explicita **qual propriedade foi medida**.
""",HISTO,CRYPTO)

add(1795667018771,"""
O **auxanograma** descreve quais nutrientes uma levedura consegue assimilar para sustentar seu metabolismo e crescimento. O **zimograma** descreve sua capacidade de fermentar determinados açúcares. Assimilar é aproveitar uma fonte de matéria ou energia; fermentar é realizar um tipo particular de transformação metabólica. Os nomes designam perfis de capacidade, e não espécies.

Na assimilação, o substrato precisa entrar no metabolismo e fornecer componentes úteis à célula. Na fermentação, o destino dos elétrons e dos produtos finais permite regenerar coenzimas necessárias à continuidade das reações. A formação de gás é uma evidência possível de certas vias fermentativas, mas não define sozinha toda fermentação.

Leveduras parecidas ao microscópio podem ter combinações diferentes dessas capacidades. O perfil conjunto ajuda a separá-las. A interpretação depende da espécie considerada e do método de identificação, e não deve transformar uma característica frequente num critério sem exceções.

Um detalhe importante é a distinção entre **respirar e fermentar**. Respiração emprega uma cadeia de transporte de elétrons com um aceptor final; fermentação equilibra o estado de redução usando moléculas orgânicas produzidas no próprio metabolismo. Uma célula pode possuir ambas as capacidades e empregar uma ou outra conforme o contexto. Por isso, aproveitar um açúcar não significa necessariamente **fermentá-lo**.
""",('OpenStax · Fermentação','https://openstax.org/books/microbiology/pages/8-4-fermentation'))

add(1795667039372,"""
A **cultura fúngica** demonstra a presença de fungo viável numa amostra e permite que sua identidade seja investigada por características próprias do organismo. Ela é diferente de procurar anticorpos do paciente ou componentes fúngicos dissolvidos. Sua contribuição é importante nas micoses sistêmicas, mas um resultado negativo não exclui todas as formas dessas doenças.

Histoplasmose, blastomicose e coccidioidomicose podem produzir manifestações semelhantes e envolvem fungos com características teciduais diferentes. A identificação precisa combinar o organismo encontrado com **local da lesão, imunidade e exposição**. O crescimento de um fungo, isoladamente, ainda precisa ser interpretado nesse conjunto.

Também é excessivo afirmar que qualquer exame com hidróxido de potássio sempre fornece diagnóstico definitivo de todas essas micoses. A microscopia pode ser muito informativa quando revela estruturas características, mas possui limites de sensibilidade. Métodos de antígeno, anticorpos e análise molecular têm utilidades próprias.

A **sensibilidade variável entre síndromes** explica por que não há um exame único com o mesmo desempenho em toda histoplasmose. Na doença disseminada, a carga de componentes fúngicos no organismo pode favorecer a detecção de antígeno; numa apresentação localizada, essa evidência pode ser menos abundante. O método mais informativo depende do que a doença está **produzindo e liberando naquele paciente**.
""",HISTO)

add(1795667039373,"""
O **KOH**, hidróxido de potássio, é uma substância alcalina usada em preparações microscópicas para tornar o material de fundo mais transparente. O objetivo é facilitar a visualização de estruturas fúngicas misturadas a componentes do hospedeiro. Ele não é um corante específico de espécie nem transforma uma estrutura inespecífica numa identificação definitiva.

O contraste depende da diferença entre o material que se torna menos visível e as estruturas que permanecem reconhecíveis. O observador procura **forma, tamanho e organização**: leveduras, filamentos e outras estruturas. A interpretação continua dependente da qualidade da amostra e do que foi efetivamente observado.

Nas micoses sistêmicas, um exame direto negativo não exclui infecção. A microscopia pode precisar ser combinada com histopatologia, detecção de antígeno ou outros métodos. A formulação de diagnóstico definitivo deve se apoiar numa evidência suficientemente específica, e não apenas no nome da preparação utilizada.

Na **histopatologia**, existe uma vantagem adicional: preservar a relação entre o fungo e o tecido. É possível reconhecer células inflamatórias, áreas de necrose e distribuição dos organismos. Essa arquitetura permite investigar não apenas se há estruturas compatíveis com fungos, mas **como elas se relacionam com a lesão**, informação que uma preparação isolada de material disperso pode perder.
""",HISTO)

add(1795667035496,"""
A **sensibilidade à optoquina** é uma propriedade fenotípica usada na identificação presuntiva de certos estreptococos. A optoquina interfere com a ATPase de membrana de pneumococos sensíveis. O resultado descreve a resposta a essa substância; não é, por si só, uma recomendação de tratamento ou um antibiograma clínico.

No grupo de cocos Gram-positivos com aspecto alfa-hemolítico, a propriedade ajuda a distinguir **pneumococo** de muitos estreptococos do grupo viridans. É um elemento de um conjunto que também considera morfologia, outras propriedades e, quando necessário, métodos de identificação mais específicos.

A associação é útil, mas não absoluta: podem existir pneumococos com resposta atípica e outras espécies com padrões sobrepostos. A identificação de uma bactéria deve resolver as discordâncias entre os achados, em vez de ignorá-las para preservar um algoritmo simplificado.

O **halo esverdeado da alfa-hemólise** e a sensibilidade à optoquina medem fenômenos diferentes. O primeiro reflete alterações da hemoglobina ao redor das colônias; a segunda reflete uma resposta metabólica do organismo. Ter uma aparência semelhante não obriga duas bactérias a compartilhar a mesma sensibilidade: **morfologia e fisiologia fornecem evidências complementares**.
""",STREP)

add(1795667035971,"""
**Resistente**, nesse contexto, significa que o organismo não apresenta a resposta inibitória característica esperada com a optoquina. É uma propriedade usada para identificar a bactéria, e não uma afirmação de resistência a todos os antibióticos. O nome de uma substância e o método empregado fazem parte do significado do resultado.

Muitos estreptococos **viridans** apresentam esse padrão, enquanto o pneumococo costuma ter o padrão oposto. A distinção é útil dentro de um grupo já delimitado por outras características. Aplicá-la a qualquer bactéria, sem essa delimitação, perde o sentido.

Uma classificação presuntiva continua sujeita a exceções e a métodos confirmatórios. Se morfologia, reação de hemólise e propriedades bioquímicas discordam, a discordância é uma informação a investigar. Não se deve concluir identidade ou comportamento clínico a partir de uma palavra isolada.

A **resistência usada na identificação** difere da resistência que orienta tratamento. Um marcador de identificação pode ser estável e útil taxonomicamente sem corresponder a uma exposição terapêutica. Já a interpretação clínica de suscetibilidade envolve concentração alcançável, local da infecção e evidências de eficácia. O mesmo termo cotidiano pode, portanto, representar **perguntas laboratoriais distintas**.
""",STREP)

add(1795667035972,"""
Os **estreptococos viridans** formam um agrupamento de espécies, muitas delas habitantes da boca e de outras mucosas. O termo não é o nome de uma espécie única. **S. mutans** e **S. mitis** pertencem a conjuntos diferentes dentro desse agrupamento e têm comportamentos biológicos próprios.

Em identificação clínica, frequentemente aparecem como cocos Gram-positivos catalase-negativos, com padrões de hemólise variáveis. Muitos apresentam alfa-hemólise e resistência à optoquina, mas nenhuma dessas características constitui uma definição sem exceções para todo o agrupamento.

A **localização habitual** ajuda a interpretar um achado. A presença na boca pode representar microbiota normal; a presença em sangue precisa ser relacionada à situação clínica e à possibilidade de infecção. O mesmo organismo pode ser comensal num local e agente de doença em outro.

O **biofilme dental** ilustra uma propriedade importante de S. mutans. A bactéria adere a uma comunidade organizada sobre a superfície dentária e produz ácidos ao metabolizar açúcares. A queda repetida do pH favorece desmineralização do esmalte. A associação com cárie nasce da combinação entre **comunidade aderida, metabolismo e exposição do dente**, e não apenas de um resultado de identificação.
""",STREP)

add(1795667036446,"""
A **bile** é uma mistura produzida pelo fígado que contém sais com ação detergente; o **NaCl**, cloreto de sódio, aumenta a concentração de solutos do ambiente. Tolerar essas condições exige propriedades celulares diferentes. Por isso, elas podem fornecer informações complementares sobre um microrganismo.

Sais biliares interferem com membranas e proteínas. Um ambiente mais salino altera o movimento de água e desafia o equilíbrio osmótico. A resposta bacteriana depende de barreiras de superfície, transporte de solutos e mecanismos de manutenção da fisiologia celular.

Nos esquemas clássicos, essas propriedades ajudam a distinguir enterococos de outros cocos que compartilham certos marcadores. O agrupamento inicial e as demais evidências importam: a tolerância a uma condição não define, sozinha, todo um gênero.

É essencial separar **tolerância à bile** de **solubilidade em bile**. A primeira pergunta se o organismo suporta uma condição; a segunda descreve um fenômeno de desintegração celular usado em outro contexto de identificação. As expressões não são intercambiáveis. Uma palavra parecida pode ocultar **processos físicos diferentes** e levar a uma conclusão errada se o método não for especificado.
""",STREP)

add(1795667036447,"""
A chamada **gama-hemólise** corresponde à ausência de alteração hemolítica visível ao redor do crescimento bacteriano nas condições avaliadas. O nome é tradicional: não designa um terceiro mecanismo de destruição de hemácias, mas um **resultado sem hemólise aparente**.

Na alfa-hemólise, há alteração esverdeada; na beta-hemólise, observa-se clareamento mais completo ao redor do crescimento. Essas aparências classificam o efeito observado no substrato, e não uma família evolutiva de bactérias. Espécies diferentes podem compartilhar a mesma aparência.

Depois de reconhecer um padrão não hemolítico, outras características podem ajudar a distinguir os organismos. A identificação precisa considerar o conjunto; enterococos, por exemplo, também podem exibir padrões de hemólise diferentes. O fenótipo visual não é uma fronteira taxonômica absoluta.

A **ausência de hemólise visível não significa ausência de patogenicidade**. Infecção depende de entrada no local apropriado, interação com defesas, adesão e outros atributos. Uma bactéria que não produz um halo hemolítico pode causar infecção importante. O exame descreve uma propriedade delimitada, e não uma medida global de **capacidade de causar doença**.
""",STREP)

add(1795667036921,"""
Os **enterococos** são um gênero próprio de cocos Gram-positivos, habitantes frequentes do intestino. **Grupo D** é uma designação sorológica histórica baseada num antígeno de parede, não o nome de um gênero. Ela reúne organismos que depois foram separados por critérios taxonômicos mais completos.

Enterococcus faecalis e Enterococcus faecium são exemplos clinicamente importantes. Podem participar de infecções urinárias, infecções associadas à assistência e endocardite, dependendo do contexto. Sua presença intestinal habitual não significa que sejam inofensivos quando alcançam outros locais.

Certas propriedades de tolerância ambiental ajudam a diferenciá-los de estreptococos não enterocócicos historicamente classificados no grupo D. Essa distinção importa porque grupos sorológicos, características metabólicas e relações evolutivas não são a mesma classificação.

A **parede bacteriana pode carregar marcadores compartilhados entre gêneros**. Reconhecer um antígeno comum é como reconhecer uma característica de superfície; isso não descreve todo o genoma ou toda a fisiologia. O caso do grupo D mostra por que uma classificação inicialmente útil pode permanecer no ensino mesmo depois de a taxonomia mudar, desde que seu **critério histórico seja explicitado**.
""",STREP)

add(1795667036922,"""
A **tolerância à bile e ao sal** descreve a manutenção da atividade bacteriana diante de dois tipos de estresse: detergentes que desafiam a superfície celular e solutos que modificam o equilíbrio de água. Uma propriedade não implica automaticamente a outra. O conjunto é útil para distinguir organismos fenotipicamente parecidos.

Nos esquemas clássicos de identificação, essa combinação apoia a classificação de enterococos num grupo já delimitado por outras características. Ela deve ser interpretada como parte de um perfil, sem converter um resultado isolado num diagnóstico de espécie.

Há ainda uma distinção terminológica importante: suportar bile é diferente de apresentar **solubilidade em bile**. Confundir essas expressões troca uma pergunta sobre tolerância por outra sobre integridade da célula. O mecanismo observado precisa estar claro antes de interpretar a resposta.

O **equilíbrio osmótico** depende de membranas seletivas. Quando aumenta a concentração externa de solutos que não atravessam livremente, a água tende a sair da célula. Microrganismos tolerantes possuem recursos para conservar seu funcionamento nessas condições. Isso explica por que a resposta ao sal informa sobre **fisiologia celular**, sem representar uma medida direta da gravidade de uma infecção.
""",STREP)

add(1795667037521,"""
**Crescer na presença de bile** e **não tolerar uma condição salina seletiva** são propriedades distintas; a expressão “bile-insoluble” não é uma maneira adequada de nomear a primeira. Solubilidade em bile designa outro fenômeno. A interpretação correta exige reconhecer qual característica foi realmente avaliada.

O perfil clássico ajuda a separar estreptococos do complexo anteriormente chamado S. bovis dos enterococos. A taxonomia atual subdividiu esse antigo conjunto, que inclui **Streptococcus gallolyticus**. As diferenças importam porque nem todas as subdivisões têm as mesmas associações clínicas.

A informação salina descreve tolerância ambiental, não um mecanismo de lise espontânea durante a infecção. Da mesma forma, uma reação envolvendo bile não deve ser transferida automaticamente para qualquer exame que contenha essa palavra. O significado é **método e organismo dependente**.

Uma consequência clínica relevante da identificação de **S. gallolyticus**, especialmente certas subespécies, é sua associação com lesões colorretais em pacientes com bacteremia ou endocardite. A associação não significa que todo portador intestinal tenha câncer. Ela ganha valor num **contexto de infecção invasiva**, em que a identificação orienta a investigação de condições associadas.
""",STREP)

add(1795667037522,"""
O **Streptococcus gallolyticus** é um estreptococo ligado ao trato gastrointestinal e integrante de um conjunto historicamente chamado **grupo S. bovis**. A nomenclatura antiga reunia organismos que hoje são separados em espécies e subespécies. Por isso, uma identificação mais precisa pode acrescentar informação clínica.

É um coco Gram-positivo que pode participar de bacteremia e endocardite. Características de hemólise e perfis bioquímicos ajudam na identificação, mas não substituem o conjunto de evidências. Também não se deve confundir tolerância à bile com o exame de solubilidade em bile usado em outro ramo da identificação.

A associação com **neoplasias e outras lesões colorretais** é particularmente importante em certos grupos de S. gallolyticus. O achado em sangue ou numa infecção valvar tem significado diferente de mera presença na microbiota intestinal. Associação clínica não transforma o organismo num teste isolado de câncer.

A **endocardite** resulta da instalação de microrganismos numa superfície endocárdica apropriada, com formação de vegetações compostas por bactérias, fibrina e plaquetas. Uma fonte intestinal pode permitir acesso ao sangue, mas não basta para explicar todo o processo. São necessários o encontro com o local suscetível e a capacidade de persistir, o que liga **porta de entrada e lesão valvar** sem equipará-las.
""",STREP)

add(1795667037996,"""
O **Streptococcus agalactiae** é um coco Gram-positivo associado ao grupo B de Lancefield; a **Listeria monocytogenes** é um bacilo Gram-positivo. Apesar dessa diferença morfológica, ambos podem apresentar aumento de hemólise em interações específicas entre produtos bacterianos. Um resultado compartilhado não implica que pertençam ao mesmo gênero.

O teste CAMP evidencia um **efeito hemolítico cooperativo**. Em S. agalactiae, um fator extracelular atua em conjunto com alterações produzidas por outra bactéria sobre a membrana das hemácias. O aumento do efeito é uma pista de identificação, interpretada com a morfologia e outros dados.

S. agalactiae e Listeria são relevantes em infecções neonatais, mas diferem em reservatórios, comportamento intracelular e possibilidades de transmissão. A identificação deve reconhecer essas diferenças, em vez de reduzir dois agentes a uma reação comum.

O detalhe físico é a **membrana da hemácia**. Sua resistência depende de lipídios e proteínas organizados em bicamada e citoesqueleto. Uma alteração prévia dos lipídios pode aumentar a vulnerabilidade a outro produto. A intensificação da lise representa uma interação sobre o mesmo substrato; **não exige que as duas bactérias sejam biologicamente equivalentes**.
""",STREP)

add(1795667038420,"""
A **hemólise** é a perda de integridade das hemácias, com liberação de hemoglobina; o **Staphylococcus aureus** é um coco Gram-positivo frequentemente organizado em agrupamentos. Certas cepas produzem uma esfingomielinase que modifica lipídios da membrana eritrocitária. Essa alteração pode favorecer um efeito cooperativo com produtos de outra bactéria.

No fenômeno CAMP, interessa o **aumento localizado de lise**, e não apenas a existência de hemólise em qualquer área. O efeito resulta da combinação de atividades sobre a membrana. Ele é usado como uma pista fenotípica, junto de outras evidências de identificação.

O resultado não significa que o paciente precise estar infectado pelos dois organismos simultaneamente. Uma interação usada num exame de identificação é diferente de uma relação causal obrigatória na doença. O exame explora uma propriedade que pode ser observada fora da situação clínica.

A **esfingomielina** é um lipídio importante da membrana celular. Quando uma enzima modifica seus componentes, muda a organização física da bicamada e a resposta a outros fatores. Esse exemplo mostra como lesões de membrana podem depender de **cooperação molecular**: um produto prepara o substrato, e outro amplia o efeito, sem que um deles sozinho explique toda a lise.
""",STREP)

add(1795667038846,"""
Um resultado **PYR positivo** indica atividade capaz de hidrolisar um substrato que contém pirrolidonila. A sigla se refere ao tipo de reação usado na identificação. O teste investiga uma propriedade enzimática, e não a produção de pus, o que não deve ser confundido com o início do nome pyogenes.

O **Streptococcus pyogenes** costuma apresentar essa atividade, que pode apoiar sua identificação dentro de um conjunto de características. Enterococos também podem apresentar positividade. Assim, o resultado não pertence exclusivamente a uma espécie.

A interpretação deve combinar morfologia, hemólise e outras evidências pertinentes. Positivo significa que a atividade foi reconhecida naquela amostra; não mede diretamente a gravidade da doença nem substitui a identificação final.

É útil distinguir **marcador de identificação e fator de virulência**. Uma enzima pode ser fácil de reconhecer e ajudar a separar espécies sem ser a principal responsável pelos sintomas. No caso de S. pyogenes, adesão, evasão imune e produtos secretados têm papéis próprios na infecção. Identificar uma atividade metabólica não explica, sozinho, **todo o mecanismo de patogenicidade**.
""",STREP)

add(1795522821196,"""
O **citomegalovírus**, ou CMV, pertence à família dos herpesvírus e possui um genoma de DNA. Depois da infecção inicial, pode persistir no organismo em **latência**, com seu material genético mantido em células do hospedeiro. A reativação ganha importância quando o controle imunológico se enfraquece.

Linfócitos T CD8 reconhecem fragmentos de proteínas apresentados por **MHC de classe I** na superfície celular. Quando a quantidade ou a apresentação desses complexos diminui, a célula infectada pode ser reconhecida com menor eficiência por essa via. O fenômeno afeta a apresentação de antígenos, e não apaga todas as formas de vigilância.

As **células NK** fornecem uma dimensão complementar. Muitos de seus receptores inibitórios reconhecem sinais associados ao MHC I normal. A perda desses sinais pode retirar um freio à ativação. O resultado depende do equilíbrio entre receptores ativadores e inibitórios, não de uma regra de morte automática sempre que MHC I diminui.

O contraste entre **latência e replicação produtiva** ajuda a entender o controle duradouro. Uma célula latentemente infectada não precisa produzir continuamente grandes quantidades de novas partículas. A resposta imune pode limitar episódios de reativação sem eliminar todo o reservatório. Por isso, ausência de doença ativa e eliminação completa do vírus são **estados biológicos diferentes**.
""",('Janeway · Imunobiologia','https://www.ncbi.nlm.nih.gov/books/NBK10757/'))

add(1795655658887,"""
Os **eosinófilos** são granulócitos reconhecidos pelo núcleo frequentemente bilobado e pelos grandes grânulos citoplasmáticos de coloração avermelhada. Seus grânulos contêm proteínas que podem danificar membranas e tecidos. A célula participa tanto de respostas contra certos parasitas quanto de formas de inflamação alérgica.

Na hipersensibilidade imediata, a ativação de mastócitos desencadeia uma fase rápida e prepara o recrutamento de outras células. Mediadores quimiotáticos ajudam a orientar o deslocamento de eosinófilos; a **IL-5** tem papel importante em sua produção, ativação e sobrevivência. O recrutamento resulta de sinais combinados.

A presença de eosinófilos pode prolongar e modificar a lesão inflamatória. Isso ajuda a distinguir a fase tardia de uma simples continuação da liberação inicial de histamina. São diferentes combinações de células e mediadores atuando no mesmo tecido ao longo do tempo.

As **eotaxinas** ilustram a diferença entre dirigir uma célula e mantê-la viva. Essas quimiocinas reconhecem receptores como CCR3 e ajudam a estabelecer uma direção de migração. Já um sinal de sobrevivência pode prolongar a permanência celular depois da chegada. O acúmulo no tecido depende de **entrada, retenção e duração de vida**, e não de um único comando de atração.
""",('Janeway · Imunobiologia','https://www.ncbi.nlm.nih.gov/books/NBK10757/'))

add(1795724936878,"""
O **piruvato** é uma molécula de três carbonos com um grupo cetona junto ao grupo carboxilato. Fica num ponto de encontro entre o metabolismo de açúcares, lactato e alguns aminoácidos. No citosol, sua relação com o lactato depende da reação reversível catalisada pela **lactato desidrogenase**.

Quando lactato é oxidado a piruvato, NAD+ recebe elétrons e se transforma em NADH. O sentido líquido da reação depende das concentrações e do estado de oxidação das coenzimas. A existência de oxigênio favorece certos destinos posteriores, mas não é um reagente da própria LDH.

O piruvato pode entrar na mitocôndria e formar **acetil-CoA**, liberando carbono como CO2. O acetil-CoA alimenta o ciclo de Krebs, e os elétrons retirados dos combustíveis podem chegar à cadeia respiratória. Assim, uma molécula exportada por uma célula ainda conserva carbono aproveitável por outra.

A **carboxilação do piruvato** oferece um destino diferente: formar oxaloacetato. Essa reação repõe intermediários do ciclo de Krebs, em vez de apenas fornecer acetil-CoA para oxidação. A distinção entre **combustível e reposição de intermediários** é útil porque uma célula proliferativa também retira moléculas do ciclo para produzir biomassa.
""",WARBURG)

add(1795724937129,"""
O **VEGF** é um sinal proteico que atua principalmente sobre células endoteliais, favorecendo respostas relacionadas à formação e à permeabilidade dos vasos. A **autofagia** é o encaminhamento de componentes celulares para degradação lisossomal. Uma resposta modifica a relação com o tecido vizinho; a outra recicla material dentro da célula.

Em regiões com pouco oxigênio, fatores de resposta à hipóxia podem aumentar a expressão de VEGF. Isso favorece o crescimento vascular, mas não garante uma rede bem organizada. Vasos tumorais podem permanecer irregulares, permeáveis e insuficientes para a demanda local.

Na autofagia, proteínas e partes de organelas podem ser degradadas e seus componentes reutilizados. O processo pode sustentar a sobrevivência durante limitação de nutrientes, embora seu efeito sobre a evolução tumoral varie com o estágio e o tipo celular. Ele não é simplesmente sinônimo de morte por autodigestão.

O **autofagossomo** tem uma membrana dupla que isola uma porção de material intracelular. Depois de se unir ao compartimento lisossomal, seu conteúdo encontra enzimas hidrolíticas. Essa separação física permite degradar estruturas que não caberiam nos sistemas destinados a proteínas individuais e explica por que a autofagia é importante para **renovação de organelas**, além da recuperação de nutrientes.
""",WARBURG,HIF)

add(1795724937130,"""
A **transição epitélio-mesenquimal** é uma mudança de programa celular que pode reduzir características epiteliais e ampliar propriedades de mobilidade. O **HIF-1** é um fator de transcrição formado por subunidades alfa e beta; sua atividade regula respostas à disponibilidade de oxigênio. São processos relacionados ao microambiente, mas não equivalentes.

Em determinadas células, sinais como TGF-beta favorecem alterações de adesão, citoesqueleto e expressão gênica. A transição pode ser parcial: células podem conservar alguns vínculos epiteliais enquanto adquirem outras propriedades. Não existe necessidade de uma troca completa e uniforme de identidade.

Quando o oxigênio cai, a subunidade alfa de HIF-1 tende a escapar da degradação dependente de hidroxilação. O complexo ativo modifica a expressão de genes de metabolismo e adaptação. As duas respostas podem coexistir, sem que a simples presença de uma prove a outra.

A **E-caderina** participa de junções aderentes entre células epiteliais. Sua ligação ao citoesqueleto ajuda a manter a coesão do grupo. Alterar sua quantidade ou distribuição muda o acoplamento entre vizinhas, mas a invasão depende também de matriz, forças mecânicas e outros sinais. Perder um contato é um componente de um processo maior, e não uma explicação isolada para **toda metástase**.
""",WARBURG,HIF)

add(1795724937480,"""
A **razão NADH/NAD+** compara formas reduzida e oxidada de uma coenzima que transporta elétrons. Uma razão alta representa um conjunto relativamente mais reduzido, mas o valor precisa ser associado ao compartimento: citosol e matriz mitocondrial não compartilham uma única reserva livremente misturada.

Na cadeia respiratória, o NADH entrega elétrons que percorrem transportadores até o oxigênio. Parte dos elétrons pode reduzir oxigênio de forma incompleta, originando espécies reativas. A taxa depende do estado dos transportadores, do potencial de membrana e do funcionamento da cadeia, não apenas de um quociente isolado.

É excessivo afirmar que alta glicólise sempre eleva a razão em toda a célula e, por si só, aumenta o vazamento mitocondrial. A conversão de piruvato em lactato **regenera NAD+ no citosol**, e diferentes fluxos podem produzir estados distintos. A formulação correta exige acompanhar o caminho dos elétrons.

As **lançadeiras de equivalentes redutores** resolvem um problema de compartimentalização. O NADH citosólico não atravessa diretamente a membrana mitocondrial interna; reações acopladas transferem seu poder redutor por intermediários. A lançadeira malato-aspartato é um exemplo. Assim, transportar elétrons entre compartimentos é diferente de **transportar a própria coenzima**.
""",WARBURG)

add(1795724937729,"""
As **defesas antioxidantes** limitam danos provocados por espécies reativas; a **plasticidade de motilidade** é a capacidade de mudar o modo de deslocamento; a **resistência à apoptose** eleva o limiar para ativar a morte celular programada. Esses termos descrevem capacidades diferentes que podem coexistir numa população tumoral.

Antioxidantes incluem enzimas e pequenas moléculas que transformam oxidantes ou recuperam componentes reduzidos. Sua função não é eliminar todo sinal oxidativo: espécies reativas também participam da sinalização normal. Importam intensidade, duração e localização da produção.

Mudanças de citoesqueleto e adesão podem favorecer modos alternativos de movimento. Já a apoptose depende de reguladores que integram estresse e sinais de sobrevivência. A resistência à morte pode contribuir para falha terapêutica, mas não explica sozinha toda resistência a medicamentos.

A **glutationa** exemplifica uma defesa que precisa ser regenerada. Sua forma reduzida participa da remoção de peróxidos e pode formar uma ponte dissulfeto com outra molécula. A glutationa redutase usa NADPH para recuperar a forma reduzida. Proteger a célula exige, portanto, não só possuir antioxidante, mas **manter o fluxo de elétrons que o restaura**.
""",WARBURG)

add(1795724937976,"""
A migração **ameboide** costuma envolver uma célula arredondada que deforma seu corpo e explora espaços disponíveis; a migração **mesenquimal** frequentemente envolve uma forma alongada, adesões à matriz e força de tração. São padrões funcionais, e uma mesma população pode alternar entre eles.

A permeabilidade física da matriz importa. Poros largos podem permitir passagem com menor necessidade de remodelação. Numa rede que limita o movimento, a célula pode depender mais de deformação, tração ou degradação de componentes. Essas possibilidades não estabelecem uma regra universal de que toda matriz densa será degradada.

Integrinas conectam a matriz ao citoesqueleto; mecanismos de actomiosina geram força. Proteases também podem abrir trajetos em certos contextos. O modo observado depende do equilíbrio entre essas capacidades e da geometria do ambiente, além dos sinais recebidos pela célula.

O **núcleo** pode ser o elemento mais difícil de atravessar um espaço estreito. Seu tamanho e sua rigidez impõem uma limitação física diferente daquela do citoplasma. Alterações das laminas nucleares modificam essa deformabilidade, mas deformar demais o núcleo também pode produzir lesão. Migrar envolve, assim, o compromisso entre **passagem mecânica e preservação estrutural**.
""",('Friedl e Alexander · Plasticidade da invasão','https://doi.org/10.1016/j.cell.2011.11.016'))

add(1795724941054,"""
A **LDHA** é uma subunidade da lactato desidrogenase; a **PDK1**, aqui, é a piruvato desidrogenase quinase 1; a **BNIP3** é uma proteína associada a respostas de estresse e à remoção seletiva de mitocôndrias. Os três alvos atuam em pontos diferentes do uso do carbono e da manutenção de organelas.

A LDH permite interconverter piruvato e lactato com troca de elétrons entre NADH e NAD+. A PDK1 fosforila o complexo piruvato desidrogenase e reduz sua atividade, restringindo a formação de acetil-CoA a partir de piruvato. Não se deve confundi-la com a quinase de sinalização também abreviada PDK1.

A BNIP3 pode participar de **mitofagia**, em que mitocôndrias são reconhecidas e encaminhadas à degradação. Esses programas podem ajudar a ajustar o metabolismo à hipóxia. O efeito sobre espécies reativas depende do contexto; não existe garantia de que cada alteração isolada reduza oxidantes em qualquer célula.

A **piruvato desidrogenase** representa uma decisão metabólica importante. Ao converter piruvato em acetil-CoA, ela libera CO2 e produz NADH. Reduzir essa atividade limita a entrada desse combustível na oxidação mitocondrial, mas não bloqueia todos os combustíveis possíveis. Glutamina e ácidos graxos podem continuar alimentando outros pontos do metabolismo, dependendo da célula.
""",WARBURG,HIF)

add(1795724941302,"""
O **FOXP3** é um fator de transcrição central no programa de muitos linfócitos T reguladores. Ele modifica a expressão de genes associados à função supressora e à identidade dessas células. Sua presença e estabilidade resultam de regulação tanto da transcrição quanto da própria proteína.

Há estudos em que HIF-1alpha se associa à redução de FOXP3 durante a diferenciação de linfócitos, favorecendo outro programa funcional. Esse resultado tem **condições específicas** e não deve ser generalizado como destruição obrigatória de FOXP3 em todo linfócito regulador num tumor.

No microambiente tumoral, disponibilidade de nutrientes, lactato, oxigênio e sinais inflamatórios modificam os efeitos de HIF. Em alguns contextos, vias de resposta à hipóxia também podem apoiar sobrevivência ou função reguladora. É necessário distinguir **diferenciação inicial, estabilidade e atividade de células maduras**.

A **estabilidade proteica** é uma dimensão independente da quantidade de RNA mensageiro. Uma proteína pode ser sintetizada e rapidamente removida pelo sistema ubiquitina-proteassomo. Assim, observar menos FOXP3 não permite concluir automaticamente que seu gene deixou de ser transcrito. São necessários dados que separem **produção e degradação**, especialmente ao interpretar mecanismos de regulação imune.
""",HIF,('Dang et al. · Equilíbrio Th17/Treg e HIF','https://pmc.ncbi.nlm.nih.gov/articles/PMC3387678/'))

add(1795724941303,"""
A **arginase** é uma enzima que transforma arginina em ornitina e ureia; a **MMP-9** é uma metaloproteinase capaz de remodelar componentes da matriz extracelular. Uma altera a disponibilidade de um aminoácido, enquanto a outra modifica o ambiente estrutural e a disponibilidade local de sinais.

Em populações mieloides de certos tumores, maior atividade de arginase pode reduzir arginina disponível aos linfócitos. Isso pode limitar processos necessários à sua ativação e proliferação. O resultado depende da intensidade do consumo, do fornecimento e das células presentes no local.

A MMP-9 pode participar de remodelação de matriz e de processos ligados a vasos e migração celular. Ela não é sinônimo de imunossupressão nem atua apenas em tumores. HIF e sinais inflamatórios podem modificar a expressão desses programas, com efeitos que variam entre populações mieloides.

A **ornitina** produzida pela arginase possui destinos próprios. Pode fornecer matéria-prima para poliaminas, ligadas a crescimento celular, e participar de vias que se conectam à síntese de prolina. A reação não apenas retira um nutriente de circulação: ela **redireciona carbono e nitrogênio para outros produtos**, o que ajuda a entender a relação entre metabolismo e reparo tecidual.
""",HIF)

add(1795724941652,"""
A **IDO**, indoleamina 2,3-dioxigenase, catalisa a etapa inicial da degradação do triptofano pela via da quinurenina. A enzima incorpora oxigênio ao anel do substrato e forma um produto que será convertido em quinurenina. Sua expressão pode ocorrer em células tumorais e em células do hospedeiro.

Essa via pode limitar respostas de linfócitos de duas maneiras complementares: reduzindo a disponibilidade de **triptofano** e aumentando metabólitos com efeitos sinalizadores. Não se trata, portanto, apenas de competição física por alimento entre tumor e linfócito.

O efeito imunológico varia com a célula, a disponibilidade de substrato e o conjunto de sinais locais. Também existem outras enzimas capazes de encaminhar triptofano à mesma via. A presença de IDO é uma evidência mecanística possível, mas não prova sozinha o grau de imunossupressão do tecido.

A **quinurenina** pode atuar no receptor de hidrocarbonetos arila, um regulador de transcrição sensível a pequenas moléculas. Isso conecta a quebra de um aminoácido a mudanças de expressão gênica. A consequência depende do contexto celular; o ponto central é que **um metabólito também pode ser sinal**, e não apenas um resíduo do catabolismo.
""",('Munn e Mellor · IDO no microambiente tumoral','https://pmc.ncbi.nlm.nih.gov/articles/PMC4916957/'))

add(1795724941903,"""
A **angiogênese** é a formação de vasos a partir de uma rede vascular preexistente. Envolve ativação de células endoteliais, mudança de contatos e organização de novos trajetos para o sangue. É diferente da simples dilatação de um vaso e participa tanto de processos normais quanto de doenças.

Num tumor, sinais liberados por células neoplásicas e pelo estroma podem estimular esse crescimento. A hipóxia é um estímulo importante, mas não é a única origem desses sinais. Vias oncogênicas e inflamação também podem contribuir antes de existir limitação intensa de oxigênio.

Mais vasos não significam necessariamente perfusão eficiente. A rede tumoral pode ter trajetos irregulares, permeabilidade elevada e fluxo desigual. A demanda do tecido também muda, permitindo que regiões mal oxigenadas coexistam com áreas relativamente bem supridas.

Os **pericitos** ajudam a estabilizar pequenos vasos e interagem com o endotélio na parede vascular. Seu recrutamento e sua organização podem ser anormais em tumores, contribuindo para uma estrutura menos regular. A qualidade de um vaso depende, portanto, de **maturação e organização**, além de sua simples presença num corte histológico.
""",HIF,WARBURG)

add(1795724941904,"""
A **glicólise aeróbia** é a produção importante de lactato a partir da glicose apesar de haver oxigênio; o **HIF-1** é um regulador de expressão gênica que coordena respostas metabólicas e vasculares à disponibilidade de oxigênio. Um descreve um padrão de fluxo, e o outro é parte de sua regulação possível.

Sinais de crescimento e alterações oncogênicas podem favorecer captação de glicose e produção de lactato antes de a massa tumoral desenvolver hipóxia marcante. Por isso, o efeito Warburg não exige que a falta de oxigênio tenha sido seu primeiro estímulo.

Quando o fornecimento se torna insuficiente, a estabilização de HIF-1alpha pode reforçar adaptações de metabolismo, vasos e sobrevivência. Entretanto, a sequência não é idêntica em todos os tumores. HIF também pode ser ativado por mecanismos que não dependem diretamente de baixa tensão de oxigênio.

A proteína **VHL** participa do reconhecimento da subunidade alfa previamente hidroxilada, encaminhando-a à degradação. Se esse reconhecimento falha, o sinal de HIF pode persistir mesmo em oxigenação adequada. Esse é um exemplo de **pseudohipóxia**: a célula ativa parte do programa de falta de oxigênio sem que a disponibilidade ambiental seja a única explicação.
""",WARBURG,HIF)

add(1795756680754,"""
A via **intrínseca da apoptose** integra sinais internos de estresse na membrana externa da mitocôndria. Seu ponto decisivo é a permeabilização que permite a saída de proteínas, como o citocromo c, envolvidas na ativação de caspases. Ela não corresponde simplesmente a uma cadeia com determinado número de etapas.

Proteínas da família BCL2 ajustam o limiar para essa permeabilização. BAX e BAK promovem a abertura; outros membros restringem sua ativação. Sinais de dano podem deslocar o equilíbrio, permitindo que a célula execute um programa de morte organizado.

Tumores podem alterar esse controle por diferentes mecanismos. A via extrínseca, iniciada por receptores de morte, também possui reguladores e pode ser bloqueada. Contar etapas não explica, por si só, a frequência com que uma via é alterada no câncer; é necessário considerar **as alterações efetivamente selecionadas**.

O **apoptossomo** liga a mitocôndria à execução. Depois de liberado, o citocromo c participa da organização de APAF1 numa plataforma que recruta e ativa caspase-9. A montagem por proximidade permite amplificar o sinal e ativar caspases executoras. A saída mitocondrial é, portanto, uma mudança espacial com consequência bioquímica concreta.
""",('Alberts · Apoptose','https://www.ncbi.nlm.nih.gov/books/NBK26873/'))

add(1795756681145,"""
A **BCL2** e a **MCL1** são proteínas antiapoptóticas da família BCL2, capazes de manter sob controle proteínas que favorecem a permeabilização mitocondrial. Elas possuem preferências diferentes de ligação e regulação. A atividade depende da quantidade de cada parceiro e dos sinais recebidos pela célula.

Em condições de estresse, proteínas que contêm o domínio BH3 podem neutralizar membros protetores e favorecer BAX e BAK. Quando estes se tornam ativos, a membrana externa mitocondrial permite a saída de fatores que levam à ativação de caspases.

Mais BCL2 ou MCL1 pode elevar o limiar de morte, permitindo sobrevivência em condições que eliminariam outra célula. Isso não significa que a mitocôndria esteja protegida contra qualquer estímulo. O resultado depende de **equilíbrio de interações**, e não apenas da presença de uma proteína.

A **meia-vida da MCL1** é relativamente curta e sua quantidade responde rapidamente a sinais de síntese e degradação. Essa característica pode permitir ajustes rápidos de sobrevivência. Já a estabilização anormal ou a produção aumentada prolonga a proteção. Regular uma via de morte envolve, assim, não só quais proteínas existem, mas **quanto tempo permanecem disponíveis**.
""",('Alberts · Apoptose','https://www.ncbi.nlm.nih.gov/books/NBK26873/'))

add(1795756685251,"""
A **senescência** é um estado de parada estável da proliferação em que a célula permanece viva. Pode acompanhar mudanças de forma, secreção e metabolismo. Sua indução tem várias origens, entre elas dano persistente e perda de proteção telomérica; não é sinônimo de morte nem de repouso fisiológico.

Telômeros disfuncionais podem manter uma resposta de dano que ativa freios do ciclo. As vias p53-p21 e p16-RB ajudam a impedir nova replicação. Se esses controles falham, a célula pode prosseguir sem que as extremidades cromossômicas tenham sido reparadas.

Essa continuidade de divisão não constitui recuperação. Extremidades desprotegidas podem participar de fusões e outros rearranjos, favorecendo uma etapa de crise em populações que persistem. A possibilidade de ultrapassar um freio deve ser distinguida da **capacidade de manter um genoma funcional**.

A diferença para **quiescência** está na reversibilidade e no programa celular. Uma célula quiescente pode retornar ao ciclo quando recebe um estímulo apropriado, preservadas suas condições. A senescência envolve barreiras mais estáveis e alterações adicionais. Ambas podem reduzir a incorporação de marcadores de proliferação, mas o mesmo achado isolado não demonstra que sejam o mesmo estado.
""",TELO)

add(1795756685497,"""
Um **promotor** é uma região de DNA associada ao início da transcrição de um gene. Nela se organiza o recrutamento da maquinaria que produz RNA, em interação com fatores reguladores e com a cromatina. Sua atividade não depende apenas de ser chamado forte ou fraco: **tipo celular e contexto regulatório** também importam.

Um rearranjo pode colocar um gene sob novos elementos reguladores; uma mutação pode criar ou alterar locais reconhecidos por fatores de transcrição. Essas são formas diferentes de modificar expressão. Elementos distantes, os enhancers, também podem participar.

No controle da telomerase, o efeito relevante é alterar a disponibilidade de componentes necessários à atividade enzimática, especialmente TERT. A telomerase, porém, é uma ribonucleoproteína: ativar um gene não dispensa todos os demais componentes de sua montagem e função.

A **cromatina do promotor** influencia o acesso à sequência. Nucleossomos e modificações de histonas podem favorecer ou restringir a ocupação por reguladores. Por isso, encontrar um motivo de ligação no DNA não prova que ele esteja ocupado naquele tecido. A regulação exige relacionar **sequência, acessibilidade e proteínas presentes**.
""",TELO,DNA)

add(1795756685756,"""
A **ATM** e a **ATR** são quinases que coordenam respostas a diferentes configurações de estresse no DNA. A ATM está fortemente associada à resposta a quebras de fita dupla; a ATR responde a estruturas que incluem DNA de fita simples revestido por proteínas apropriadas. Elas distribuem sinais por fosforilação de múltiplos alvos.

Uma extremidade cromossômica normal também contém DNA que poderia ser confundido com lesão. A shelterina evita essa interpretação e restringe reações de reparo inadequadas. TRF2 e POT1 contribuem para proteger aspectos distintos da estrutura telomérica.

Quando essa proteção se perde, podem ser ativadas vias de ATM ou ATR conforme a estrutura exposta. A resposta converge sobre controle do ciclo e outras decisões celulares. Isso não significa que a retirada de qualquer componente produza sempre **uma única via exclusiva** em toda condição.

O **DNA de fita simples** também aparece temporariamente na replicação normal. A diferença entre uma etapa fisiológica e um problema depende de extensão, persistência e proteínas associadas. Revesti-lo com RPA protege a fita e cria uma plataforma de sinalização apropriada. A célula reconhece, portanto, **estruturas organizadas com proteínas**, e não uma palavra abstrata chamada dano.
""",TELO,DNA)

add(1795756686001,"""
A **p16**, também chamada p16INK4A, é uma proteína inibidora de quinases dependentes de ciclina codificada pelo locus CDKN2A. Liga-se a CDK4 e CDK6 e limita sua participação no avanço do ciclo. Atua como um freio regulador, sem remover diretamente uma lesão do DNA.

CDK4/6 associadas a ciclinas favorecem mudanças de fosforilação de RB. A forma de RB que retém fatores E2F restringe a expressão de genes necessários à entrada na fase S. A ação de p16 ajuda a manter esse bloqueio.

Essa via pode participar da senescência junto de outros sistemas, como p53-p21. A intensidade do papel de cada via varia com a célula e o estímulo. Não se deve reduzir toda parada proliferativa a uma proteína ou considerar que qualquer quantidade de p16 prova senescência.

O locus **CDKN2A** produz também um regulador distinto, ARF, por uma organização alternativa de transcritos e de leitura. ARF pode interferir no controle de p53 por MDM2. Assim, alterações de uma mesma região genômica podem afetar **duas redes supressoras**, embora p16 e ARF sejam proteínas diferentes com parceiros diferentes.
""",TELO,DNA)

add(1795756686249,"""
O **estresse replicativo** é a dificuldade de completar a cópia do DNA; a **shelterina** é um complexo de proteínas que reconhece os telômeros; o **dano oxidativo** resulta de reações que modificam bases ou outras partes da molécula. São categorias distintas de ameaça à estabilidade das extremidades cromossômicas.

Sequências repetitivas e estruturas particulares tornam os telômeros regiões desafiadoras para a replicação. Forquilhas podem encontrar obstáculos e deixar regiões incompletas. A proteção adequada depende tanto da cópia do DNA quanto da organização final da extremidade.

A perda de componentes da shelterina pode expor sinais que ativam respostas de dano e junção inadequada. Oxidação pode acrescentar lesões químicas, e encurtamento pode reduzir a margem disponível de proteção. Esses mecanismos podem interagir, sem serem sinônimos de um único processo.

A **8-oxoguanina** é um exemplo de base modificada por oxidação. Sua geometria pode favorecer pareamento inadequado durante a cópia. Reparar a lesão exige reconhecer a base alterada e restaurar a informação, uma tarefa diferente de simplesmente acrescentar repetições à ponta. Por isso, manter o comprimento telomérico não corrige automaticamente **todas as lesões químicas do telômero**.
""",TELO,DNA)

add(1795756686499,"""
A **p53** é um fator de transcrição codificado por TP53 que altera a expressão de genes de resposta ao estresse. Sua quantidade e atividade são reguladas por proteínas como MDM2 e por sinais de dano. Pode favorecer reparo, parada proliferativa ou apoptose, conforme o contexto.

Quando telômeros deixam de proteger adequadamente as extremidades, a resposta de dano pode aumentar a atividade de p53. A indução de p21 ajuda a bloquear o ciclo. Em outras condições, sinais pró-apoptóticos contribuem para eliminar a célula.

Perder p53 pode permitir que algumas células continuem proliferando com cromossomos desprotegidos. Contudo, fusão não é consequência obrigatória da ausência de p53 sozinha: depende de **extremidades disponíveis e vias de junção**. RB, p16 e outros controles também influenciam a resposta.

A **p21** exemplifica a ligação entre transcrição e decisão do ciclo. Ela inibe complexos de quinases que promovem progressão, reduzindo a entrada em nova fase de cópia. Esse bloqueio ganha tempo ou sustenta uma parada estável, mas não restaura material perdido. Impedir divisão e reparar DNA são **tarefas complementares**, não equivalentes.
""",TELO,DNA)

add(1795756686751,"""
A **recombinação** usa semelhança de sequência para promover interações entre moléculas de DNA. Pode permitir que uma fita reconheça outra como molde e seja estendida por síntese. Esse princípio também participa de formas de manutenção telomérica que não utilizam telomerase.

No alongamento alternativo dos telômeros, ou ALT, a célula aproveita DNA telomérico como fonte de informação para nova cópia. O resultado não é uma repetição produzida a partir do RNA da telomerase, mas uma extensão dependente de outra sequência de DNA.

ALT ocorre em um subconjunto de tumores e costuma acompanhar grande heterogeneidade de comprimento telomérico. Detectar pouca atividade de telomerase, portanto, não basta para excluir manutenção de telômeros. A população pode empregar **uma rota biologicamente diferente**.

Os **corpos nucleares associados a ALT** reúnem proteínas PML, DNA telomérico e fatores relacionados à manutenção do genoma. Eles são uma característica encontrada em muitas células que usam essa rota. Sua presença fornece uma pista estrutural, mas não deve ser confundida com prova isolada de todo o mecanismo: identificar um compartimento e demonstrar o **fluxo de síntese** são perguntas diferentes.
""",TELO)

add(1795756687121,"""
A **telomerase** é um complexo que estende DNA usando um RNA como molde; o **ALT** reúne mecanismos de extensão associados à recombinação; uma **translocação não recíproca** transfere material cromossômico sem uma troca equivalente no sentido oposto. Os termos descrevem soluções de naturezas diferentes.

A telomerase acrescenta repetições à extremidade rica em guanina. No ALT, sequências teloméricas de DNA participam como molde. Em certos rearranjos, uma extremidade pode adquirir material protetor de outro cromossomo, alterando sua organização.

Reestabelecer proteção reduz a disponibilidade de pontas para fusão, mas não apaga os rearranjos anteriores. Também não basta ativar uma dessas rotas para garantir sobrevivência a qualquer lesão. A célula precisa continuar mantendo outras funções essenciais.

A distinção entre **reparo de uma ponta e estabilidade global** é importante. Um cromossomo pode adquirir um telômero funcional e, ao mesmo tempo, permanecer com amplificações, deleções ou translocações em outras regiões. O evento que permite nova divisão preserva uma configuração existente; ele não funciona como um comando para **voltar ao genoma original**.
""",TELO,DNA)

add(1795756687377,"""
Um cromossomo **dicêntrico** contém duas regiões centroméricas. O centrômero é o local onde se organiza o cinetócoro, estrutura que interage com os microtúbulos do fuso. Ter dois centrômeros ativos numa mesma molécula pode criar conflitos mecânicos durante a segregação.

Se as duas regiões se ligarem a polos opostos, o DNA entre elas pode formar uma ponte na anáfase. Dependendo da configuração e do que acontece com a ponte, podem surgir rupturas ou outros rearranjos. A fusão de extremidades desprotegidas é uma origem possível desse problema.

As pontas resultantes podem participar de novas junções, alimentando ciclos de quebra-fusão-ponte. A repetição favorece perdas, ganhos e reorganização de material. O destino não é uma ruptura obrigatória no mesmo local nem um aumento uniforme de alterações em toda célula.

Há **dicêntricos funcionalmente estáveis** quando um dos centrômeros é inativado ou quando a geometria permite comportamento coordenado. Isso mostra que contar regiões centroméricas não basta para prever a mecânica. A consequência depende de **quais cinetócoros estão ativos e como se orientam**, uma qualificação importante ao relacionar estrutura e segregação.
""",TELO,DNA)

add(1795756687626,"""
O **pleomorfismo nuclear** é a variação de tamanho e forma dos núcleos numa população de células. Pode incluir núcleos grandes, contornos irregulares e diferenças acentuadas entre vizinhas. É uma descrição morfológica, e não o nome de uma alteração cromossômica única.

Mudanças no conteúdo de DNA podem contribuir para essa aparência. Aneuploidia altera o número de certos cromossomos; poliploidia aumenta conjuntos completos. Rearranjos, organização da cromatina e propriedades do envelope também influenciam o aspecto do núcleo.

Pontes e segregação anormal podem participar da instabilidade que acompanha tumores. Entretanto, não se pode deduzir, só pela forma do núcleo, qual evento específico ocorreu. A morfologia oferece indícios que precisam ser relacionados ao tecido, ao padrão de crescimento e a outras evidências.

A **relação núcleo-citoplasma** acrescenta outra dimensão. Uma célula pode ter núcleo relativamente grande sem que o núcleo seja extremamente irregular; outra pode apresentar contorno anormal sem grande aumento proporcional. O exame histológico combina esses e outros critérios. Nenhum deles, isoladamente, substitui a avaliação de **arquitetura e comportamento invasivo**.
""",TELO)

add(1795756687875,"""
A faixa **85–95%** expressa uma estimativa de frequência de atividade de telomerase em amostras de neoplasias estudadas. É um intervalo aproximado, dependente dos tipos de tumor e dos métodos avaliados. Não representa uma lei biológica nem a porcentagem de células positivas em todo tumor individual.

A telomerase favorece manutenção das extremidades cromossômicas e pode apoiar proliferação prolongada. Parte dos tumores utiliza mecanismos alternativos de manutenção telomérica. Assim, ausência de atividade detectável da enzima não equivale automaticamente a incapacidade de manter telômeros.

A atividade também não é exclusiva do câncer: células germinativas, certas populações progenitoras e linfócitos ativados podem apresentá-la. Essa sobreposição precisa ser considerada quando se discute seletividade de uma intervenção. Além disso, a enzima possui **componentes de RNA e proteína**, não é o produto completo de um único gene.

Uma **frequência de grupo** não fornece, sozinha, o resultado de um exame individual. Ela informa quão comum é o mecanismo no conjunto estudado; o tumor específico pode diferir. Escolher um alvo terapêutico requer demonstrar dependência e avaliar tecidos normais, em vez de transformar uma porcentagem alta em **garantia de resposta ou ausência de toxicidade**.
""",TELO,('Hiyama et al. · Telomerase em células normais','https://pubmed.ncbi.nlm.nih.gov/7561072/'))

add(1795756688126,"""
A **inibição direta** reduz a atividade de um alvo molecular; a **imunoterapia ativa** procura induzir uma resposta imune do próprio organismo; agentes que **alteram estruturas teloméricas** interferem com configurações físicas do DNA e de suas interações. São estratégias definidas pelo ponto em que atuam, não pelo mesmo mecanismo de morte.

Uma intervenção sobre a telomerase pode reduzir a extensão de telômeros. Uma resposta imune pode reconhecer antígenos relacionados a componentes da enzima. Alterar estruturas teloméricas pode modificar sua proteção ou acessibilidade. Esses efeitos têm escalas de tempo e limitações diferentes.

Não se deve supor que todas essas estratégias preservem automaticamente os tecidos normais. Alguns tecidos fisiológicos dependem de manutenção telomérica, e alvos relacionados também podem estar presentes fora do tumor. Racional biológico, resposta imune mensurável e benefício clínico são **níveis distintos de evidência**.

A **demora até o efeito** é especialmente importante na inibição de extensão. Uma célula com reserva telomérica pode continuar se dividindo antes de algumas pontas se tornarem criticamente disfuncionais. Já interferir diretamente com proteção telomérica pode produzir outra dinâmica. O tempo de resposta depende, portanto, de **qual função foi atingida e do estado inicial das extremidades**.
""",TELO)

add(1795756688377,"""
O **imetelstat** é um oligonucleotídeo que reconhece a região molde do RNA da telomerase. O **INVAC-1** é uma estratégia de vacina de DNA investigada para induzir resposta imune contra a subunidade proteica da telomerase. Um age diretamente sobre a função do complexo; o outro procura mobilizar reconhecimento imunológico.

Na telomerase, o RNA fornece a sequência que orienta o acréscimo de repetições ao DNA. O imetelstat interfere com essa disponibilidade funcional do molde. É mais preciso descrever essa interação do que afirmar que ele apenas impede qualquer DNA de chegar à enzima.

Uma vacina terapêutica contra um antígeno tumoral não precisa produzir telomerase funcional para ter seu objetivo imunológico. Sua avaliação exige separar segurança, reconhecimento do antígeno e benefício clínico. A presença de uma resposta imune não garante, isoladamente, regressão tumoral.

Na **apresentação por MHC I**, peptídeos derivados de proteínas intracelulares podem ser expostos na superfície celular e reconhecidos por linfócitos CD8. Isso permite ao sistema imune perceber uma proteína que originalmente atua no interior da célula. O alvo do reconhecimento é o **complexo peptídeo-MHC**, não uma enzima intacta visível do lado externo.
""",TELO,('Estudo de fase I · INVAC-1','https://pubmed.ncbi.nlm.nih.gov/31558479/'))

add(1795756688625,"""
Um **ponto de controle** limita a progressão do ciclo diante de problemas; a **crise telomérica** é uma fase de grande instabilidade e perda de viabilidade; a **telomerase** pode permitir a manutenção de extremidades em células que conseguem sobreviver. Os termos se referem a regulação, estado populacional e atividade molecular, respectivamente.

Ultrapassar uma parada não remove a causa do estresse. Se telômeros continuam se tornando disfuncionais, fusões e segregação anormal podem comprometer a população. Muitas células deixam de produzir descendentes viáveis, mesmo que ainda consigam iniciar divisões.

Uma célula que estabelece manutenção telomérica pode passar a sustentar proliferação mais duradoura. Essa possibilidade depende de outras funções preservadas e não significa que todas as células em crise serão resgatadas. O que se observa é a sobrevivência e expansão de **subconjuntos selecionados**.

A diferença entre **sobrevivência individual e expansão clonal** ajuda a interpretar a sequência. Permanecer vivo por algum tempo não é o mesmo que gerar muitas gerações de descendentes. Um tumor persistente precisa combinar viabilidade, divisão e manutenção estrutural suficiente. Uma adaptação que melhora apenas um desses aspectos pode ser insuficiente para sustentar o clone.
""",TELO)

add(1795756688998,"""
A faixa **1 a 3 quilobases** descreve uma ordem de grandeza de segmentos teloméricos curtos num modelo ou conjunto de células. Uma quilobase corresponde a mil posições de sequência. O valor não é um comprimento obrigatório para todos os tumores nem uma medida direta da proteção de cada extremidade.

O comprimento observado resulta do equilíbrio entre perda durante divisões, processamento das pontas e mecanismos de reposição. A atividade de telomerase pode permitir manutenção de telômeros relativamente curtos, sem restaurar os comprimentos encontrados no início da vida.

A estabilidade funcional depende também da organização proteica. Dois telômeros com tamanho parecido podem diferir na proteção, e uma média populacional pode esconder pontas muito curtas. Por isso, um número médio não representa sozinho **todas as extremidades de todas as células**.

O **telômero mais vulnerável** pode limitar a divisão antes de a média do conjunto parecer extremamente baixa. Uma única extremidade incapaz de manter proteção adequada pode sinalizar dano persistente. Esse fato ajuda a entender por que a distribuição dos comprimentos e sua heterogeneidade acrescentam informação que se perde quando se comunica apenas **um valor médio**.
""",TELO)

add(1795756689249,"""
Um **cariótipo complexo** apresenta múltiplas alterações cromossômicas. Pode incluir perdas, ganhos e rearranjos estruturais, cuja combinação depende da doença e do critério de classificação. A expressão descreve o estado dos cromossomos; não identifica sozinha a sequência de eventos que o produziu.

Durante instabilidade telomérica, fusões e segregação anormal podem gerar novas combinações. Outras fontes de lesão e falhas de manutenção também contribuem. Assim, um cariótipo complexo é compatível com diferentes histórias de instabilidade, e não exclusivo da crise telomérica.

Reestabelecer manutenção das pontas pode reduzir novos eventos relacionados a extremidades desprotegidas. Os rearranjos já incorporados ao genoma podem permanecer nos descendentes. Estabilizar uma função não significa reverter automaticamente **alterações herdadas pelo clone**.

A distinção entre **cariótipo e mutação de sequência** é útil. O cariótipo convencional observa cromossomos e rearranjos em escala relativamente grande; pequenas variantes podem não ser visíveis. Uma célula pode ter muitos defeitos de sequência com aparência cromossômica simples, ou grandes alterações estruturais. Cada técnica revela **uma escala diferente da organização genética**.
""",TELO,DNA)

add(1795756689498,"""
A **8-oxoguanina** é uma base alterada por oxidação; a **O6-metilguanina** carrega um grupo metila numa posição específica da guanina; os **dímeros de pirimidina** unem covalentemente bases vizinhas da mesma fita. As lesões diferem em química e geometria, o que modifica como são reconhecidas.

Algumas lesões alteram o pareamento sem produzir uma grande deformação; outras distorcem a hélice ou impedem a progressão da síntese. Essa diferença ajuda a organizar as vias de manutenção. Reconhecer uma base alterada e remover um trecho contendo uma distorção são operações distintas.

A associação com uma via é útil, mas não deve ser entendida como exclusividade absoluta em todas as condições. Reversão direta, excisão de bases e excisão de nucleotídeos tratam classes diferentes de problemas; suas limitações podem exigir respostas adicionais.

A **MGMT** corrige certas alquilações transferindo o grupo da base para um resíduo da própria proteína. Depois dessa transferência, a molécula enzimática não repete indefinidamente a mesma função. É um mecanismo diferente da retirada de um fragmento seguida de síntese: a lesão é **quimicamente revertida**, e a proteína assume a modificação.
""",DNA)

add(1795756689499,"""
A **uracila** é uma base pirimidínica comum no RNA, mas sua presença em determinados pontos do DNA pode sinalizar alteração de citosina. Um **malpareamento** é a combinação inadequada de bases entre as duas fitas. Os dois problemas podem surgir por origens diferentes e exigir reconhecimento distinto.

A desaminação da citosina modifica sua estrutura química e a converte em uracila. Se a alteração não for corrigida antes de nova cópia, pode mudar a informação transmitida. Reconhecer a base imprópria permite iniciar excisão de base e restaurar a sequência usando a fita complementar.

Erros de replicação podem deixar bases que não formam o par esperado, além de pequenos laços de inserção ou deleção. O sistema de reparo de malpareamentos remove material da fita apropriada e permite nova síntese. O problema inicial não precisa ser uma base quimicamente danificada.

A **desaminação de 5-metilcitosina** gera timina, uma base normal do DNA. Isso torna o reconhecimento mais difícil que encontrar uracila: é necessário perceber o par incompatível e identificar qual informação deve ser preservada. Essa química ajuda a explicar por que certos locais de citosina metilada são **pontos frequentes de mutação**.
""",DNA)

add(1795756696426,"""
A **leucemia** é uma neoplasia do sistema hematopoético que se manifesta predominantemente na medula óssea e, com frequência, no sangue. Existem formas mieloides e linfoides, agudas e crônicas. O termo descreve uma família de doenças, não apenas uma contagem elevada de leucócitos.

Na ataxia-telangiectasia, a perda da atividade de ATM compromete a coordenação de respostas a quebras do DNA. Linfócitos atravessam etapas fisiológicas de corte e religação ao formar seus receptores. A instabilidade dentro dessas células contribui para predisposição a neoplasias linfoides.

A imunodeficiência pode modificar o controle de infecções e outras interações, mas reduzir o risco de câncer apenas a falta de vigilância é incompleto. Importam os defeitos de **manutenção genômica da própria célula precursora**. A apresentação tumoral também muda conforme a idade e o tipo de alteração.

A diferença entre **leucemia e linfoma** nem sempre separa origens moleculares distintas. Algumas neoplasias linfoides podem se apresentar com maior envolvimento de sangue ou como massas teciduais, compartilhando características celulares. A distribuição anatômica ajuda a nomear a apresentação, enquanto exames adicionais definem a identidade. Forma de apresentação e **linhagem da célula** são eixos complementares.
""",('GeneReviews · Ataxia-telangiectasia','https://www.ncbi.nlm.nih.gov/books/NBK26468/'))

add(1795756696776,"""
A **H3K4me3** é uma modificação da histona H3: a lisina na posição 4 carrega três grupos metila. A notação especifica a proteína, o aminoácido, a posição e o estado de metilação. Costuma estar enriquecida em regiões de início de transcrição, associadas a promotores ativos ou preparados para atividade.

A modificação não altera a sequência de bases. Proteínas que depositam, removem ou reconhecem marcas participam da organização funcional da cromatina. A consequência depende dos parceiros presentes e de outras características da região.

É inadequado tratar toda metilação de histona como repressora. H3K4me3 tem associação diferente de marcas como H3K27me3 e H3K9me3. Tampouco a presença de uma marca isolada garante que um gene esteja produzindo grande quantidade de RNA naquele momento.

Os **promotores bivalentes** ilustram essa limitação. Em certos estados celulares, uma região pode exibir sinais associados à ativação e à repressão, como H3K4me3 e H3K27me3. Essa organização está relacionada à regulação de genes de desenvolvimento. Ler uma marca exige considerar **o conjunto e o estado celular**, em vez de atribuir a cada símbolo uma ordem universal de ligar ou desligar.
""",('Baylin e Jones · Epigenoma do câncer','https://doi.org/10.1038/nrc3130'))

add(1795756697147,"""
**Hipometilado** significa ter menor metilação em relação a uma referência; **hipermetilado**, maior metilação. No DNA de mamíferos, a discussão frequentemente envolve citosinas em dinucleotídeos CpG. A comparação deve especificar a região: uma média do genoma não descreve todos os promotores.

Num câncer, perda ampla de metilação pode coexistir com ganhos focais em determinadas ilhas CpG. Essas mudanças não são contraditórias, porque ocorrem em partes diferentes do genoma. O efeito depende da função da região e das proteínas que interagem com ela.

A metilação de certos promotores pode contribuir para silenciamento estável, inclusive de genes supressores. Perda em outras regiões pode alterar repetidos e organização genômica. Nenhum desses resultados deve ser deduzido apenas de uma porcentagem global de citosinas metiladas.

A **manutenção após replicação** explica a persistência de parte dessas marcas. Quando o DNA é copiado, a fita nova inicialmente não reproduz todas as modificações químicas da fita antiga. Sistemas de manutenção reconhecem configurações apropriadas e podem restaurar o padrão na nova fita. A herança epigenética exige, portanto, **copiar informação química além da sequência de bases**.
""",('Baylin e Jones · Epigenoma do câncer','https://doi.org/10.1038/nrc3130'))

add(1795756697399,"""
O **ambiente** inclui exposições externas; a **dieta** fornece substratos e modifica sinais metabólicos; o **estresse celular** reúne perturbações como dano e desequilíbrio de oxigênio ou nutrientes. Esses fatores podem influenciar cromatina por caminhos diferentes. Nenhum deles determina uma marca única de forma obrigatória.

Enzimas que modificam DNA e histonas dependem de substratos, cofatores e condições celulares. Sinais de inflamação ou dano também alteram reguladores de transcrição. Assim, uma exposição pode modificar tanto a atividade imediata quanto estados mais persistentes de expressão.

Não alterar a sequência não torna toda mudança epigenética facilmente reversível. Alguns estados se mantêm por muitas divisões; outros mudam rapidamente. Demonstrar associação entre exposição e marca também não basta para provar que a marca causou uma doença.

O metabolismo de **um carbono** ajuda a conectar nutrientes e metilação. Folato e outras vias fornecem unidades para reações que sustentam a produção de S-adenosilmetionina, doadora de grupos metila. Isso mostra uma dependência bioquímica concreta, mas não significa que variar um alimento determine sozinho o padrão de metilação de um gene: importam **transporte, regulação e destino metabólico**.
""",('Baylin e Jones · Epigenoma do câncer','https://doi.org/10.1038/nrc3130'))

add(1795756697650,"""
O **vorinostat** e a **romidepsina** são inibidores de histona desacetilases, enzimas que removem grupos acetila de certas proteínas. Suas estruturas e perfis de ação diferem. O efeito celular não se restringe a um único gene supressor nem apenas às histonas.

A acetilação de lisinas pode modificar interações entre proteínas e DNA e criar locais reconhecidos por reguladores. Inibir sua remoção altera o equilíbrio entre estados acetilados e desacetilados. A resposta de expressão gênica depende da região e do contexto celular.

É incorreto chamar a desacetilação de uma marca de silenciamento única e supor que bloqueá-la sempre reative todos os supressores. Esses medicamentos produzem efeitos amplos sobre regulação, ciclo e sobrevivência. Seu uso clínico depende de indicação e evidências específicas.

A **carga elétrica da lisina** esclarece parte do mecanismo físico. Sua cadeia lateral costuma carregar carga positiva; a acetilação neutraliza esse grupo, modificando contatos eletrostáticos e reconhecimento por outras proteínas. Isso pode favorecer acesso em certos contextos, mas a organização da cromatina inclui muitas outras interações. A química ajuda a explicar possibilidades, sem impor **uma consequência universal a todo gene**.
""",('Baylin e Jones · Epigenoma do câncer','https://doi.org/10.1038/nrc3130'))

add(1795756697651,"""
A **azacitidina** e a **decitabina** são análogos de nucleosídeos que interferem na atividade de DNA metiltransferases após incorporação em ácidos nucleicos. A decitabina está relacionada à forma desoxirribonucleosídica; a azacitidina também possui efeitos ligados à incorporação em RNA. Não são agentes que simplesmente apagam uma marca de todas as células.

Durante sua interação com substratos modificados, metiltransferases podem ficar aprisionadas e perder disponibilidade funcional. Com novas divisões, a manutenção de parte dos padrões de metilação pode diminuir. Os efeitos incluem mudanças regulatórias e, conforme exposição e contexto, toxicidade celular.

Alterar metilação pode modificar expressão de diferentes conjuntos de genes. Isso não garante reativação seletiva de supressores nem restauração do epigenoma original. A resposta clínica depende da doença e das características da população tratada.

A **dependência de síntese e divisão** ajuda a compreender o tempo de certas alterações. Se a fita nova não recebe o mesmo padrão de metilação da antiga, divisões sucessivas podem reduzir a proporção de posições metiladas. Esse mecanismo é diferente da remoção ativa imediata em cada sítio. Menor manutenção e **apagamento químico direto** não são a mesma operação.
""",('Baylin e Jones · Epigenoma do câncer','https://doi.org/10.1038/nrc3130'))

add(1795667028671,"""
**Inibir** uma enzima significa reduzir sua capacidade de transformar um substrato nas condições consideradas. Isso pode acontecer por ligação reversível ou por mecanismos que diminuem a quantidade de enzima funcional. O efeito depende da concentração do inibidor e de qual proteína está sendo avaliada.

A isoniazida pode inibir isoformas de citocromo P450, com evidências importantes para CYP2C19 e CYP3A. Não existe uma única enzima chamada CYP450 com resposta uniforme. A família reúne proteínas com diferentes substratos e sensibilidades.

Se a via inibida normalmente remove um medicamento ativo, sua exposição pode aumentar. A consequência depende de quanto essa via contribui para a eliminação total e de outros caminhos disponíveis. Uma interação enzimática não permite prever automaticamente o mesmo efeito para todos os fármacos.

A **fração metabolizada pela via** explica a dimensão da interação. Se quase toda a eliminação depende de uma isoforma, reduzi-la pode ter grande efeito; se ela participa pouco, o impacto pode ser menor. É preciso combinar a intensidade da inibição com **a dependência do substrato**, em vez de interpretar uma lista de inibidores como previsão universal.
""",('Desta et al. · Isoniazida e isoformas CYP','https://pubmed.ncbi.nlm.nih.gov/11158730/'))

add(1795667029047,"""
A **indução enzimática** é o aumento da capacidade metabólica associado à maior expressão ou disponibilidade de enzimas. Em geral, requer síntese e renovação de proteínas e tem evolução temporal diferente de uma inibição reversível imediata. O termo descreve regulação da capacidade, não ativação direta obrigatória de cada molécula.

A griseofulvina é tradicionalmente associada a indução de enzimas hepáticas e a interações que reduzem a exposição ou o efeito de certos medicamentos. Entretanto, atribuir cada interação exclusivamente a uma isoforma de P450 pode ser mais específico do que os dados permitem.

A informação clínica precisa vir do par de substâncias considerado. A bula descreve redução da atividade de anticoagulantes do tipo varfarina, mas isso não autoriza presumir que todos os substratos de todas as CYP sofram a mesma alteração. Importam **via, contribuição e evidência de interação**.

A **persistência após retirada do indutor** decorre da renovação proteica. Enzimas produzidas em maior quantidade não desaparecem assim que a concentração do indutor cai; sua degradação leva tempo. Assim, a regulação por síntese pode produzir um intervalo entre a mudança de exposição e o retorno da capacidade metabólica ao estado anterior.
""",('DailyMed · Griseofulvina','https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=98829d90-b289-4bec-a625-7af412a5cb2d'))

add(1795667029547,"""
A **inibição metabólica aguda** pode ocorrer quando uma substância presente ocupa ou interfere numa via que também transforma outro composto. Ela é diferente da adaptação produzida por exposições repetidas. O efeito precisa ser relacionado à enzima, ao momento da exposição e ao substrato considerado.

O etanol pode competir em vias metabólicas e alterar a eliminação de certos medicamentos enquanto está presente. A maior parte de seu metabolismo envolve álcool desidrogenase; CYP2E1 tem participação própria, que pode aumentar em exposição crônica. Não é correto generalizar a todas as CYP um único comportamento.

Uso crônico e presença aguda podem produzir efeitos sobrepostos. Depois de adaptações, a capacidade de algumas vias pode estar elevada, enquanto o etanol presente ainda interfere com certos substratos. Doença hepática acrescenta outro fator, que pode reduzir a função metabólica.

Há também **interação farmacodinâmica**. Duas substâncias podem reforçar sedação ou prejuízo de coordenação sem que uma aumente a concentração da outra. Distinguir alteração de concentração e soma de efeitos evita atribuir toda interação com álcool a uma enzima. São mecanismos diferentes, embora possam coexistir no mesmo contexto.
""",('Weathermon e Crabb · Álcool e medicamentos','https://pmc.ncbi.nlm.nih.gov/articles/PMC6761694/'))

add(1795667029921,"""
Um **inibidor de CYP** reduz o metabolismo de determinados substratos por uma isoforma da família citocromo P450. A denominação deve informar qual via é relevante. Essas enzimas não são intercambiáveis, e uma interação demonstrada com uma delas não se transfere automaticamente às demais.

No caso do ciprofloxacino, a informação clínica importante é a **inibição de CYP1A2**. Se um medicamento depende dessa via para eliminação, sua exposição pode aumentar. A relevância varia com as demais rotas de eliminação e com a margem entre efeitos desejados e tóxicos.

O efeito antibacteriano do ciprofloxacino tem outros alvos, relacionados à manutenção do DNA bacteriano. Portanto, sua ação sobre metabolismo hepático e seu efeito sobre a bactéria são propriedades distintas. A interação medicamentosa não é uma explicação alternativa para a atividade antimicrobiana.

A **janela terapêutica** modifica o significado de um aumento de concentração. Para um substrato com pequena distância entre exposição eficaz e tóxica, uma alteração relativamente modesta pode importar muito. Para outro, a mesma mudança relativa pode produzir outro resultado. Interpretar a interação exige combinar **mecanismo farmacocinético e sensibilidade do desfecho**.
""",('DailyMed · Ciprofloxacino','https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a914512b-9a4a-4c53-ab7a-2e2b1ea8a012'))

add(1795667030296,"""
A **inibição do metabolismo** reduz a velocidade de eliminação de um composto por determinada via. Pode elevar a exposição ao substrato ativo, mas o efeito não é uniforme para todos os medicamentos. É necessário identificar a via relevante e distinguir sua contribuição das demais formas de eliminação.

O metronidazol tem uma interação importante com anticoagulantes cumarínicos, especialmente varfarina. A informação consolidada é o potencial de **aumentar o efeito anticoagulante**, acompanhado de alteração do tempo de protrombina ou INR. A participação do metabolismo precisa ser interpretada no contexto desse par específico.

Não é rigoroso tratar o metronidazol como um bloqueador idêntico de toda a família CYP nem transferir a interação a qualquer anti-inflamatório ou antiepiléptico. As evidências variam conforme o substrato, e uma classificação ampla é apenas um ponto de partida.

A **varfarina possui enantiômeros** que diferem em potência e metabolismo. A forma S é mais potente e depende de modo importante de CYP2C9; a forma R tem outro perfil de vias. Essa diferença permite interações estereosseletivas: modificar mais uma rota pode alterar de forma desigual a exposição a moléculas com a mesma fórmula, mas **organização espacial diferente**.
""",('FDA · Metronidazol, interações','https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/012623s072lbl.pdf'),('Estudo · Varfarina e metronidazol','https://pubmed.ncbi.nlm.nih.gov/934223/'))

add(1795667030646,"""
Um **inibidor enzimático** diminui a transformação de um substrato por uma proteína específica. A potência dessa ação varia entre enzimas e condições de exposição. O ácido valproico apresenta evidência de inibição preferencial de CYP2C9 em estudos de isoformas humanas, e não uma inibição uniforme de todo o sistema P450.

As interações do valproato também podem envolver outras vias, como **glicuronidação**, além de distribuição e ligação a proteínas. Por isso, saber apenas que ele é classificado como inibidor de CYP não explica cada interação clínica.

Quando uma via de eliminação diminui, a exposição ao outro medicamento pode aumentar se ela tiver contribuição importante. Contudo, a concentração total no sangue e a fração livre podem mudar de maneiras diferentes. A interpretação depende do fármaco e do mecanismo efetivamente envolvido.

A **fração livre** é a parte não ligada às proteínas plasmáticas e disponível para distribuição e eliminação. Se a ligação muda, uma medida de concentração total pode não acompanhar proporcionalmente a exposição farmacologicamente relevante. Esse detalhe mostra por que uma interação não deve ser reduzida automaticamente a **mais concentração total significa mais efeito**, sem avaliar distribuição e depuração.
""",('Wen et al. · Valproato e CYP2C9','https://pmc.ncbi.nlm.nih.gov/articles/PMC2014611/'))

add(1795667034421,"""
O **Staphylococcus aureus** é um coco Gram-positivo que pode colonizar pele e mucosas. Ao microscópio, suas células frequentemente aparecem em agrupamentos. É capaz de causar quadros diversos, de lesões locais a infecções invasivas; encontrar a bactéria num local colonizado não equivale, sozinho, a demonstrar doença.

A atividade de coagulase é uma característica clássica de sua identificação presuntiva. Ela envolve proteínas bacterianas que favorecem a formação de fibrina em interação com componentes do hospedeiro. Existem diferentes fatores e formas de avaliar esse comportamento, que não devem ser confundidos entre si.

O resultado é interpretado junto da identificação do gênero e de outras evidências. Não se deve generalizar que toda bactéria com alguma atividade coagulante seja S. aureus, nem que uma reação isolada descreva seu perfil de resistência antimicrobiana.

A **fibrina** é um polímero formado a partir do fibrinogênio e constitui parte da rede dos coágulos. Sua presença também pode organizar material ao redor de microrganismos em lesões. Essa interação ajuda a relacionar um marcador de identificação com a interface entre bactéria e hospedeiro, sem reduzir toda a doença a **um único produto bacteriano**.
""",('Baron · Staphylococcus','https://www.ncbi.nlm.nih.gov/books/NBK8448/'))

add(1795667034422,"""
**Coagulase positivo** significa que foi demonstrada uma atividade capaz de favorecer coagulação no sistema avaliado. A expressão é um resultado fenotípico, não o nome de uma espécie nem uma medida geral de agressividade. Sua interpretação depende do tipo de atividade que o exame reconhece.

No contexto de identificação de estafilococos, a positividade é uma pista clássica para S. aureus. Fatores extracelulares podem interagir com a protrombina e favorecer transformação de fibrinogênio em fibrina. Proteínas de ligação a fibrinogênio também participam de outros fenômenos de superfície.

Essas propriedades precisam ser distinguidas e combinadas com outras evidências de identidade. Um resultado positivo não permite deduzir automaticamente quais antimicrobianos serão ativos nem qual doença o organismo provocou naquele paciente.

A **protrombina** é o precursor de uma enzima central da coagulação do hospedeiro. Sua participação numa interação bacteriana mostra que um microrganismo pode aproveitar proteínas preexistentes do plasma, em vez de produzir sozinho todos os componentes do efeito observado. O resultado emerge de **fator bacteriano e substrato do hospedeiro**, o que esclarece por que o contexto do exame importa.
""",('Baron · Staphylococcus','https://www.ncbi.nlm.nih.gov/books/NBK8448/'))

add(1795667034896,"""
A **beta-hemólise** é um padrão de clareamento ao redor do crescimento bacteriano associado à lise mais completa das hemácias no substrato. A letra beta é uma convenção descritiva da aparência. Não indica uma única molécula hemolítica nem estabelece, sozinha, a identidade da bactéria.

Dentro dos estreptococos, diferentes espécies podem apresentar esse padrão. Por isso, outras características são necessárias para separá-las. A aparência é um ponto de partida de identificação, e não a conclusão do raciocínio.

O uso clássico de sensibilidade à bacitracina oferece uma pista presuntiva em certos grupos, mas possui limitações. A identificação moderna pode incluir antígenos e métodos mais específicos. Não se deve transformar um algoritmo simplificado numa regra sem exceções.

A **membrana da hemácia** pode ser lesada por produtos diferentes que convergem no mesmo efeito final. Uma proteína que forma poros e outra que modifica lipídios podem terminar em perda de integridade, apesar de mecanismos distintos. Assim, observar lise informa sobre **o desfecho físico**, mas não identifica automaticamente o agente molecular que o produziu.
""",STREP)

add(1795667034897,"""
A **sensibilidade à bacitracina** descreve uma resposta bacteriana a uma substância que interfere na síntese da parede. Historicamente, essa característica foi usada como pista na identificação de certos estreptococos. O resultado não constitui uma classificação completa da espécie nem uma recomendação de tratamento.

A bacitracina interfere com a reciclagem de um transportador lipídico envolvido na movimentação de precursores da parede. Se esse ciclo é prejudicado, a célula encontra dificuldade para manter a síntese de componentes necessários à sua integridade.

O padrão clássico ajuda a reconhecer S. pyogenes dentro de um grupo apropriado, mas existem exceções e sobreposições. Dados de hemólise, antígenos e outras propriedades precisam ser integrados. O valor de uma pista depende de **quais candidatos já foram delimitados**.

O **transportador lipídico da parede** faz uma espécie de circuito entre disponibilidade e reutilização. Ele precisa retornar a um estado funcional para participar de novas transferências de precursores. Interferir na reciclagem pode limitar o fluxo sem atacar diretamente cada bloco final. Esse é um exemplo de como bloquear **um componente reutilizável** afeta uma construção muito maior.
""",STREP)

add(1795667035495,"""
A **alfa-hemólise** é a alteração esverdeada do substrato ao redor de certas colônias bacterianas. A aparência envolve transformação de pigmentos da hemoglobina e não corresponde simplesmente à mesma lise completa observada no padrão beta. O nome descreve uma observação, não uma identidade taxonômica.

Pneumococos e muitos estreptococos viridans podem compartilhar esse aspecto. Para diferenciá-los, são consideradas outras propriedades, incluindo resposta à optoquina e características específicas. A existência de uma cor semelhante não implica fisiologia idêntica.

O padrão também pode variar com a espécie e o contexto do método. Não é correto afirmar que todo membro de um agrupamento apresentará obrigatoriamente o mesmo halo. A identificação procura uma combinação coerente de evidências.

A **hemoglobina** contém grupos heme cujo ferro e ambiente químico determinam parte de suas propriedades ópticas. Transformações químicas podem mudar a cor sem que isso corresponda à mesma extensão de destruição de todas as células. Esse detalhe explica por que se deve separar **mudança de pigmento e perda de integridade da hemácia** ao interpretar os padrões.
""",STREP)

add(1795756684174,"""
A **ligação** é a associação física entre telomerase e extremidade cromossômica; a **elongação** é a síntese de nova sequência de DNA a partir dessa ponta. A telomerase é uma ribonucleoproteína: reúne uma transcriptase reversa e um RNA que fornece informação de sequência. Reconhecer o substrato e catalisar sua extensão são tarefas distintas.

Na síntese, o grupo hidroxila da extremidade 3 prima participa da formação da próxima ligação fosfodiéster. Nucleotídeos são incorporados individualmente em uma sequência orientada pelo RNA. O acréscimo de uma repetição não significa que seis bases sejam ligadas de uma só vez.

Depois de copiar a região apropriada do molde, o complexo pode reposicionar a extremidade e iniciar outra repetição. Se o contato se desfaz, há dissociação. Uma mesma associação pode sustentar mais de um ciclo, dependendo da capacidade de permanecer ligada ao substrato.

A **processividade** mede essa continuidade de ação antes da dissociação. Na telomerase, é útil distinguir avançar dentro de uma repetição e conseguir iniciar repetições adicionais mantendo o contato. Proteínas teloméricas podem influenciar essa eficiência. Assim, produzir uma enzima cataliticamente ativa e assegurar sua **permanência funcional na ponta** são aspectos complementares da manutenção telomérica.
""",TELO)

def main():
    cards={c['cardId']:c for c in json.loads((P/'cards.json').read_text())}
    db=e.open_store(P/'rascunhos.sqlite')
    stamp=__import__('datetime').datetime.now().isoformat(sep=' ',timespec='seconds')
    for cid,answer in TEXTOS.items():
        c=cards[int(cid)]; payload,digest,nid=e.item(None,c)
        body=answer['texto']
        first=re.split(r'\n\s*\n',body)[0].replace('**','')
        answer['abertura_nova']=re.split(r'(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕ])',first)[:2]
        problem=e.problema_estilo(body) or e.problema_abertura(body,payload,answer['abertura_nova'])
        if problem: raise ValueError((cid,problem))
        db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)',(int(cid),nid,digest,'ok',body,None,e.style_version(e.STYLE.read_text()),'codex-editorial-conceitual',stamp))
        e.gravar_fontes(db,int(cid),body,e.fontes_validas(answer['fontes']))
        answer.update(status='ok',autoria='executor; leitura integral; escopo conceitual')
        (P/'respostas'/f'{cid}.json').write_text(json.dumps(answer,ensure_ascii=False,indent=2))
    db.commit();db.close()
    (P/'manuais.json').write_text(json.dumps(TEXTOS,ensure_ascii=False,indent=2))
    print(len(TEXTOS),'textos conceituais escritos e lidos pelo executor.')

if __name__=='__main__': main()
