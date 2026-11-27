# Especificação curada — Reparo tecidual e cicatrização de feridas (UC03 P3, Patologia; Luiz Fernando Ferraz da Silva; 45 lâminas; transcrição lida inteira).
# Ciclo básico: mecanismo do reparo (arcabouço, fases, células e mediadores); doença só como exemplo do mecanismo.
# História do deck: toda lesão pede dois componentes, células e arcabouço → se o arcabouço fica, regenera; se não, repara com cicatriz → o reparo corre em fases (hemostasia, inflamação, proliferação, maturação) → o que atrasa ou desvia cada fase → a mesma lógica na inflamação crônica.
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 4
SECOES_DA_AULA = [l for l in (HERE / "busca" / "secoes-da-aula.txt").read_text(encoding="utf-8").split() if l]
AUTORAL_EXCECAO = ("A aula é uma sequência causal (arcabouço decide regeneração ou cicatriz; fases com células e mediadores; o que atrasa cada fase; fibrose difusa da inflamação crônica) "
                   "e o AnKing traz só fatos soltos do Pathoma e do First Aid; Robbins e a aula trazem o processo; busca nos três caminhos não achou esses cards.")
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt65-20261022a"
SHORT = "pt65"
LESSON = "2026-uc03-patologia-65-reparo-tecidual"
DECK = "NEBLI::UC03::P4::Patologia::65 Reparo tecidual e cicatrização"
CRITERIOS = "MEMORY.md §3/§5/§6/§7/§8 + FEEDBACKS até F-20261022-CLAUDE-02 + ANTI-EXEMPLARES §1–16, 22/10/2026"
MEDIA = {}
BUSCA = ("Três caminhos (22/10): seções de recurso do AnKing (cicatrização de feridas e cicatrizes: Pathoma, First Aid, Physeo, OME; busca/secoes); palavra-chave e significado "
         "em AnKing, Referências Externas e NEBLI vivo (busca/semantica.jsonl, uma consulta por conceito). ")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


A_, B_, C_, D_, E_ = "A-regeneracao-arcabouco", "B-hemostasia-inflamacao", "C-proliferacao", "D-maturacao-intencao", "E-atraso-cronica"
EXCLUIDOS = []
FORA_DO_RECORTE = [
    "Síntese do colágeno em detalhe (hidroxilação, glicosilação, ligações cruzadas) e doenças do colágeno: são de Bioquímica e Biologia Celular.",
    "Granulomas (Physeo): são da aula de inflamação granulomatosa.",
    "Cicatriz hipertrófica e queloide em detalhe de epidemiologia e recidiva: a aula só cita a cicatriz hipertrófica como exemplo de excesso de proliferação.",
    "Tabela completa de fatores de crescimento (lâminas 8 e 9) e escolha de fios cirúrgicos: ilustram, a aula pede só TNF, IL-1, TGF-β e os fatores de crescimento principais.",
]

CARDS = [
    # Bloco A — regeneração ou cicatriz: células e arcabouço (lâminas 2–14)
    K(1487981487576, "A-aula", A_, "Tecido lábil: células-tronco ciclando sempre", 4, "lâmina 4 (tecidos lábeis); First Aid e Pathoma"),
    K(1487981494590, "A-aula", A_, "Tecido estável: células voltam ao ciclo quando preciso", 4, "lâminas 4 e 8 (estáveis em G0)"),
    K(1487981520428, "A-aula", A_, "Tecido permanente: sem potencial regenerativo relevante", 4, "lâmina 4 (permanentes)"),
    K(1486608763486, "R-detalhe", A_, "As células-tronco do intestino ficam nas criptas", 12, "lâmina 12 (célula-tronco na base da cripta)"),
    au("au-arcabouco", ORG("<b>After tissue injury</b>:<br>- matrix scaffold kept: {{c1::regeneration}}<br>- scaffold destroyed: {{c1::scar}}"),
       "V-pilar", A_, "Arcabouço preservado regenera, destruído cicatriza", 4, "lâminas 3–4 e 10 (células e arcabouços; regeneração × reparo)",
       extra="- Dividing cells need the extracellular matrix as the frame to rebuild on<br>- Hepatitis A spares the scaffold, hepatitis B destroys it"),
    K(1487981353937, "A-aula", A_, "Regeneração: tecido nativo no lugar do lesado", 10, "lâmina 10 (regeneração × reparo)"),
    K(1487981526005, "A-aula", A_, "Reparo: o tecido lesado é trocado por cicatriz fibrosa", 10, "lâmina 10"),
    au("au-compensatorio", "After a partial hepatectomy the liver regains its mass by {{c1::compensatory growth}}, not by true regeneration of its shape",
       "A-aula", A_, "Crescimento compensatório do fígado", 10, "lâmina 10 (transplante intervivos e crescimento compensatório)",
       extra="- The remaining lobes grow, but the removed part does not grow back"),
    # Bloco B — hemostasia e inflamação (lâminas 13–24)
    au("au-fases", ORG("<b>Phases of wound healing</b>:<br>- hemostasis<br>- inflammatory<br>- {{c1::proliferative}}<br>- {{c2::maturation}}"),
       "V-pilar", B_, "As fases da cicatrização", 15, "lâminas 13–17 (hemostasia, inflamatória, proliferativa, maturação)",
       extra="- The phases overlap: inflammation fades while proliferation starts"),
    au("au-hemostasia", "The first phase only stops the bleeding with vasoconstriction and a platelet plug sealed by {{c1::fibrin}}",
       "A-aula", B_, "Hemostasia: vasoconstrição, plug de plaquetas e fibrina", 19, "lâminas 18–19 (plug primário e secundário)",
       extra="- It lasts about the first day"),
    au("au-plaqueta-sinal", "After the plug forms, platelet serotonin and histamine cause {{c1::vasodilation}} that lets inflammatory cells in",
       "A-aula", B_, "A plaqueta sinaliza o início da inflamação", 20, "lâmina 20 (plaqueta libera mediadores vasoativos e PDGF)",
       extra="- Vasoconstriction was needed first, vasodilation comes after the vessel is sealed"),
    K(1487642786172, "A-aula", B_, "Os macrófagos predominam depois dos neutrófilos", 21, "lâmina 21 (polimorfonucleares no 2º ao 4º dia e macrófagos depois)"),
    au("au-m1-m2", ORG("<b>Macrophages in repair</b>:<br>- early {{c1::M1}} clear debris and bacteria<br>- late {{c1::M2}} release IL-10 and TGF-β"),
       "V-pilar", B_, "Macrófago M1 limpa, M2 regula e induz proliferação", 21, "lâminas 21–23 (macrófago M1 para M2)",
       extra="- DAMPs and bacterial products keep the macrophage in M1<br>- Once the debris is gone, new monocytes turn M2"),
    K(1520715124462, "A-aula", B_, "A resolução da inflamação aguda depende de IL-10 e TGF-β", 21, "lâminas 21–23 (M2, IL-10 e TGF-β)"),
    au("au-tnf-tgf", "TNF and IL-1 drive the early inflammatory phase, and {{c1::TGF-β}} drives the start of the proliferative phase",
       "V-pilar", B_, "TNF e IL-1 na inflamação, TGF-β na proliferação", 21, "lâminas 21 e 44 (quais mediadores em cada fase)",
       extra="- PDGF, FGF, EGF and VEGF also push the proliferative phase"),
    # Bloco C — proliferação: tecido de granulação, colágeno, vasos, epitélio (lâminas 26–35)
    K(1487981531796, "V-pilar", C_, "A fase proliferativa deposita tecido de granulação", 26, "lâmina 26 (fase proliferativa)"),
    K(1487981537242, "V-pilar", C_, "Tecido de granulação: colágeno III, capilares e miofibroblastos", 26, "lâminas 26–34"),
    K(1487981539804, "A-aula", C_, "Os fibroblastos depositam o colágeno III", 27, "lâmina 27 (fibroblasto e colágeno)"),
    K(1487981541929, "A-aula", C_, "Os capilares nutrem o tecido de granulação", 31, "lâmina 31 (angiogênese)"),
    K(1487981543711, "A-aula", C_, "Os miofibroblastos fazem a contração da ferida", 26, "lâmina 26 (contração e reepitelização)"),
    K(1487981545623, "A-aula", C_, "A cicatriz troca o colágeno III pelo colágeno I", 29, "lâmina 29 (remodelamento)"),
    K(1487981558376, "V-pilar", C_, "O TGF-β induz fibrose e angiogênese e inibe a inflamação", 27, "lâminas 21 e 27 (TGF-β)"),
    K(1487981560574, "A-aula", C_, "O PDGF vem das plaquetas ativadas e dos macrófagos", 27, "lâmina 20 e 27 (PDGF)"),
    K(1487981564266, "A-aula", C_, "O PDGF estimula o fibroblasto a fazer colágeno", 27, "lâmina 27 (PDGF e fibroblasto)"),
    K(1487981568284, "A-aula", C_, "O VEGF faz angiogênese", 31, "lâmina 31 (VEGF)"),
    K(1487981566131, "R-detalhe", C_, "O FGF-2 faz angiogênese", 31, "lâmina 27 (FGF)"),
    K(1487981570164, "R-detalhe", C_, "O EGF estimula o crescimento celular por tirosina-quinase", 27, "lâmina 27 (EGF)"),
    # Bloco D — maturação, primeira e segunda intenção (lâminas 36–41)
    K(1487981574852, "V-pilar", D_, "Primeira intenção: bordas aproximadas", 39, "lâminas 39–41 (ferida cirúrgica fechada)"),
    K(1487981576976, "A-aula", D_, "Primeira intenção: cicatriz mínima", 39, "lâminas 39–41"),
    K(1487981578907, "V-pilar", D_, "Segunda intenção: bordas não aproximadas", 40, "lâminas 40–41 (úlcera e ferida infectada)"),
    K(1487981581148, "A-aula", D_, "Segunda intenção: cicatriz evidente", 40, "lâmina 41"),
    K(1487981599441, "R-detalhe", D_, "Cicatriz hipertrófica: fica dentro das bordas da ferida", 37, "lâmina 18 (cicatriz hipertrófica citada como excesso de proliferação); posta depois da maturação, onde a cicatriz se completa"),
    K(1487981612881, "R-detalhe", D_, "Queloide: passa das bordas da ferida", 37, "lâmina 18 (cicatriz hipertrófica citada como excesso de proliferação); posta depois da maturação, onde a cicatriz se completa"),
    K(1487981592613, "A-aula", D_, "Deiscência: a ferida se abre, mais comum após cirurgia abdominal", 41, "lâmina 41 e prova 2025 P3 4.2 (deiscência)"),
    au("au-pontos", "Surgical stitches only {{c1::approximate}} the wound edges and give the wound no strength",
       "A-aula", D_, "O ponto aproxima, não dá resistência", 39, "lâmina 39 (o ponto cirúrgico aproxima as bordas)",
       extra="- Close edges need less new matrix, and new matrix is always weaker than the original<br>- The strength comes later from the collagen"),
    au("au-maturacao", "In the maturation phase the vessels {{c1::regress}} and the collagen is remodeled, leaving more matrix and fewer nuclei",
       "V-pilar", D_, "A maturação reduz vasos e remodela o colágeno", 36, "lâminas 36–38 (regressão dos vasos, remodelamento e força tênsil)",
       extra="- It starts around day 21 and can last up to 2 years"),
    K(1487981594443, "A-aula", D_, "A cicatriz recupera 70–80% da força em três meses", 36, "lâminas 36 e 38 (força máxima na 12ª semana)"),
    # Bloco E — o que atrasa o reparo e o reparo na inflamação crônica (lâminas 42–44)
    K(1468250287632, "R-detalhe", C_, "O colágeno é feito pelos fibroblastos como repetição Gly-X-Y", 27, "lâminas 27 e 52–54 (fibroblasto e organização do colágeno)"),
    K(1468250383192, "R-detalhe", C_, "Ligações cruzadas reforçam as fibrilas de colágeno", 29, "lâminas 54–58 (fibrilas e fibras; retração)"),
    K(1476583846055, "A-aula", E_, "O escorbuto é a deficiência de vitamina C", 40, "lâmina 40 (déficit nutricional atrasa a cicatrização)"),
    K(1487981587235, "A-aula", E_, "A infecção atrasa a cicatrização", 40, "lâmina 40 (infecção prolonga a inflamação e atrasa a proliferação)"),
    K(1487981589146, "A-aula", E_, "A falta de vitamina C atrasa a cicatrização", 40, "lâmina 40 (déficit nutricional)"),
    K(1487981591003, "R-detalhe", E_, "A falta de zinco e cobre atrasa a cicatrização", 40, "lâmina 40 (déficit nutricional)"),
    au("au-drogas", ORG("<b>Drugs that slow healing</b>:<br>- corticosteroids reduce {{c1::macrophage}} activity<br>- NSAIDs reduce {{c1::fibroblast}} activity"),
       "A-aula", E_, "Corticoide e anti-inflamatório atrasam o reparo", 40, "lâminas 21 e 27 (corticoide e AINH)",
       extra="- Pain control after surgery should not rely on NSAIDs alone"),
    au("au-cronica-fibrose", "In chronic inflammation the fibrosis is {{c1::diffuse}}, and its retraction can narrow a hollow organ",
       "V-pilar", E_, "Fibrose difusa da inflamação crônica", 44, "lâminas 42–44 (reparo na inflamação)",
       extra="- The mechanism is the same as in a scar: proliferative phase, then maturation that retracts<br>- Crohn disease can end in a narrowed bowel"),
]


_CZ = _re.compile(r"\{\{c(\d+)::((?:(?!\}\}).)*?)(::(?:(?!\}\}).)*?)?\}\}", _re.S)
def _bold_cloze(t):
    def sub(m):
        corpo = m.group(2)
        if "<b>" not in corpo and "<strong>" not in corpo:
            corpo = f"<b>{corpo}</b>"
        return "{{c%s::%s%s}}" % (m.group(1), corpo, m.group(3) or "")
    return _CZ.sub(sub, t)
for _c in CARDS:
    if _c["kind"] == "autoral":
        _c["text"] = _bold_cloze(_c["text"])

exec((HERE / "exclusoes.py").read_text(encoding="utf-8")) if (HERE / "exclusoes.py").exists() else None
_CENTRAIS = [("pilares", *[c["key"] for c in CARDS if c.get("cod") == "V-pilar"])]
finalizar(CARDS, HERE, BUSCA)

VERSO = {
 "ak1487981537242": "- The three parts are the fibroblast that makes collagen, the capillary that feeds and the myofibroblast that contracts",
 "ak1487981543711": "- They are fibroblasts with smooth-muscle actin at the wound margin, and they pull the edges together",
 "ak1487981539804": "- The fibroblast is stimulated by TGF-β, PDGF, EGF, FGF and IL-1",
 "ak1487981541929": "- The new capillaries are leaky, which helps nutrients reach the wound",
 "ak1487981599441": "- It comes from excess collagen made while the wound heals, but stays inside the scar area",
 "ak1487981574852": "- Close edges leave a small gap to fill, so little new matrix is needed",
 "ak1487981576976": "- Less granulation tissue means a thin scar with little contraction",
 "ak1487981578907": "- Large or infected wounds cannot be closed, so more granulation tissue and more contraction are needed",
 "ak1487981587235": "- Infection keeps the inflammation going and delays the proliferative phase",
 "ak1487981592613": "- It happens when the new matrix is still weak or the wound is under tension or infected",
}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {
 "au-arcabouco": "os cards do AnKing dão as definições de regeneração e reparo; este dá o fator que decide entre os dois, o arcabouço da matriz",
 "au-drogas": "o card de infecção, vitamina C e zinco dá causas locais e nutricionais; este dá as drogas que reduzem a atividade das células do reparo",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
SEM_IMAGEM = "fato ou conjunto sem estrutura a reconhecer; as figuras que ensinam (fases da cura, tecido de granulação, cicatrizes) estão nos cards do AnKing com imagem"
for c in CARDS:
    blob = c.get("text", "") + c.get("extra", "") + c.get("extra_add", "")
    if c["kind"] in ("text", "autoral") and "<img" not in blob:
        c["sem_imagem"] = SEM_IMAGEM
IMAGENS_VISTAS = {}
STRIP_IMG = {}
REVISAO = {}
ESCOPO = {"objetivo": "Explicar por que a lesão regenera ou cicatriza e como a ferida passa pelas fases do reparo até a maturação.",
          "centrais": _CENTRAIS, "exemplos": [], "outras_aulas": []}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
