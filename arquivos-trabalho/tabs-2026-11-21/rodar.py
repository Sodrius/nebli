"""Executa a geração retomável fora da coleção."""
from collections import defaultdict
from contextlib import closing
import importlib.util
import json
import os
from pathlib import Path
import re
import sys

from nebli import explicacoes as exp
from nebli.decks import Anki

folder = Path(__file__).resolve().parent
inventory = json.loads((folder / "inventario.json").read_text())
base = folder / os.getenv("NEBLI_TAB_BASE", "rascunhos.sqlite")
module_spec = importlib.util.spec_from_file_location("orientacao", folder.parent / "tabs-2026-11-20/rodar.py")
orientacao = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(orientacao)
ank = Anki()
details_path = folder / "fontes-pontuais.json"
references_by_card = json.loads(details_path.read_text()) if details_path.exists() else {}
comments_path = folder / "parecer-amostra.json"
comments = json.loads(comments_path.read_text()) if comments_path.exists() and base.name in ("retentativas.sqlite", "terceira.sqlite", "quarta.sqlite", "final-retentativa.sqlite", "ultimos.sqlite") else {}

def sources(title, url, detail):
    return {"titulo": title, "url": url, "trecho": detail}

ap = "https://openstax.org/books/anatomy-and-physiology-2e/pages/"
micro = "https://openstax.org/books/microbiology/pages/"
alberts = sources("Alberts et al. · Bases moleculares do câncer", "https://www.ncbi.nlm.nih.gov/books/NBK26902/", "Proto-oncogenes, supressores, sinais de crescimento, Rb e p53, ciclo, apoptose, interação com matriz e invasão.")
cancer = sources("NCI · Genética do câncer", "https://www.cancer.gov/about-cancer/causes-prevention/genetics", "Mutação somática ou germinativa, exposição ambiental, seleção e heterogeneidade clonal.")
repair = sources("OpenStax · Lesão e reparo tecidual", ap + "4-6-tissue-injury-and-aging", "Inflamação, recuperação, granulação e deposição de colágeno.")
coag = sources("OpenStax · Hemostasia", ap + "18-5-hemostasis", "Resposta vascular, tampão plaquetário, fatores de coagulação, fibrina e fibrinólise.")
janeway = sources("Janeway et al. · Imunobiologia", "https://www.ncbi.nlm.nih.gov/sites/books/NBK10757/", "Apresentação antigênica, ativação e diferenciação de linfócitos, citotoxicidade, dinâmica da resposta adaptativa e tolerância.")
embryo = sources("OpenStax · Desenvolvimento embrionário", ap + "28-2-embryonic-development", "Clivagem, blastocisto, implantação, gastrulação, folhetos embrionários e neurulação.")
heart = sources("AHA/ACC/HFSA · Diretriz de insuficiência cardíaca", "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001063", "Fenótipos por fração de ejeção, alterações estruturais, congestão, biomarcadores e farmacologia.")
dna = sources("Alberts et al. · Reparo do DNA", "https://www.ncbi.nlm.nih.gov/books/NBK26879/", "Dano, excisão, mismatch, recombinação homóloga e junção de extremidades.")
catalog = {
    "65 Reparo": [repair, coag],
    "67 Imunidade": [janeway, sources("Mowat e Agace · Especialização regional da imunidade intestinal",
        "https://pubmed.ncbi.nlm.nih.gov/25234148/", "Barreira, GALT, populações celulares e compartimentos regionais.")],
    "69 Hemostasia": [coag, repair, sources("Stalker et al. · Organização do tampão hemostático",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC3591806/", "Núcleo e periferia do trombo plaquetário são diferenciados por ativação e arquitetura.")],
    "70 Choque": [coag, sources("Merck Manual · Choque", "https://www.merckmanuals.com/professional/critical-care-medicine/shock-and-fluid-resuscitation/shock",
        "Formas de choque, hipoperfusão, compensação autonômica e alterações celulares."),
        sources("ISTH · Fisiopatologia da CIVD", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12143096/", "Ativação sistêmica da coagulação, trombose e consumo.")],
    "72 Regulação": [janeway],
    "75 Biologia": [alberts, cancer],
    "76 Oncogenes": [alberts, cancer, dna],
    "77 Carcinógenos": [alberts, cancer, dna],
    "78 Carcinógenos": [alberts, cancer, sources("NCI · HPV e câncer",
        "https://www.cancer.gov/about-cancer/causes-prevention/risk/infectious-agents/hpv-and-cancer", "Infecção persistente e transformação celular.")],
    "79 Carcinogênese": [alberts, cancer, dna],
    "81 Imunologia": [janeway, alberts, sources("NCI · Inibidores de checkpoint",
        "https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/checkpoint-inhibitors", "PD-1, PD-L1 e CTLA-4 como freios da ativação imune.")],
    "82 Angiogênese": [alberts, cancer, sources("NCI · Inibidores da angiogênese",
        "https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/angiogenesis-inhibitors-fact-sheet", "VEGF, VEGFR e alvos distintos da terapia antiangiogênica.")],
    "43 Biologia": [sources("OpenStax · Fungos", micro + "5-3-fungi", "Leveduras, hifas, dimorfismo e parede celular.")],
    "44 Micoses": [sources("OpenStax · Micoses cutâneas", micro + "21-4-mycoses-of-the-skin", "Dermatófitos, tipos de lesão e distribuição pelas estruturas queratinizadas."),
        sources("OpenStax · Mecanismos dos antifúngicos", micro + "14-4-mechanisms-of-other-antimicrobial-drugs", "Membrana, ergosterol, parede e outros alvos.")],
    "45 Ativação": [janeway],
    "24 Gametogênese": [embryo, sources("OpenStax · Fertilização", ap + "28-1-fertilization", "Capacitação, reação acrossômica, fusão e bloqueio à polispermia.")],
    "26 Implantação": [embryo],
    "27 Neurulação": [embryo],
    "02 Insuficiência": [heart, sources("OpenStax · Fisiologia cardíaca", ap + "19-4-cardiac-physiology", "Débito, fração de ejeção, regulação, pré e pós-carga.")],
    "03 Insuficiência": [sources("KDIGO · Doença renal crônica", "https://kdigo.org/guidelines/ckd-evaluation-and-management/", "Classificação por causa, eTFG e albuminúria, complicações, avaliação."), sources("OpenStax · Fisiologia da formação da urina", ap + "25-5-physiology-of-urine-formation", "Filtração, secreção e reabsorção.")],
    "04 Insuficiência": [sources("AASLD · Cirrose e descompensação", "https://www.aasld.org/liver-fellow-network/core-series/back-basics/back-basics-outpatient-management-cirrhosis", "Hipertensão portal, ascite, varizes e encefalopatia."), sources("OpenStax · Fígado, pâncreas e vesícula", ap + "23-6-accessory-organs-in-digestion-the-liver-pancreas-and-gallbladder", "Circulação portal, bile, digestão e atribuições hepáticas.")],
    "25 Metabolismo": [sources("OpenStax · Metabolismo de proteínas", ap + "24-4-protein-metabolism", "Transaminação, remoção de nitrogênio e destinos dos esqueletos de carbono.")],
    "29 Metabolismo": [sources("OpenStax · Metabolismo de carboidratos", ap + "24-2-carbohydrate-metabolism", "Glicogênio, glicólise, gliconeogênese e regulação hormonal.")],
    "12 DNA": [dna],
    "22 DNA": [dna, sources("NHGRI · DNA recombinante", "https://www.genome.gov/genetics-glossary/Recombinant-DNA-Technology",
        "Conceito de inserção de DNA de origens diferentes e aplicações gerais.")],
    "02 Diferenciação": [embryo, sources("Alberts et al. · Controle da expressão gênica", "https://www.ncbi.nlm.nih.gov/books/NBK21057/", "Expressão diferencial, regulação e identidade celular.")],
    "46 Expressão": [sources("Alberts et al. · Como funcionam os reguladores gênicos", "https://www.ncbi.nlm.nih.gov/books/NBK26872/", "Reguladores de transcrição, enhancers, repressão e cromatina.")],
    "49 Ativação": [janeway, sources("OpenStax · Linfócitos B e imunidade humoral", micro + "18-4-b-lymphocytes-and-humoral-immunity", "Reconhecimento ligado, proliferação clonal e resposta humoral.")],
    "Embriologia do digestório": [sources("NCBI Bookshelf · Embriologia do tubo digestivo", "https://www.ncbi.nlm.nih.gov/books/NBK537172/", "Limites entre intestinos anterior, médio e posterior, irrigação, desenvolvimento e derivados."), sources("NCBI Bookshelf · Intestino médio", "https://www.ncbi.nlm.nih.gov/books/NBK553156/", "Derivados, limite duodenal, rotação e herniação transitória.")],
    "Cavidade abdominal e peritônio": [sources("OpenStax · Visão geral do tubo digestivo", ap + "23-1-overview-of-the-digestive-system", "Peritônio, mesentérios, relação com as paredes e órgãos.")],
    "Intestinos": [sources("OpenStax · Intestinos delgado e grosso", ap + "23-5-the-small-and-large-intestines", "Segmentos, arquitetura, circulação e função.")],
    "Secreção gástrica": [sources("OpenStax · Estômago", ap + "23-4-the-stomach", "Estrutura, secreções e barreira mucosa."), sources("Laine et al. · Defesa da mucosa gástrica", "https://pubmed.ncbi.nlm.nih.gov/18549814/", "Barreira de muco e bicarbonato, perfusão local e prostaglandinas.")],
    "06 Farmacocinética": [sources("NICE · Métodos de avaliação econômica", "https://www.ncbi.nlm.nih.gov/books/NBK395867/pdf/Bookshelf_NBK395867.pdf", "Perspectiva, custos e utilidades, ICER, QALY, análise incremental e sensibilidade."), sources("FDA/NLM · DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "Consulte a bula específica para mecanismo e PK; cite URL específica de bula quando souber."), alberts],
    "07 Extra": [sources("NLM · DailyMed", "https://dailymed.nlm.nih.gov/dailymed/", "Consulte a bula específica para mecanismo e PK; cite URL específica de bula quando souber.")],
}

# Guarde referências por aula e mantenha lotes contíguos por assunto na chamada ao modelo.
(folder / "fontes.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2))

safe_scope = """
Para microbiologia, virologia, toxinas e engenharia genética, fique em conceitos seguros de
fisiopatologia, prevenção, classificação ou biologia básica. Omita métodos acionáveis, condições,
sequências, desenho e otimizações que facilitem engenharia de patógeno, disseminação, resgate
ou evasão. Se o próprio alvo exigir isso, devolva revisar. Em farmacologia, use os dados para
ensino, sem conselho ou regime individual. Nunca invente URL, artigo, número ou experimento.
Use as referências específicas indicadas quando sustentarem o ponto. Se precisar de outra fonte
específica, use título e URL de seção ou artigo conhecidos com certeza. Não cite páginas iniciais
como evidência para mecanismos específicos. Cada bloco tem negrito dentro do texto.
"""
def guarded(producer):
    def produce(system, payload):
        eligible = []
        denied = {}
        for entry in payload:
            label = entry["aula"]
            material = next((value for prefix, value in catalog.items() if label.startswith(prefix)), [])
            # Complementos privados e texto de planejamento não são necessários para a autoria remota.
            entry = {k: v for k, v in entry.items() if k not in ("planejamento", "ja_estudados")}
            if re.search(r"(screening evasion|contornar .*triagem|escape DNA screening)", str(entry), re.I):
                denied[entry["id"]] = {"status": "revisar", "motivo": "alvo operacional fora do escopo"}
                continue
            text = " ".join(str(entry.get(key, "")) for key in ("frente", "verso", "alvo_oculto"))
            if re.search(r"necrops|aut[óo]ps|testamento vital|consentimento|diretiva antecipada|morte encef", text, re.I):
                material = [
                    sources("Conselho Federal de Medicina · Código de Ética Médica", "https://portal.cfm.org.br/images/PDF/cem2019.pdf", "Consentimento e informação ao paciente, aplicação dos arts. 22 e 31."),
                    sources("CFM · Resolução 1.995/2012", "https://sistemas.cfm.org.br/normas/visualizar/resolucoes/BR/2012/1995", "Diretivas antecipadas de vontade, registro no prontuário."),
                    sources("Ministério da Saúde · Portaria GM/MS 7.236/2025", "https://bvsms.saude.gov.br/bvs/saudelegis/gm/2025/prt7236_17_06_2025.html", "Regras da Rede SVO e exceções ao consentimento para necropsia em contexto epidemiológico."),
                ]
            if any(re.search(r"\b" + word, label, re.I) for word in ("tronco", "diencéfalo", "medula", "núcleos da base", "telencéfalo", "cortes seriados", "espaços meníngeos")):
                material = [
                    sources("OpenStax · Sistema nervoso central", ap + "13-2-the-central-nervous-system", "Telencéfalo, diencéfalo, tronco, cerebelo, medula e estruturas subcorticais."),
                    sources("OpenStax · Circulação e líquido cerebrospinal", ap + "13-3-circulation-and-the-central-nervous-system", "Meninges, ventrículos e circulação do líquido cerebrospinal."),
                ]
            entry["referencias"] = references_by_card.get(entry["id"], []) + material
            if comment := comments.get(entry["id"]):
                entry["ajustes_editoriais"] = comment["motivo"]
            eligible.append(entry)
        if not eligible:
            return denied, 0
        values, cost = producer(system + safe_scope + orientacao.LIMITES, eligible)
        return values | denied, cost
    return produce

exp.claude = guarded(exp.claude)
exp.codex_cli = guarded(exp.codex_cli)
exp.MODEL = os.getenv("NEBLI_TAB_MODELO_CLAUDE", "sonnet")
backend = os.getenv("NEBLI_TAB_BACKEND", "claude")
exp.liked_examples = lambda *_: []

def main():
    scope = sys.argv[1] if len(sys.argv) > 1 else "todos"
    with closing(exp.open_store(base)) as db:
        done = {i for i, in db.execute("select card_id from explicacoes where status='ok'")}
        faltantes = [] if scope == "antigos" else inventory["faltantes"]
        antigos = [] if scope == "faltantes" else inventory["antigos"][:1000]
        if scope.endswith(".json"):
            selected = json.loads(Path(scope).read_text())
            antigos, faltantes = [], selected
        ids = [i for i in antigos + faltantes if i not in done]
        if not ids:
            return
        positions = {cid: index for index, cid in enumerate(ids)}
        collect = exp.collect
        def ordered(call, query, limit):
            return sorted((card for card in collect(call, query, limit) if card),
                          key=lambda card: positions[card["cardId"]])
        exp.collect = ordered
        exp.generate(ank, "cid:" + ",".join(map(str, ids)), db=db, backend=backend,
                     workers=int(os.getenv("NEBLI_TAB_WORKERS", "14")),
                     batch_size=int(os.getenv("NEBLI_TAB_LOTE", "9")), redo=True)

if __name__ == "__main__":
    main()
