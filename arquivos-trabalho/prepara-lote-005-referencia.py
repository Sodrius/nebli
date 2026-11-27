"""Cura factual dos fallbacks sem figura do lote 005; não acessa o Anki."""
from __future__ import annotations

import json
from pathlib import Path

from nebli.kenhub.fallbacks_locais import validar

ROOT = Path.home() / "NEBLI-privado/kenhub/referencia-externa/lote-005"
CAT = ROOT / "catalogo-50.json"
REPORT = ROOT / "catalogo-50.fallbacks.json"

# Relações curtas e recuperáveis. Nenhuma formulação é mera enumeração de partes.
TEXT = {
"posterior-inferior-iliac-spine":"A projeção do ílio situada entre a espinha ilíaca posterior superior e a incisura isquiática maior é a {{c1::espinha ilíaca posterior inferior}}.",
"iliac-tuberosity":"A área rugosa do ílio que dá inserção aos ligamentos sacroilíacos é a {{c1::tuberosidade ilíaca}}.",
"ischial-spine":"A projeção do ísquio que separa as incisuras isquiáticas maior e menor é a {{c1::espinha isquiática}}.",
"auricular-surface":"A face do ílio que se articula com a face auricular do sacro é a {{c1::face auricular do ílio}}.",
"anatomical-internal-orifice-of-uterus":"O canal cervical desemboca na cavidade uterina através do {{c1::óstio interno do útero}}.",
"isthmus-of-uterus":"A porção estreita do útero situada entre o corpo e o colo é o {{c1::istmo do útero}}.",
"arteria-iliaca-externa":"A artéria que continua como femoral após atravessar o ligamento inguinal é a {{c1::artéria ilíaca externa}}.",
"scrotal-skin":"A camada externa do escroto que recobre o dartos é a {{c1::pele escrotal}}.",
"lymphatic-vessels-of-the-spermatic-cord":"Os vasos que acompanham os vasos testiculares no funículo e drenam para linfonodos lombares são os {{c1::vasos linfáticos do funículo espermático}}.",
"ischiocavernosus-muscle-male":"O músculo superficial do períneo que recobre o ramo do pênis é o {{c1::músculo isquiocavernoso}}.",
"external-urethral-sphincter-male":"O músculo estriado voluntário que circunda a uretra membranácea é o {{c1::esfíncter externo da uretra}}.",
"paracystium":"O tecido conjuntivo extraperitoneal que envolve e sustenta a bexiga é o {{c1::paracístio}}.",
"frenulum-of-labia-minora":"A prega mediana posterior formada pela união dos lábios menores é o {{c1::frênulo dos lábios menores}}.",
"lateral-fold-of-labia-minora":"A divisão lateral do lábio menor que contribui para o prepúcio do clitóris é a {{c1::prega lateral do lábio menor}}.",
"medial-fold-of-labia-minora":"A divisão medial do lábio menor que se une à face inferior da glande do clitóris é a {{c1::prega medial do lábio menor}}.",
"opening-of-duct-of-para-urethral-gland":"A abertura no vestíbulo, junto ao óstio externo da uretra, que drena a glândula parauretral é o {{c1::óstio do ducto da glândula parauretral}}.",
"opening-of-duct-of-greater-vestibular-gland":"A abertura posterolateral do vestíbulo que drena a glândula vestibular maior é o {{c1::óstio do ducto da glândula vestibular maior}}.",
"posterior-labial-commissure":"A união posterior dos lábios maiores, anterior ao ânus, forma a {{c1::comissura posterior dos lábios}}.",
"sacral-nere-4":"O nervo espinal que contribui para os plexos sacral e coccígeo é o {{c1::quarto nervo sacral (S4)}}.",
"posterior-scrotal-branches-of-internal-pudendal-artery":"Os ramos da artéria pudenda interna que irrigam a face posterior do escroto são os {{c1::ramos escrotais posteriores}}.",
"left-superior-gluteal-vein":"A veia que acompanha a artéria glútea superior e drena para a ilíaca interna é a {{c1::veia glútea superior esquerda}}.",
"left-lateral-sacral-vein":"A veia que acompanha a artéria sacral lateral e drena para a ilíaca interna é a {{c1::veia sacral lateral esquerda}}.",
"middle-rectal-plexus":"A rede autonômica que acompanha os vasos retais médios até o reto é o {{c1::plexo retal médio}}.",
"left-middle-rectal-plexus":"A rede autonômica esquerda que acompanha os vasos retais médios até o reto é o {{c1::plexo retal médio esquerdo}}.",
"angular-artery":"A continuação terminal da artéria facial junto ao ângulo medial do olho é a {{c1::artéria angular}}.",
"external-acoustic-meatus":"O canal do osso temporal que conduz da aurícula à membrana timpânica é o {{c1::meato acústico externo}}.",
"ciliary-body":"A porção da túnica vascular entre a coroide e a íris que produz humor aquoso é o {{c1::corpo ciliar}}.",
"crystalline-lens":"A estrutura biconvexa transparente que focaliza a luz sobre a retina é o {{c1::cristalino}}.",
"optic-part-of-retina":"A porção fotossensível da retina que recobre a coroide é a {{c1::parte óptica da retina}}.",
"bulbar-conjunctiva":"A parte da conjuntiva que recobre a esclera anterior é a {{c1::conjuntiva bulbar}}.",
"pupil":"A abertura central da íris que regula a entrada de luz é a {{c1::pupila}}.",
"iridocorneal-angle":"O ângulo entre a íris e a córnea que conduz humor aquoso à malha trabecular é o {{c1::ângulo iridocorneano}}.",
"limbus":"A córnea continua com a esclera através do {{c1::limbo esclerocorneano}}.",
"bulb-of-vorticose-vein":"A dilatação da veia vorticosa antes de ela atravessar a esclera é o {{c1::bulbo da veia vorticosa}}.",
"eyelashes":"Os pelos da margem livre das pálpebras que protegem a superfície ocular são os {{c1::cílios}}.",
"conjunctiva":"A mucosa que recobre a face interna das pálpebras e a esclera anterior é a {{c1::conjuntiva}}.",
"opening-of-nasolacrimla-duct":"A abertura no meato nasal inferior que recebe o ducto nasolacrimal é o {{c1::óstio do ducto nasolacrimal}}.",
"nasal-vestibule":"A porção inicial da cavidade nasal situada logo após a narina é o {{c1::vestíbulo nasal}}.",
"posterior-process-of-cartilage-of-nasal-septum":"A projeção posterior da cartilagem septal que se articula com o vômer é o {{c1::processo posterior da cartilagem do septo nasal}}.",
"auricle":"A parte cartilaginosa externa da orelha que conduz o som ao meato acústico externo é a {{c1::aurícula}}.",
"auricularis-posterior-muscle":"O músculo facial que retrai discretamente a aurícula é o {{c1::músculo auricular posterior}}.",
"cochlear-duct":"O ducto membranáceo da cóclea que contém endolinfa e o órgão espiral é o {{c1::ducto coclear}}.",
"common-membranous-crus":"O ramo membranáceo comum formado pela união dos ductos semicirculares anterior e posterior é o {{c1::ramo membranáceo comum}}.",
"common-bony-crus":"O canal ósseo comum que recebe os canais semicirculares anterior e posterior é o {{c1::ramo ósseo comum}}.",
"anterior-semicircular-duct":"O ducto do labirinto membranáceo que ocupa o canal semicircular anterior é o {{c1::ducto semicircular anterior}}.",
"anterior-ampullary-nerve":"O ramo do nervo vestibular que inerva a crista ampular anterior é o {{c1::nervo ampular anterior}}.",
"lateral-ampullary-nerve":"O ramo do nervo vestibular que inerva a crista ampular lateral é o {{c1::nervo ampular lateral}}.",
"inferior-part-of-vestibular-ganglion":"A divisão do gânglio vestibular que recebe fibras do sáculo e do ducto semicircular posterior é a {{c1::parte inferior do gânglio vestibular}}.",
"utricle":"O órgão vestibular que recebe os ductos semicirculares e detecta aceleração linear horizontal é o {{c1::utrículo}}.",
"oral-cavitis-propria":"O espaço da boca situado medialmente às arcadas dentárias é a {{c1::cavidade oral propriamente dita}}.",
"body-of-tongue":"A porção móvel da língua situada anterior ao sulco terminal é o {{c1::corpo da língua}}.",
"lateral-glossoepiglottic-fold":"A prega mucosa lateral que liga a língua à epiglote é a {{c1::prega glossoepiglótica lateral}}.",
"median-glossoepiglottic-fold":"A prega mucosa mediana que liga a língua à epiglote é a {{c1::prega glossoepiglótica mediana}}.",
"median-sulcus-of-tongue":"O sulco longitudinal que separa externamente as metades direita e esquerda do corpo da língua é o {{c1::sulco mediano da língua}}.",
"lingual-tonsil":"O agregado linfático que recobre a raiz da língua é a {{c1::tonsila lingual}}.",
"epiglottic-vallecula":"As pregas glossoepiglóticas delimitam entre a língua e a epiglote a {{c1::valécula epiglótica}}.",
"foliate-papillae":"As pregas paralelas da margem posterolateral da língua que contêm botões gustativos são as {{c1::papilas folhadas}}.",
"lymphoid-nodules":"Os agregados de tecido linfoide que formam a tonsila lingual são os {{c1::nódulos linfáticos}}.",
"filiform-papilla":"As papilas queratinizadas que promovem atrito e não contêm botões gustativos são as {{c1::papilas filiformes}}.",
"fungiform-papilla":"As papilas vascularizadas dispersas no dorso da língua que contêm poucos botões gustativos são as {{c1::papilas fungiformes}}.",
"sulcus-of-papilla":"O sulco que circunda cada papila valada e recebe secreção das glândulas gustativas é o {{c1::sulco da papila}}.",
"deep-lingual-vein":"A veia que drena o corpo da língua para a veia lingual é a {{c1::veia profunda da língua}}.",
"enamel":"A camada altamente mineralizada que recobre a coroa e protege o dente é o {{c1::esmalte}}.",
"dental-root":"A porção do dente recoberta por cemento e alojada no alvéolo é a {{c1::raiz dentária}}.",
"pharyngeal-recess":"A depressão da nasofaringe situada posterior ao toro tubário é o {{c1::recesso faríngeo}}.",
"piriform-fossa":"A depressão da laringofaringe situada lateralmente ao ádito da laringe é o {{c1::recesso piriforme}}.",
"pharyngeal-raphe":"A faixa fibrosa mediana posterior onde se inserem os constritores da faringe é a {{c1::rafe faríngea}}.",
}

REUSE = {
"angular-artery":"khref-text:superficial-arteries-and-veins-of-the-head:angular-artery",
"external-acoustic-meatus":"khref-text:skull-posterior-lateral-views:external-acoustic-meatus",
"auricularis-posterior-muscle":"khref-text:facial-muscles:auricularis-posterior-muscle",
"external-urethral-sphincter-male":"khref-text:peritoneal-relations:external-urethral-sphincter-male",
}

data=json.loads(CAT.read_text())
pending={(r["unit"],r["slug"]) for r in json.loads(REPORT.read_text())["resultados"] if r["status"]=="pendente"}
done=set(); occurrences=0; reuses=0
for unit in data["units"]:
    payload=json.loads((Path(unit["source_dir"])/"itens.json").read_text())
    current={x["structure"]:x for x in unit.get("written_cards",[])}
    for item in payload["itens"]:
        key=(unit["slug"],item["slug"])
        if key not in pending: continue
        slug=item["slug"]
        if slug not in TEXT: raise SystemExit(f"sem texto: {key}")
        errs=validar(TEXT[slug])
        if errs: raise SystemExit(f"G48 {slug}: {errs}")
        spec={"structure":slug,"text":TEXT[slug],"extra":item.get("nome_en",slug)}
        if slug in REUSE:
            spec["reuse_id"]=REUSE[slug]; reuses+=1
        current[slug]=spec; done.add(key); occurrences+=1
    if current: unit["written_cards"]=list(current.values())
if done != pending: raise SystemExit(f"G48 cobertura: faltam {sorted(pending-done)}")
CAT.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
rep=json.loads(REPORT.read_text())
rep["curadoria_manual"]={"ocorrencias":occurrences,"reusos_anteriores":reuses,"novos":occurrences-reuses,"pendentes":0}
for r in rep["resultados"]:
    if r["status"]=="pendente":
        r.update(status="resolvido",metodo="reuso_slug_curado" if r["slug"] in REUSE else "curadoria_relacional",erro="")
rep["resolvidos"]=len([r for r in rep["resultados"] if r["status"]=="resolvido"]); rep["pendentes"]=0
REPORT.write_text(json.dumps(rep,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(rep["curadoria_manual"],ensure_ascii=False))
