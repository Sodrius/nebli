# Especificação curada — Anatomia 03: medula, plexos, nervos, tronco encefálico, nervos cranianos e cerebelo
# (UC07 P1, 14/10/2026; medula: Prof. Alfredo Jacomo; tronco/nervos cranianos/cerebelo: videoaulas). Sem lâminas: 62 unidades do percurso.
# Ordem = percurso (fontes/slides.txt). Reserva da UC07 reaproveitada com ID e histórico; Kenhub primeiro; AnKing para relação e clínica.
import json as _json, pathlib as _pl, re as _re, sys as _sys, urllib.request as _u
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
_sys.path.insert(0, str(HERE))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar
import curadoria as _cur, textos as _tx, decisoes_secoes as _dec, plano as _plano

PIPELINE_VERSAO = 16
PIPELINE = "anking-primeiro"
MODO = "aula"
RUN_ID = "uc07-an03-20261108"
SHORT = "u7an03"
LESSON = "2026-uc07-anatomia-03-medula-tronco-nervos-cerebelo"
DECK = "NEBLI::UC07::P1::Anatomia::03 Medula, plexos, nervos, tronco encefálico, nervos cranianos e cerebelo"
CRITERIOS = "MEMORY e guias vigentes até F-20261106-CLAUDE-01; Davi 08/11 (só Anatomia, transcrição sem slide, aplicar só no fim)."
BUSCA = ("Três caminhos (08/11): seções FirstAid/B&B/Bootcamp de medula, tronco, nervos cranianos e cerebelo (busca/secoes, 591 notas decididas); "
         "significado por chave em AnKing, Referências Externas, Kenhub e NEBLI-vivo (busca/semantica.jsonl); Kenhub da Referência Externa por nome. ")
AUTORAL_EXCECAO = ""
SECOES_MOTIVO = ""
SECOES_DA_AULA = sorted(p.name for p in (HERE / "busca/secoes").glob("*.txt"))
MEDIA = {}
SHARED_FIELDS = {}


def _ac(a, **p):
    return _json.load(_u.urlopen(_u.Request("http://127.0.0.1:8765", _json.dumps({"action": a, "version": 6, "params": p}).encode())))["result"]


_res_nids = [r[3] for r in _cur.R if r[2] == "res"]
_live = {n["noteId"]: n for n in _ac("notesInfo", notes=_res_nids)}
_ak_nids = [r[3] for r in _cur.R if r[2] == "ak"]
_akinfo = {n["noteId"]: n for n in _ac("notesInfo", notes=_ak_nids)}
_imgs = lambda s: "".join(_re.findall(r"<img[^>]*>", s or ""))
_FIG = '<br><br>'


def _bloco(u):
    return "A-%02d" % u


# figura real da estrutura (Kenhub da própria aula) para card de texto sem figura no acervo
_FIGURA_DE = {"substancia-negra": 1792697001032, "coliculo-superior-olhar": 1792572870648, "coliculo-inferior-auditivo": 1792572870644,
 "abertura-lateral-luschka": 1792696997953, "abertura-mediana-magendie": 1792572870691, "plexo-corioide-producao": 1792696998307,
 "olfatorio-fratura": 1792697322029, "oculomotor-lesao": 1792572870637, "oculomotor-pupila": 1792572870637, "troclear-obliquo": 1792572870636,
 "troclear-escada": 1792572870636, "abducente-lesao": 1792697323927, "facial-lesao-inferior": 1792697326627, "vago-uvula": 1792244855343,
 "acessorio-trapezio": 1792697328606, "hipoglosso-lesao": 1792697329074, "bulbo-respiracao": 1792696993352, "purkinje-saida": 1792603707307,
 "hemisferios-planejamento": 1792572870690, "funcoes-cerebelo": 1793889229450, "cone-filamento": 1792328850946, "puncao-l3-l5": 1792572870671,
 "saco-dural-s2": 1792446778471, "puncao-aracnoide": 1792446778471, "coliculo-facial-origem": 1792244849621, "raqui-x-epidural": 1792328879263,
 "purkinje-alcool": 1792572870690}
_FIGURA_DE.update({"bulbo-area-lateral": 1792696995021, "trigeminal-pseudounipolar": 1792572870683})
_BASE = "nebli-u7an03-base-nervos-cranianos.png"
MEDIA[_BASE] = "img/" + _BASE
_FIG_LOCAL = {k: f'<img src="{_BASE}" style="width:100%;max-width:820px;height:auto">' for k in ("nc-nomes-1-6", "nc-nomes-7-12", "origem-aparente-org")}
IMAGENS_LOCAIS = {_BASE: "Recorte da Monitoria Neuroanato 2 (p. 6): base do encéfalo (Kenhub) com os nervos cranianos rotulados à mão; mostra de que segmento sai cada nervo, alvo dos organizadores de nomes e de origem aparente."}
_SEM_IMAGEM = {k: "Organizador de nomes por número/segmento/território: tabela verbal da aula; uma figura genérica de base do encéfalo não mostraria o alvo de cada linha (anti 1792588687068)."
               for k in ("lingua-org", "olho-musculos-org")}


def _figura(nid):
    f = _ac("notesInfo", notes=[nid])[0]["fields"]
    for k in ("Imagem", "Imagem Verso", "Image", "Extra", "Text"):
        if k in f and "<img" in f[k]["value"]:
            m = _re.search(r'<img[^>]*src="([^"]+)"[^>]*>', f[k]["value"])
            if m:
                return f'<img src="{m.group(1)}" style="width:100%;max-width:820px;height:auto">'
    return ""


# figura: uma por card, a que mostra o alvo (conferido nas folhas visual/imagens-cards-NN.png em 08/11)
_FIG_INDICE = {"oculomotor-lesao": 0, "abducente-lesao": 0, "troclear-obliquo": 0, "puncao-aracnoide": 0, "coliculo-facial-origem": 0,
               "hipoglosso-lesao": 0, "purkinje-alcool": 0, "facial-lesao-inferior": 1}
_FIG_TROCA = {"olfatorio-fratura": 1792697322029}
_FIG_TROCA_KH = {"espinal-anterior-territorio": 1792329455189}  # a figura original mostra a espinal posterior  # mapa de lobos do AnKing não mostra a lâmina crivosa
_FIG_NENHUMA = {"vago-uvula": "Sem figura real da úvula desviada nos acervos (busca úvula/uvula em toda a coleção, 08/11): a do AnKing é mnemônico Sketchy e as Kenhub mostram a úvula normal; a ID genérica do tronco não mostra o alvo (MEMORY §7)."}
_FIG_LOCAL = {}  # 09/11: recorte da monitoria saiu cortado (formatação final); organizadores verbais ficam sem figura
_SEM_IMAGEM.update({k: "Organizador verbal (número/segmento → nome); a figura disponível da base do encéfalo vinha recortada, sem os rótulos do 1º, 2º, 6º e 9º pares; a origem de cada nervo tem IO Kenhub próprio no subdeck." for k in ("nc-nomes-1-6", "nc-nomes-7-12", "origem-aparente-org")})
_FIG_INDICE.update({"ak-1481131302726": 0, "ak-1480992359270": 0, "ak-1480995049190": 0, "ak-1480995250290": 1, "ak-1480995276659": 2, "ak-1481048531329": 0, "ak-1583772835785": 0, "ak-1481244744770": 1, "ak-1481944803231": 0, "ak-1572125602786": 0, "ak-1481131180829": 1, "ak-1481131190951": 0, "ak-1481131193845": 0, "ak-1481131197822": 0, "ak-1481131223840": 0, "ak-1481131226679": 0, "ak-1481131276608": 0, "ak-1481131286173": 0, "ak-1481131289717": 0, "ak-1480612351879": 0})
_FIG_NENHUMA.update({"ak-1483845104394": "Figura do AnKing não mostra o alvo (Quadro de funções dos lobos cerebrais e cerebelo, sem formação reticular nem sistema ativador: não mostra o que o card cobra.); conceito clínico/funcional sem figura própria no acervo; a estrutura tem IO Kenhub no mesmo subdeck.", "ak-1480640416381": "Figura do AnKing não mostra o alvo (Regra dos 4 só põe o número 8 na faixa lateral da ponte; não mostra cóclea, vestíbulo, surdez nem equilíbrio.); conceito clínico/funcional sem figura própria no acervo; a estrutura tem IO Kenhub no mesmo subdeck.", "ak-1480995354262": "Figura do AnKing não mostra o alvo (Tabela de tumores cerebrais primários em texto, sem meato acústico nem ângulo pontocerebelar: não mostra o que o card cobra.); conceito clínico/funcional sem figura própria no acervo; a estrutura tem IO Kenhub no mesmo subdeck.", "ak-1480640478299": "Figura do AnKing não mostra o alvo (Regra dos 4 só mostra o número 9 na faixa lateral do bulbo; nada de faringe, reflexo do vômito ou ramo sensitivo.); conceito clínico/funcional sem figura própria no acervo; a estrutura tem IO Kenhub no mesmo subdeck.", "ak-1480640546367": "Figura do AnKing não mostra o alvo (Regra dos 4 só mostra o número 10 na faixa lateral do bulbo; nada de faringe, palato ou reflexo do vômito.); conceito clínico/funcional sem figura própria no acervo; a estrutura tem IO Kenhub no mesmo subdeck.", "ak-1480477492660": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480516731737": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480516738724": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480612597831": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480639972059": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480639977379": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480639982785": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480640343976": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480640351009": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1483903791158": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480640382358": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480640388246": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480876316829": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1521560265284": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480908637718": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480640469967": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1483903803399": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480640519181": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480640527660": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1483903805476": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1473733256463": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar.", "ak-1480640598307": "Relação clínica/funcional sem figura no AnKing; a estrutura correspondente tem IO do Kenhub no mesmo subdeck, que serve de imagem para decorar."})
CARDS = []
META = {}
PLANKEY = {}
for (u, key, kind, nid, cod, alvo) in _cur.R:
    motivo = f"{cod}: {alvo} (unidade {u} do percurso)."
    cor = {"V": "verde", "A": "azul", "R": "rosa"}[cod[0]]
    if kind in ("res", "an01"):
        c = sh(nid, cor, _bloco(u), alvo, u, motivo)
        PLANKEY[key] = c["key"]
        if kind == "res":
            n = _live[nid]; f = {k: v["value"] for k, v in n["fields"].items()}
            edit = {}
            if nid in _tx.TEXT_RES:
                edit["Text"] = _tx.TEXT_RES[nid]
            if nid in _tx.EXTRA_RES and "Extra" in f:
                edit["Extra"] = _tx.EXTRA_RES[nid] + (_FIG + _imgs(f["Extra"]) if _imgs(f["Extra"]) else "")
            if nid in _tx.RENOMEAR:
                from nebli.kenhub.renomear import renomear
                novos, midia = renomear(f, _tx.RENOMEAR[nid], HERE / "img", _pl.Path(_ac("getMediaDirPath")))
                edit.update(novos)
                MEDIA.update({k: str(v.relative_to(HERE)) for k, v in midia.items()})
            if edit:
                SHARED_FIELDS[str(nid)] = edit
    elif kind == "kh":
        c = kh(key, nid, cod, _bloco(u), alvo, u, motivo)
    elif kind == "khnome":
        c = kh(key, nid, cod, _bloco(u), alvo, u, motivo, nome={1792244823068: "Trígono do nervo vago"}[nid])
    elif kind == "khtxt":
        f = {k: v["value"] for k, v in _ac("notesInfo", notes=[nid])[0]["fields"].items()}
        figs = _figura(_FIG_TROCA_KH[key]) if key in _FIG_TROCA_KH else _imgs(f.get("Extra", ""))
        c = ak(key, nid, cod, _bloco(u), alvo, u, motivo, origin="Kenhub", text=_tx.KH_TEXTO.get(nid, f["Text"]), extra=_tx.KH_TXT[nid] + (_FIG + figs if figs else ""), copia_traducao_uc07=True)
    elif kind == "ak":
        txt, ext = _tx.AK[nid]
        f = {k: v["value"] for k, v in _akinfo[nid]["fields"].items()}
        figs = _imgs(f.get("Extra", "")) + _imgs(f.get("Image", "")) + _imgs(f.get("Front", ""))
        _todas = _re.findall(r"<img[^>]*>", figs)
        if key in _FIG_TROCA:
            figs = _figura(_FIG_TROCA[key])
        elif key in _FIG_NENHUMA:
            figs = ""
        elif key in _FIG_INDICE and _todas:
            figs = _todas[min(_FIG_INDICE[key], len(_todas) - 1)]
        if not figs and key in _FIGURA_DE and key not in _FIG_NENHUMA:
            figs = _figura(_FIGURA_DE[key])
        c = ak(key, nid, cod, _bloco(u), alvo, u, motivo, origin="AnKing", text=txt, extra=ext + (_FIG + figs if figs else ""), copia_traducao_uc07=True)
    elif kind == "au":
        txt, ext = _tx.AU[key]
        mot = {"raqui-x-epidural": "m-u24-anestesias", "nc-nomes-1-6": "m-u42-excecoes", "nc-nomes-7-12": "m-u42-excecoes",
               "origem-aparente-org": "m-u41-craniano-espinal", "olho-musculos-org": "m-u47-abducente", "lingua-org": "m-u54-hipoglosso",
               "bulbo-area-lateral": "m-u32-oliva", "trigeminal-pseudounipolar": "m-u48-trigemeo"}[key]
        figs = _FIG_LOCAL.get(key) or (_figura(_FIGURA_DE[key]) if key in _FIGURA_DE else "")
        c = au(key, txt, cod, _bloco(u), alvo, u, _tx.AU_FONTE[key], extra=ext + (_FIG + figs if figs else ""), motivacao=mot,
               espelhos=(1480639926790, 1480640109659, 1480640178545), organizador="data-nebli-organizacao" in txt)
        if key in _SEM_IMAGEM:
            c["sem_imagem"] = _SEM_IMAGEM[key]
    else:
        raise SystemExit(kind)
    if key in _FIG_NENHUMA:
        c["sem_imagem"] = _FIG_NENHUMA[key]
    PLANKEY.setdefault(key, c["key"])
    CARDS.append(c)
    META[c["key"]] = {"unidade": u, "label": key, "tipo_fonte": kind}

finalizar(CARDS, HERE, BUSCA)

# ---- decisão de toda nota das seções da aula
_used_src = {c.get("src") for c in CARDS if c.get("src")}
_sh_nids = {int(c["nid"]) for c in CARDS if c["kind"] == "compartilhado"}
_viva = _json.loads((HERE / "busca/secoes-viva.json").read_text())
RES_FORA = {}  # nota viva da reserva/AN01 (cópia de nota da seção) que não entra: motivo
EXCLUIDOS = []
for _f in SECOES_DA_AULA:
    for _l in (HERE / "busca/secoes" / _f).read_text().splitlines()[1:]:
        _m = _re.match(r"(\d{13}) \S+ (.*)", _l)
        if not _m:
            continue
        _n, _t = int(_m[1]), _m[2]
        if _n in _used_src:
            continue
        _copias = [int(x) for x in _viva.get(str(_n), [])]
        if any(x in _sh_nids for x in _copias):
            continue
        if _copias:
            EXCLUIDOS.append((_n, f"Cópia NEBLI viva {_copias[0]} decidida na curadoria da reserva e deixada fora: " + _dec.RES_FORA.get(_copias[0], "duplica outra nota mantida ou não é da aula 03 (ver curadoria.py e REVISAO-DE-QUALIDADE.md).")))
            continue
        _mot = _dec.motivo(_n, _t)
        EXCLUIDOS.append((_n, _mot or "PENDENTE"))
EXCLUIDOS += list(_dec.SUSPENSOS_OUTRAS) + [(1792341640682, "Suspensa na reserva antiga; a função e a saída do nervo já estão nos cards mantidos desta aula (ver curadoria.py)."), (1792588687018, "Davi suspendeu após estudo; a posição do cerebelo segue em 1792696996582 e na tenda (1792697439601).")]
EXCLUIDOS += [(1550694286713, "Fonte Only_Step_2 (gate F-20261105-CODEX-05): a degeneração alcoólica do vérmis entra pelo AnKing Step 1 1481131279871.")]
EXCLUIDOS += [(1792244857819, "Identificação do pedúnculo cerebral repetida: a aula puxa 1792572870634 (mesmo alvo, Kenhub); esta fica na reserva com o histórico (20 revisões)."),
 (1792697000082, "Fossa interpeduncular com III e corpos mamilares: coberta pela identificação Kenhub da fossa e pelo card do oculomotor desta aula."),
 (1792697127074, "Canal vertebral na articulação atlantoccipital: o limite superior da medula no forame magno (1792697126920) já traz a articulação no Extra."),
 (1792697441829, "Purkinje como saída do córtex cerebelar: coberta pelo AnKing purkinje-saida (1481130979826) desta aula.")]
EXCLUIDOS += [(n, "Nota da Anatomia 01 (aula anterior, já instalada) que Davi suspendeu junto com o deck; a aula 03 já tem a estrutura pela identificação própria ou pela regra da medula, então não é puxada.") for n in (1792572870656, 1792572870659, 1792572870664, 1792572870676, 1793889229449, 1793966747213, 1793966747214)]
EXCLUIDOS = list(dict(EXCLUIDOS).items())

# organizadores autorais: fonte local e trecho literal
_OF = _json.loads((HERE / "organizadores-fontes.json").read_text())
for _c in CARDS:
    if _c["key"] in _OF:
        _c.update(organizacao_fonte=_OF[_c["key"]]["arquivo"], organizacao_trecho=_OF[_c["key"]]["trecho"])
DUPLICACAO = {
 "raqui-x-epidural": "ganho: contrasta os dois procedimentos pelo espaço; os cards vizinhos só definem cada espaço (epidural com gordura, subaracnóideo com líquor).",
 "nc-nomes-1-6": "ganho: recupera a sequência numerada como conjunto; as identificações Kenhub cobram reconhecer a figura, não a ordem.",
 "nc-nomes-7-12": "ganho: recupera a sequência numerada como conjunto; as identificações Kenhub cobram reconhecer a figura, não a ordem.",
 "olho-musculos-org": "ganho: mapa dos três nervos lado a lado; os avulsos (reto lateral, oblíquo superior) seguem como fatos isolados e o organizador permite distinguir.",
 "lingua-org": "ganho: reúne quatro nervos por território da língua; o card de gustação do IX cobra só um território.",
 "origem-aparente-org": "ganho: mapa da origem aparente por segmento; os cards de cada nervo cobram o sulco local, não o mapa do tronco.",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v

FORA_DO_RECORTE = []
VERSO = {}
IMAGENS_VISTAS = {**{k: v["intencao"] for k, v in _json.loads((HERE / "imagens-vistas.json").read_text()).items()}, **IMAGENS_LOCAIS}
REVISAO = {}
ESCOPO = {"objetivo": "Topografia macroscópica de medula, tronco, nervos cranianos e cerebelo para localizar estruturas e prever a lesão.",
          "centrais": [(r[1], r[1]) for r in _cur.R if r[4] in ("V-pilar", "V-hy") and r[2] not in ("res", "an01")],
          "exemplos": [], "outras_aulas": ["01 Construção morfofuncional", "04 Diencéfalo/telencéfalo/irrigação", "06 Meninges, ventrículos e líquor", "Vias neurais", "Fisiologia do cerebelo"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# 09/11 — troclear com lacuna única (verificador 2ª rodada): a tróclea vai para o verso
for _c in CARDS:
    if _c["key"] == "troclear-obliquo":
        _c["flags"] = {1: _c["flags"][1]}
