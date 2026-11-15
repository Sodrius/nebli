"""Revisão do deck UC03 67 Imunidade de mucosas (F-20261115-CLAUDE-07). Gera spec.json.

Partindo do deck vivo (antes.json): ordem final, reescritas (texto novo de nota existente, mesmo nid),
notas novas (autorais), associações que entram (sh) e saem (desassocia), retiradas (suspensas com tag),
comentários de Davi marcados CORRIGIDO e comandos resolvidos.
"""
import json
from pathlib import Path

RUN = Path(__file__).parent
LESSON = "2026-uc03-imunologia-67-imunidade-mucosas"
DECK = "NEBLI::Primeiro ano::Segundo semestre::UC03::P4::Imunologia::67 Imunidade de mucosas"
IMG = 'style="width:100%;max-width:850px;height:auto"'


def img(f):
    return f'<img src="{f}" {IMG}>'


# ---------- notas novas (autorais) ----------
NEW = {
    "barreiras-inatas": dict(cor="azul", itens=["apostila p64 muco/cílio/lisozima/tight junction", "P3 2017 1.4", "veteranos barreiras inatas"],
        Text="<b>Innate barriers</b> of mucosae:<br><br>Gel that keeps microbes off the epithelium: {{c1::mucus}}<br>"
             "Beating that sweeps airway mucus to the pharynx: {{c1::cilia}}<br>"
             "Peptides that pierce microbial membranes: {{c2::defensins}}<br>"
             "Enzyme that breaks bacterial peptidoglycan: {{c2::lysozyme}}",
        Extra="Tight junctions seal the gaps between epithelial cells, and cough expels airway mucus.<br>"
              "Behind these barriers wait alveolar macrophages, NK cells and dendritic cells, and IgA adds the adaptive layer."),
    "neutrofilo-invasao": dict(cor="azul", itens=["lâmina 10", "P3 2018 5.6"],
        Text="When a <b>pathogen crosses</b> the gut epithelium, the calm lamina propria infiltrate is quickly joined by {{c1::neutrophils}}",
        Extra="Helminths bring eosinophils instead.<br>"
              "T and B cells primed earlier in the gut return as effectors, and IgA already made against the microbe is the first barrier."),
    "nao-agressiva": dict(cor="verde", itens=["lâminas 14–22 (as mucosas privilegiam respostas não agressivas)"],
        Text="<b>Why gut immune responses stay non-aggressive</b>:<br><br>"
             "Dendritic cells conditioned by retinoic acid: {{c1::tolerogenic}}<br>"
             "Epithelial surface without microbe sensors: {{c1::apical}}<br>"
             "Antibody that neutralizes without inflammation: {{c2::IgA}}<br>"
             "T cells induced to suppress effectors: {{c2::regulatory}} T cells",
        Extra="Together they let the gut tolerate food and commensals.<br>"
              "A pathogen that invades still meets defense, because IL-6 and a minority of inflammatory dendritic cells flip the switch."),
    "rota-iga-secretora": dict(cor="verde", itens=["P3 2024 1.7", "P3 2025 2.2", "lâminas 20–21"],
        Text="Route to <b>secretory IgA</b> after a mucosal infection:<br><br>"
             "Dendritic cell carries antigen to the {{c1::regional lymph node}}<br>"
             "Helped B cell switches to IgA under {{c1::TGF-β}}<br>"
             "Plasma cell homes back to the {{c2::lamina propria}} and secretes dimers<br>"
             "Dimer crosses the epithelium bound to the {{c2::polymeric Ig receptor}}",
        Extra="After an airway virus the node is bronchopulmonary; in the gut it is the mesenteric node or the Peyer patch itself.<br>"
              "At the apical side the receptor is cleaved, and its piece stays on IgA as the protease-resistant secretory component."),
    "deficiencia-iga-igm": dict(cor="azul", itens=["P3 2024 3.1 (deficiência de IgA)", "Janeway 12 (IgM secretora compensa)"],
        Text="Most people with <b>selective IgA deficiency</b> have few infections because {{c1::IgM}}, also a J-chain polymer, "
             "is carried into secretions by the same receptor",
        Extra="The polymeric Ig receptor binds any J-chain polymer, so mucosal plasma cells switch to making secretory IgM.<br>"
              "Mice lacking IgA look normal, but mice lacking the receptor suffer mucosal infections."),
}

# ---------- reescritas (mesmo nid; só os campos listados mudam) ----------
EDIT = {
    1794313585305: dict(  # Davi: AO INVÉS DE ESTATAR UM FATO...
        Text="Gut immunity <b>tolerates</b> food and commensals by default and switches to <b>defense</b> only when a microbe {{c1::crosses the epithelium}}",
        Extra="Food is essential and commensals protect the gut, so attacking either would harm the host.<br>"
              "That is why pattern-recognition receptors sit away from the apical surface and neutrophils arrive only after invasion."),
    1794313583505: dict(
        Text="Lymphoid masses of the posterior oral cavity and nasopharynx that meet antigens from the <b>mouth and nose</b> "
             "are the {{c1::tonsils}}, covered by {{c2::stratified squamous}} epithelium",
        Extra="Gut lymphoid tissue lies under simple columnar epithelium instead.<br>"
              "Tonsil follicles hold B and T cells, so they make antibodies and activate T cells.<br><br>" + img("im67-tonsila.png")),
    1794313583756: dict(  # comando comentário + imagem
        Extra="There are 10 to 15 per 100 epithelial cells, many with a γδ T-cell receptor of little diversity.<br>"
              "They recognize stress molecules (MIC-A, MIC-B) on damaged or infected epithelial cells and kill them, keeping the barrier intact.<br><br>"
              + img("im67-iel-vilosidade.png")),
    1794313584006: dict(
        Extra="Top figure: ileum cross section with Peyer patches along one side.<br>"
              "Bottom figure: colon, the arrow marks a solitary lymphoid nodule.<br>"
              "The appendix also holds many lymphoid follicles.<br><br>" + img("im67-peyer-ileo.png") + "<br><br>" + img("im67-nodulo-colon.png")),
    1794313584255: dict(  # Davi: não precisa ser organizador
        Text="The <b>healthy gut</b> lamina propria is packed with lymphocytes and plasma cells but <u>causes no damage</u>: "
             "a regulated, {{c1::physiological}} inflammation against food and commensals",
        Extra="It looks like chronic inflammation, but nothing is destroyed, so digestion and absorption go on.<br>"
              "An inflamed mucosa, acute or chronic, would absorb poorly."),
    1791780605649: dict(  # Davi: não ficou claro + escrita
        Text="Over a <b>Peyer patch</b>, M cells carry luminal antigen across the epithelium to {{c1::dendritic cells}} "
             "in their basal pocket, which present it to follicle T cells",
        Extra="M cells have microfolds instead of microvilli and little mucus above them, so antigen reaches them easily.<br>"
              "B cells of the follicle can bind the intact antigen directly.<br><br>" + img("im67-mcelula-junqueira.png")),
    1794323273167: dict(  # comando escrita
        Text="Without M cells, some <b>gut dendritic cells</b> sample the lumen by pushing processes between epithelial cells, "
             "sealed by their own {{c1::tight junctions}} so the barrier stays closed",
        Extra="This route works over ordinary villi, not only over Peyer patches.<br>"
              "The loaded dendritic cell then goes to the follicle or, through lymph, to the mesenteric node."),
    1794313585057: dict(
        Extra="This is the second route of induction, beside M cells over Peyer patches.<br>"
              "In the node the dendritic cell presents to T cells, and B cells meet the antigen directly.<br><br>"
              + img("im67-linfatico-mesenterico.png")),
    1794313584560: dict(
        Text="Lymphocytes activated in <b>gut lymphoid tissue</b> return as effectors to the intestinal {{c1::lamina propria}}, "
             "so the clones that know gut antigens act where those antigens enter",
        Extra="They also come back already tuned to the gut: IgA, regulation and gut-type effector functions.<br>"
              "A clone primed in an axillary node would carry a pattern less suited to the mucosa."),
    1794323899219: dict(  # comando comentário (fármaco no verso)
        Extra="Retinoic acid from gut dendritic cells imprints α4β7 and the chemokine receptor CCR9 on the T and B cells they activate.<br>"
              "MAdCAM-1 is the addressin of gut venules, so only imprinted cells leave the blood there."),
    1794313585558: dict(  # Davi: cards ruins, explicar e pôr cloze
        Text="<b>Gut dendritic cells</b> make TGF-β rather than IL-12 or IL-4 because the epithelium and the cells themselves "
             "supply {{c1::retinoic acid}}, a vitamin A derivative",
        Extra="So the T cells they activate lean toward regulation, not Th1 or Th2.<br>"
              "Retinoic acid also imprints gut homing on the T and B cells these dendritic cells activate."),
    1794313585805: dict(  # comando comentário
        Text="<b>Tolerogenic gut dendritic cells</b> secrete IL-10 and the <u>tryptophan-degrading</u> enzyme "
             "{{c1::indoleamine 2,3-dioxygenase}} (IDO), which favor regulatory T cells",
        Extra="T cells need tryptophan to proliferate, so IDO starves the ones nearby.<br>"
              "IL-10 lowers costimulation on the dendritic cell, so antigen it presents induces tolerance instead of activation."),
    1794313586307: dict(  # comando comentário
        Text="<b>Gut epithelial cells</b> keep their microbe sensors away from the lumen:<br><br>"
             "Toll-like receptors: {{c1::basolateral}} membrane<br>NOD-like receptors: {{c1::cytosol}}",
        Extra="Pattern-recognition receptors are absent from the apical surface, so commensals that only touch it trigger nothing.<br>"
              "A microbe that enters the cell or slips between cells reaches a receptor and starts inflammation.<br><br>" + img("im67-prr.png")),
    1794323273817: dict(  # comando comentário
        Text="Feeding a protein makes the systemic response to a later injection of it weak and antigen-specific, "
             "a phenomenon called {{c1::oral tolerance}}",
        Extra="It works through anergy, deletion and regulatory T cells induced in the mesenteric node by retinoic-acid-producing dendritic cells.<br>"
              "It is being tested to treat diseases of excessive immune reaction."),
    1794313586606: dict(  # Davi: negrito ruim / bom conteúdo
        Text="<b>Secretory IgA</b> protects mucosae by {{c1::neutralization}}: it blocks microbial adhesion and toxins "
             "<u>without complement or inflammation</u>"),
    1794314505386: dict(
        Extra="Being dimeric, IgA has four binding sites and cross-links microbes.<br>"
              "Clumps leave with the feces in the gut and with mucociliary clearance in the airways."),
    1794313587358: dict(  # Davi: card não fica claro
        Text="In the TGF-β-rich gut, naive CD4 T cells become <b>regulatory</b>; when infection adds {{c1::IL-6}} "
             "from activated macrophages and dendritic cells, they become <b>Th17</b> cells",
        Extra="One cytokine flips tolerance into defense.<br>"
              "Th17 cells release IL-17, IL-21 and IL-22, which recruit neutrophils and boost epithelial antimicrobial peptides.<br><br>"
              + img("im67-th3-th17.png")),
    1794313587889: dict(  # Davi: não ficou nada claro + escrita
        Text="<b>Anterior chamber of the eye</b>, kept free of inflammation that would cloud it:<br><br>"
             "Cornea, so few cells arrive: no {{c1::blood vessels}}<br>"
             "Aqueous humor, inhibitory cytokine: {{c1::TGF-β}}<br>"
             "Epithelium, kills arriving lymphocytes: {{c2::Fas ligand}}<br>"
             "Epithelium, switches T cells off: {{c2::PD-L1}}",
        Extra="Like the gut, this immune-privileged site regulates immunity locally to protect an organ's function, here vision.<br>"
              "Corneal inflammation can cost sight, sometimes beyond what a transplant fixes."),
    # associadas de outras aulas: acrescentar ao Extra (não apagar o que a fonte trouxe)
    1791147098269: dict(Extra="- Pollution and biomass smoke impair this clearance<br><br>" + img("im67-escada-mucociliar.png")),
    1791023297666: dict(Extra="Mucus lubricates and protects the epithelium from bacteria<br>"
                              "In the gut it is the main innate barrier: a bacterium must cross this gel to touch the epithelium.<br><br>"
                              '<img src="bt04-goblet.png">'),
    1794314502449: dict(Extra="Commensals also secrete antimicrobial peptides that inhibit pathogens.<br>"
                              "The gut holds about ten times more bacteria than the body has cells, so tolerating them is protection, not just harmlessness."),
    1794323900696: dict(Extra="Antibiotics kill the commensals that give colonization resistance, so C. difficile overgrows.<br><br>"
                              "- Transferred in hospitals by medical providers not washing hands<br><br>- <b>Hands must be washed</b> very well with <u>soap and water</u> (<b>alcohol will not work</b>)<br><br>"
                              '<img src="eb25de26083611de85778fb80f2b7f29.webp" width="900px">'),
    1791629596622: dict(Extra="However, IgA has lower <u>serum</u> concentration than IgG<br>"
                              "Of about 8 g of antibody made per day, 5 g is IgA, and about 3 g of it goes to the mucosae.<br><br>"
                              '<img src="2ed48de586dceb80416a8eeb128fc496.webp" width="1200px">'),
    1791780353019: dict(Extra="They are the effector cells against helminths, recruited by IL-5 from Th2 cells.<br>"
                              "They release major basic protein onto worms too large to phagocytose."),
    # saem desta aula, mas Davi deixou comando de comentário quando os via aqui
    1791780601643: dict(Extra="Also called colonization resistance or barrier effect<br>Antibiotics that kill commensals open the way to C. difficile."),
    1791780613803: dict(Extra="Constant microbial contact trains regulatory T cells and IL-10, which restrain Th2 and IgE responses."),
}

# ---------- associações novas (cópias NEBLI vivas de outras aulas) ----------
SH_NEW = {
    1791000304527: dict(cor="rosa", itens=["apostila: parede epitelial com tight junctions"]),
    1791629595321: dict(cor="azul", itens=["apostila: anticorpo típico opsoniza; IgA não", "fala p50"]),
    1791629595197: dict(cor="azul", itens=["P3 2025 2.2/2.4 neutralização", "fala p58"]),
    1791746129426: dict(cor="rosa", itens=["lateral: bactéria que cliva IgA mostra o peso da IgA na mucosa"]),
    1791625431383: dict(cor="azul", itens=["P3 2024 1.7: ajuda T na troca para IgA"]),
    1792166990038: dict(cor="azul", itens=["P3 2024 3.1 deficiência de IgA"]),
}

# ---------- saem desta aula (só as tags da 67; a nota fica na aula de origem) ----------
SH_OUT = {
    1791592724520: "duplica o card de fumaça e cílio (fica na Patologia 24)",
    1791983685881: "folículo terciário é da inflamação crônica (Patologia 62)",
    1791023302370: "duplica o organizador Peyer × nódulo do cólon (fica na BT04)",
    1791780601643: "duplica resistência à colonização (fica na Microbiologia 39)",
    1791000315902: "proteínas da tight junction não são da aula; entra a função da junção",
    1791780602055: "genérico, coberto pelos cards de tolerância (fica na Microbiologia 39)",
    1791983683185: "fibrose e angiogênese são do reparo (Patologia 62/65)",
    1791780613803: "duplica a hipótese da higiene (fica na Microbiologia 39)",
}

# ---------- retiradas (só desta aula; suspensas com tag, nada apagado) ----------
RETIRAR = {
    1794313584807: "rev-im67-duplicado",   # muco caliciforme, duplica a nota Histology 1791023297666
    1794323271743: "rev-im67-clinica",     # natalizumabe: fármaco numa aula de processo
    1794323275593: "rev-im67-duplicado",   # Crohn × barreira inata, duplica o card de NOD2
}

# ---------- ordem final (lâminas, fala, apostila, provas) ----------
ORDEM = [
    1794313583258, 1794313585305, 1791023357519, 1794313583505,                     # MALT, princípio, tonsila
    1790980914855, 1790980914730, 1791625425757, 1794313583756, 1794313584006,     # Peyer, IEL, cólon
    "barreiras-inatas", 1791147098269, 1794323269618, 1791023297666, 1790980913229, 1791000304527,
    1794314502449, 1794323900696,                                                   # microbiota
    1794313584255, "neutrofilo-invasao", 1791780608272,                              # saudável × infectado
    1790980915172, 1791780605649, 1794323273167, 1794313585057, 1794313584560, 1794323899219,  # indução e retorno
    "nao-agressiva", 1794313585558, 1794313585805, 1794313586058, 1794323903166,   # tolerância: DC
    1794313586307, 1792240191394, 1794323273817,                                    # PRR, NOD2, tolerância oral
    1791629596622, 1792241812821, 1791629597172, 1792241813071, 1791629595321,     # IgA
    1794313586606, 1791629595197, 1794314505386, 1791746129426,
    1791629594773, 1791625431383, 1790980915277, 1792241812572, 1791629591820,
    1791629596747, 1791629596922, 1791629597045, "rota-iga-secretora",
    "deficiencia-iga-igm", 1792166990038, 1791629597547, 1794323276667, 1791629598422,
    1791625433083, 1794313586858, 1794313587104, 1791625434757, 1791625435233, 1791625435657,  # Treg
    1794313587358, 1791625432907, 1791625432733, 1792242114021, 1791625422173, 1791625422039,  # Treg ↔ Th17
    1794313587635, 1791625432007, 1791780353019,                                    # efetores na infecção
    1794314507159, 1794325347486,                                                   # higiene, desenvolvimento
    1794313587889, 1791625430882,                                                   # olho
]

# comentários de Davi atendidos nesta revisão → acrescentar CORRIGIDO
CORRIGIDO = [1791780602055, 1791780605649, 1794313584255, 1794313585305, 1794313585558,
             1794313586606, 1794313587358, 1794313587889]
# comandos resolvidos → tirar a tag
COMANDOS_RESOLVIDOS = {
    1791780353019: ["comentario"], 1791780601643: ["comentario"], 1791780613803: ["comentario"],
    1791780605649: ["comentario", "escrita"], 1794313583756: ["comentario", "imagem"],
    1794313585805: ["comentario"], 1794313586307: ["comentario"], 1794323273817: ["comentario"],
    1794323899219: ["comentario"], 1791147098269: ["imagem"], 1794313584807: ["imagem"],
    1794313587889: ["escrita"], 1794323273167: ["escrita"],
}
MIDIA = ["im67-mcelula-junqueira.png", "im67-iel-vilosidade.png", "im67-linfatico-mesenterico.png", "im67-escada-mucociliar.png"]

# ---------- correções do revisor único (revisao.json, aceitas) ----------
_AJ = json.loads((RUN / "ajustes-revisor.json").read_text())
for _k, _d in _AJ["over"].items():
    _d = {f: v for f, v in _d.items() if v}
    if _k in NEW:
        NEW[_k].update(_d)
    else:
        EDIT.setdefault(int(_k), {}).update(_d)
_F = _AJ["faltas"]
_F[5]["Extra"] = "Type I interferon acts on almost any cell, while type III acts mainly on epithelia, where the virus enters.<br><br>"
for _key, _i, _cor, _it in [("celulas-inatas-via-aerea", 0, "azul", ["P3 2017 1.4"]),
                            ("epitelio-prr-quimiocinas", 1, "azul", ["P3 2024 1.7 passo 1"]),
                            ("lamina-propria-celulas", 2, "rosa", ["lâmina 9", "fala p26", "P3 2018 5.6"]),
                            ("iga-contra-virus", 3, "azul", ["P3 2025 2.2"]),
                            ("interferon-tipo-i", 4, "azul", ["P3 2025 2.2 e 2.5"]),
                            ("interferon-lambda", 5, "rosa", ["P3 2025 2.5"]),
                            ("iel-gama-delta", 6, "azul", ["apostila p64", "veterano 4"])]:
    NEW[_key] = dict(cor=_cor, itens=_it, Text=_F[_i]["Text"], Extra=_F[_i]["Extra"])
SH_OUT[1792241813071] = "sim/não que repete o card da IgA secretora sem inflamação (fica na aula 17)"
ORDEM.remove(1792241813071)
def _depois(ref, key): ORDEM.insert(ORDEM.index(ref) + 1, key)
_depois(1794313583756, "iel-gama-delta")
_depois(1794323269618, "celulas-inatas-via-aerea")
_depois(1794313584255, "lamina-propria-celulas")
_depois(1794323903166, "interferon-tipo-i")
_depois("interferon-tipo-i", "interferon-lambda")
_depois(1794314505386, "iga-contra-virus")
ORDEM.insert(ORDEM.index("rota-iga-secretora"), "epitelio-prr-quimiocinas")

if __name__ == "__main__":
    keys = [k for k in ORDEM]
    assert len(keys) == len(set(map(str, keys))), "ordem com repetido"
    assert all(k in NEW for k in keys if isinstance(k, str))
    assert not (set(SH_OUT) | set(RETIRAR)) & {k for k in keys if isinstance(k, int)}
    spec = dict(lesson=LESSON, deck=DECK, new=NEW, edit={str(k): v for k, v in EDIT.items()},
                sh_new={str(k): v for k, v in SH_NEW.items()}, sh_out={str(k): v for k, v in SH_OUT.items()},
                retirar={str(k): v for k, v in RETIRAR.items()}, ordem=[str(k) for k in ORDEM],
                corrigido=CORRIGIDO, comandos={str(k): v for k, v in COMANDOS_RESOLVIDOS.items()}, midia=MIDIA)
    (RUN / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
    print(len(ORDEM), "cards na ordem;", len(NEW), "novos;", len(EDIT), "reescritos;", len(SH_NEW), "associados novos;",
          len(SH_OUT), "desassociados;", len(RETIRAR), "retirados")
