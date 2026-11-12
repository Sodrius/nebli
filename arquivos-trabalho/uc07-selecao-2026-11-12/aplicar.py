"""UC07 12/11: seleção por prova/resumo de veterano, nomes mínimos dos IO e lacunas das provas.

Uma janela de escrita (nebli.decks.escrita, sync=False), protege a nota em tela e irmãos,
respeita as 22 suspensões feitas por Davi depois da última seleção, readback no fim.
Sem --aplicar só mostra o plano.
"""
import base64, json, re, sys, time
from pathlib import Path
from PIL import Image
from nebli.decks import Anki, escrita, em_tela, now
from nebli.rotulos import canonical

P = Path(__file__).resolve().parent
D = json.loads((P / "antes.json").read_text())
R = json.loads((P / "tabela.json").read_text())
DM = set(json.loads((P / "davi-mudou.json").read_text())["davi_mudou"])
REN = json.loads((P / "renomear.json").read_text())
REN.pop(str(R[37]["nid"]), None)  # estrias medulares: figura de atlas com seta errada, fica para correção própria
N = {n["noteId"]: n for n in D["notes"]}
MD = Path.home() / "Library/Application Support/Anki2/User 1/collection.media"

DESSUSPENDER = [3, 8, 18, 65, 124, 153, 154, 217, 308, 314, 480, 539, 1114, 1115, 1116, 756, 14, 939, 219,
                901, 56, 476, 477, 57, 481, 482, 310,
                819, 870, 825,
                591, 738, 739, 929, 743, 757, 758, 759, 765, 766, 764, 940, 899, 900, 908, 909, 912, 920, 924,
                937, 999, 1000, 1003, 1004, 1027, 1028, 1052, 1053, 1054, 769,
                1156, 1157, 1158, 1180, 1181, 1182, 1173, 1174, 1175, 1183, 1184, 1185, 1169, 1171, 610, 1077]
SUSPENDER = [282, 535, 404, 420, 431, 501, 331, 332]

L3 = "NEBLI::2026-uc07-anatomia-03-medula-tronco-nervos-cerebelo"
L4 = "NEBLI::2026-uc07-anatomia-04-diencefalo-telencefalo-irrigacao"
RUN = "NEBLI::run::uc07-selecao-20261112"
IMG = 'style="width:100%;max-width:850px;height:auto"'
BS_IMG = f'<img src="2f17dd4ad782ab1f45e1a1dd6a44a56c.webp" {IMG}>'
MN_IMG = f'<img src="032a952ab31292904cbea6fdb63b41cb.webp" {IMG}>'


def deck_de(i):
    return canonical(re.sub(r" \(\d+\|\d+\|\d+\)", "", next(c for c in D["cards"] if c["cardId"] == R[i]["cid"])["deckName"]))


def ak_tags(src):
    return [t for t in N.get(src, {}).get("tags", [])] if src in N else []


NOVAS = [  # (âncora para o deck, src AnKing ou None, lição, cor, ordem, Text, Extra)
    (953, 1480519737086, L3, "azul", "u7an03-177",
     "Na <b>síndrome de Brown-Séquard</b> (hemissecção da medula), a perda de dor e temperatura abaixo da lesão é {{c1::contralateral}}.",
     "The spinothalamic tract crosses in the anterior white commissure within one or two segments of entry, so below the lesion it already carries the opposite side.<br><br>" + BS_IMG),
    (953, 1480519732488, L3, "azul", "u7an03-177",
     "Na <b>síndrome de Brown-Séquard</b>, a perda de <u>vibração, propriocepção e tato fino</u> abaixo da lesão é {{c1::ipsilateral}}.",
     "The dorsal columns ascend uncrossed and only decussate in the medulla, so a hemisection removes the same side.<br><br>" + BS_IMG),
    (953, 1480519723597, L3, "azul", "u7an03-177",
     "Na <b>síndrome de Brown-Séquard</b>, abaixo da lesão surgem sinais de neurônio motor {{c2::superior}} do lado {{c1::ipsilateral}}.",
     "The lateral corticospinal tract has already crossed in the pyramidal decussation, so spasticity, hyperreflexia and Babinski appear on the side of the hemisection.<br><br>" + BS_IMG),
    (99, 1590830689837, L3, "azul", "u7an03-157",
     "Sinais de lesão do <b>neurônio motor inferior</b>:<br><br>- {{c1::atrofia}}<br>- {{c1::fasciculações}}<br>- {{c1::hipotonia}}<br>- {{c1::hiporreflexia}}",
     "The muscle loses its own motor neuron, so it loses tone, the reflex arc and trophic support.<br>Fasciculations are spontaneous discharges of the damaged motor units.<br><br>" + MN_IMG),
    (99, 1590832297986, L3, "azul", "u7an03-157",
     "Sinais de lesão do <b>neurônio motor superior</b>:<br><br>- {{c1::hiper-reflexia}}<br>- {{c1::clônus}}<br>- {{c1::hipertonia}}<br>- {{c1::sinal de Babinski}}",
     "The lower motor neuron is intact but loses descending inhibition from cortex and brainstem, so tone and reflexes rise.<br><br>" + MN_IMG),
    (594, None, L4, "rosa", "u7an04-10",
     "Na <b>parede lateral do III ventrículo</b>, a depressão que vai do aqueduto cerebral ao forame interventricular é o sulco {{c1::hipotalâmico}}.",
     "The thalamus lies above it and the hypothalamus below, so this groove is the landmark that divides the diencephalon.<br><br>__IMG_SULCO__"),
    (1117, None, L4, "rosa", "u7an04-162",
     "<b>Fibras do centro branco</b> do cérebro:<br><br>- ligam os dois hemisférios (corpo caloso, comissura anterior): {{c1::comissurais}}<br>- ligam áreas do mesmo hemisfério: {{c1::de associação}}<br>- ligam o córtex a centros abaixo dele (cápsula interna): {{c1::de projeção}}",
     "The corpus callosum is the largest commissure.<br>Projection fibers include the corticospinal tract in the posterior limb of the internal capsule."),
]
TRIGONO = 1792696997205
TRIGONO_TEXT = ("No <b>assoalho do quarto ventrículo</b>, junto ao sulco mediano, o trígono do {{c1::hipoglosso}} "
                "fica medial e o trígono do {{c1::vago}} logo lateral a ele.")
TRIGONO_EXTRA_PRE = ("Each trigone overlies the nucleus of its nerve: the hypoglossal nucleus near the midline "
                     "and the dorsal motor nucleus of the vagus just lateral.<br><br>")


def sulco_img():
    n = N[R[335]["nid"]]
    base = MD / re.findall(r'src="([^"]+)"', n["fields"]["Imagem"]["value"])[0]
    ov = MD / re.findall(r'src="([^"]+)"', n["fields"]["MascaraR"]["value"])[0]
    b = Image.open(base).convert("RGBA"); o = Image.open(ov).convert("RGBA").resize(b.size)
    b.alpha_composite(o)
    out = P / "midia" / "u7sel-sulco-hipotalamico.jpg"; b.convert("RGB").save(out, quality=90)
    return out


def plano():
    cards = {c["cardId"]: c for c in D["cards"]}
    des = [R[i]["cid"] for i in DESSUSPENDER if R[i]["susp"] and R[i]["cid"] not in DM]
    sus = [R[i]["cid"] for i in SUSPENDER if not R[i]["susp"]]
    return des, sus


des, sus = plano()
print(f"dessuspender {len(des)} | suspender {len(sus)} | renomear {len(REN)} | novas {len(NOVAS)} | trígono 1")
if "--aplicar" not in sys.argv:
    raise SystemExit

A = Anki()
rec = {"inicio": now(), "dessuspensos": [], "suspensos": [], "renomeados": [], "novas": [], "protegidos": []}


def tela():
    for _ in range(60):
        try:
            return em_tela(A)
        except RuntimeError as exc:
            if "collection operation" not in str(exc):
                raise
            time.sleep(.5)
    raise SystemExit("Anki ocupado")


def store(path, name=None):
    A("storeMediaFile", filename=name or Path(path).name, data=base64.b64encode(Path(path).read_bytes()).decode())


sulco = sulco_img()
with escrita(A, "UC07 12/11: seleção por prova/resumo, nomes mínimos, lacunas", sync=False):
    prot = tela()
    notas_de = dict(zip(des + sus, A("cardsToNotes", cards=des + sus))) if des + sus else {}
    ok_d = [c for c in des if notas_de.get(c) not in prot]
    ok_s = [c for c in sus if notas_de.get(c) not in prot]
    rec["protegidos"] = [c for c in des + sus if c not in ok_d + ok_s]
    if ok_d:
        A("unsuspend", cards=ok_d); rec["dessuspensos"] = ok_d
    if ok_s:
        A("suspend", cards=ok_s); rec["suspensos"] = ok_s
    for nid, r in REN.items():
        if int(nid) in prot:
            rec["protegidos"].append(int(nid)); continue
        for f, p in r["midia"].items():
            store(p, f)
        A("updateNoteFields", note={"id": int(nid), "fields": r["novos"]})
        rec["renomeados"].append(int(nid))
    # trígono: reescreve, migra da reserva para o tronco, dessuspende
    if TRIGONO not in prot:
        t = A("notesInfo", notes=[TRIGONO])[0]
        img = re.findall(r"<img[^>]+>", t["fields"]["Extra"]["value"])
        A("updateNoteFields", note={"id": TRIGONO, "fields": {"Text": TRIGONO_TEXT, "Extra": TRIGONO_EXTRA_PRE + "".join(img)}})
        A("changeDeck", cards=t["cards"], deck=deck_de(12))
        A("unsuspend", cards=t["cards"])
        A("addTags", notes=[TRIGONO], tags=f"{L3} NEBLI::cor::{L3[7:]}::rosa NEBLI::ordem::u7an03-228 {RUN}")
        rec["trigono"] = t["cards"]
    store(sulco)
    for anc, src, lic, cor, ordem, text, extra in NOVAS:
        extra = extra.replace("__IMG_SULCO__", f'<img src="{sulco.name}" {IMG}>')
        tags = [lic, f"NEBLI::cor::{lic[7:]}::{cor}", f"NEBLI::ordem::{ordem}", RUN, "NEBLI::escopo::aula"]
        if src:
            tags += ["NEBLI::origem::AnKing", f"NEBLI::source::nid-{src}"] + [x for x in A("notesInfo", notes=[src])[0]["tags"] if x.startswith("#AK")]
        else:
            tags += ["NEBLI::origem::Autoral"]
        nid = A("addNote", note={"deckName": deck_de(anc), "modelName": "NEBLI AnKing independente - v3",
                                  "fields": {"Text": text, "Extra": extra}, "tags": tags,
                                  "options": {"allowDuplicate": True}})
        rec["novas"].append(nid)
    rec["fim"] = now()

# readback
cids = rec["dessuspensos"] + rec["suspensos"]
estado = dict(zip(cids, A("areSuspended", cards=cids))) if cids else {}
rec["readback_ok"] = all(not estado[c] for c in rec["dessuspensos"]) and all(estado[c] for c in rec["suspensos"])
nov = A("notesInfo", notes=rec["novas"])
rec["novas_cards"] = [c for n in nov for c in n["cards"]]
(P / "aplicacao.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
print({k: (len(v) if isinstance(v, list) else v) for k, v in rec.items()})
