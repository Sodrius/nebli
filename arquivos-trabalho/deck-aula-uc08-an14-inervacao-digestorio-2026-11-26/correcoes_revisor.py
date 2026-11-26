# Correções do revisor único (26/11), aplicadas sobre CARDS do spec.py. Importado pelo spec antes de finalizar().
def fig(src, w=820):
    return f'<br><br><img src="{src}" style="width:100%;max-width:{w}px;height:auto">'

TEXTO = {
 "au-plexo-celiaco-raizes": ('O <b>plexo celíaco</b> é misto: recebe os nervos esplâncnicos maior e menor como raízes simpáticas e, como raiz parassimpática principal, o ramo celíaco do tronco vagal {{c1::posterior}}', "Vagal fibers only pass through the plexus; they synapse later, in the gut wall<br>The anterior trunk sends only a small celiac branch"),
 "au-sne-ductos": ('O sistema nervoso entérico vai <b>além do tubo digestório</b>: plexos menores seguem também pela parede do ducto {{c1::pancreático}} e das <b>vias biliares</b>',
                   "That is why bile and pancreatic duct motility also has local reflex control<br>Smaller, sparser ganglia also reach the gallbladder"),
 "au-fibras-acompanham-vasos": ('As fibras <b>extrínsecas</b> chegam ao intestino <u>junto das artérias</u>, pelo {{c1::mesentério}}, e só então se distribuem aos plexos da parede',
                   "This is why each gut segment is innervated along the artery that supplies it"),
 "au-submucoso-onde": ('O plexo submucoso, que comanda a <u>secreção e a absorção</u> da mucosa, é <b>escasso</b> no esôfago e no estômago e contínuo a partir do {{c1::intestino delgado}}',
                   "The myenteric plexus is continuous from esophagus to anus<br>Submucosal ganglia and neurons are also smaller"),
 "au-reflexo-curto": ('No <b>reflexo curto</b>, neurônios aferentes primários intrínsecos (IPANs) detectam a distensão e ativam {{c1::interneurônios}} e neurônios motores, <u>sem passar pelo sistema nervoso central</u>',
                   "IPAN: intrinsic primary afferent neuron<br>The local arc keeps peristalsis going even without the central nervous system"),
 "au-glia-enterica": (None, "They supply neurotransmitter precursors and respond to neurotransmitters<br>Capillaries around the ganglia are poorly permeable, a barrier like the blood-brain barrier"),
 "au-microbiota-sne": ('Os ácidos graxos de {{c1::cadeia curta}} da <b>microbiota</b> ativam receptores FFAR em <u>neurônios aferentes intrínsecos</u> (IPANs) e na glia entérica, modulando o sistema nervoso entérico',
                   "FFAR: free fatty acid receptors (GPR41, GPR43)<br>The microbiota is also needed to keep the mucosal enteric glia"),
 "au-dii-sne": ('Na doença de Crohn e na retocolite ulcerativa, a <b>inflamação crônica</b> lesa neurônios e células da {{c1::glia}} entérica, e a motilidade intestinal fica alterada',
                   "Damaged enteric neurons and glia lose local coordination, so peristalsis becomes disordered"),
 "au-esplancnico-preganglionar": ('Como as fibras do <b>nervo esplâncnico maior</b> atravessam o <u>tronco simpático</u> sem fazer sinapse, ele chega ao gânglio celíaco levando fibras {{c1::pré-ganglionares}}', "The synapse happens only in the prevertebral ganglion, close to the gut<br>Postganglionic fibers then ride the periarterial plexuses" + fig("khref-8a427752347f427e0a2a-back.jpg")),
 "au-esplancnico-diafragma": ('Do tórax ao abdome, os <b>nervos esplâncnicos</b> maior e menor descem ao lado dos corpos vertebrais e perfuram o {{c1::pilar}} do diafragma para chegar aos gânglios pré-vertebrais',
                   "They synapse only after crossing, in the abdominal prevertebral ganglia" + fig("nebli-uc08-an14-p09-esplancnicos.png")),
 "au-esofago-simpatico": ('O <b>simpático</b> chega à parte abdominal do esôfago pelos plexos que cercam a artéria gástrica esquerda e a artéria {{c1::frênica inferior}}',
                   "It comes from the greater splanchnic nerves, like the stomach's"),
 "au-ganglio-raiz-arteria": ('Cada <b>gânglio pré-vertebral</b> fica na origem da artéria de mesmo nome, e dele as fibras {{c1::pós-ganglionares}} seguem para as vísceras pelos plexos <u>periarteriais</u>',
                   "So nerves and arteries reach each gut segment together" + fig("khatlas-609-en.jpg")),
 "au-estomago-vago-curvatura": ('No estômago, os <b>troncos vagais</b> anterior e posterior descem junto à curvatura {{c1::menor}}, onde dão os ramos gástricos às duas faces',
                   "Both trunks enter the abdomen through the esophageal hiatus<br>The posterior trunk is larger and also gives the celiac branch" + fig("khatlas-738-en.jpg")),
 "au-estomago-simpatico": ('O simpático do estômago sai dos segmentos medulares <b>T6 a T9</b> e chega ao plexo celíaco pelo nervo esplâncnico {{c1::maior}}, de onde segue pelas artérias gástricas',
                   "Stomach pain returns along the same path, so it is felt in the epigastrium" + fig("nebli-uc08-an14-p17-estomago-duodeno.png")),
 "au-vagotomia-piloroplastia": (None, "Cutting the trunks also lowers acid, which the vagus drives in parietal cells<br>A proximal gastric vagotomy spares the pyloric branch of the anterior trunk, so the pylorus keeps opening"),
 "au-dor-gastrica-simpatico": ('A <b>dor de úlcera gástrica</b> volta à medula por fibras aferentes viscerais que acompanham o {{c1::simpático}} até os gânglios sensitivos torácicos',
                   "Vagotomy does not abolish ulcer pain, while sympathectomy can<br>Vagal afferents carry unconscious reflex signals such as fullness and nausea"),
 "au-tronco-posterior-delgado": ('O <b>parassimpático</b> do <u>jejuno, íleo e colo ascendente</u> vem do tronco vagal {{c1::posterior}}, que o leva pelo plexo celíaco e pelos ramos da artéria mesentérica superior',
                   "The preganglionic fibers synapse in the myenteric and submucosal plexuses of the wall" + fig("nebli-uc08-an14-p19-jejuno-ileo.png")),
 "au-flexura-esquerda": ('O parassimpático do <b>vago</b> chega ao intestino até a flexura {{c1::esquerda}} do colo. Daí em diante, até o reto, vem dos nervos esplâncnicos pélvicos',
                   "The left colic flexure also divides the superior mesenteric territory from the inferior mesenteric one" + fig("khref-fc04a55fca6c78b57f69-back.jpg")),
"au-hipogastrico-inferior-misto": ('O plexo hipogástrico inferior é <b>misto</b>: recebe o simpático pelos nervos hipogástricos e o parassimpático pelos nervos {{c1::esplâncnicos pélvicos}}',
                   "From it the rectal plexus reaches the rectum and the internal anal sphincter<br>The superior rectal plexus comes down along the superior rectal artery from the IMA" + fig("nebli-uc08-an14-p21-colo-reto.png")),
 "au-esfincter-interno-simpatico": ('No <b>esfíncter interno do ânus</b> (músculo liso), as fibras {{c1::simpáticas}} mantêm o tônus e as {{c1::parassimpáticas}} o relaxam, o <u>inverso</u> do resto do tubo',
                   "Rectal distension relaxes it by reflex; the external sphincter, voluntary, holds until defecation" + fig("khref-100c2da8a3a43c9fb69d-back.jpg")),
 "au-linha-pectinea-sensibilidade": ('Acima da <b>linha pectínea</b>, a inervação do canal anal é visceral e ele só percebe {{c1::distensão}}. Abaixo dela, o nervo pudendo traz dor, tato e temperatura',
                   "Above the line fibers come from the inferior hypogastric plexus; below, from the inferior rectal (anal) nerves" + fig("khref-ff170492472515a02532-back.jpg")),
 "kh-ramo-hepatico": ('O <b>tronco vagal anterior</b> manda ramos pelo <u>omento menor</u> às vias biliares e ao {{c1::fígado}}, então a vagotomia troncular desnerva também esses órgãos',
                   "Hepatic branch of anterior vagal trunk<br>The same trunk also gives duodenal branches before the gastric ones begin" + fig("khatlas-738-en.jpg")),
 "kh-plexo-esofagico": ('Antes do hiato do diafragma, os dois <b>vagos</b> se entrelaçam em rede com fibras simpáticas e depois se reagrupam em dois troncos: é o {{c1::plexo esofágico}}',
                   "Esophageal plexus<br>It wraps the thoracic esophagus; the vagal trunks leave it at the hiatus" + fig("khatlas-349-en.jpg")),
 "ak1479351943301": (None, '<img src="e42114a61375e4c6d399d000c064a2f3.webp">'),
 "ak1578931163024": (None, "Due to destruction of enteric neurons → failure of relaxation in fundus and uncoordinated peristalsis (↓ gastric pacemaker)"),
}
KH_COM = {
 "kh-plexo-mioenterico": "Also controls <b>vasomotion</b> in the muscle layers, besides motility",
 "kh-plexo-submucoso": "Also handles endocrine secretion and <b>mucosal immune</b> activity",
 "kh-vago-direito": "Descends <b>behind</b> the lung root, while the phrenic nerve passes in front",
 "kh-frenico": "Arises from <b>C3 to C5</b> and descends to the diaphragm",
 "kh-plexo-gastrico-anterior": "Network from the <b>left vagus</b> on the front wall of the stomach",
 "kh-laringeo-recorrente": "Hooks under the <b>subclavian artery</b> and sends branches to the upper esophagus",
 "kh-plexo-mesenterico-superior": "Carries fibers from the <b>celiac plexus</b> along the superior mesenteric artery",
 "kh-nervo-hipogastrico": "Links the superior to the <b>inferior hypogastric plexus</b> with sympathetic fibers",
}
REMARKS = {
 "io-esplancnico-maior-cadaver": "Formed by roots from the <b>T5 to T9</b> sympathetic ganglia",
 "io-esplancnico-menor-cadaver": "Arises lower, from <b>T10 and T11</b>, and reaches the superior mesenteric ganglion",
 "io-ganglio-simpatico-cadaver": "Receives preganglionic fibers through the <b>white rami communicantes</b>",
 "io-tronco-vagal-posterior": "Mostly from the <b>right vagus</b> and gives the celiac branch",
 "io-ramo-anterior-vago-cadaver": "Mostly from the <b>left vagus</b>, gives hepatic and duodenal branches",
 "io-hipogastrico-inferior-cadaver": "Lies beside the <b>rectum</b>, bladder and cervix or prostate",
 "io-hipogastrico-superior-cadaver": "Also feeds plexuses on the <b>common iliac arteries</b> and ureters",
}
RETIRAR = {"kh-nervo-retal-inferior", "kh-ramo-pilorico", "ak1480875922836"}


def aplicar(CARDS, au, ORG, V, A, Rr, blocos):
    SNE, SNA, DEL, RET = blocos
    out = [c for c in CARDS if c["key"] not in RETIRAR]
    for c in out:
        if c["key"] in TEXTO:
            t, e = TEXTO[c["key"]]
            if t: c["text"] = t
            if e is not None: c["extra"] = e
        if c["key"] in KH_COM: c["kh_com"] = KH_COM[c["key"]]
        if c["key"] in REMARKS: c["remarks"] = REMARKS[c["key"]]
    out += [
     au("au-org-plexos-sne", ORG("<b>Plexos</b> do sistema nervoso entérico:<br><br>Entre as camadas musculares, comanda a <b>peristalse</b>: {{c1::mioentérico}}<br>Mais perto do lúmen, comanda <b>secreção</b> e fluxo sanguíneo: {{c1::submucoso}}"),
        V, SNE, "mioentérico × submucoso", 5, "falta do revisor: a pergunta orientadora 9 pede diferenças e semelhanças dos dois plexos",
        extra="The submucosal plexus is scant in the esophagus and stomach and has smaller ganglia<br>Both hold sensory neurons, interneurons, motor neurons and glia",
        itens=["PO-q9", "L5a", "L5b", "L4a", "M832c"], lacuna="busquei myenteric × submucosal no AnKing: há cards soltos de posição e de função (associados), nenhum compara os dois"),
     au("au-frenico-vago-raiz", "Em relação à <b>raiz do pulmão</b>, o nervo frênico desce {{c1::anteriormente}} e o nervo vago passa {{c1::posteriormente}}",
        A, SNA, "frênico × vago na raiz do pulmão", 12, "falta do revisor: a lâmina 12 mostra frênico e vagos lado a lado e o roteiro manda identificar os vagos",
        extra="The vagus goes behind the root to reach the esophagus and form the plexus<br>The phrenic nerve stays in front and ends in the diaphragm" + fig("khatlas-2290-en.jpg"),
        itens=["L12a"], lacuna="busquei phrenic vagus lung root no AnKing e no Kenhub: nenhum card"),
     au("au-org-parassimpatico-segmento", ORG("<b>Parassimpático</b> de cada segmento:<br><br>Estômago e duodeno: troncos vagais {{c1::anterior e posterior}}<br>Jejuno, íleo e colo ascendente: tronco vagal {{c1::posterior}}<br>Colo descendente e reto: nervos {{c1::esplâncnicos pélvicos}}"),
        V, DEL, "parassimpático por segmento", 19, "falta do revisor: lâminas 15-21, perguntas 1 e 4-6 e P2 2021 q9a pedem a via parassimpática de cada órgão",
        extra="The vagus reaches up to the left colic flexure; beyond it the pelvic splanchnic nerves (S2 to S4) take over",
        itens=["L17a", "PO-q1", "PO-q4", "PO-q5", "PO-q6", "P2b-9a", "L19a", "L19b"],
        lacuna="busquei parasympathetic foregut midgut hindgut no AnKing: os cards dão o nervo por região embriológica, nenhum o tronco de cada órgão da aula"),
     au("au-aferentes-reto", "Como o reto fica abaixo da <u>linha de dor pélvica</u>, suas fibras <b>aferentes viscerais</b> voltam à medula junto com o {{c1::parassimpático}}",
        A, RET, "aferentes do reto seguem o parassimpático", 21, "falta do revisor: Moore p. 923 e p. 834 (a partir do meio do sigmoide a dor segue o parassimpático)",
        extra="They reach the sacral cord at S2 to S4<br>Above the pelvic pain line, visceral pain fibers travel with the sympathetic instead",
        itens=["M923", "M834", "M768"], lacuna="busquei rectum visceral afferent pelvic pain line no AnKing: nenhum card"),
    ]
    return out
