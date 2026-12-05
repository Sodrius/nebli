"""Porta única de entrega de um deck-aula: falha se faltar evidência de qualquer passo do pipeline.

    python3 -m nebli.gates arquivos-trabalho/<corrida> [--sem-anki] [--sem-drive]

Verifica evidências estruturais; não substitui revisão semântica nem certifica funções planejadas.
A corrida precisa de `fontes.json` e `plan.json`. Sai com código 1 se algo falhar.
Em fontes.json, escopo="cards" dispensa E1; o padrão é escopo="e1+cards".

fontes.json:
  {"nome": "<Nome da aula>", "drive_pasta": "UCxx/<Componente>/<NN - Aula>",
   "slides": {"arquivo": "fontes/slides.pdf", "todas_vistas": true},
   "livros": [{"livro": "Aires cap. 62", "texto": "<arquivo com o capítulo extraído>", "lido": true}],
   "canais": [{"canal": "MK Fisiologia", "transcricao": "<arquivo>", "lido": "integral" | "trechos"}],
   "provas": {"estado": "consultada" | "não localizada", "busca": "<onde procurei>"},
   "exercicios": {...mesmo formato...}, "caoc": {...mesmo formato...}}
"""
from __future__ import annotations

import os
import argparse
import html
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ESTADOS = {"consultada", "não localizada", "inacessível", "não aplicável"}
MIN_CANAIS = 1  # F-20261021-CLAUDE-06: “tem que buscar algum do yt, não só Ninja Nerd, de preferência os que gosto”
MAX_AUTORAL = 0.15  # gatilho de auditoria da busca, não cota da aula
MAX_IDENT_HISTO = 0.25
MAX_CLOZE = 3  # F-20261003-CLAUDE-18: cloze de 1–2 palavras no geral, até 3 (era 4)
MAX_TEXTO = 250  # F-20261003-CLAUDE-14: "cards enormes... melhor recortar e fazer vários menores"
CLASSES_SLIDE = {"capa", "logistica", "conteudo", "revisao", "fora_do_recorte"}
GENERIC_EXTRAS = (
    "connect the fact to inhaled pollutants and the tissue response described in this lesson",
    "in this lesson, use this card for",
    "in this lesson, this term identifies",
)

# Registro de exceções históricas, mantido para interpretar corridas anteriores.
AUTHOR_EXCEPTIONS = {
    "2026-uc03-microbiologia-43-biologia-fungos": "F-20261004-CODEX-02",
}
# F-20261009-CLAUDE-03: "decks-anking like ... (só se realmente forem, se não só aumentamos a qtd de autorais para refletir melhor a
# aula)". Completude prevalece sobre o teto quando a busca registrada mostra que os acervos não cobrem a aula; vale só com o
# inventário atômico aprovado (todo autoral ligado a item do material de base) e lint sem reprovação dura.
COMPLETUDE_EXCEPTIONS = {
    "2026-uc03-microbiologia-43-biologia-fungos": "micologia geral ausente do AnKing/MCAT",
    "2026-uc03-microbiologia-26-morfologia-estrutura-bacteriana": "bacteriologia geral parcial no AnKing",
    "2026-uc08-fisiologia-09-motilidade-ii": "motilidade fina ausente dos acervos",
    "2026-uc03-patologia-23-edema-congestao": "cavidades, linfedema e histologia da aula sem AnKing",
    "2026-uc03-patologia-24-patologia-ambiental": "poluição atmosférica ausente do AnKing (só antracose)",
    "2026-uc03-patologia-radiologia-19-correlacao-2": "leitura das imagens da própria aula (US, TC, peças) sem equivalente nos acervos",
    "2026-uc03-microbiologia-44-micoses-cutaneas": "micologia de bancada (habitat, localização por gênero, cultivo e identificação das espécies) e micoses superficiais raras ausentes do AnKing",
    "2026-uc03-microbiologia-28-pratica-1": "aula prática: biossegurança, corantes/mordente e meios específicos (mínimo, Mueller-Hinton, manitol-sal, cetrimida) ausentes do AnKing; o resto é associado de Morfologia e Fisiologia",
    "2026-uc03-microbiologia-27-fisiologia-bacteriana": "nutrição, fatores físicos, imunidade nutricional, fermentação × respiração, fases da curva e meios brasileiros (SS, Rugai, cromogênicos) ausentes ou só listados no AnKing",
    "2026-uc03-bioquimica-25-integracao-metabolica-i": "papel de cada tecido, controle por Km/afinidade, PP1, glucagon × epinefrina, metabolismo cardíaco e hemácia ausentes como cards no AnKing",
    "2026-uc03-biologia-molecular-52-expressao-eucariotos-ii": "remodeladores dependentes de ATP, HAT/HDAC, código de histonas, HP1, DNMT de manutenção, ilhas CpG e epigenética ausentes ou dispersos no AnKing",
    "2026-uc03-microbiologia-50-micoses-sistemicas": "epidemiologia brasileira da PCM (P. lutzii, tatu, café, 15:1, estradiol), parede e dimorfismo, macroconídios tuberculados, identificação laboratorial de Candida e C. gattii ausentes do AnKing",
    "2026-uc03-biologia-molecular-54-rnas-nao-codificadores": "atenuação trp, riboswitches, biologia do CRISPR, via Dicer/RISC/Drosha, siRNA × miRNA, miR-31, lncRNA e Xist ausentes do AnKing",
    "2026-uc03-imunologia-49-ativacao-celulas-b": "B-1 × B-2, edição do receptor, CD19/CD22, mecanismo TI/conjugada, AID, CDR, FDC e cinética primária × secundária ausentes do AnKing",
    "2026-uc03-microbiologia-48-micoses-subcutaneas": "cromomicose, eumicetoma, doença de Jorge Lobo e epidemia brasileira por gatos ausentes do AnKing",
    "2026-uc03-biologia-molecular-46-expressao-eucariotos-i": "maquinaria eucariótica (Mediador, TBP), Gal4 (universalidade, modularidade) e sinalização a fatores de transcrição ausentes do AnKing",
    "2026-uc03-imunologia-45-ativacao-linfocitos-t": "sinapse, IL-2 autócrina, AICD, contração/memória, apresentação cruzada e Treg × Th17 ausentes do AnKing",
}


def sources(run, data):
    out = []
    def material(path):
        candidate = run / path
        return candidate.is_file() and candidate.stat().st_size > 0
    slides = data.get("slides", {})
    out.append(("slides: arquivo não vazio na corrida e todas as lâminas vistas", bool(slides.get("todas_vistas")) and material(slides.get("arquivo", "_"))))
    # F-20261016-CLAUDE-05: “não há slide para isso, é necessário criar a lógica da aula”. Sem PDF de lâminas, só vale aula
    # declarada sem lâminas por Davi (fala literal + id do feedback) com o roteiro da aula escrito na corrida no lugar do PDF.
    if not str(slides.get("arquivo", "")).lower().endswith(".pdf"):
        sl = data.get("sem_laminas") or {}
        out.append(("[duro] aula sem lâminas: declarada por Davi (fala + F-id) e roteiro da aula na corrida",
                    bool(str(sl.get("fala", "")).strip() and re.match(r"F-\d{8}-", str(sl.get("feedback", ""))) and material(slides.get("arquivo", "_")))))
    books = [b for b in data.get("livros", []) if b.get("lido") and material(b.get("texto", "_"))]
    out.append(("bibliografia da UC: capítulo da aula extraído e lido", bool(books)))
    channels = [c for c in data.get("canais", []) if c.get("lido") == "integral" and material(c.get("transcricao", "_"))]
    blocked = canais_bloqueados(data)
    out.append((f"canais que Davi acompanha: pelo menos {MIN_CANAIS} aulas com transcrição lida" + (_nota(blocked) if blocked else ""),
                len(channels) >= MIN_CANAIS or bool(blocked)))
    # F-20261021-CLAUDE-06: sai o gate só do Ninja Nerd; entra a leitura de vídeo de qualquer canal que Davi acompanha (dispensa revogada).
    uncal = [c.get("canal", "?")[:40] for c in channels if not str(c.get("calibracao", "")).strip()]
    out.append(("cada canal com 'calibracao': o que mudou ou confirmou no deck" + (f" (faltam: {uncal[:3]})" if uncal else ""), not uncal))
    for kind in ("provas", "exercicios", "caoc", "veteranos"):
        item = data.get(kind, {})
        ok = item.get("estado") in ESTADOS and (item.get("estado") == "consultada" or bool(str(item.get("busca", "")).strip()))
        out.append((f"{kind}: consultado, ou busca no Drive registrada", ok))
    out += source_evidence(run, data)
    out.append(class_folder(run, data))
    out += uc_materials(run, data)
    return out


NAO_LIVRO = re.compile(r"transcri|slides?\b|grupo|plataforma|relat[oó]rio|apresenta", re.I)


def _arquivos(pasta):
    import os
    pasta = Path(os.path.expanduser(str(pasta)))
    if not pasta.is_dir():
        return []
    return sorted(p for p in pasta.rglob("*") if p.is_file() and not p.name.startswith(".") and p.suffix.lower() not in {".mp4", ".mov", ".m4a"})


def uc_materials(run, data):
    """F-20261015-CLAUDE-05 (gate duro): “verificar slide + bibliografia + apostila de veterano + o que mais houver na pasta ou em
    outras pastas, tipo outros”. Em 14–15/10 várias corridas declararam a transcrição como 'veteranos' e 'bibliografia' e saíram
    rasas. Cada arquivo de: apostilas de veteranos da UC (`UCxx/Outros/Apostilas de veteranos`), pasta pessoal da aula,
    `Material para Estudos` do componente no drive da turma e `pastas_extra` está em `materiais_uc` como lido (texto extraído na
    corrida + seção) ou descartado com motivo; a bibliografia tem de ser um livro, não transcrição/slides/relatório."""
    from nebli import entrega
    out = []
    import unicodedata
    nfc = lambda x: unicodedata.normalize("NFC", str(x))
    mats = {nfc(k): v for k, v in (data.get("materiais_uc", {}) or {}).items()}
    lidos = {nfc(os.path.basename(str(x))) for x in data.get("turma_arquivos_lidos", [])}
    lidos |= {nfc(os.path.basename(str(r.get("arquivo", "")))) for recs in data.get("evidencias", {}).values() if isinstance(recs, list)
              for r in recs if isinstance(r, dict)}

    def conta(nome):
        nome = nfc(nome)
        m = mats.get(nome)
        if isinstance(m, dict) and str(m.get("descartado", "")).strip():
            return True
        if isinstance(m, dict) and m.get("texto") and str(m.get("secao", "")).strip():
            f = run / str(m["texto"])
            return f.is_file() and f.stat().st_size > 0
        return nome in lidos

    livros = [b for b in data.get("livros", []) if not NAO_LIVRO.search(f"{b.get('livro', '')} {b.get('texto', '')}")]
    out.append(("bibliografia é livro da UC (não transcrição, slides nem relatório de grupo)", bool(livros)))
    parts = Path(str(data.get("drive_pasta", ""))).parts
    uc = parts[0] if parts and re.fullmatch(r"UC\d\d", parts[0]) else None
    grupos = []
    if uc:
        ap = [p for p in _arquivos(entrega.ROOT / uc / "Outros") if "veteran" in str(p).lower()]
        grupos.append(("apostilas de veteranos da UC", ap, True))
        pessoal = [p for p in _arquivos(entrega.ROOT / Path(*parts)) if p.suffix.lower() != ".apkg"
                   and not p.name.startswith(str(data.get("nome", "\0")) + " - ")]
        grupos.append(("pasta pessoal da aula", pessoal, False))
    turma = data.get("pasta_turma")
    if isinstance(turma, str) and os.path.isdir(os.path.expanduser(turma)):
        comp = Path(os.path.expanduser(turma)).parent
        grupos.append(("Material para Estudos do componente", [p for p in _arquivos(comp) if "material para estudo" in str(p).lower()], False))
    for extra in data.get("pastas_extra", []):
        grupos.append((f"pasta extra {Path(extra).name}", _arquivos(extra), False))
    if not uc and not data.get("pastas_extra"):
        out.append(("materiais da UC: drive_pasta sem UC reconhecida e sem 'pastas_extra'", False))
    for rotulo, arquivos, precisa_lido in grupos:
        faltam = [p.name for p in arquivos if not conta(p.name)]
        ok = not faltam
        if precisa_lido and arquivos:
            ok = ok and any(isinstance(mats.get(nfc(p.name)), dict) and mats[nfc(p.name)].get("texto") for p in arquivos)
        out.append((f"{rotulo}: cada arquivo lido (com seção) ou descartado com motivo" + (f"; faltam {faltam[:4]}" if faltam else "")
                    + ("; nenhuma lida" if precisa_lido and arquivos and not faltam and not ok else ""), ok))
    return out



def _nota(blocked):
    return f" ({blocked})" if blocked.startswith("vídeos dispensados") else f" (PENDENTE: {blocked})"


def canais_bloqueados(data):
    """10/10/2026: o YouTube bloqueou transcrições por IP (youtube_transcript_api IpBlocked; yt-dlp 'page needs to be reloaded').
    Não se finge leitura: fontes.json › canais_bloqueados registra data, erro real e ≥ MIN_CANAIS vídeos identificados pela busca
    (canal, url); a pendência aparece no rótulo do gate e no ESTADO-ATUAL, e os vídeos são lidos quando o bloqueio passar."""
    b = data.get("canais_bloqueados") or {}
    # F-20261021-CLAUDE-06: a dispensa de vídeos (F-20261010-CLAUDE-06) foi revogada; só vale o bloqueio real do YouTube.
    videos = [v for v in b.get("videos", []) if str(v.get("url", "")).startswith("https://") and v.get("canal")]
    if b.get("erro") and b.get("em") and len(videos) >= MIN_CANAIS:
        return f"YouTube bloqueado desde {b['em']}, {len(videos)} vídeos a ler"
    return ""


def class_folder(run, data):
    """F-20261009-CLAUDE-02/03: a Morfologia usou só o PDF I (havia II e III com respostas da lista), o Edema e a Ambiental
    ignoraram Edema II, Ambiental II (mudanças climáticas) e as palavras-cruzadas. Toda corrida declara a pasta da aula no
    drive da turma ('pasta_turma': caminho) e cada arquivo de lá está nas evidências (mesmo nome de arquivo) ou em
    'turma_descartados' com motivo; sem pasta, 'pasta_turma': {"nao_ha": "<busca feita>"}."""
    import os
    label = "pasta da aula no drive da turma: todo arquivo lido (evidência) ou descartado com motivo"
    pasta = data.get("pasta_turma")
    if isinstance(pasta, dict):
        return label + " (sem pasta: busca registrada)", bool(str(pasta.get("nao_ha", "")).strip())
    if not pasta or not os.path.isdir(os.path.expanduser(pasta)):
        return label + " (falta 'pasta_turma')", False
    usados = {os.path.basename(str(r.get("arquivo", ""))) for recs in data.get("evidencias", {}).values() if isinstance(recs, list)
              for r in recs if isinstance(r, dict)}
    usados |= {os.path.basename(str(a)) for a in data.get("turma_arquivos_lidos", [])}
    descartados = data.get("turma_descartados", {})
    faltam = [f for f in sorted(os.listdir(os.path.expanduser(pasta))) if not f.startswith(".")
              and f not in usados and not str(descartados.get(f, "")).strip()]
    return label + (f": faltam {faltam[:4]}" if faltam else ""), not faltam

def source_evidence(run, data):
    """Evidência verificável por família, sem aceitar um booleano como leitura.

    Não prova que uma pessoa/IA leu: verifica artefato, integridade, localizador,
    leitura integral declarada e contribuição rastreável ao plano. Ausência de
    fonte essencial bloqueia; ausência opcional exige busca e impacto explícitos.
    """
    evidence = data.get("evidencias", {})
    try:
        plan = json.loads((run / "planejamento.json").read_text())
    except (OSError, ValueError):
        plan = {}
    targets = {t.get("id") for t in plan.get("alvos", []) if isinstance(t, dict) and t.get("id")}
    checks = []
    for family in FONTES_PLANO:
        records = evidence.get(family, [])
        ok = isinstance(records, list) and bool(records)
        for r in records if isinstance(records, list) else []:
            if not isinstance(r, dict):
                ok = False
                continue
            state = r.get("estado")
            if state == "consultada":
                path = run / str(r.get("arquivo", "_"))
                valid_file = path.is_file() and path.stat().st_size > 0
                digest = hashlib.sha256(path.read_bytes()).hexdigest() if valid_file else None
                refs = r.get("alvos", [])
                ok = ok and bool(valid_file and r.get("sha256") == digest
                    and r.get("leitura") == "integral" and r.get("localizador")
                    and r.get("contribuicao") and r.get("lida_antes_da_selecao") is True
                    and isinstance(refs, list) and refs and all(t in targets for t in refs))
                if family == "youtube":
                    ok = ok and bool(r.get("canal") and str(r.get("url", "")).startswith("https://"))
            elif state in {"não localizada", "inacessível", "não aplicável"}:
                # Slides e bibliografia nunca podem ser dispensados por esta rota.
                ok = ok and family not in {"slides", "bibliografia"}
                ok = ok and r.get("essencial") is False and bool(r.get("busca") and r.get("impacto"))
            else:
                ok = False
        # Não aceitar evidência que dispense uma fonte declarada consultada no resumo.
        summary = data.get(family, {})
        if isinstance(summary, dict) and summary.get("estado") == "consultada":
            ok = ok and any(isinstance(r, dict) and r.get("estado") == "consultada" for r in records or [])
        if family in {"slides", "bibliografia"} or (family == "youtube" and not canais_bloqueados(data)):
            ok = ok and any(isinstance(r, dict) and r.get("estado") == "consultada" for r in records or [])
        checks.append((f"fonte obrigatória {family}: leitura integral rastreável e contribuição ao plano", bool(ok)))
    # Cada livro/vídeo declarado precisa estar na evidência, sem duplicar uma
    # transcrição três vezes para passar o mínimo de aulas.
    videos = evidence.get("youtube", [])
    urls = {r.get("url") for r in videos if isinstance(r, dict) and r.get("estado") == "consultada"}
    declared = {c.get("url") for c in data.get("canais", [])}
    blocked = canais_bloqueados(data)
    checks.append(("vídeos distintos e todos rastreados na evidência" + (_nota(blocked) if blocked else ""),
                   bool(len(urls) >= MIN_CANAIS and None not in declared and declared <= urls) or bool(blocked and not data.get("canais"))))
    for key, family, field in (("livros", "bibliografia", "texto"), ("canais", "youtube", "transcricao")):
        paths = {str((run / str(r.get("arquivo", "_"))).resolve()) for r in evidence.get(family, []) if isinstance(r, dict) and r.get("estado") == "consultada"}
        if key == "canais" and blocked and not data.get(key):
            checks.append(("canais: nenhum declarado como lido" + _nota(blocked), True))
            continue
        checks.append((f"{key}: todos os materiais declarados têm evidência", bool(data.get(key)) and all(str((run / str(r.get(field, "_"))).resolve()) in paths for r in data.get(key, []))))
    return checks


def require_sources(run):
    """Bloqueio antes de escrever seleção no Anki; não admite bypass de fontes."""
    run = Path(run)
    plan_path = run / "plan.json"
    if plan_path.exists() and int(json.loads(plan_path.read_text()).get("pipeline_versao") or 0) >= 20:
        from nebli import gates_v20  # corrida v20: fontes.json tem outro formato; vale o gate 2 do v20
        label, ok = gates_v20.g2_fontes(run)
        if not ok:
            raise SystemExit(f"Fontes incompletas; nada instalado:\n- {label}")
        return
    try:
        data = json.loads((run / "fontes.json").read_text())
        failed = [label for label, ok in sources(run, data) if ok is not True]
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        raise SystemExit(f"Fontes sem evidência válida: {exc}. Nada instalado.") from exc
    if failed:
        raise SystemExit("Fontes incompletas; nada instalado:\n- " + "\n- ".join(failed))


def coverage(run, plan):
    """Conferência final item a item (F-20261002-CLAUDE-09): todo rótulo/estrutura dos slides, do roteiro prático e dos
    exercícios aparece em cobertura.json com os cards que o cobrem. Item de roteiro ou exercício não pode ser excluído."""
    label = "cobertura.json: todo item de slide, roteiro e exercício com card (conferência final item a item)"
    path = run / "cobertura.json"
    if not path.exists():
        return label, False
    data = json.loads(path.read_text(encoding="utf-8"))
    keys = {e["key"] for e in plan["entries"]} | {f"sh-{n}" for n in plan.get("compartilhados", {})}
    items = data.get("itens", [])
    sources = {str(i.get("fonte", "")).split()[0].lower() for i in items if str(i.get("fonte", "")).strip()}
    # F-20261003-CLAUDE-13: "tem que cobrir bem de acordo com toda a bibliografia": as seções do capítulo do livro
    # também entram, com card ou com motivo de ficar fora (outra aula, fora do recorte)
    ok = bool(items) and data.get("conferido_depois_de_instalar") is True and "slide" in sources and "livro" in sources
    for i in items:
        cards = i.get("cards") or []
        if cards:
            ok = ok and all(c in keys for c in cards)
        else:
            fonte = str(i.get("fonte", "")).lower()  # F-20261013-CLAUDE-03: material de apoio (não prova) pode ficar sem card, com motivo
            ok = ok and bool(str(i.get("excluido", "")).strip()) and (fonte.startswith(("slide", "livro")) or "prova" not in fonte)
    return label.replace("exercício com card", "exercício com card; seções do livro com card ou motivo"), ok




def matriz_fontes(run, plan):
    """F-20261110-CLAUDE-01 (Davi: “faltou cruzar todas as fontes (provas, slides, aula, material, livro, resumos...) para
    garantir profundidade e cobertura total […] isso é o erro que mais já corrigi, queria que ele parasse de acontecer”).
    Pipeline v17+: `matriz-fontes.json` = {"linhas": [{"fonte": lamina|transcricao|apostila|resumo|prova|livro|video,
    "ref": "N" (lâmina/página) ou id, "item": o que a fonte ensina (≥ 15 caracteres), "cards": [chaves do plano] ou
    "motivo": por que fica fora (≥ 30)}]}. Reprova: lâmina de conteúdo do inventário sem linha; página da transcrição com
    fala (≥ 40 palavras) sem linha; questão de prova sem linha; apostila/resumo lido e livro de referência sem nenhuma
    linha; card inexistente; mais de 10% das linhas de lâmina/fala/prova fora. Nunca passa no vazio."""
    if int(plan.get("pipeline_versao") or 1) < 17:
        return []
    run = Path(run)
    label = "[duro] matriz de fontes cruzadas: cada lâmina, página da fala, questão de prova, apostila/resumo e livro com card ou motivo (F-20261110-CLAUDE-01)"
    try:
        linhas = json.loads((run / "matriz-fontes.json").read_text(encoding="utf-8")).get("linhas") or []
    except (OSError, ValueError, AttributeError):
        return [(label + ": matriz-fontes.json ausente ou inválida", False)]
    if not linhas:
        return [(label + ": matriz vazia", False)]
    chaves = {e["key"] for e in plan.get("entries", [])} | {f"sh-{n}" for n in (plan.get("compartilhados") or {})}
    prob = []
    tem = lambda f, r: any(str(l.get("fonte")) == f and str(l.get("ref")) == str(r) for l in linhas)
    try:
        import importlib.util
        sp = importlib.util.spec_from_file_location("inv_matriz", run / "inventario.py")
        mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
        conteudo = [s[0] for s in getattr(mod, "SLIDES", []) if s[1] == "conteudo"]
    except (OSError, ImportError, AttributeError, SyntaxError):
        conteudo = []
    if not conteudo:
        prob.append("inventário sem lâminas de conteúdo")
    prob += [f"lâmina {n} sem linha" for n in conteudo if not tem("lamina", n)]
    tr = run / "fontes" / "transcricao.txt"
    if tr.exists():
        for m in re.finditer(r"===== página (\d+) =====\n(.*?)(?=\n===== página |\Z)", tr.read_text(encoding="utf-8"), re.S):
            if len(m.group(2).split()) >= 40 and not tem("transcricao", m.group(1)):
                prob.append(f"fala p.{m.group(1)} sem linha")
    provas = "\n".join(a.read_text(encoding="utf-8", errors="ignore") for a in sorted((run / "fontes").glob("provas*")))
    for m in re.finditer(r"^── \[([^\]]+)\] (\S+)", provas, re.M):
        if not tem("prova", f"{m.group(1).strip()} {m.group(2)}"):
            prob.append(f"prova {m.group(1).strip()} {m.group(2)} sem linha")
    try:
        decl = json.loads((run / "fontes-decl.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        decl = {}
    if any(isinstance(v, dict) and v.get("texto") for v in (decl.get("materiais_uc") or {}).values()) and \
            not any(l.get("fonte") in ("apostila", "resumo") for l in linhas):
        prob.append("apostila/resumo lido sem nenhuma linha")
    if decl.get("referencia") and not any(l.get("fonte") == "livro" for l in linhas):
        prob.append("livro de referência sem nenhuma linha")
    base, fora = 0, 0
    for i, l in enumerate(linhas):
        cs = l.get("cards") or []
        if len(str(l.get("item", "")).strip()) < 15:
            prob.append(f"linha {i}: item vago")
        if cs:
            ruins = [c for c in cs if c not in chaves]
            if ruins:
                prob.append(f"linha {i}: cards fora do plano {ruins[:2]}")
        elif len(str(l.get("motivo", "")).strip()) < 30:
            prob.append(f"linha {i}: sem card nem motivo")
        if l.get("fonte") in ("lamina", "transcricao", "prova", "exercicio"):
            base += 1
            fora += 0 if cs else 1
    if base and fora / base > 0.10:
        prob.append(f"{fora}/{base} linhas de lâmina/fala/prova/exercício fora (> 10%)")
    if int(plan.get("pipeline_versao") or 1) >= 19:
        prob += lista_congelada_cumprida(run, linhas)
    return [(label + (f": {prob[:4]}" if prob else ""), not prob)]


def _norm_item(l):
    return (str(l.get("fonte")), str(l.get("ref")), re.sub(r"\s+", " ", str(l.get("item", ""))).strip().lower())


def lista_congelada_cumprida(run, linhas):
    """F-20261112-CLAUDE-03 (“UMA LISTA COM TUDO QUE TEM QUE SABER, CONFORME AS FONTES […] UM PLANEJAMENTO PRÉ-BUSCA DE CARDS”).
    A lista do que o deck tem que cobrir é congelada na E3 (`etapas/E3-lista.json`, antes da busca). Na E5/E7: (1) nenhum item da
    lista some ou muda; (2) item de prova ou de exercício termina com card (só sai com motivo que começa por 'outra aula:');
    (3) todo item da lista tem card ou motivo próprio. Item novo pode entrar depois; item congelado não sai."""
    run = Path(run)
    try:
        cong = json.loads((run / "etapas" / "E3-lista.json").read_text(encoding="utf-8")).get("linhas") or []
    except (OSError, ValueError, AttributeError):
        return ["lista do que cobrir não congelada na E3 (etapas/E3-lista.json; registre a E3 com a matriz-fontes.json pronta)"]
    atuais = {_norm_item(l): l for l in linhas}
    prob = []
    for c in cong:
        k = _norm_item(c)
        l = atuais.get(k)
        if l is None:
            prob.append(f"item congelado sumiu ou mudou: {c.get('fonte')} {c.get('ref')}")
            continue
        if c.get("fonte") in ("prova", "exercicio") and not (l.get("cards") or []) and \
                not str(l.get("motivo", "")).strip().lower().startswith("outra aula:"):
            prob.append(f"{c.get('fonte')} {c.get('ref')} sem card (prova e exercício só saem por 'outra aula:')")
    return prob


def sugestao_apos_tres_rodadas(run, resultados):
    """F-20261105-CLAUDE-01 (Davi): depois da terceira rodada o parecer do revisor/verificador/formatação vira sugestão.
    A corrida declara `pareceres-como-sugestao.json` com rodadas >= 3 e o que ficou pendente; a reprovação continua visível, mas não bloqueia."""
    p = Path(run) / "pareceres-como-sugestao.json"
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return resultados
    if int(d.get("rodadas") or 0) < 3 or len(str(d.get("pendencias", "")).strip()) < 30:
        return resultados
    return [(r[0] + (" [sugestão após 3 rodadas: não bloqueia]" if not r[1] else ""), True) + tuple(r[2:]) for r in resultados]


def orphans(run, plan):
    """F-20261009-CLAUDE-02: "tem coisa que não foi dada". Todo card precisa apontar para um item do material de base
    (lâmina, material docente, apostila/monitoria, prova ou livro) em cobertura.json; card sem item é fuga da aula.
    Cards de conexão declaram 'conexao' no spec (ligam dois itens já cobertos)."""
    label = "revisão contra o material de base: todo card ligado a um item ensinado (sem card fora da aula)"
    path = run / "cobertura.json"
    if not path.exists():
        return label, False
    used = {c for i in json.loads(path.read_text(encoding="utf-8")).get("itens", []) for c in (i.get("cards") or [])}
    keys = [e["key"] for e in plan["entries"] if not e.get("conexao")] + [f"sh-{n}" for n in plan.get("compartilhados", {})]
    loose = [k for k in keys if k not in used]
    return label + (f": {len(loose)} sem item ({loose[:5]})" if loose else ""), not loose


def _inventory_items(data):
    """Normaliza os três locais do inventário que podem conter itens atômicos."""
    out = []
    for slide in data.get("slides", []):
        for item in slide.get("itens", []):
            out.append((item, "slide", slide))
    for section in ("exercicios", "capitulo"):
        for entry in data.get(section, []):
            if isinstance(entry, dict) and isinstance(entry.get("itens"), list):
                out.extend((item, section, entry) for item in entry["itens"])
            elif isinstance(entry, dict):
                out.append((entry, section, {}))
    return out


def inventory(run, plan):
    """F-20261004-CODEX-05: cobertura só vale depois do inventário de cada lâmina."""
    label = "inventário atômico: todas as páginas classificadas e cada item de conteúdo ligado ao card instalado"
    path = run / "inventario-aula.json"
    review_path = run / "revisao-inventario.json"
    coverage_path = run / "cobertura.json"
    if not (path.exists() and review_path.exists() and coverage_path.exists()):
        return label, False
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        review = json.loads(review_path.read_text(encoding="utf-8"))
        covered = json.loads(coverage_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return label, False
    slides = data.get("slides", [])
    if not data.get("lido_antes_da_selecao") or not slides:
        return label, False
    numbers = [s.get("numero") for s in slides if isinstance(s, dict)]
    if (len(numbers) != len(slides) or len(set(numbers)) != len(numbers)
            or not all(isinstance(n, int) for n in numbers)
            or numbers != list(range(numbers[0], numbers[0] + len(numbers)))):
        return label, False
    source_file = run / "fontes.json"
    if source_file.exists():
        try:
            source = json.loads(source_file.read_text(encoding="utf-8"))
            pdf = run / source.get("slides", {}).get("arquivo", "_")
            if pdf.is_file() and pdf.suffix.lower() == ".pdf":
                try:
                    import fitz
                    with fitz.open(pdf) as doc:
                        page_count = len(doc)
                except ImportError:
                    # PyMuPDF is optional on macOS; Spotlight exposes the same
                    # page count without modifying the system Python.
                    result = subprocess.run(
                        ["mdls", "-raw", "-name", "kMDItemNumberOfPages", str(pdf)],
                        capture_output=True, text=True, check=False,
                    )
                    page_count = int(result.stdout.strip())
                if page_count != len(slides):
                    return label, False
        except (json.JSONDecodeError, OSError, ImportError, ValueError):
            return label, False
    if any(s.get("classe") not in CLASSES_SLIDE or
           (s.get("classe") == "conteudo" and not s.get("itens")) or
           (s.get("classe") != "conteudo" and not str(s.get("justificativa", "")).strip())
           for s in slides):
        return label, False
    atomic = _inventory_items(data)
    ids = [i.get("id") for i, _, _ in atomic if isinstance(i, dict)]
    if not ids or len(ids) != len(atomic) or len(set(ids)) != len(ids):
        return label, False
    planning_file = run / "planejamento.json"
    if planning_file.exists():
        try:
            targets = json.loads(planning_file.read_text(encoding="utf-8")).get("alvos", [])
            if {t.get("id") for t in targets} != set(ids):
                return label, False
        except (json.JSONDecodeError, OSError):
            return label, False
    entries = {e["key"]: e for e in plan.get("entries", [])}
    entries.update({f"sh-{n}": value for n, value in plan.get("compartilhados", {}).items()})
    cov = {i.get("id"): i for i in covered.get("itens", []) if i.get("id")}
    reviewed = review.get("itens", {})
    for item, source, _ in atomic:
        rec = cov.get(item["id"], {})
        cards = rec.get("cards") or []
        excluded = str(rec.get("excluido", "")).strip()
        if cards:
            if not all(card in entries for card in cards):
                return label, False
        elif not (excluded and item.get("exclusao_permitida") is True
                  and (source == "slide" or (source in ("livro", "capitulo") and "aula" in excluded.lower())
                       or item.get("apoio") is True)):  # F-20261012-CLAUDE-01; apoio (não prova) por F-20261013-CLAUDE-03
            return label, False
        verdict = reviewed.get(item["id"], {})
        if verdict.get("veredito") not in ("ok", "corrigido") or not str(verdict.get("card_visto", "")).strip():
            return label, False
        if item.get("visual") == "necessaria" and cards:
            if not any(has_img(entries[c]) for c in cards if c in entries) and not str(rec.get("sem_imagem", "")).strip():
                return label, False
    return label, review.get("feita_depois_de_instalar") is True


def specific_extras(plan):
    """Recusa o texto-modelo que tornou Extras intercambiáveis entre aulas."""
    label = "Extra específico da aula em cada card externo (sem texto-modelo reutilizado)"
    bad = []
    for entry in plan.get("entries", []):
        if entry.get("origin") == "Autoral":
            continue
        fields = entry.get("fields", {})
        raw = fields.get("Extra", "") or fields.get("Back Extra", "")
        clean = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw))).strip().lower()
        if any(phrase in clean for phrase in GENERIC_EXTRAS):
            bad.append(entry.get("key", "?"))
    return label + (f": {bad[:4]}" if bad else ""), not bad


FONTES_PLANO = ("slides", "bibliografia", "caoc", "youtube", "veteranos", "provas", "exercicios")
REVISAO = ("cobertura_item_a_item", "ordem_estrita_dos_slides", "imagens_vistas", "autorais_conferidos_no_livro", "autoral_sem_duplicar_alvo",
           "dope_so_sem_alternativa", "sem_credito_visivel", "ingles_nos_cards", "hy_verde", "tab_lido_por_amostra", "erros_anteriores_do_memory")


def answers(entry):
    """Respostas que a entrada cobra: clozes do texto, nome em negrito do verso das oclusões, rótulos de prancha."""
    import html, re
    fields = entry.get("fields", {})
    clean = lambda v: re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", v))).strip().lower())
    out = [clean(m.split("::")[0]) for m in re.findall(r"\{\{c\d+::(.*?)\}\}", fields.get("Text", ""), flags=re.S)]
    bold = re.match(r"\s*<b>(.*?)</b>", fields.get("Remarks", ""), flags=re.S)
    if bold: out.append(clean(bold.group(1)))
    out += [clean(v) for k, v in fields.items() if re.fullmatch(r"\d+a", k) and v.strip()]
    return [a for a in out if len(a) > 3]


def planning(run):
    label = "planejamento.json: alvos por slide a partir de todas as fontes de direcionamento, antes de montar o deck"
    path = run / "planejamento.json"
    if not path.exists():
        return label, False
    data = json.loads(path.read_text(encoding="utf-8"))
    sources = data.get("fontes", {})
    ok = all(sources.get(k, {}).get("estado") in ESTADOS and str(sources[k].get("contribuicao", "")).strip() for k in FONTES_PLANO)
    targets = data.get("alvos", [])
    ok = ok and len(targets) >= 5 and all(str(t.get("slide", "")).strip() and t.get("alvo") and t.get("fontes") and t.get("origem_prevista") for t in targets)
    return label, bool(ok)


def final_review(run):
    label = "revisao-final.json: cada checagem da revisão final feita no deck instalado, com evidência"
    path = run / "revisao-final.json"
    if not path.exists():
        return label, False
    data = json.loads(path.read_text(encoding="utf-8"))
    # Sem Tab (Codex depois): o Tab fica 'pendente' e nunca é declarado lido (EXECUCAO passo 6.3)
    sem_tab = _sem_tab()
    feito = lambda k: (data.get(k, {}).get("ok") is True and str(data[k].get("evidencia", "")).strip()) or (
        sem_tab and k == "tab_lido_por_amostra" and str(data.get(k, {}).get("pendente", "")).strip())
    ok = all(feito(k) for k in REVISAO)
    return label, bool(ok and data.get("feita_depois_de_instalar") is True)


def frontier_cases(run):
    """F-20261014-CLAUDE-02: “Registre casos de fronteira para calibrarmos a profundidade.”
    Só vale para corridas com percurso-aula.md (PLANO-CARDS-TABS); a seção pode dizer “nenhum”."""
    path = run / "percurso-aula.md"
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    ok = any(line.lstrip("#").strip().lower().startswith("casos de fronteira")
             for line in text.splitlines() if line.startswith("#"))
    return ("percurso-aula.md: seção “Casos de fronteira” (profundidade em dúvida, decisão e motivo)", ok)


def card_review(run, plan):
    """F-20261003-CLAUDE-15: "sinto que ainda falta a revisão final do deck". Cada card do deck vivo (notas da aula e
    compartilhados) é lido depois de instalar e recebe veredito em revisao-final.json["cards"][chave]:
    {"veredito": "ok" | "corrigido", "nota": "<o que foi visto ou mudado>"}; "corrigido" exige a nota."""
    label = "revisão final card a card no deck instalado (revisao-final.json 'cards')"
    path = run / "revisao-final.json"
    if not path.exists():
        return label, False
    cards = json.loads(path.read_text(encoding="utf-8")).get("cards", {})
    keys = [e["key"] for e in plan["entries"]] + [f"sh-{n}" for n in plan.get("compartilhados", {})]
    missing = [k for k in keys if k not in cards]
    bad = [k for k, v in cards.items() if v.get("veredito") not in ("ok", "corrigido") or (v.get("veredito") == "corrigido" and not str(v.get("nota", "")).strip())]
    if missing or bad:
        label += f": faltam {len(missing)}" + (f", sem nota {bad[:3]}" if bad else "")
    return label, not missing and not bad


CLOZE_RE = re.compile(r"\{\{c\d+::((?:(?!\}\}).)*?)\}\}", re.S)
PARTIAL = re.compile(r"[A-Za-z]\{\{c\d+::|\}\}[A-Za-z]")
BAD_HINT = re.compile(r"^(s|x|related.*|all .*|\d+)$", re.I)


IMG = re.compile(r'<img[^>]+src="([^"]+)"', re.I)
SLIDE_IMG = re.compile(r"^nebli-uc\d+-[a-z]+\d*-(s|p)\d+", re.I)


def has_img(e):
    f = e.get("fields") or {}
    return any(IMG.search(f.get(k, "") or "") for k in f)


def only_slide_img(e):
    f = e.get("fields") or {}
    srcs = [m for k in f for m in IMG.findall(f.get(k, "") or "")]
    return bool(srcs) and all(SLIDE_IMG.match(x) for x in srcs)


def visible(e):
    t = (e.get("fields") or {}).get("Text", "") or ""
    t = CLOZE_RE.sub(lambda m: m.group(1).split("::")[0], t)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


def bad_cloze(e):
    t = (e.get("fields") or {}).get("Text", "") or ""
    if e.get("origin") == "AnKing" or (e.get("kind") == "text" and e.get("manter")):  # AnKing e acervos externos originais (16/10) ficam como são
        return False
    if PARTIAL.search(t):
        return True
    if any(re.search(r"\b(or|ou)\b", re.sub(r"<[^>]+>", " ", m.split("::")[0]), re.I) for m in CLOZE_RE.findall(t)):
        return True  # comentários de Davi (F-15): cloze de um termo, nunca "x ou y"
    return any("::" in m and BAD_HINT.match(m.split("::", 1)[1].strip()) for m in CLOZE_RE.findall(t))


def past_errors(plan):
    """Erros apontados por Davi em F-20261002-CLAUDE-10 viram reprovação."""
    entries = plan["entries"]
    v9 = int(plan.get("pipeline_versao") or 1) >= 9
    dope = [e["key"] for e in entries if e.get("origin") == "Dope" and not str(e.get("sem_alternativa", "")).strip()]
    others = {}
    for e in entries:
        if e.get("origin") != "Autoral":
            for a in answers(e): others.setdefault(a, e["key"])
    dup = [e["key"] for e in entries if e.get("origin") == "Autoral" and not str(e.get("duplicacao_ok", "")).strip()
           and any(a == o or (min(len(a), len(o)) >= 8 and (a in o or o in a)) for a in answers(e) for o in others)]
    legend = [e["key"] for e in entries if e.get("kind") == "slideio" and e.get("aponta") != "estrutura"]
    blocks = {}
    # Compartilhados são conteúdo real da aula; ignorá-los reprovava blocos
    # com IO novo e relações já recuperáveis nas notas preservadas.
    for e in entries + list((plan.get("compartilhados") or {}).values()):
        b = blocks.setdefault(e.get("bloco"), {"slides": set(), "texto": 0})
        b["slides"].add(str(e.get("evid", "")).split(";")[0])
        fields = e.get("fields", {})
        text = re.sub(r"<[^>]+>", "", fields.get("Text") or fields.get("Front") or "").strip()
        b["texto"] += bool(text) and e.get("kind") != "anatoking" and not re.match(r"(?:ID do|Qual estrutura a seta)", text, re.I)
    thin = [k for k, b in blocks.items() if b["texto"] < len(b["slides"])]
    # F-20261003-CLAUDE-13: oclusão do slide é autoral (busca antes) e mascara o rótulo inteiro (verso mostra o nome todo)
    ios = [e for e in entries if e.get("kind") == "slideio"]
    cut = [e["key"] for e in ios if not str(e.get("rotulo", "")).strip() or e.get("parcial")]
    unsearched = [e["key"] for e in ios if not str(e.get("busca", "")).strip()]
    extra = [("oclusão do slide com rótulo inteiro, refeita pelo slide_io r2 (nenhum nome cortado)" + (f": {cut[:4]} (+{len(cut) - 4})" if len(cut) > 4 else f": {cut}" if cut else ""), not cut),
             ("oclusão do slide só depois de procurar o alvo no AnKing e nos externos (campo 'busca')" + (f": faltam {len(unsearched)}" if unsearched else ""), not unsearched),
             ("oclusão do slide aponta uma estrutura na figura (não legenda/lista ao lado)" + (f": {legend[:4]}" if legend else ""), not legend),
             ("cada bloco tem cards de texto (função, relação, definição), não só identificação" + (f": {thin}" if thin else ""), not thin)]
    # F-20261003-CLAUDE-14: card enorme não tem repetição espaçada; Histology entra recortado; cloze limpo
    big = [e["key"] for e in entries if e.get("origin") != "AnKing" and e.get("kind") in ("text", "autoral") and len(visible(e)) > MAX_TEXTO]
    hxlong = [e["key"] for e in entries if e.get("origin") == "Histology" and e.get("manter")]
    badcz = [e["key"] for e in entries if bad_cloze(e)]
    # F-20261020-CODEX-03: "negrito" em todos os autorais, conferido card a card.
    sem_negrito = []
    for e in entries:
        if e.get("origin") != "Autoral" and e.get("kind") != "autoral":
            continue
        txt = (e.get("fields") or {}).get("Text", "") or ""
        clozes = CLOZE_RE.findall(txt)
        if not v9 and any(not re.search(r"<(?:b|strong)>", c, re.I) for c in clozes):
            sem_negrito.append(e["key"])
    extra += [(f"card curto: texto visível ≤ {MAX_TEXTO} caracteres fora do AnKing" + (f" (longos: {big[:4]})" if big else ""), not big or v9),
              ("nota do Histology entra recortada em cards de uma frase (nebli.hx_cortes)" + (f": {hxlong[:4]}" if hxlong else ""), not hxlong),
              ("cloze de palavra inteira, sem 'x ou y' nem dica '::s/::x/::related/::all/::número' fora do AnKing" + (f": {badcz[:4]}" if badcz else ""), not badcz)]
    if not v9:
        extra += [("[duro] toda resposta de cloze autoral está em negrito, conferida card a card"
                   + (f": {sem_negrito[:6]}" if sem_negrito else ""), not sem_negrito)]
    # F-20261003-CLAUDE-15: "tá faltando comentário": todo card tem no verso uma explicação curta, não só figura
    def back_text(e):
        f = e.get("fields") or {}
        return re.sub(r"\s+|&nbsp;|/", "", html.unescape(re.sub(r"<[^>]+>", "", f.get("Extra", "") or f.get("Back Extra", "") or "")))
    bare = [e["key"] for e in entries if e.get("kind") in ("text", "autoral") and not back_text(e)]
    longcz = [e["key"] for e in entries if e.get("origin") != "AnKing" and e.get("kind") in ("text", "autoral") and not (e.get("kind") == "text" and e.get("manter"))
              and any(len(re.sub(r"<[^>]+>", " ", m.split("::")[0]).split()) > MAX_CLOZE for m in CLOZE_RE.findall((e.get("fields") or {}).get("Text", "") or ""))]
    extra += [(f"cloze curto (até {MAX_CLOZE} palavras) fora do AnKing" + (f": {longcz[:4]}" if longcz else ""), not longcz or v9)]
    extra += [("verso com explicação curta (não só figura)" + (f": faltam {len(bare)} ({bare[:3]})" if bare else ""), not bare)]
    # F-20261003-CLAUDE-15: card de estrutura leva imagem (livro da UC ou AnKing; slide só sem alternativa)
    if re.search(r"anatomia|biologia-tecidual|patologia|radiologia", plan.get("lesson_id", "")):
        noimg = [e["key"] for e in entries if e.get("kind") in ("text", "autoral") and not has_img(e) and not str(e.get("sem_imagem", "")).strip()]
        slide_only = [e["key"] for e in entries if e.get("kind") in ("text", "autoral") and has_img(e) and only_slide_img(e)
                      and not str(e.get("slide_sem_alternativa", "")).strip()]
        extra += [("card de estrutura com imagem no verso (ou 'sem_imagem' com motivo)" + (f": faltam {len(noimg)} ({noimg[:3]})" if noimg else ""), not noimg),
                  ("imagem de livro ou AnKing; do slide só com 'slide_sem_alternativa'" + (f": {len(slide_only)} ({slide_only[:3]})" if slide_only else ""), not slide_only)]
    extra += images_checked(plan)
    return [(f"Dope Anatomy só sem alternativa (sem justificativa: {dope[:5]})" if dope else "Dope Anatomy só sem alternativa, justificada", not dope),
            (f"autoral não repete alvo já cobrado no deck (conferir: {dup[:6]})" if dup else "autoral não repete alvo já cobrado no deck", not dup)] + extra


RUN = {"dir": None}


def images_checked(plan):
    """F-20261003-CLAUDE-19: "imagens do livro não são boas [...] cortar aquele texto ao lado das imagens"; "qualidade da
    imagem importante e intencionalidade também". Toda imagem de card fora do AnKing (livro, acervo externo, slide) é vista
    e julgada em imagens-vistas.json {src: {"qualidade": "boa"|"aceitável", "intencao": "<o que mostra do alvo>"}};
    figura com versão recortada em imagens-recortadas.json não pode continuar com a original."""
    run = RUN["dir"]
    seen = json.loads((run / "imagens-vistas.json").read_text()) if run and (run / "imagens-vistas.json").exists() else {}
    cropped = json.loads((run / "imagens-recortadas.json").read_text()) if run and (run / "imagens-recortadas.json").exists() else {}
    srcs, raw = set(), set()
    for e in plan["entries"]:
        if e.get("kind") == "slideio":
            continue
        for v in (e.get("fields") or {}).values():
            for m in IMG.findall(v or ""):
                if e.get("origin") == "AnKing" and m not in plan.get("media", {}):
                    continue
                srcs.add(m)
                if m in cropped:
                    raw.add(m)
    unseen = sorted(s for s in srcs if not (isinstance(seen.get(s), dict) and seen[s].get("qualidade") in ("boa", "aceitável")
                                            and str(seen[s].get("intencao", "")).strip()))
    return [("imagens fora do AnKing vistas e julgadas (qualidade e intenção, imagens-vistas.json)" + (f": faltam {len(unseen)} ({unseen[:3]})" if unseen else ""), not unseen),
            ("figura de livro recortada, só a imagem (sem título nem legenda ao lado)" + (f": {sorted(raw)[:3]}" if raw else ""), not raw)]


def _norm(t):
    import unicodedata
    t = html.unescape(re.sub(r"<[^>]+>", " ", str(t or "")))
    t = re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", t)
    t = unicodedata.normalize("NFD", t.lower())
    return re.sub(r"\s+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn"))


def _mapa(run):
    path = Path(run) / "mapa-de-profundidade.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _itens(m):
    return [i for p_ in (m or {}).get("passos", []) if isinstance(p_, dict) for i in p_.get("itens", []) if isinstance(i, dict)]


def _autorais_no_mapa(run, plan):
    m = _mapa(run)
    if not m:
        return False
    no_mapa = {k for i in _itens(m) for k in i.get("cards", [])}
    aut = [e["key"] for e in plan.get("entries", []) if e.get("origin") == "Autoral"]
    return bool(aut) and all(k in no_mapa for k in aut)


def _textos_vivos(nids):
    try:
        from nebli.decks import Anki
        A = Anki()
        return {str(n["noteId"]): " ".join(f["value"] for f in n["fields"].values()) for n in A("notesInfo", notes=[int(x) for x in nids])}
    except Exception:
        return {}


TIPOS_MAPA = ("decorar", "explicar", "distinguir", "e-se", "organizar")


def profundidade(run, plan):
    """F-20261022-CLAUDE-04: PROFUNDIDADE é gate duro. `mapa-de-profundidade.json` (feito antes dos cards) diz, por passo da linha
    lógica, o que Davi tem de decorar, explicar, distinguir, prever (e-se) e organizar, com a fonte textual e os termos; cada item liga a
    cards que contêm esses termos. Cada passo tem por quê e e-se/distinguir; item fora da aula exige motivo e checagem do cronograma
    (“TOMA CUIDADO PARA NÃO SAIR DA AULA”); profundidade não é clínica (itens de explicar/e-se não se cumprem só com clínica lateral)."""
    run = Path(run)
    m = _mapa(run)
    if m is None:
        return [("[duro] profundidade: mapa-de-profundidade.json (decorar/explicar/distinguir/e-se/organizar por passo, com fonte e termos) — ausente", False)]
    entries = {e["key"]: e for e in plan.get("entries", [])}
    comp = plan.get("compartilhados") or {}
    alias = {f"ak{v.get('source_nid')}": f"sh-{k}" for k, v in comp.items() if v.get("source_nid")}
    def resolve(k):
        k = alias.get(k, k)
        return k if (k in entries or (k.startswith("sh-") and k[3:] in comp)) else None
    esc = json.loads((run / "escopo.json").read_text(encoding="utf-8")) if (run / "escopo.json").exists() else {}
    lat = set(esc.get("clinica_lateral", []))
    # F-20261109-CLAUDE-01: em neuroanatomia o IO do Kenhub é a maioria (decorar estruturas); identificações não entram na conta de proporção
    _io = lambda v: "Nome PT" in (v.get("fields") or {}) or v.get("kind") == "kenhub"
    total = sum(len(e.get("cards", [])) or 1 for e in entries.values() if not _io(e)) + sum(v.get("n_cards", 1) for v in comp.values() if not _io(v))
    passos = [p_ for p_ in m.get("passos", []) if isinstance(p_, dict)]
    itens = _itens(m)
    probs = []
    if len(str(m.get("objetivos_da_aula", "")).strip()) < 80:
        probs.append("objetivos_da_aula < 80 caracteres")
    crono = m.get("cronograma") or {}
    if len(crono.get("aulas_vizinhas", [])) < 2 or len(str(crono.get("conferido", "")).strip()) < 80:
        probs.append("cronograma: ≥ 2 aulas vizinhas e 'conferido' ≥ 80 caracteres")
    if len(passos) < max(4, len(esc.get("linha_logica", []))):
        probs.append(f"{len(passos)} passos no mapa (mín. {max(4, len(esc.get('linha_logica', [])))})")
    sem_porque = [i for i, p_ in enumerate(passos, 1) if not any(x.get("tipo") == "explicar" for x in p_.get("itens", []))]
    sem_ese = [i for i, p_ in enumerate(passos, 1) if not any(x.get("tipo") in ("e-se", "distinguir") for x in p_.get("itens", []))]
    if sem_porque: probs.append(f"passos sem 'explicar': {sem_porque}")
    if sem_ese: probs.append(f"passos sem 'e-se' ou 'distinguir': {sem_ese}")
    minimo = max(12, round(0.30 * total))
    if len(itens) < minimo:
        probs.append(f"{len(itens)} itens (mín. {minimo} para {total} cards)")
    ruins, sem_card, sem_termo, so_clinica = [], [], [], []
    vivos_pend = set()
    for i in itens:
        if i.get("tipo") not in TIPOS_MAPA or len(str(i.get("o_que", "")).strip()) < 15 or len(str(i.get("fonte", "")).strip()) < 5:
            ruins.append(i.get("id", "?")); continue
        ks = [resolve(k) for k in i.get("cards", [])]
        if not ks or None in ks:
            sem_card.append(i.get("id", "?")); continue
        if i.get("tipo") in ("explicar", "e-se") and all(k in lat or k.replace("sh-", "ak", 1) in lat for k in i.get("cards", [])):
            so_clinica.append(i.get("id", "?"))
        for k in ks:
            if k.startswith("sh-"): vivos_pend.add(k[3:])
    vivos = _textos_vivos(vivos_pend) if vivos_pend else {}
    # E7 ocorre antes da instalação: avaliar a redação materializada do compartilhado.
    # A conferência posterior no Anki continua sendo obrigatória na E8.
    vivos.update({nid: " ".join(v["fields"].values()) for nid, v in comp.items()
                  if isinstance(v.get("fields"), dict) and v["fields"]})
    for i in itens:
        ks = [resolve(k) for k in i.get("cards", [])]
        if not ks or None in ks: continue
        blob = " ".join(_norm(" ".join((entries[k].get("fields") or {}).values())) if k in entries else _norm(vivos.get(k[3:], "")) for k in ks)
        falta = [t for t in i.get("termos", []) if _norm(t) not in blob]
        if not i.get("termos") or falta:
            sem_termo.append(f"{i.get('id', '?')}:{(falta or ['sem termos'])[0]}")
    if ruins: probs.append(f"itens sem tipo/o_que/fonte: {ruins[:4]}")
    if sem_card: probs.append(f"itens sem card válido: {sem_card[:4]}")
    if sem_termo: probs.append(f"termo ausente do card (cobertura textual): {sem_termo[:4]}")
    if so_clinica: probs.append(f"explicar/e-se cumprido só por clínica lateral: {so_clinica[:4]}")
    for x in m.get("extras_fora_da_aula", []):
        if len(str(x.get("por_que_essencial", "")).strip()) < 60 or len(str(x.get("nao_e_de_outra_aula", "")).strip()) < 40:
            probs.append(f"extra fora da aula sem motivo/checagem de cronograma: {str(x.get('o_que', ''))[:40]}")
    for x in m.get("fora", []):
        if len(str(x.get("motivo", "")).strip()) < 15:
            probs.append(f"item fora sem motivo: {str(x.get('o_que', ''))[:40]}")
    mapeados = {resolve(k) for i in itens for k in i.get("cards", [])} - {None}
    cob = sum((len(entries[k].get("cards", [])) or 1) if k in entries else comp[k[3:]].get("n_cards", 1) for k in mapeados) / max(1, total)
    if cob < 0.5:
        probs.append(f"só {cob:.0%} dos cards ligados ao mapa (mín. 50%)")
    return [(f"[duro] profundidade: mapa com {len(passos)} passos e {len(itens)} itens (decorar/explicar/distinguir/e-se/organizar), "
             f"termos no texto dos cards, {cob:.0%} dos cards no mapa" + (f"; {'; '.join(probs)}" if probs else ""), not probs)]


def revisao_raciocinio(run, plan):
    """F-20261022-CLAUDE-04: a revisão é raciocínio, não checklist. Depois de instalar: (1) cada passo explicado só com os cards vivos
    (≥ 300 caracteres, citando ≥ 3 cards do deck); (2) perguntas-teste da aula respondidas só com o deck (≥ 2 por passo, mín. 8);
    (3) releitura da transcrição/apostila procurando o que faltou, com o que foi acrescentado."""
    run = Path(run)
    m = _mapa(run) or {}
    r = m.get("revisao") or {}
    entries = {e["key"] for e in plan.get("entries", [])} | {f"sh-{k}" for k in (plan.get("compartilhados") or {})}
    alias = {f"ak{v.get('source_nid')}": f"sh-{k}" for k, v in (plan.get("compartilhados") or {}).items() if v.get("source_nid")}
    ok_k = lambda k: alias.get(k, k) in entries
    passos = m.get("passos", [])
    exp = r.get("passos", [])
    probs = []
    if len(exp) < len(passos) or any(len(str(x.get("explicacao_com_os_cards", ""))) < 300
                                     or sum(1 for k in x.get("cards_usados", []) if ok_k(k)) < 3 for x in exp):
        probs.append("explicação por passo (≥ 300 caracteres e ≥ 3 cards do deck)")
    pt = r.get("perguntas_teste", [])
    if len(pt) < max(8, 2 * len(passos)) or any(not x.get("cards") or not all(ok_k(k) for k in x["cards"]) for x in pt):
        probs.append(f"perguntas-teste respondidas pelo deck ({len(pt)}; mín. {max(8, 2 * len(passos))})")
    if len(str(r.get("releitura_da_transcricao", "")).strip()) < 200:
        probs.append("releitura da transcrição/apostila (≥ 200 caracteres: o que conferi e o que acrescentei)")
    return [("[duro] revisão com raciocínio: passos explicados com os cards vivos, perguntas-teste e releitura da fonte" + (f"; falta {'; '.join(probs)}" if probs else ""), not probs)]


def autorais_com_motivo(run, plan):
    """F-20261022-CLAUDE-04: “garante que os autorais sairão anking like tb, com negrito como gate + ensinando algo + todos autorais tem que
    ter motivos”. Todo autoral: resposta do cloze em negrito, Extra com o porquê (≥ 40 caracteres), motivo de lacuna em decisoes.json
    (≥ 40 caracteres) e, havendo mapa, ligado a um item dele."""
    run = Path(run)
    dec = json.loads((run / "decisoes.json").read_text(encoding="utf-8")) if (run / "decisoes.json").exists() else {}
    m = _mapa(run)
    no_mapa = {k for i in _itens(m) for k in i.get("cards", [])} if m else None
    probs = []
    for e in plan.get("entries", []):
        if e.get("origin") != "Autoral":
            continue
        f = e.get("fields") or {}
        txt = f.get("Text", "")
        czs = re.findall(r"\{\{c\d+::(.*?)(?:::[^}]*)?\}\}", txt)
        if int(plan.get("pipeline_versao") or 1) < 9 and (not czs or any("<b>" not in c and "<strong>" not in c for c in czs)):
            probs.append(f"{e['key']}: cloze sem negrito")
        if len(_norm(f.get("Extra", "") or f.get("Back Extra", ""))) < 40:
            probs.append(f"{e['key']}: Extra sem o porquê")
        d = dec.get(e["key"])
        if not d or len(str(d[-1] if isinstance(d, list) else d)) < 40:
            probs.append(f"{e['key']}: sem motivo em decisoes.json")
        if no_mapa is not None and e["key"] not in no_mapa:
            probs.append(f"{e['key']}: fora do mapa-de-profundidade")
    return [("[duro] autoral AnKing-like com motivo: negrito, Extra com o porquê, lacuna em decisoes.json e item do mapa" + (f": {probs[:4]}" if probs else ""), not probs)]


def imagens_batem(run, plan):
    """F-20261022-CLAUDE-01: a imagem de cada card bate com a pergunta/cloze dele? Toda imagem de card (AnKing, externa ou da
    aula) é vista em visual/imagens-cards-NN.png (nebli.imagens_cards folha) e julgada em imagens-batem.json."""
    from nebli import imagens_cards
    falta, v = imagens_cards.pendentes(run, plan)
    ruins = [k for k, x in v.items() if isinstance(x, dict) and x.get("veredito") in ("trocar", "retirar")]
    # F-20261031-CODEX-04: Davi rejeitou a captura de quatro parágrafos usada como imagem
    # no card de meia-vida contexto-sensível. Um veredito antigo de "ok" não a valida.
    texto_em_vez_de_figura = {"paste-ab1fe31810f535c3b8f8f6228e11440150723366.jpg"}
    capturas = [key for key, _, srcs in imagens_cards.cartoes_com_imagem(plan)
                if any(src in texto_em_vez_de_figura for _, src in srcs)]
    return [(f"[duro] imagem de cada card confere com a pergunta/cloze (imagens-batem.json)" +
             (f": faltam {len(falta)} ({falta[:3]})" if falta else "") + (f"; a trocar {ruins[:3]}" if ruins else "") +
             (f"; captura de texto no lugar de figura {capturas[:3]}" if capturas else ""), not falta and not ruins and not capturas)]


def imagens_legiveis(run, plan):
    """F-20261103-CODEX-03: imagens novas não podem nascer com largura fixa pequena."""
    from nebli import imagens_cards
    ruins = imagens_cards.imagens_legiveis(plan)
    fontes = imagens_cards.fontes_visiveis_sob_imagem(plan)
    # Novas corridas desde o feedback de10/11 medem TODAS as figuras com CSS vivo.
    # O hash impede reutilizar uma aprovação depois de trocar o campo.
    from nebli.layout_imagens import verificar_arquivo
    data_run = re.search(r"(20\d{2})-(\d{2})-(\d{2})", Path(run).name)
    novas = bool(data_run and tuple(map(int, data_run.groups())) >= (2026, 11, 10))
    medidas = verificar_arquivo(run, plan) if novas else []
    return [("[duro] figura de qualquer origem sem largura fixa pequena; conferir arquivo e render no celular" +
             (f": {ruins[:5]}" if ruins else ""), not ruins),
            ("[duro] F-20261110-CODEX-01: tamanho real das figuras a390px" +
             (f": {medidas[:5]}" if medidas else ""), not medidas),
            ("[duro] sem fonte visível abaixo da imagem" +
             (f": {fontes[:5]}" if fontes else ""), not fontes)]


def destaque_anking(plan):
    """Uma adaptação não pode apagar todo destaque visível da fonte."""
    from nebli.decks import Anki
    from nebli.qualidade_comentarios import negrito_traducao
    entries = [e for e in plan.get('entries', [])
               if e.get('origin') == 'AnKing' and str(e.get('src', '')).isdigit()
               and e.get('fields', {}).get('Text')]
    ids = sorted({int(e['src']) for e in entries})
    fontes = {n['noteId']: n for n in Anki()('notesInfo', notes=ids)} if ids else {}
    ruins = [e['key'] for e in entries if int(e['src']) not in fontes or
             not negrito_traducao(fontes[int(e['src'])]['fields'].get('Text', {}).get('value', ''),
                                 e['fields']['Text'])]
    return [("[duro] adaptação AnKing preserva destaque visível da fonte" +
             (f": {ruins[:6]}" if ruins else ""), not ruins)]


COMPREENSAO_DESDE = 20261023  # corridas posteriores (ou PIPELINE_VERSAO ≥ 5) exigem compreensão da aula e fidelidade ao slide


def _novo_06(run, plan):
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", Path(run).name)
    return int(plan.get("pipeline_versao") or 1) >= 5 or bool(m and int("".join(m.groups())) >= COMPREENSAO_DESDE)


PAPEIS_BLOCO = ("motivacao", "principio", "exemplo", "resumo", "repeticao")


def _compreensao(run):
    path = Path(run) / "compreensao-aula.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def compreensao_aula(run, plan):
    """F-20261022-CLAUDE-06: antes de planejar, a pergunta que a E1 fazia — o que esta aula busca ensinar e o que o professor ensina
    em cada slide? `compreensao-aula.json` (escrito depois de ler todo o material e antes da busca) diz o que a aula ensina, onde se
    encaixa, o que lembrar e, bloco a bloco das lâminas, o que o professor ensina ali e qual o papel do bloco (motivação, princípio,
    exemplo, resumo, repetição). O deck segue esses blocos: todo card cai num bloco, todo bloco de princípio/exemplo tem card (ou motivo),
    e exemplo clínico vem depois do princípio que ilustra e não o supera em número (“o básico, depois os exemplos, como é feito na aula”)."""
    from nebli import ordem
    d = _compreensao(run)
    if d is None:
        return [("[duro] compreensão da aula: compreensao-aula.json (o que a aula ensina, onde se encaixa, blocos de lâminas com o que o professor ensina) — ausente", False)]
    probs = []
    if len(str(d.get("o_que_a_aula_ensina", "")).strip()) < 150:
        probs.append("o_que_a_aula_ensina < 150 caracteres")
    if len(str(d.get("onde_se_encaixa", "")).strip()) < 120:
        probs.append("onde_se_encaixa < 120 caracteres (aulas antes/depois e o que esta prepara)")
    if sum(1 for x in d.get("o_que_lembrar", []) if len(str(x).strip()) >= 20) < 3:
        probs.append("o_que_lembrar com < 3 itens")
    blocos = [b for b in d.get("blocos", []) if isinstance(b, dict)]
    n = 0
    for f in ("fontes.json", "fontes-decl.json"):  # o número de lâminas é declarado no fontes-decl.json
        try:
            n = n or int(json.loads((Path(run) / f).read_text(encoding="utf-8")).get("n_laminas") or 0)
        except (OSError, ValueError):
            pass
    cobertas = set()
    for b in blocos:
        a, z = (list(b.get("laminas") or [0, 0]) + [0, 0])[:2]
        cobertas |= set(range(int(a), int(z) + 1))
        if b.get("papel") not in PAPEIS_BLOCO or len(str(b.get("o_que_o_professor_ensina", "")).strip()) < 40:
            probs.append(f"bloco {a}-{z} sem papel ({'|'.join(PAPEIS_BLOCO)}) ou sem o que o professor ensina (≥ 40)")
    faltam = sorted(set(range(1, n + 1)) - cobertas)
    if not n or faltam:
        probs.append(f"lâminas fora dos blocos: {faltam[:8]}" if n else "fontes.json sem n_laminas")
    def bloco(s):
        return next((i for i, b in enumerate(blocos) if s and int(b["laminas"][0]) <= s <= int(b["laminas"][-1])), None)
    por_bloco = {}
    for e in plan.get("entries", []):
        i = bloco(ordem.slide(e.get("evid")))
        if i is None:
            probs.append(f"card fora dos blocos da aula: {e['key']}")
        else:
            por_bloco.setdefault(i, []).append(e)
    sh = {k for b in blocos for k in b.get("cards_associados", [])}
    for i, b in enumerate(blocos):
        if b.get("papel") in ("principio", "exemplo") and not por_bloco.get(i) and not (set(b.get("cards_associados", [])) & sh) \
                and len(str(b.get("sem_card", "")).strip()) < 30:
            probs.append(f"bloco {b['laminas'][0]}-{b['laminas'][-1]} ({b['papel']}) sem card nem motivo 'sem_card'")
        ex = set(b.get("cards_exemplo", []))
        es = por_bloco.get(i, [])
        exs, prs = [e for e in es if e["key"] in ex], [e for e in es if e["key"] not in ex]
        if exs and b.get("papel") == "principio":
            if not prs or min(e.get("order") or 0 for e in exs) < min(e.get("order") or 0 for e in prs):
                probs.append(f"exemplo antes do princípio no bloco {b['laminas'][0]}-{b['laminas'][-1]}")
            if len(exs) > len(prs) and len(str(b.get("motivo_exemplos", "")).strip()) < 40:
                probs.append(f"mais cards de exemplo que de princípio no bloco {b['laminas'][0]}-{b['laminas'][-1]} sem 'motivo_exemplos'")
    keys = {e["key"] for e in plan.get("entries", [])}
    if int(plan.get("pipeline_versao") or 1) >= 6:  # F-20261022-CLAUDE-08: compreensão no nível do processo, não do título
        rasos = [f"{b['laminas'][0]}-{b['laminas'][-1]}" for b in blocos if b.get("papel") in ("principio", "exemplo")
                 and len(str(b.get("processo", "")).strip()) < 120]
        if rasos:
            probs.append(f"blocos sem 'processo' (como e por quê, ≥ 120 caracteres): {rasos[:5]}")
        validos = keys | {f"sh-{k}" for k in (plan.get("compartilhados") or {})}
        rec = [r for r in d.get("reconstrucoes", []) if isinstance(r, dict)]
        if not rec or any(len(str(r.get("o_que", "")).strip()) < 60 or not r.get("cards") or not set(r["cards"]) <= validos for r in rec):
            probs.append("'reconstrucoes': o que as provas pedem para Davi reconstruir (≥ 60 caracteres), cada uma com cards válidos")
    validos = keys | {f"sh-{k}" for k in (plan.get("compartilhados") or {})}
    soltos = [k for b in blocos for k in b.get("cards_exemplo", []) if k not in validos]
    if soltos:
        probs.append(f"cards_exemplo que não estão no plano: {soltos[:4]}")
    return [(f"[duro] compreensão da aula: o que ensina, onde se encaixa, {len(blocos)} blocos de lâminas com o que o professor ensina; "
             "deck nos blocos, exemplo depois do princípio" + (f"; {'; '.join(probs[:5])}" if probs else ""), not probs)]



def nomenclatura_oficial(run, plan):
    """F-20261022-CLAUDE-10: deck de anatomia confere se o nome de cada estrutura bate com a nomenclatura oficial (nome da aula ou de
    livro brasileiro; Kenhub não atesta). Correção no spec: NOMENCLATURA = {nome do deck: nome da aula} (vira fields_override)."""
    from nebli import nomenclatura
    if "anatomia" not in (plan.get("deck", "") + plan.get("lesson_id", "")).lower():
        return []
    nomes = nomenclatura.nomes_do_plano(plan.get("entries", []))
    textos = [f.read_text(errors="ignore") for pat in ("fontes/*.txt", "fontes/transcricao*") for f in sorted(run.glob(pat))]
    probs = nomenclatura.conferir(nomes, textos) if textos else ["[nomenclatura] sem texto da aula em fontes/ (gate nunca passa no vazio)"]
    return [(f"nomenclatura oficial em {len(nomes)} nomes de estrutura (aula ou livro brasileiro)"
             + (f": {len(probs)} fora — " + "; ".join(probs[:4]) if probs else ""), not probs)]

FORA_MAX = 0.10  # F-20261106-CLAUDE-01: no máximo 10% das lâminas de conteúdo fora do recorte
FORA_GENERICO = re.compile(r"figura ou detalhe sem card pr[oó]prio|sem card pr[oó]prio\s*\(FORA_DO_RECORTE\)", re.I)
GRAFICO = re.compile(r"\b(gr[aá]fico|curva|esquema|tabela|figura|diagrama|histolog|ciclo|fases)\b", re.I)


def cobertura_por_lamina(run, plan):
    """F-20261106-CLAUDE-01 (Davi: “sinto que os últimos ficaram rasos: coloca um gate para isso”; 65 v3: 13 de 43 lâminas,
    inclusive os três gráficos, foram para `fora_do_recorte` com o texto genérico e nada reprovou). Pipeline v16+:
    (1) no máximo 10% das lâminas de conteúdo fora do recorte; (2) cada lâmina fora tem motivo próprio (≥ 40 caracteres, sem o
    texto genérico) no título do inventário; (3) toda lâmina de conteúdo cuja página tem pouco texto (é figura, gráfico ou
    tabela) ou cujo título diz gráfico/esquema/tabela tem ao menos um card ligado com <img>; (4) toda lâmina de conteúdo
    aponta ao menos um card do plano. Lâmina coberta só no Extra/Tab não conta (MEMORY §2.2)."""
    if int(plan.get("pipeline_versao") or 1) < 16:
        return []
    run = Path(run)
    inv = run / "inventario.py"
    if not inv.exists():
        return [("[duro] cobertura por lâmina (F-20261106-CLAUDE-01): inventario.py ausente", False)]
    import importlib.util
    sp = importlib.util.spec_from_file_location("inv_cobertura", inv)
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    slides = list(getattr(mod, "SLIDES", []))
    conteudo = [s for s in slides if s[1] in ("conteudo", "fora_do_recorte")]
    if not conteudo:
        return [("[duro] cobertura por lâmina (F-20261106-CLAUDE-01): nenhuma lâmina de conteúdo no inventário", False)]
    fora = [s for s in conteudo if s[1] == "fora_do_recorte"]
    gen = [s[0] for s in fora if FORA_GENERICO.search(str(s[2])) or len(re.sub(r"^L[aâ]mina \d+:?\s*", "", str(s[2])).strip()) < 40]
    entries = {e["key"]: e for e in plan.get("entries", [])}
    comp = {f"sh-{n}" for n in (plan.get("compartilhados") or {})}
    chaves = set(entries) | comp
    txt = {}
    stxt = run / "fontes" / "slides.txt"
    if stxt.exists():
        for m in re.finditer(r"===== página (\d+) =====\n(.*?)(?=\n===== página |\Z)", stxt.read_text(encoding="utf-8"), re.S):
            corpo = re.sub(r"\S+@\S+", " ", m.group(2))
            txt[int(m.group(1))] = len(re.findall(r"[A-Za-zÀ-ú]{3,}", corpo))
    sem_card, sem_fig = [], []
    sem_fig_ok = {int(k): v for k, v in (getattr(mod, "FIGURA_SEM_CARD", {}) or {}).items() if len(str(v).strip()) >= 40}
    for n, classe, titulo, itens in conteudo:
        if classe != "conteudo":
            continue
        ks = set()
        for it in itens:
            d = it[2] if len(it) > 2 else ""
            for k in (d if isinstance(d, (list, tuple)) else [d]):
                if isinstance(k, str) and not k.startswith("EXC"):
                    ks.add(k)
        ligados = ks & chaves
        if not ligados:
            sem_card.append(n)
            continue
        visual = txt.get(n, 99) <= 12 or bool(GRAFICO.search(str(titulo)))
        if visual:
            com_img = any("<img" in " ".join(str(v) for v in (entries.get(k, {}).get("fields") or {}).values())
                          + str(entries.get(k, {}).get("extra_add", "")) for k in ligados) or any(k in comp for k in ligados)
            if not com_img and n not in sem_fig_ok:
                sem_fig.append(n)
    frac = len(fora) / len(conteudo)
    return [
        (f"[duro] lâminas fora do recorte ≤ {FORA_MAX:.0%} das de conteúdo (F-20261106-CLAUDE-01): {len(fora)}/{len(conteudo)} = {frac:.0%}"
         + (f" {[s[0] for s in fora]}" if fora else ""), frac <= FORA_MAX),
        ("[duro] cada lâmina fora do recorte tem motivo próprio (≥ 40 caracteres, não o texto genérico)"
         + (f": {gen}" if gen else ""), not gen),
        ("[duro] toda lâmina de conteúdo aponta card do plano (menção no Extra/Tab não cobre)"
         + (f": {sem_card}" if sem_card else ""), not sem_card),
        ("[duro] lâmina de figura, gráfico ou tabela (pouco texto ou título visual) tem card com a figura (ou FIGURA_SEM_CARD com motivo próprio no inventário)"
         + (f": {sem_fig}" if sem_fig else ""), not sem_fig),
    ]


def fidelidade_ao_slide(run, plan):
    """F-20261022-CLAUDE-06: ao fechar o deck, revisar se ele bate em ordem e conteúdo com o slide — bloco a bloco, o que o professor
    ensina tem card, nada fora da aula entrou e nenhum exemplo virou carro-chefe. `compreensao-aula.json` › `fidelidade`."""
    d = _compreensao(run) or {}
    f = d.get("fidelidade") or {}
    blocos = [b for b in d.get("blocos", []) if isinstance(b, dict) and b.get("papel") != "repeticao"]
    vistos = {tuple(x.get("laminas") or []) for x in f.get("blocos", []) if isinstance(x, dict) and x.get("bate") is True
              and len(str(x.get("nota", "")).strip()) >= 30}
    falta = [b["laminas"] for b in blocos if tuple(b.get("laminas") or []) not in vistos]
    ok = bool(blocos) and not falta and len(str(f.get("conclusao", "")).strip()) >= 150
    out = [("[duro] revisão final de fidelidade ao slide: cada bloco conferido (bate em ordem e conteúdo, exemplo no lugar de exemplo)"
            + (f"; faltam blocos {falta[:4]}" if falta else "") + ("" if len(str(f.get("conclusao", "")).strip()) >= 150 else "; sem conclusão (≥ 150)"), ok)]
    if int(plan.get("pipeline_versao") or 1) >= 13:
        from nebli import auditoria_cobertura
        erros = auditoria_cobertura.problemas(d, plan)
        out.append(("[duro] cobertura em dois sentidos: cada relação de aprender recuperável e cada card conferido na aula"
                    + (f": {erros[:4]}" if erros else ""), not erros))
    return out


def plan_checks_frentes(run, plan):
    """Gates das frentes que valem em qualquer versão (também no v20): relatório AnKing, UC07, UC19, correções vigentes,
    plano não vazio e fontes Only_Step_2 fora."""
    out = []
    from nebli.relatorio_anking import verify as verificar_relatorio_anking
    out += verificar_relatorio_anking(run, plan)
    from nebli.uc07_cobertura import verificar as verificar_uc07
    out += verificar_uc07(run, plan)
    from nebli.uc19_farmaco import verificar as verificar_uc19
    out += verificar_uc19(run, plan)
    from nebli.correcoes_vigentes import verificar as verificar_correcoes
    out += verificar_correcoes(run, plan)
    entries = plan["entries"]
    out.append(("plano contém cards", bool(entries)))
    if int(plan.get("pipeline_versao") or 1) >= 9:
        from nebli.decks import Anki
        from nebli.qualidade_comentarios import step2_only
        fontes = {int(e['src']) for e in entries if str(e.get('src', '')).isdigit()}
        fontes |= {int(k) for k in plan.get('compartilhados', {}) if str(k).isdigit()}
        fontes |= {int(v['source_nid']) for v in plan.get('compartilhados', {}).values()
                   if str(v.get('source_nid', '')).isdigit()}
        notas_fontes = Anki()('notesInfo', notes=sorted(fontes)) if fontes else []
        fora = step2_only([n for n in notas_fontes if n])
        out.append(("[duro] seleção sem fonte marcada Only_Step_2 (tag Step2 junto de Step1 não exclui)"
                    + (f": {fora[:6]}" if fora else ""), not fora))
    return out


def plan_checks(run, plan):
    from nebli import lint_cards
    out = []
    from nebli.relatorio_anking import verify as verificar_relatorio_anking
    out += verificar_relatorio_anking(run, plan)
    from nebli.uc07_cobertura import verificar as verificar_uc07
    out += verificar_uc07(run, plan)
    from nebli.uc19_farmaco import verificar as verificar_uc19
    out += verificar_uc19(run, plan)
    from nebli.correcoes_vigentes import verificar as verificar_correcoes
    out += verificar_correcoes(run, plan)
    entries = plan["entries"]
    out.append(("plano contém cards", bool(entries)))
    if int(plan.get("pipeline_versao") or 1) >= 9:
        from nebli.decks import Anki
        from nebli.qualidade_comentarios import step2_only
        fontes = {int(e['src']) for e in entries if str(e.get('src', '')).isdigit()}
        fontes |= {int(k) for k in plan.get('compartilhados', {}) if str(k).isdigit()}
        fontes |= {int(v['source_nid']) for v in plan.get('compartilhados', {}).values()
                   if str(v.get('source_nid', '')).isdigit()}
        notas_fontes = Anki()('notesInfo', notes=sorted(fontes)) if fontes else []
        fora = step2_only([n for n in notas_fontes if n])
        out.append(("[duro] seleção sem fonte marcada Only_Step_2 (tag Step2 junto de Step1 não exclui)"
                    + (f": {fora[:6]}" if fora else ""), not fora))
    dates = re.findall(r"20\d{2}-\d{2}-\d{2}", Path(run).name)
    if dates and max(dates) >= "2026-10-25":
        out.append(("[duro] corrida nova usa pipeline v9 e revisão independente", int(plan.get("pipeline_versao") or 1) >= 9))
    cards = lambda es: sum(len(e.get("cards", [])) or 1 for e in es)
    authored = [e for e in entries if e.get("origin") == "Autoral"]
    share = cards(authored) / max(1, cards(entries))
    exception = AUTHOR_EXCEPTIONS.get(plan.get("lesson_id"))
    completude = COMPLETUDE_EXCEPTIONS.get(plan.get("lesson_id"))
    # A porcentagem sinaliza nova revisão da busca; não decide a cobertura da aula.
    # Lint, inventário e órfãos continuam como gates separados. Para proporção alta,
    # cada autoral precisa deixar rastreável a busca e os espelhos que o motivaram.
    allowed = author_volume_supported(plan)
    suffix = (f"; completude: {completude}" if completude and share > MAX_AUTORAL
              else f"; exceção histórica {exception}" if exception and share > MAX_AUTORAL else "")
    if pipeline_novo(run, plan):  # F-20261015-CLAUDE-06: exceções de completude não valem; vale a prova de lacuna por autoral
        out += cobertura_anking(run, plan)
        out += cores_rubrica(plan) + inducao_clozes(plan)  # F-20261016-CLAUDE-01
        out += escopo_basico(run, plan)  # F-20261021-CLAUDE-01
        out += linha_e_provas(run, plan)  # F-20261021-CLAUDE-02
        out += exemplares_lidos(run)  # F-20261021-CLAUDE-06
        out += imagens_batem(run, plan)  # F-20261022-CLAUDE-01
        out += imagens_legiveis(run, plan)  # F-20261103-CODEX-03
        out += destaque_anking(plan)  # F-20261110: perda de negrito na tradução
        out += profundidade(run, plan)  # F-20261022-CLAUDE-04
        out += cobertura_por_lamina(run, plan)  # F-20261106-CLAUDE-01
        out += matriz_fontes(run, plan)  # F-20261110-CLAUDE-01
        out += autorais_com_motivo(run, plan)  # F-20261022-CLAUDE-04
        if _novo_06(run, plan):
            out += compreensao_aula(run, plan)  # F-20261022-CLAUDE-06
        out += nomenclatura_oficial(run, plan)  # F-20261022-CLAUDE-10
        if int(plan.get("pipeline_versao") or 1) >= 7:
            out += v7_pre(run, plan) + passo_a_passo_pre(run, plan)  # F-20261023-CLAUDE-01/02
            if int(plan.get("pipeline_versao") or 1) >= 10:
                out += exemplo_da_aula(run, plan)  # F-20261029-CLAUDE-03
            out += modelos_citados(run, plan)  # F-20261112-CLAUDE-03 (v19)
        if plan.get("modo") == "prova" or Path(run).name.startswith("deck-prova"):
            out.append(("[duro] corrida deck-prova-* roda no modo prova (MODO = \"prova\")", plan.get("modo") == "prova"))
            out += deck_prova(run, plan)  # F-20261029-CLAUDE-04
        if int(plan.get("pipeline_versao") or 1) >= 8:
            out += motivacao_autorais(run, plan)
            if int(plan.get("pipeline_versao") or 1) < 9:
                out += qualidade_autorais(run, plan)
        if int(plan.get("pipeline_versao") or 1) >= 9:
            from nebli.revisor_autorais import verificar
            from nebli.acervos import verificar_amplitude
            out += sugestao_apos_tres_rodadas(run, verificar(run, plan))
            out += organizadores_com_fonte(run, plan)
            erros = verificar_amplitude(run, [e["key"] for e in authored])
            out.append(("[duro] amplitude verificável em todos os acervos" + (": " + "; ".join(erros[:5]) if erros else ""), not erros))
        if int(plan.get("pipeline_versao") or 1) >= 12:  # F-20261101-CLAUDE-01: tipos, princípio, imagem, repetição e verificador por casos
            from nebli import verificador_casos
            out += sugestao_apos_tres_rodadas(run, verificador_casos.verificar(run, plan))
            from nebli import puxar_suspensos  # F-20261101-CLAUDE-03
            out += puxar_suspensos.verificar(run, plan)
    else:
        out.append((f"autoria {share:.0%} dos cards; acima de {MAX_AUTORAL:.0%} exige busca externa e espelhos por autoral{suffix}", allowed))
    if "biologia-tecidual" in plan.get("lesson_id", ""):  # F-20261003-CLAUDE-13: aprender, não visualizar em excesso
        ident = cards([e for e in entries if e.get("kind") == "slideio" or e.get("identificacao")]) / max(1, cards(entries))
        out.append((f"histologia: teoria é maioria; identificação por imagem {ident:.0%} dos cards (teto {MAX_IDENT_HISTO:.0%})", ident <= MAX_IDENT_HISTO))
        # F-20261003-CODEX-20: haustros são anatomia macroscópica, sem objetivo histológico na BT04.
        if "bt04" in plan.get("lesson_id", ""):
            off_scope = [e["key"] for e in entries if "haustra" in str(e.get("alvo", "")).lower()
                         or e["key"] == "grosso-mucosa-haustros"]
            out.append(("BT04 sem card cujo alvo é apenas haustros (anatomia macroscópica)"
                        + (f": {off_scope[:3]}" if off_scope else ""), not off_scope))
    hard = [key for key, text, extra, extra_problems in lint_cards.from_plan(run / "plan.json")
            if any(level == "dura" for level, _ in (lint_cards.check(key, text, extra, version=int(plan.get("pipeline_versao") or 1), front_language=lint_cards.idioma_frente(plan)) if text else []) + extra_problems)]
    out.append(("lint dos autorais sem reprovação dura (busca nos externos, espelhos, forma AnKing)", not hard))
    orders = [e.get("order") for e in entries]
    out.append(("ordem da aula: toda entrada com posição e slide em 'evid'", all(orders) and all(str(e.get("evid", "")).lower().startswith("slide") for e in entries)))
    from nebli import ordem, rotulos
    slides = [ordem.slide(e.get("evid")) for e in sorted(entries, key=lambda e: e.get("order") or 0)]
    # F-20261021-CLAUDE-05: o deck acompanha a aula como foi dada; quando o professor não segue a ordem do PDF, escopo.json declara
    # 'ordem_da_fala' (faixas de lâminas na ordem falada, conferida na transcrição) e a ordem estrita vale dentro dessa sequência.
    try:
        faixas = json.loads((run / "escopo.json").read_text(encoding="utf-8")).get("ordem_da_fala") or []
    except (OSError, ValueError):
        faixas = []
    def chave(s):
        for i, f in enumerate(faixas):
            if f[0] <= s <= f[1]:
                return (i, s)
        return (len(faixas), s)
    ks = [chave(s) for s in slides if s]
    out.append(("ordem estrita dos slides no plano (nenhum recuo; na ordem falada se 'ordem_da_fala' declarada no escopo.json)",
                all(slides) and all(a <= b for a, b in zip(ks, ks[1:]))))
    out.append(coverage(run, plan))
    out.append(orphans(run, plan))
    out.append(inventory(run, plan))
    out.append(planning(run))
    out.append(final_review(run))
    frontier = frontier_cases(run)
    if frontier:
        out.append(frontier)
    out.append(card_review(run, plan))
    out += past_errors(plan)
    out.append(specific_extras(plan))
    out.append(("cada cor justificada em 'motivo'", all(str(e.get("motivo", "")).strip() for e in entries)))
    out.append(("REVISAO-DE-QUALIDADE.md na corrida", (run / "REVISAO-DE-QUALIDADE.md").exists()))
    if pipeline_novo(run, plan):
        out += revisao_raciocinio(run, plan)  # F-20261022-CLAUDE-04
        if _novo_06(run, plan):
            out += fidelidade_ao_slide(run, plan)  # F-20261022-CLAUDE-06
        if int(plan.get("pipeline_versao") or 1) >= 7:
            out += v7_pos(run, plan) + passo_a_passo_pos(run, plan) + instalar_por_ultimo(run, plan)  # F-20261023-CLAUDE-01/02; F-20261104-CLAUDE-02
    return out


# F-20261023-CLAUDE-01 — comentários de 23/10 e “gate em consultar a referência (se não souber, perguntar antes de rodar o deck)”.
# Valem a partir do PIPELINE_VERSAO 7.
VISUAL = re.compile(r"anatomia|biocel|embrio|biologia-tecidual|histolog", re.I)
EMBRIO_CTX = re.compile(r"embry|fetal|fetus|develop|primitive|\bbuds?\b|primordi|\bweek|gestation|septum transversum", re.I)
_CLOZE_TODO = re.compile(r"\{\{c\d+::.*?\}\}", re.S)
REF_INDICADA = re.compile(r"bibliografia da aula|bibliografia|MEMORY|Davi", re.I)


def _nids(arquivo, tipo):
    try:
        return set(re.findall(rf"### {tipo} · note (\d{{13}})", Path(arquivo).read_text(encoding="utf-8")))
    except OSError:
        return set()


def v7_pre(run, plan):
    """Antes de instalar: imagem em aula visual, contexto embriológico, autoral moldado num exemplar real, referência consultada."""
    run = Path(run)
    out, entries = [], plan.get("entries", [])
    aut = [e for e in entries if e.get("origin") == "Autoral"]
    lesson = plan.get("lesson_id", "")
    campo = lambda e, k: (e.get("fields") or {}).get(k, "") or ""
    if VISUAL.search(lesson):  # “imagens tem que ter … pôr gate-hard” (BC10, 23/10)
        falta = [e["key"] for e in entries if "<img" not in campo(e, "Text") + campo(e, "Extra") + campo(e, "Imagem")
                 + campo(e, "Imagem Verso") and len(str(e.get("sem_imagem", "")).strip()) < 20]
        out.append(("[duro] aula visual (anatomia, embriologia, histologia): todo card com figura real ou 'sem_imagem' com motivo"
                    + (f": faltam {len(falta)} ({falta[:4]})" if falta else ""), not falta))
    if "embrio" in lesson:  # “faltou falar que era sobre embrio”
        sem = [e["key"] for e in aut if not EMBRIO_CTX.search(re.sub(r"<[^>]+>", " ", _CLOZE_TODO.sub(" ", campo(e, "Text"))))]
        out.append(("[duro] autoral de embriologia diz na frente que é desenvolvimento (embryo, bud, week, primitive…)"
                    + (f": {sem[:4]}" if sem else ""), not sem))
    # “cada autoral tem que ser inspirado num exemplar específico, para tentar sair como modelo, mas mudando o conteúdo”
    proj = Path(__file__).resolve().parents[1] / "flashcards" / "projeto"
    ex = _nids(proj / "GUIA_CARDS.md", "Exemplar")
    # o GUIA_CARDS de 25–27/10 trocou o título "Anti-exemplar" por "Caso de feedback" (28/10: sem isso o gate nunca passava)
    anti = _nids(proj / "GUIA_CARDS.md", "Anti-exemplar") | _nids(proj / "GUIA_CARDS.md", "Caso de feedback")
    rev = (run / "REVISAO-AUTORAIS.md").read_text(encoding="utf-8") if (run / "REVISAO-AUTORAIS.md").exists() else ""
    ruins = []
    for e in aut:
        linha = next((l for l in rev.splitlines() if re.search(re.escape(e["key"]) + r"\b.*par:", l)), "")
        m_ex = re.search(r"EXEMPLAR\s+(\d{13})", linha); m_an = re.search(r"ANTI\s+(\d{13})", linha)
        if not (m_ex and m_ex.group(1) in ex and m_an and m_an.group(1) in anti):
            ruins.append(e["key"])
    out.append(("[duro] cada autoral moldado num EXEMPLAR real e conferido contra um ANTI-EXEMPLAR real (nids dos arquivos gerados)"
                + (f": {ruins[:4]}" if ruins else ""), not ruins))
    # referência da aula consultada; desconhecida → perguntar a Davi antes de rodar o deck
    try:
        ref = json.loads((run / "fontes-decl.json").read_text(encoding="utf-8")).get("referencia") or {}
    except (OSError, ValueError):
        ref = {}
    txt = run / str(ref.get("texto", ""))
    ok = (all(str(ref.get(k, "")).strip() for k in ("livro", "capitulo")) and REF_INDICADA.search(str(ref.get("indicada_por", "")))
          and txt.is_file() and len(txt.read_text(encoding="utf-8", errors="ignore")) >= 3000)
    out.append(("[duro] referência da aula consultada (fontes-decl.json 'referencia': livro, capítulo, indicada_por = bibliografia da aula, "
                "MEMORY §4 ou resposta de Davi, texto lido ≥ 3000 caracteres); sem saber qual é, perguntar a Davi antes de rodar o deck", bool(ok)))
    return out


# F-20261023-CLAUDE-04 — “identificação de motivação para existência de um card autoral → criação do card → garantia que está nos
# padrões e com bom custo-efetividade”; “a necessidade de manter um conceito a longo prazo gera o autoral, o autoral não é justificado
# depois de feito”; “análise de qualidade … escrita, didática, indução e quantidade de conteúdo … útil a longo prazo e encaixar no deck”.
# Valem a partir do PIPELINE_VERSAO 8.
CAUSAL = re.compile(r"\b(because|so|so that|thus|therefore|which|whereas|while|unlike|leads?|causes?|drives?|blocks?|prevents?|allows?|"
                    r"lets|keeps|makes|without|instead|then|until|when|if)\b|→|←", re.I)
CRITERIOS_QUALIDADE = ("escrita", "didatica", "inducao", "quantidade", "longo_prazo", "encaixe")


def _txt(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h or ""))).strip()


def motivacao_autorais(run, plan):
    """Cada autoral aponta para uma motivação congelada na E3 (etapas/E3-motivacoes.json) e o texto dela não mudou depois; toda
    motivação termina atendida no deck (por acervo ou autoral); o autoral entra logo depois do card que a motivação indica."""
    run = Path(run)
    probs = []
    try:
        cong = {x["id"]: x for x in json.loads((run / "etapas" / "E3-motivacoes.json").read_text(encoding="utf-8")).get("motivacoes", [])}
        atual = {x["id"]: x for x in json.loads((run / "motivacoes.json").read_text(encoding="utf-8")).get("motivacoes", [])}
    except (OSError, ValueError, KeyError):
        return [("[duro] autoral nasce de motivação congelada na E3 (motivacoes.json + nebli.etapa E3)", False)]
    entries = plan.get("entries", [])
    keys = {e["key"]: e for e in entries} | {f"sh-{k}": {"key": f"sh-{k}"} for k in (plan.get("compartilhados") or {})}
    comp = plan.get("compartilhados") or {}
    alias = {f"ak{v.get('source_nid')}": f"sh-{k}" for k, v in comp.items() if v.get("source_nid")}
    ordem = {e["key"]: int(e.get("order", 0)) for e in entries}
    novas = sorted(set(atual) - set(cong))
    if novas:
        probs.append(f"motivações criadas depois da E3: {novas[:4]}")
    mudadas = [i for i in cong if i in atual and any(str(atual[i].get(c, "")) != str(cong[i].get(c, "")) for c in ("item_mapa", "reconstruir", "por_que_dura"))]
    if mudadas:
        probs.append(f"motivação reescrita depois da E3: {mudadas[:4]}")
    usadas = {}
    for e in entries:
        if e.get("origin") != "Autoral":
            continue
        mid = e.get("motivacao")
        if mid not in cong:
            probs.append(f"{e['key']}: sem motivação congelada")
            continue
        usadas.setdefault(mid, []).append(e["key"])
        antes = alias.get(str(cong[mid].get("depois_de", "")), str(cong[mid].get("depois_de", "")))
        if antes and antes in ordem and not (0 < ordem[e["key"]] - ordem[antes] <= 4):
            probs.append(f"{e['key']}: fora da sequência (deveria vir logo depois de {antes})")
    for mid, x in atual.items():
        at = [alias.get(k, k) for k in x.get("atendida_por", [])]
        if not at or not all(k in keys for k in at):
            probs.append(f"{mid}: não atendida no deck ('atendida_por' com chaves do plano)")
    for mid, ks in usadas.items():
        if len(ks) > 2:
            probs.append(f"{mid}: {len(ks)} autorais para uma motivação (máx. 2): cadeia picada")
    return [("[duro] autoral nasce de motivação congelada na E3, não é justificado depois; toda motivação atendida; autoral na sequência"
             + (f"; {'; '.join(probs[:5])}" if probs else ""), not probs)]


def qualidade_autorais(run, plan):
    """Análise de qualidade de cada autoral (qualidade-autorais.json: escrita, didática, indução, quantidade, longo prazo, encaixe,
    cada uma com julgamento próprio ≥ 30 caracteres) e checagens mecânicas: resposta não vazada na frente, verso com consequência,
    no máximo 2 índices fora de organizador, julgamentos não repetidos entre cards."""
    run = Path(run)
    try:
        q = json.loads((run / "qualidade-autorais.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        q = {}
    probs, vistos = [], {}
    for e in plan.get("entries", []):
        if e.get("origin") != "Autoral":
            continue
        k = e["key"]
        f = e.get("fields") or {}
        texto = f.get("Text", "")
        x = q.get(k) or {}
        falta = [c for c in CRITERIOS_QUALIDADE if len(str(x.get(c, "")).strip()) < 30]
        if falta or x.get("veredito") != "aprovado":
            probs.append(f"{k}: análise incompleta ({', '.join(falta) or 'veredito'})")
        for c in CRITERIOS_QUALIDADE:
            j = str(x.get(c, "")).strip()
            if j and j in vistos and vistos[j] != k:
                probs.append(f"{k}: julgamento de {c} copiado de {vistos[j]}")
            vistos.setdefault(j, k)
        respostas = [_txt(m.split("::")[0]).lower() for m in re.findall(r"\{\{c\d+::(.*?)\}\}", texto, re.S)]
        fora = _txt(_CLOZE_TODO.sub(" ", texto)).lower()
        vazou = [r for r in respostas if len(r) > 3 and re.search(r"\b" + re.escape(r) + r"\b", fora)]
        if vazou:
            probs.append(f"{k}: resposta visível na frente ({vazou[0]})")
        if not CAUSAL.search(_txt(texto) + " " + _txt(f.get("Extra", ""))):
            probs.append(f"{k}: nem a frente nem o verso dizem consequência ou porquê")
        n_idx = len(set(re.findall(r"\{\{c(\d+)::", texto)))
        if n_idx > 2 and 'data-nebli-organizacao' not in texto:
            probs.append(f"{k}: {n_idx} índices fora de organizador")
    return [("[duro] qualidade de cada autoral: escrita, didática, indução, quantidade, longo prazo e encaixe julgados um a um; "
             "resposta não vazada; verso com consequência" + (f"; {'; '.join(probs[:5])}" if probs else ""), not probs)]


def _bloco_de(blocos, s):
    return next((i for i, b in enumerate(blocos) if s and int(b["laminas"][0]) <= s <= int(b["laminas"][-1])), None)


def passo_a_passo_pre(run, plan):
    """F-20261023-CLAUDE-02: “problema recorrente: não pensou sobre o que é a aula e nem seguiu o step by step com gates-hards”.
    Etapas E0–E5 registradas em ordem; cada bloco diz o que se aprende nele; todo card ligado ao mapa; o exemplo não supera o princípio
    que ilustra; nenhum bloco vira ficha técnica (até 3 cards por item 'aprender', salvo motivo)."""
    from nebli import etapa, ordem
    run = Path(run)
    probs = []
    falta, fora = etapa.ordem_ok(run, "E5")
    if falta or fora:
        probs.append(f"etapas {falta or ''} {('fora de ordem ' + str(fora)) if fora else ''} (nebli.etapa)".strip())
    probs += etapa.problemas_compreensao(run)
    d = _compreensao(run) or {}
    blocos = [b for b in d.get("blocos", []) if isinstance(b, dict)]
    comp = plan.get("compartilhados") or {}
    cards_de = {}
    for e in plan.get("entries", []):
        i = _bloco_de(blocos, ordem.slide(e.get("evid")))
        cards_de[i] = cards_de.get(i, 0) + (len(e.get("cards", [])) or 1)
    for k, v in comp.items():
        i = _bloco_de(blocos, ordem.slide(v.get("evid")))
        cards_de[i] = cards_de.get(i, 0) + v.get("n_cards", 1)
    for i, b in enumerate(blocos):
        n = cards_de.get(i, 0)
        apr = [x for x in b.get("aprender", []) if len(str(x).strip()) >= 15]
        if apr and n > 3 * len(apr) and len(str(b.get("motivo_volume", "")).strip()) < 60:
            probs.append(f"bloco {b['laminas']} com {n} cards para {len(apr)} itens a aprender (máx. 3 por item): ficha técnica, não a aula")
        if b.get("papel") == "exemplo" and b.get("ilustra"):
            j = _bloco_de(blocos, int(b["ilustra"]))
            if j is not None and n > max(1, cards_de.get(j, 0)) and len(str(b.get("motivo_exemplos", "")).strip()) < 60:
                probs.append(f"exemplo {b['laminas']} ({n} cards) supera o princípio que ilustra {blocos[j]['laminas']} ({cards_de.get(j, 0)})")
    m = _mapa(run) or {}
    alias = {f"ak{v.get('source_nid')}": f"sh-{k}" for k, v in comp.items() if v.get("source_nid")}
    no_mapa = {alias.get(k, k) for i in _itens(m) for k in i.get("cards", [])}
    todos = {e["key"] for e in plan.get("entries", [])} | {f"sh-{k}" for k in comp}
    soltos = sorted(todos - no_mapa)
    if soltos:
        probs.append(f"{len(soltos)} card(s) fora de qualquer item do mapa (lateral sem motivo): {soltos[:5]}")
    return [("[duro] passo a passo de verdade: etapas em ordem, o que aprender em cada bloco, todo card num item do mapa, exemplo ≤ princípio, "
             "sem ficha técnica" + (f"; {'; '.join(probs[:5])}" if probs else ""), not probs)]



def instalar_por_ultimo(run, plan):
    """F-20261104-CLAUDE-02: “a e7 tem que ser pré instalar … instalar é a última coisa”. Com pipeline ≥ 14, o recibo da instalação
    (receipt.json › at) é posterior ao registro da E7 em etapas.jsonl; sem recibo ou sem E7, reprova."""
    run = Path(run)
    if int(plan.get("pipeline_versao") or 1) < 14:
        return []
    try:
        at = json.loads((run / "receipt.json").read_text(encoding="utf-8")).get("at", "")
    except (OSError, ValueError):
        at = ""
    e7 = ""
    p = run / "etapas.jsonl"
    for l in (p.read_text(encoding="utf-8").splitlines() if p.exists() else []):
        try:
            x = json.loads(l)
        except ValueError:
            continue
        if x.get("etapa") == "E7":
            e7 = x.get("em", "")
    ok = bool(at and e7 and e7 < at)
    return [("[duro] v14: E7 registrada antes de instalar; instalar é a última mudança (F-20261104-CLAUDE-02)", ok)]


def passo_a_passo_pos(run, plan):
    """Revisão de verdade: E6 e E7 registradas; fidelidade com nota própria por bloco (≥ 80 caracteres, sem texto repetido) e os cards
    conferidos de cada bloco de conteúdo."""
    from nebli import etapa
    run = Path(run)
    probs = []
    falta, fora = etapa.ordem_ok(run, "E7")
    if falta or fora:
        probs.append(f"etapas {falta} {fora}")
    d = _compreensao(run) or {}
    fb = (d.get("fidelidade") or {}).get("blocos", [])
    notas = [str(x.get("nota", "")).strip() for x in fb]
    if len(set(notas)) < len(notas):
        probs.append("notas de fidelidade repetidas entre blocos: revisão genérica, não bloco a bloco")
    keys = {e["key"] for e in plan.get("entries", [])} | {f"sh-{k}" for k in (plan.get("compartilhados") or {})}
    conteudo = {tuple(b["laminas"]) for b in d.get("blocos", []) if b.get("papel") in ("principio", "exemplo")}
    for x in fb:
        if tuple(x.get("laminas", [])) in conteudo:
            if len(str(x.get("nota", "")).strip()) < 80 or not x.get("cards_conferidos") or not set(x["cards_conferidos"]) <= keys:
                probs.append(f"bloco {x.get('laminas')} sem nota própria (≥ 80) ou sem 'cards_conferidos' válidos")
    return [("[duro] revisão de verdade: E6–E7 registradas e fidelidade bloco a bloco com nota própria e cards conferidos"
             + (f"; {'; '.join(probs[:4])}" if probs else ""), not probs)]


def v7_pos(run, plan):
    """Depois de instalar: “cada autoral deve ser revisto no fim para boa escrita, cloze no local adequado, aprofundamento grande e negrito”."""
    run = Path(run)
    rev = (run / "REVISAO-AUTORAIS.md").read_text(encoding="utf-8") if (run / "REVISAO-AUTORAIS.md").exists() else ""
    sec = rev.split("## Revisão final no deck vivo", 1)[1] if "## Revisão final no deck vivo" in rev else ""
    falta = []
    for e in (e for e in plan.get("entries", []) if e.get("origin") == "Autoral"):
        l = next((l for l in sec.splitlines() if re.search(re.escape(e["key"]) + r"\b", l)), "")
        if not all(re.search(rf"{p}\s*:\s*\S", l, re.I) for p in ("escrita", "cloze", "aprofundamento", "negrito")):
            falta.append(e["key"])
    return [("[duro] revisão final de cada autoral no deck vivo (REVISAO-AUTORAIS.md › '## Revisão final no deck vivo': escrita, cloze, "
             "aprofundamento, negrito)" + (f": faltam {falta[:4]}" if falta else ""), bool(sec) and not falta)]


# ---------------------------------------------------------------------------------------------------------------
# F-20261015-CLAUDE-06 — pipeline AnKing-primeiro, gates duros. Davi: "criar autoral SÓ PARA LACUNAS REAIS […] em último
# do último caso (gate-hard nisso)"; "SEMPRE BUSCA EM TODOS ESSES DECKS DE REF EXTERNA - GATE HARD, UM DECK NÃO PODE
# TERMINAR SEM PASSAR POR TODOS ESSES GATES HARDS"; "pode puxar todos os irmãos, eu suspendo". Prova autoral por autoral
# de que nenhum acervo tinha o card e, desde F-20261016-CLAUDE-04, teto de autoral (MAX_AUTORAL; exceção até MAX_AUTORAL_EXCECAO).
PIPELINE_DESDE = 20261016
COB_COLS = ["chave", "conceito", "fonte_aula", "veredito", "lidos", "decora", "decisao"]
FONTE_AULA = re.compile(r"slide|l[âa]mina|prova|apostila|monitoria|transcri|exerc[íi]cio|palavras|gabarito|caso", re.I)


def pipeline_novo(run, plan):
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", Path(run).name)
    return plan.get("pipeline") == "anking-primeiro" or bool(m and int("".join(m.groups())) >= PIPELINE_DESDE)


def _norm(s):
    return re.sub(r"[^a-z0-9α-ω]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or "")).lower()).strip()


def _jsonl(path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


MAX_AUTORAL = 0.20          # F-20261016-CLAUDE-04: autoral é caso especial; acervos (AnKing e externos) têm prioridade máxima
MAX_AUTORAL_EXCECAO = 0.30  # teto absoluto, mesmo com AUTORAL_EXCECAO ("aula introdutória" não basta: a 03, com 68%, foi o excesso)
LEGADO_V2 = {"deck-aula-uc03-pt09-lesao-celular-v2-2026-10-15", "deck-aula-uc03-rd02-diagnostico-radiologico-v2-2026-10-16",
             "deck-aula-uc03-pt03-diagnostico-patologico-v2-2026-10-16"}  # entregues antes do teto


def escopo_basico(run, plan):
    """F-20261021-CLAUDE-01 (feedback do deck 58): (1) “isso é ciclo básico ou clínico?” = básico, declarado em escopo.json;
    (2) clínica lateral (ajuda, mas não é da aula) ≤ 7% dos cards, ≤ 5% se só ilustra princípios, salvo clínica como tema da aula
    (apostila e livro); (3) autoral com cloze único ≤ 50% dos autorais (excesso = escrita fraca, longe dos EXEMPLARES)."""
    run = Path(run)
    out = []
    path = run / "escopo.json"
    d = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    ciclo_ok = str(d.get("ciclo", "")).strip().lower() in ("básico", "basico") and len(str(d.get("justificativa", "")).strip()) >= 40
    entries = plan.get("entries", [])
    n = lambda e: len(e.get("cards", [])) or 1
    total = sum(n(e) for e in entries) + sum(v.get("n_cards", 1) for v in (plan.get("compartilhados") or {}).values())
    lat = set(d.get("clinica_lateral", []))
    desconhecidas = [k for k in lat if k not in {e["key"] for e in entries} and k not in (plan.get("compartilhados") or {}) and not str(k).startswith("sh-")]
    cl = sum(n(e) for e in entries if e["key"] in lat) + sum(v.get("n_cards", 1) for k, v in (plan.get("compartilhados") or {}).items() if f"sh-{k}" in lat)
    tema = bool(d.get("clinica_e_tema")) and len(str(d.get("motivo_tema", "")).strip()) >= 40
    teto = 1.0 if tema else 0.07  # F-20261022-CLAUDE-04: teto 7%; sem teto se a clínica é o tema da aula
    share = cl / max(1, total)
    lat_ok = share <= teto and not desconhecidas and "clinica_lateral" in d
    lat_msg = f"clínica lateral {share:.0%} (teto {teto:.0%}; sem teto só se a clínica é o tema, com motivo)" + (f"; chaves desconhecidas {desconhecidas[:3]}" if desconhecidas else "")
    DOENCA = re.compile(r"pênfigo|goodpasture|graves|miastenia|l[úu]pus|artrite|poliarterite|febre reum|anemia pernic|glomerulonefrite|diabetes|asma|rinite|anafilaxia|dermatite|trombocitopenia|anemia hemol|doença hemol|transfus|esclerose|hepatite|tuberculose|psor[ií]ase|crohn|vasculite", re.I)
    nd = sum(n(e) for e in entries if DOENCA.search(str(e.get("alvo", "")))) + sum(v.get("n_cards", 1) for v in (plan.get("compartilhados") or {}).values() if DOENCA.search(str(v.get("alvo", ""))))
    out.append((f"[duro] ciclo básico (escopo.json: básico + justificativa; {lat_msg}; doenças no alvo {nd/max(1, total):.0%}, máx. 10%: mecanismo geral, não lista de doenças)",
                bool(ciclo_ok and lat_ok and nd / max(1, total) <= 0.10)))
    aut = [e for e in entries if e.get("origin") == "Autoral"]
    unico = [e for e in aut if len(e.get("cards", [])) <= 1]
    return out


def _provas_ausentes_autorizadas(run, escopo):
    """Aceita ausência real e autorizada; não substitui questões disponíveis por dispensa."""
    path = Path(run) / "fontes-decl.json"
    fontes = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    provas = (fontes.get("familias") or {}).get("provas")
    autorizacao = escopo.get("provas_ausentes", {})
    return (isinstance(provas, dict) and provas.get("estado") == "não localizada"
            and len(str(provas.get("busca", "")).strip()) >= 30
            and len(str(provas.get("impacto", "")).strip()) >= 30
            and isinstance(autorizacao, dict)
            and len(str(autorizacao.get("autorizado_por", "")).strip()) >= 30
            and not list((Path(run) / "fontes").glob("provas*")))


def linha_e_provas(run, plan):
    """F-20261021-CLAUDE-02: (1) todas as fontes (aula, prova, bibliografia, apostila) alimentam cards declarados em escopo.json;
    (2) o deck explica a aula numa linha lógica, com progressão do mecanismo (passos em ordem, cada um com cards, na ordem do deck);
    (3) calibrado com as provas: toda questão não-eco do índice da aula liga a cards ou tem motivo de ficar fora."""
    run = Path(run)
    path = run / "escopo.json"
    d = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    entries = {e["key"]: e for e in plan.get("entries", [])}
    comp = plan.get("compartilhados") or {}
    alias = {f"ak{v.get('source_nid')}": f"sh-{k}" for k, v in comp.items() if v.get("source_nid")}  # card compartilhado também por ak<nid original>
    def ordem(k):
        k = alias.get(k, k)
        if k in entries:
            return int(entries[k].get("order", 0))
        m = re.search(r"(\d+)$", str((comp.get(str(k)[3:]) or {}).get("ordem_tag", "")))
        return int(m.group(1)) if m else None
    valido = lambda k: k in entries or (alias.get(k, k).startswith("sh-") and alias.get(k, k)[3:] in comp)
    out = []
    uso = d.get("uso_das_fontes", {})
    provas_ausentes = _provas_ausentes_autorizadas(run, d)
    faltam = [f for f in ("aula", "prova", "bibliografia", "apostila")
              if not (f == "prova" and provas_ausentes)
              if not (isinstance(uso.get(f), list) and uso[f] and all(valido(k) for k in uso[f]))]
    out.append((f"[duro] fontes usadas nos cards (aula, prova, bibliografia, apostila), cada uma com cards válidos em escopo.json 'uso_das_fontes'" +
                (f": faltam {faltam}" if faltam else ""), not faltam))
    passos = d.get("linha_logica", [])
    ok = isinstance(passos, list) and len(passos) >= 4
    pos = []
    for p_ in passos if ok else []:
        ks = p_.get("cards") if isinstance(p_, dict) else None
        if not (isinstance(ks, list) and ks and all(valido(k) for k in ks) and len(str(p_.get("passo", "")).strip()) >= 25):
            ok = False
            break
        pos.append(min(o for o in (ordem(k) for k in ks) if o is not None) if any(ordem(k) is not None for k in ks) else None)
    ok = ok and None not in pos and pos == sorted(pos)
    mecan = sum(1 for p_ in passos if isinstance(p_, dict) and p_.get("mecanismo") is True) if ok else 0
    out.append((f"[duro] linha lógica: a aula explicada em ≥4 passos encadeados (causa→efeito), cada um com cards, em ordem no deck; {mecan} passos de mecanismo (mín. 3)",
                ok and mecan >= 3))
    hist_ok = len(str(d.get("historia", "")).strip()) >= 200 and isinstance(passos, list) and all(
        isinstance(p_, dict) and (i == len(passos) - 1 or len(str(p_.get("liga_ao_proximo", "")).strip()) >= 20) for i, p_ in enumerate(passos))
    conex = d.get("cards_de_conexao", [])
    # F-20261109-CLAUDE-01: em neuroanatomia o IO do Kenhub é a maioria (decorar estruturas); identificações não entram na conta de proporção
    _io = lambda v: "Nome PT" in (v.get("fields") or {}) or v.get("kind") == "kenhub"
    total = sum(len(e.get("cards", [])) or 1 for e in entries.values() if not _io(e)) + sum(v.get("n_cards", 1) for v in comp.values() if not _io(v))
    ncon = sum((len(entries[k].get("cards", [])) or 1) for k in conex if k in entries) if isinstance(conex, list) else 0
    no_passo = {k for p_ in passos if isinstance(p_, dict) for k in p_.get("cards", [])} if isinstance(passos, list) else set()
    con_ok = (isinstance(conex, list) and len(conex) >= 2 and all(k in entries and entries[k].get("origin") == "Autoral" and k in no_passo for k in conex)
              and 0.02 <= ncon / max(1, total) <= 0.10)
    out.append((f"[duro] o deck conta uma história: 'historia' (≥200 caracteres), 'liga_ao_proximo' em cada passo e cards de conexão autorais (2–10%, hoje {ncon}/{total}) dentro dos passos",
                bool(hist_ok and con_ok)))
    arquivos = sorted((run / "fontes").glob("provas*"))
    texto = "\n".join(a.read_text(encoding="utf-8", errors="ignore") for a in arquivos)
    ids, eco = [], set()
    for m in re.finditer(r"^── \[([^\]]+)\] (\S+)([^\n]*)", texto, re.M):
        i = f"{m.group(1).strip()} {m.group(2)}"
        ids.append(i)
        if "[eco" in m.group(3):
            eco.add(i)
    ids = list(dict.fromkeys(ids))
    reg = {str(x.get("id")): x for x in d.get("provas", []) if isinstance(x, dict)}
    pend = []
    for i in ids:
        r = reg.get(i)
        if r is None:
            if i in eco:
                continue
            pend.append(i); continue
        if r.get("cards"):
            if not all(valido(k) for k in r["cards"]):
                pend.append(i)
        elif len(str(r.get("fora", "")).strip()) < 30:
            pend.append(i)
    out.append((f"[duro] calibrado com as provas: {len(ids)} questões do índice, cada uma (menos ecos) com cards ou 'fora' justificado em escopo.json 'provas'" +
                ("; provas não disponíveis, busca e autorização documentadas; sem inferir recorrência" if provas_ausentes else "") +
                (f"; pendentes {pend[:4]}" if pend else ""), (bool(ids) or provas_ausentes) and not pend))
    return out


def aprendizados_copiados(run, aps):
    """F-20261112-CLAUDE-03: leitura feita noutra conversa não vale. Os aprendizados desta corrida são escritos por quem leu agora:
    um aprendizado idêntico ao de outra corrida (exemplares-lidos.json de arquivos-trabalho/*) é cópia e reprova."""
    raiz = Path(__file__).resolve().parent.parent / "arquivos-trabalho"
    norm = lambda x: re.sub(r"\s+", " ", str(x)).strip().lower()
    meus = {norm(x) for v in (aps or {}).values() for x in (v or []) if len(norm(x)) >= 50}
    outros = set()
    for f in raiz.glob("*/exemplares-lidos.json"):
        if f.parent.resolve() == Path(run).resolve():
            continue
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for chave in ("leitura_aprendizados", "guias_aprendizados"):
            v = d.get(chave)
            if isinstance(v, dict):
                outros |= {norm(x) for xs in v.values() for x in (xs or [])}
    copiados = sorted(meus & outros)
    return [f"aprendizado copiado de outra corrida: '{c[:60]}…'" for c in copiados[:3]]


def modelos_por_tipo(txt=None):
    """{'T1': {nid,…}, …}: os **Modelo <nid>** de cada seção §Tn da Parte D do MODELOS-AUTORAL.md (só cards elogiados por Davi)."""
    if txt is None:
        mod = Path(__file__).resolve().parents[1] / "flashcards" / "projeto" / "MODELOS-AUTORAL.md"
        txt = mod.read_text(encoding="utf-8") if mod.exists() else ""
    out = {}
    for m in re.finditer(r"^## §(T\d)\b(.*?)(?=^## |^# |\Z)", txt, re.S | re.M):
        out[m.group(1)] = set(re.findall(r"\*\*Modelo (\d{13})", m.group(2)))
    return out


def modelos_citados(run, plan):
    """F-20261112-CLAUDE-03 (“cada autoral é filho de um modelo já consolidado que eu já elogiei; modelos por tipo de card”).
    Em corrida v19 cada autoral do plano tem, na sua linha do REVISAO-AUTORAIS.md: `tipo: T<n>`; `MODELO <nid>` que é um **Modelo**
    da seção §T<n> do MODELOS-AUTORAL.md vigente; `ANTI <nid>` que é um **Anti** do arquivo; os trechos literais `modelo: "…"` e
    `anti: "…"` (≥ 30 caracteres, presentes no arquivo); `semelhança:` e `adaptação:` preenchidos. Prova de que o arquivo foi aberto
    nesta corrida e de que o autoral herdou a estrutura de um card que Davi aprovou."""
    if int(plan.get("pipeline_versao") or 1) < 19:
        return []
    run = Path(run)
    mod = Path(__file__).resolve().parents[1] / "flashcards" / "projeto" / "MODELOS-AUTORAL.md"
    txt = mod.read_text(encoding="utf-8") if mod.exists() else ""
    tipos = modelos_por_tipo(txt)
    an = set(re.findall(r"\*\*Anti (\d{13})", txt))
    flat = re.sub(r"\s+", " ", txt)
    rev = (run / "REVISAO-AUTORAIS.md").read_text(encoding="utf-8") if (run / "REVISAO-AUTORAIS.md").exists() else ""
    ruins = []
    for e in [e for e in plan.get("entries", []) if e.get("origin") == "Autoral"]:
        linha = next((l for l in rev.splitlines() if re.search(re.escape(e["key"]) + r"\b.*par:", l)), "")
        t = re.search(r"tipo:\s*(T\d)", linha)
        m_mo = re.search(r"MODELO\s+(\d{13})", linha); m_an = re.search(r"ANTI\s+(\d{13})", linha)
        q_mo = re.search(r'modelo:\s*"([^"]{30,})"', linha); q_an = re.search(r'anti:\s*"([^"]{30,})"', linha)
        sem = re.search(r"semelhan[çc]a:\s*(.{15,}?)(?:—|;|$)", linha); ada = re.search(r"adapta[çc][ãa]o:\s*(.{15,}?)(?:—|;|$)", linha)
        falta = []
        if not (t and m_mo and m_mo.group(1) in tipos.get(t.group(1), set())):
            falta.append("tipo/MODELO fora da seção do tipo")
        if not (m_an and m_an.group(1) in an):
            falta.append("ANTI")
        if not (q_mo and q_an and re.sub(r"\s+", " ", q_mo.group(1)) in flat and re.sub(r"\s+", " ", q_an.group(1)) in flat):
            falta.append("trechos literais")
        if not (sem and ada):
            falta.append("semelhança/adaptação")
        if falta:
            ruins.append(f"{e['key']} ({', '.join(falta)})")
    return [("[duro] cada autoral é filho de um Modelo elogiado do seu tipo no MODELOS-AUTORAL.md (tipo: Tn, MODELO <nid>, ANTI <nid>, "
             "trechos literais, semelhança e adaptação; F-20261112-CLAUDE-03)" + (f": {ruins[:4]}" if ruins else ""), not ruins)]


def exemplares_lidos(run):
    """F-20261021-CLAUDE-06 + F-20261023-CLAUDE-02/03: ler o GUIA_CARDS.md (exemplares, anti-exemplares com o processo de ajuste e a
    análise de cada um) é gate duro. `exemplares-lidos.json` guarda o sha256 do guia vigente (relido nesta corrida) e ≥ 5 aprendizados
    concretos; o guia não pode ter item sem análise. Corridas anteriores ao guia (chaves antigas) passam como legado."""
    import hashlib
    base = Path(__file__).resolve().parent.parent / "flashcards" / "projeto"
    path = Path(run) / "exemplares-lidos.json"
    d = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    apr = isinstance(d.get("aprendizados"), list) and sum(1 for x in d["aprendizados"] if len(str(x).strip()) >= 50) >= 5
    guia = base / "GUIA_CARDS.md"
    if "guia_sha256" not in d and d.get("exemplares_sha256"):
        return [("EXEMPLARES/ANTI-EXEMPLARES lidos (corrida anterior ao GUIA_CARDS.md, legado)", bool(apr))]
    txt = guia.read_text(encoding="utf-8") if guia.exists() else ""
    from nebli import etapa as _etapa
    if _etapa.versao(Path(run)) >= 10:
        # GUIA-1 (31/10): "O histórico completo, nota a nota, fica em GUIA_CARDS.md (consulta, não leitura obrigatória)". Em v10+ a leitura
        # obrigatória são os quatro guias e LEITURA_OBRIGATORIA (abaixo); do GUIA_CARDS vale só não ter item sem análise e os aprendizados.
        ok = guia.exists() and apr and "SEM ANÁLISE" not in txt
        out = [("[duro] GUIA_CARDS.md (consulta em v10+): ≥ 5 aprendizados registrados e nenhum item sem análise", bool(ok))]
    else:
        ok = guia.exists() and d.get("guia_sha256") == hashlib.sha256(guia.read_bytes()).hexdigest() and apr and "SEM ANÁLISE" not in txt
        out = [("[duro] GUIA_CARDS.md lido nesta corrida (exemplares-lidos.json: sha256 vigente + ≥ 5 aprendizados; nenhum item sem análise)", bool(ok))]
    # F-20261029-CLAUDE-01 (Davi: "leia sempre o guia cards inteiro, é das coisas mais importantes" / "transforma em 3 arquivos mais
    # direcionados"): em corrida v9 a leitura obrigatória são os três guias curtos (regras, exemplares, anti-exemplares), INTEIROS e na
    # versão vigente: `guias_sha256` com o sha256 de cada arquivo + ≥ 2 aprendizados de ≥ 50 caracteres por guia (`guias_aprendizados`).
    from nebli import etapa as _etapa
    if _etapa.versao(Path(run)) >= 9:
        lidos = d.get("guias_sha256") if isinstance(d.get("guias_sha256"), dict) else {}
        aps = d.get("guias_aprendizados") if isinstance(d.get("guias_aprendizados"), dict) else {}
        pend = []
        for nome in GUIAS:
            p = base / nome
            if not p.exists():
                pend.append(f"{nome} ausente"); continue
            if lidos.get(nome) != hashlib.sha256(p.read_bytes()).hexdigest():
                pend.append(f"{nome} não lido na versão vigente")
            if sum(1 for x in aps.get(nome, []) if len(str(x).strip()) >= 50) < 2:
                pend.append(f"{nome}: < 2 aprendizados")
        out.append(("[duro] os três guias lidos INTEIROS na versão vigente (exemplares-lidos.json › guias_sha256 e guias_aprendizados)"
                    + (f": {pend[:3]}" if pend else ""), not pend))
    # F-20261029-CLAUDE-03 (Davi: “coloca como gate-hard ler os exemplares, anti-exemplares e mais coisas que tiver nos arquivos e forem
    # importantes para o padrão de qualidade alta”): em corrida v10 a leitura obrigatória é LEITURA_OBRIGATORIA inteira (guias de card,
    # guia de compreensão da aula com seus exemplares e anti-exemplares de deck, MEMORY, pipeline, rubrica do revisor e calibração de
    # Davi), cada arquivo com sha256 vigente e ≥ 2 aprendizados; e `feedbacks_lidos_ate` = o F-id mais recente das FEEDBACKS.
    if _etapa.versao(Path(run)) >= 10:
        raiz = Path(__file__).resolve().parent.parent
        lidos = d.get("leitura_sha256") if isinstance(d.get("leitura_sha256"), dict) else {}
        aps = d.get("leitura_aprendizados") if isinstance(d.get("leitura_aprendizados"), dict) else {}
        pend = []
        for rel in LEITURA_OBRIGATORIA:
            p = raiz / rel
            if not p.exists():
                pend.append(f"{rel} ausente"); continue
            if lidos.get(rel) != hashlib.sha256(p.read_bytes()).hexdigest():
                pend.append(f"{rel} não lido na versão vigente")
            if sum(1 for x in aps.get(rel, []) if len(str(x).strip()) >= 50) < 2:
                pend.append(f"{rel}: < 2 aprendizados")
        if _etapa.versao(Path(run)) >= 19:  # F-20261112-CLAUDE-03: “TIRA ISSO DE PODER PULAR ESSA LEITURA PQ OUTRA CONVERSA LEU”
            pend += aprendizados_copiados(run, aps)
        ultimo = ultimo_feedback()
        if not ultimo or d.get("feedbacks_lidos_ate") != ultimo:
            pend.append(f"feedbacks_lidos_ate ≠ {ultimo} (ler as FEEDBACKS novas até a mais recente)")
        out.append((f"[duro] leitura obrigatória INTEIRA na versão vigente: {len(LEITURA_OBRIGATORIA)} arquivos + FEEDBACKS até a mais "
                    "recente (exemplares-lidos.json › leitura_sha256, leitura_aprendizados, feedbacks_lidos_ate; F-20261029-CLAUDE-03)"
                    + (f": {pend[:3]}" if pend else ""), not pend))
    return out


# F-20261112-CLAUDE-03: os exemplares e anti-exemplares que guiam o autoral ficam num arquivo curto, lido INTEIRO em toda conversa
# (MODELOS-AUTORAL.md); GUIA-2/GUIA-3 viram histórico de consulta (continuam gerados e usados pela rodada de comentários).
GUIAS = ("GUIA-1-REGRAS.md", "MODELOS-AUTORAL.md")
LEITURA_OBRIGATORIA = tuple(f"flashcards/projeto/{g}" for g in GUIAS) + (
    "flashcards/projeto/GUIA-4-AULA.md",  # compreensão da aula: exemplares e anti-exemplares de DECK inteiro
    "MEMORY.md",
    "flashcards/projeto/EXECUCAO-DECK-AULA.md",
    "config/revisor-autorais.md",
    "flashcards/projeto/CALIBRACAO-QUALIDADE-2026-10-25.md",
)


def ultimo_feedback():
    """O F-id mais recente das FEEDBACKS (maior data; empate, maior número)."""
    p = Path(__file__).resolve().parent.parent / "flashcards" / "projeto" / "FEEDBACKS.md"
    ids = set(re.findall(r"F-(\d{8})-([A-Z]+)-(\d{2})", p.read_text(encoding="utf-8"))) if p.exists() else set()
    return max((f"F-{a}-{b}-{c}" for a, b, c in ids), key=lambda s: (s[2:10], int(s[-2:]), s), default="")  # empate de data e número: desempate pela string (determinístico)


def exemplo_da_aula(run, plan):
    """F-20261029-CLAUDE-03: “VIROU UM DECK DE HEPATITE, MAS ISSO ERA SÓ PARA ILUSTRAR / O COMEÇO DA AULA É MAIS IMPORTANTE”.
    (1) bloco que o slide chama de exemplo está como exemplo (nebli.etapa.problemas_exemplo_da_aula); (2) cada card de bloco de exemplo
    está em `principios_ilustrados` (carrega um princípio geral, não um fato da doença); (3) peso: os blocos de princípio (o começo da
    aula) têm mais cards que os de exemplo — sem exceção por motivo."""
    from nebli import etapa, ordem
    probs = etapa.problemas_exemplo_da_aula(Path(run))
    d = _compreensao(run) or {}
    blocos = [b for b in d.get("blocos", []) if isinstance(b, dict)]
    comp = plan.get("compartilhados") or {}
    chaves = {}
    for e in plan.get("entries", []):
        chaves.setdefault(_bloco_de(blocos, ordem.slide(e.get("evid"))), []).append((e["key"], len(e.get("cards", [])) or 1))
    for k, v in comp.items():
        chaves.setdefault(_bloco_de(blocos, ordem.slide(v.get("evid"))), []).append((f"sh-{k}", v.get("n_cards", 1)))
    n_pr = n_ex = 0
    for i, b in enumerate(blocos):
        cs = chaves.get(i, [])
        if b.get("papel") == "principio":
            n_pr += sum(n for _, n in cs)
        elif b.get("papel") == "exemplo":
            n_ex += sum(n for _, n in cs)
            decl = {k for p in b.get("principios_ilustrados", []) if isinstance(p, dict) for k in p.get("cards", [])}
            sem = [k for k, _ in cs if k not in decl]
            if sem:
                probs.append(f"exemplo {b['laminas']}: cards sem princípio ilustrado {sem[:4]}")
    if n_ex and n_pr <= n_ex:
        probs.append(f"blocos de exemplo com {n_ex} cards ≥ blocos de princípio com {n_pr}: o deck virou o exemplo")
    if not plan.get("entries"):
        probs.append("plano vazio")
    return [("[duro] exemplo do professor é exemplo, cada card dele carrega um princípio geral e o começo da aula pesa mais "
             f"(princípio {n_pr} × exemplo {n_ex} cards; F-20261029-CLAUDE-03)" + (f"; {'; '.join(probs[:4])}" if probs else ""), not probs)]


def cobertura_anking(run, plan):
    from nebli import semantica
    run = Path(run)
    out = []
    entries = plan.get("entries", [])
    keys = {e["key"]: e for e in entries}
    autorais = [e for e in entries if e.get("origin") == "Autoral"]
    # Rota (a): palavra-chave em AnKing e externos (nebli.busca_acervos)
    kw = run / "busca" / "anking.txt"
    kwtxt = kw.read_text(encoding="utf-8") if kw.exists() else ""
    out.append(("[duro] rota (a) palavra-chave em AnKing E Referências Externas (busca/anking.txt)",
                "| AnKing |" in kwtxt and "| Externos |" in kwtxt))
    # Rota (b): seções de recurso lidas inteiras
    sec = _jsonl(run / "busca" / "secoes.jsonl")
    out.append(("[duro] rota (b) seções de recurso do AnKing lidas (busca/secoes.jsonl)" + (f": {len(sec)}" if sec else ""),
                bool(sec) and all((run / x["arquivo"]).exists() for x in sec)))
    # Rota (c): significado, em TODOS os acervos
    sem = _jsonl(run / "busca" / "semantica.jsonl")
    todos = set(semantica.ACERVOS)
    if int(plan.get("pipeline_versao") or 1) >= 2:  # F-20261016-CLAUDE-03: também os decks NEBLI vivos (sem repetir entre aulas)
        todos = todos | {"NEBLI-vivo"}
    falta_acervo = [x["chave"] for x in sem if not todos <= set(x.get("acervos", []))]
    out.append(("[duro] rota (c) busca por significado em todos os acervos (AnKing + cada deck de Referências Externas)"
                + (f": consultas sem algum acervo {falta_acervo[:3]}" if falta_acervo else ""), bool(sem) and not falta_acervo))
    # Matriz de cobertura
    cob_path = run / "busca" / "cobertura.tsv"
    rows = {}
    if cob_path.exists():
        lines = [l.split("\t") for l in cob_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        if lines and [c.strip() for c in lines[0]] == COB_COLS:
            rows = {r[0].strip(): dict(zip(COB_COLS, [c.strip() for c in r] + [""] * 7)) for r in lines[1:]}
    out.append(("[duro] busca/cobertura.tsv com cabeçalho " + "|".join(COB_COLS), bool(rows)))
    sem_linha = [k for k in keys if k not in rows]
    out.append(("[duro] todo card do plano tem linha na matriz de cobertura" + (f": faltam {sem_linha[:4]}" if sem_linha else ""),
                bool(rows) and not sem_linha))
    vered = [k for k, r in rows.items() if r["veredito"] not in ("coberto", "parcial", "lacuna")]
    out.append(("[duro] veredito coberto|parcial|lacuna em cada linha" + (f": {vered[:4]}" if vered else ""), bool(rows) and not vered))
    # Autoral: só lacuna/parcial, com prova da busca, fonte da aula e cloze no nome decorado
    vistos = {}
    for x in sem:
        vistos.setdefault(x["chave"], set()).update(str(t["nid"]) for t in x.get("top", []))
    ruins = {}
    for e in autorais:
        k = e["key"]; r = rows.get(k); prob = []
        if not r:
            prob.append("sem linha")
        else:
            if r["veredito"] not in ("lacuna", "parcial"):
                prob.append("veredito não é lacuna/parcial")
            if k not in vistos:
                prob.append("sem busca por significado com esta chave")
            lidos = re.findall(r"\d{10,}", r["lidos"])
            if len(lidos) < 3 or not set(lidos) <= vistos.get(k, set()):
                prob.append("menos de 3 candidatos lidos da busca desta chave")
            if not FONTE_AULA.search(r["fonte_aula"]):
                prob.append("fonte da aula ausente (livro sozinho não origina autoral)")
            clozes = [_norm(c) for c in re.findall(r"\{\{c\d+::(.*?)(?:::[^}]*)?\}\}", e.get("fields", {}).get("Text", ""))]
            if not r["decora"] or _norm(r["decora"]) not in clozes:
                prob.append("'decora' não é a resposta de um cloze")
            if len(r["decisao"]) < 25:
                prob.append("decisão sem motivo de os candidatos não servirem")
        if prob:
            ruins[k] = prob
    out.append((f"[duro] cada autoral ({len(autorais)}) prova lacuna: busca nos 3 caminhos, 3+ candidatos lidos, fonte da aula, cloze no nome decorado"
                + (f": {dict(list(ruins.items())[:3])}" if ruins else ""), not ruins))
    # Rechecagem dos autorais contra as referências boas e ruins; decisão
    # explícita sobre organizadores, como Davi pediu nos comentários de 20/10.
    rev = run / "REVISAO-AUTORAIS.md"
    rtxt = rev.read_text(encoding="utf-8") if rev.exists() else ""
    sem_rev = [e["key"] for e in autorais if not re.search(re.escape(e["key"]) + r".*par:", rtxt)]
    out.append(("[duro] REVISAO-AUTORAIS.md: cada autoral relido contra EXEMPLARES e ANTI-EXEMPLARES ('<chave> … par: …')"
                + (f": faltam {sem_rev[:4]}" if sem_rev else ""), not autorais or (rev.exists() and not sem_rev)))
    org_decidido = bool(re.search(r"(?im)^Organizadores necessários:\s*(sim|não)\s*[—:-]\s*\S+", rtxt))
    out.append(("[duro] revisão final responde 'Organizadores necessários: sim|não — motivo'", org_decidido))
    # Irmãos: nota de acervo entra com todos os clozes (Davi suspende)
    irm = []
    for e in entries:
        if e.get("origin") != "Autoral" and e.get("manter") and e.get("fields", {}).get("Text"):
            n = {int(x) for x in re.findall(r"\{\{c(\d+)::", e["fields"]["Text"])}
            if n and n != {c["n"] for c in e.get("cards", [])}:
                irm.append(e["key"])
    out.append(("[duro] notas de acervo com todos os irmãos (clozes) incluídos" + (f": {irm[:4]}" if irm else ""), not irm))
    # F-20261016-CLAUDE-08 (refação): autoral antigo da própria aula mantido por sh() (sem source::nid e no deck da aula) conta como autoral,
    # e todo compartilhado conta no total de cards do deck; corridas antigas sem "n_cards" no plano seguem a conta só das entradas.
    shs = [v for v in (plan.get("compartilhados") or {}).values() if "n_cards" in v]
    au_sh = sum(v["n_cards"] for v in shs if not v.get("source_nid") and v.get("deck_proprio"))
    share = (sum(len(e.get("cards", [])) or 1 for e in autorais) + au_sh) / max(1, sum(len(e.get("cards", [])) or 1 for e in entries) + sum(v["n_cards"] for v in shs))
    # F-20261016-CLAUDE-04: "excesso de autoral… só para casos especiais; no geral, sempre decks outros, AnKing e os outros, prioridade máxima (gate-hard)"
    exc = str(plan.get("autoral_excecao") or "").strip()
    versao = int(plan.get("pipeline_versao") or 1)
    if run.name not in LEGADO_V2:
        out.append(("[duro] PIPELINE_VERSAO ≥ 4 (teto de autoral + todo AnKing das seções da aula) em toda corrida nova", versao >= 4))
    if versao >= 3 and run.name not in LEGADO_V2:
        _mapa_ok = _autorais_no_mapa(run, plan)
        ok = share <= MAX_AUTORAL or (len(exc) >= 80 and (share <= MAX_AUTORAL_EXCECAO or _mapa_ok))  # F-20261022-CLAUDE-04
        if versao < 9 and _novo_06(run, plan):  # F-20261022-CLAUDE-06: “pode tirar limite de autoral” — vale só a prova de lacuna em todos os acervos
            out.append((f"autoral = {share:.0%} dos cards, sem teto (F-20261022-CLAUDE-06); cada autoral prova lacuna em AnKing e em todas as Referências Externas", True))
            ok = None
        if versao >= 9:
            # F-20261029-CLAUDE-02 (Davi: "avalia se a aula toda tá coberta, que é mais importante que o teto de 30%"): o teto nunca
            # corta conteúdo; acima de 30% vale com AUTORAL_EXCECAO fundamentada e todo autoral ligado a um item do mapa da aula.
            ok = share <= MAX_AUTORAL or (len(exc) >= 80 and (share <= MAX_AUTORAL_EXCECAO or _mapa_ok))
        if ok is not None:
            out.append((f"[duro] autoral = {share:.0%} dos cards: até {MAX_AUTORAL:.0%}; até {MAX_AUTORAL_EXCECAO:.0%} só com AUTORAL_EXCECAO (≥ 80 caracteres); acima, só com todo autoral ligado ao mapa-de-profundidade"
                        + (" — exceção declarada" if share > MAX_AUTORAL and ok else ""), ok))
    else:
        out.append((f"autoral = {share:.0%} dos cards (corrida legada, entregue antes do teto)", True))
    # F-20261016-CLAUDE-06: “se tiver um card anking daquele conteúdo, pode entrar, sem limite de quantos, quanto mais melhor, se
    # realmente for da aula. Só cuidado para não ir para outros conteúdos / deck não tem limite de cards”. Cada seção de recurso que a
    # corrida declara como do conteúdo da aula (SECOES_DA_AULA) tem TODA nota no deck (ak, ou sh de cópia NEBLI) ou em EXCLUIDOS.
    if versao >= 4 and run.name not in LEGADO_V2:
        secs = plan.get("secoes_da_aula") or []
        dentro = {str(e.get("src")) for e in entries if e.get("src")}
        dentro |= {str(v.get("source_nid")) for v in (plan.get("compartilhados") or {}).values() if v.get("source_nid")}
        fora = {str(x["nid"]) for x in plan.get("excluidos", []) if str(x.get("motivo", "")).strip()}
        faltam = []
        for s in secs:
            f = run / "busca" / "secoes" / s
            nids = re.findall(r"(?m)^(\d{13})\b", f.read_text(encoding="utf-8")) if f.exists() else ["arquivo-ausente:" + s]
            faltam += [n for n in nids if n not in dentro and n not in fora]
        # v7 (F-20261023-CLAUDE-02): aula de princípio geral pode não ter seção de recurso do seu assunto; então SECOES_DA_AULA fica
        # vazia com SECOES_MOTIVO (≥ 60 caracteres) e entra só o AnKing que responde a um item 'aprender' (gate passo_a_passo).
        sem_secao = versao >= 7 and not secs and len(str(plan.get("secoes_motivo", "")).strip()) >= 60
        # v12 (F-20261101-CLAUDE-01, "entra se ensina"): toda nota das seções é decidida; a que não ensina o princípio da aula
        # vai para EXCLUIDOS com motivo, sem ser obrigada a entrar.
        out.append((f"[duro] todo AnKing das seções da aula ({len(secs)}) decidido: no deck se ensina o princípio da aula, senão em EXCLUIDOS com motivo"
                    + (" — aula de princípio geral sem seção própria (SECOES_MOTIVO)" if sem_secao else "")
                    + (f": faltam {sorted(set(faltam))[:6]}" if faltam else ""), (bool(secs) or sem_secao) and not faltam))
    return out


# F-20261029-CLAUDE-04 (UC19): “deck-prova de farmáco independente das minhas aulas, mas cobrindo tudo da apostila e tudo dos
# materiais extras”, “vou querer principalmente anking” e “realmente cobrindo tudo e um pouco mais”. Modo prova (MODO = "prova").
MOTIVOS_FORA_MATRIZ = ("eco", "fora-do-escopo", "calculo-sem-conceito")
# lote-N: a nota entra noutro lote do mesmo deck-prova (a rodada final confere); outra-uc: fisiologia/bioquímica sem princípio farmacológico
MOTIVOS_EXCLUIDO_PROVA = re.compile(r"^(duplica \d{13}|clinico-especifico|autonomico|toxicologia-especifica|lote-[123]|outra-uc)\b")
MAX_AUTORAL_PROVA = 0.20
CYP_SOLTO = re.compile(r"^[\w.' -]{2,40}? (is|are) an? ?(\(n\) )?(potent )?(inducer|inhibitor)s? of (cytochrome ?P-?450|CYP-?450)( and thus may have many drug interactions)?$"
                       r"|^[\w.' -]{2,40}? (induces|inhibits|inhibit) cytochrome ?P-?450$|^(chronic|acute) alcohol use leads to (induction|inhibition) of CYP-?450$", re.I)


def _frente_simples(e):
    t = (e.get("fields") or {}).get("Text", "")
    t = re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", t)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip(" .")


def deck_prova(run, plan):
    from nebli import base_prova
    run = Path(run)
    out = []
    entries = plan.get("entries", [])
    comp = plan.get("compartilhados") or {}
    keys = {e["key"] for e in entries} | {f"sh-{k}" for k in comp}  # nota reaproveitada (sh-) também é card do deck
    no_deck = {str(e.get("src")) for e in entries if e.get("src")} | {str(v.get("source_nid")) for v in comp.values() if v.get("source_nid")}
    # (1) base da prova: excertos literais, toda fonte base usada, lâmina só com motivo
    pb = base_prova.conferir(run)
    out.append(("[duro] deck-prova: base da prova com excertos literais de toda fonte base (lâmina só com motivo)"
                + (f": {pb[:3]}" if pb else ""), not pb))
    # (2) tudo: toda linha da matriz (itens e questões) tem card do plano ou 'fora' com motivo da lista fechada
    try:
        m = json.loads((run / "matriz-prova.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        m = {}
    linhas = [x for x in m.get("linhas", []) if isinstance(x, dict)]
    fontes_txt = {}
    probs, questoes = [], 0
    for x in linhas:
        f = x.get("fonte", "")
        if f not in fontes_txt:
            try:
                with __import__("fitz").open(run / f) as d:
                    fontes_txt[f] = base_prova.norm(" ".join(p.get_text() for p in d))
            except Exception:
                fontes_txt[f] = ""
        if len(base_prova.norm(x.get("trecho", ""))) < 15 or base_prova.norm(x.get("trecho", "")) not in fontes_txt[f]:
            probs.append(f"{x.get('id')}: trecho não é literal de {f}")
        cs = [c for c in x.get("cards", []) if c in keys]
        fora = str(x.get("fora", ""))
        if x.get("cards") and len(cs) != len(x["cards"]):
            probs.append(f"{x.get('id')}: cards fora do plano {sorted(set(x['cards']) - keys)[:3]}")
        if not cs and not (fora in MOTIVOS_FORA_MATRIZ and len(str(x.get("porque", "")).strip()) >= 20):
            probs.append(f"{x.get('id')}: sem card nem 'fora' ({'/'.join(MOTIVOS_FORA_MATRIZ)}) com porquê")
        questoes += x.get("tipo") == "questao"
    decl = m.get("questoes_por_fonte") or {}
    for f, n in decl.items():
        k = sum(1 for x in linhas if x.get("tipo") == "questao" and x.get("fonte") == f)
        if k != int(n):
            probs.append(f"{f}: {k} questões na matriz, {n} declaradas")
    out.append((f"[duro] deck-prova cobre tudo: {len(linhas)} linhas da matriz ({questoes} questões) com card ou fora justificado"
                + (f": {probs[:4]}" if probs else ""), bool(linhas) and bool(decl) and not probs))
    # (3) um pouco mais: nota das seções de farmacologia geral só sai por motivo da lista fechada (o AnKing de princípio geral entra)
    ruins = [f"{x['nid']}: {str(x.get('motivo', ''))[:40]}" for x in plan.get("excluidos", [])
             if not MOTIVOS_EXCLUIDO_PROVA.match(str(x.get("motivo", "")).strip())]
    dup = [x["nid"] for x in plan.get("excluidos", []) if str(x.get("motivo", "")).startswith("duplica ")
           and str(x["motivo"]).split()[1] not in no_deck]
    out.append(("[duro] deck-prova um pouco mais: AnKing fora só por duplica <nid no deck>|clinico-especifico|autonomico|toxicologia-especifica|lote-N|outra-uc"
                + (f": {ruins[:3]}" if ruins else "") + (f"; duplica de nid fora do deck: {dup[:3]}" if dup else ""),
                bool(plan.get("secoes_da_aula")) and not ruins and not dup))
    # F-20261030-CLAUDE-01: "cobrindo bem as coisas do anking e step + as coisas da prova" — o núcleo Step (HY 1–2) das seções entra sempre
    hy = {}
    for s in plan.get("secoes_da_aula") or []:
        f = run / "busca" / "secoes" / s
        for l in (f.read_text(encoding="utf-8").splitlines()[1:] if f.exists() else []):
            mm = re.match(r"(\d{13}) (\d)-", l)
            if mm:
                hy[mm.group(1)] = mm.group(2)
    step_fora = [f"{x['nid']} (HY {hy[str(x['nid'])]})" for x in plan.get("excluidos", []) if hy.get(str(x["nid"])) in ("1", "2")
                 and not re.match(r"^(duplica \d{13}|lote-[123])\b", str(x.get("motivo", "")).strip())]
    out.append(("[duro] deck-prova cobertura ampla do Step: AnKing HY 1–2 das seções só fica fora por duplica ou lote-N"
                + (f": {step_fora[:4]}" if step_fora else ""), not step_fora))
    # F-20261030-CLAUDE-02: "card de CYP450 inibição e estímulo tem que virar um só organizador e suspender os outros / um só amplo /
    # lista tem que ter tudo" — card de acervo que só diz que um fármaco induz ou inibe o CYP450 não entra (vai para o organizador)
    soltos = [e["key"] for e in entries if e.get("origin") != "Autoral" and CYP_SOLTO.search(_frente_simples(e))]
    out.append(("[duro] deck-prova: indutor/inibidor de CYP450 só no organizador amplo, sem card solto por fármaco"
                + (f": {soltos[:4]}" if soltos else ""), not soltos))
    # (4) principalmente AnKing: autoral ≤ 20% dos cards, sem exceção (acima disso, perguntar a Davi)
    n = lambda es: sum(len(e.get("cards", [])) or 1 for e in es)
    share = n([e for e in entries if e.get("origin") == "Autoral"]) / max(1, n(entries))
    out.append((f"[duro] deck-prova principalmente AnKing: autoral = {share:.0%} dos cards (máx. {MAX_AUTORAL_PROVA:.0%}, sem exceção)",
                bool(entries) and share <= MAX_AUTORAL_PROVA))
    return out


# F-20261016-CLAUDE-01: "não pode ser tudo verde… nem tudo é tão importante" e "quando for mais de 2 clozes por card garanta que a
# indução está boa / em cards organizadores… deixar a primeira letra". Rubrica em PESQUISA-IMPORTANCIA-2026-10-16.md e MEMORY §6/§8.
RUBRICA = {"V-hy": "verde", "V-pilar": "verde", "V-prova": "verde", "A-aula": "azul", "A-step": "azul", "R-detalhe": "rosa", "R-org": "rosa"}
MAX_VERDE = 0.50
_CLOZE_FULL = re.compile(r"\{\{c(\d+)::(.*?)\}\}", re.S)


def cores_rubrica(plan):
    if re.search(r'(?:^|::)UC07(?:$|::)', plan.get('deck', ''), re.I):
        from nebli.uc07_prioridades import verificar
        problemas = verificar(plan)
        return [("[duro] F-20261111-CODEX-01 UC07: IO verde, AnKing azul, demais rosa" +
                 (": " + "; ".join(problemas[:5]) if problemas else ""), not problemas)]
    out = []
    entries = plan.get("entries", [])
    centrais = set()
    for item in (plan.get("escopo") or {}).get("centrais", []):
        centrais.update(item[1:])
    sem_cod, erradas, verde_sem_base, org_verde = [], [], [], []
    for e in entries:
        m = re.match(r"\s*([VAR]-[a-z]+(?:/[VAR]-[a-z]+)*)\s*:", str(e.get("motivo", "")))
        cods = m.group(1).split("/") if m else []
        if not cods or any(c not in RUBRICA for c in cods):
            sem_cod.append(e["key"]); continue
        permitidas = {RUBRICA[c] for c in cods}
        if any(x.get("cor") not in permitidas for x in e.get("cards", [])):
            erradas.append(e["key"])
        if "V-pilar" in cods and e["key"] not in centrais:
            verde_sem_base.append(e["key"])
        if "V-prova" in cods and not (e["key"] in centrais and ("prova" in str(e.get("motivo", "")).lower() or e.get("hy") == "1")):
            verde_sem_base.append(e["key"])
        if "data-nebli-organizacao" in (e.get("fields", {}).get("Text", "")) and "verde" in permitidas and "V-pilar" not in cods:
            org_verde.append(e["key"])
    # F-20261016-CLAUDE-03: todo HY 1–2 do AnKing é verde; o limite de 50% vale para o resto
    eh_hy = lambda e: e.get("origin") == "AnKing" and e.get("hy") in ("1", "2")
    hy_nao_verde = [e["key"] for e in entries if eh_hy(e) and any(x.get("cor") != "verde" for x in e.get("cards", []))]
    vhy_sem_hy = [e["key"] for e in entries if str(e.get("motivo", "")).startswith("V-hy") and not eh_hy(e)]
    out.append(("[duro] todo HY 1–2 do AnKing é verde (V-hy), mesmo acima de 50%" + (f": {hy_nao_verde[:4]}" if hy_nao_verde else "")
                + (f"; V-hy sem HY {vhy_sem_hy[:4]}" if vhy_sem_hy else ""), not hy_nao_verde and not vhy_sem_hy))
    cards = [x for e in entries if not eh_hy(e) for x in e.get("cards", [])]
    verde = sum(x.get("cor") == "verde" for x in cards) / max(1, len(cards))
    out.append(("[duro] cor por rubrica: motivo começa com V-hy|V-pilar|V-prova|A-aula|A-step|R-detalhe|R-org e a cor bate" +
                (f": sem código {sem_cod[:4]}" if sem_cod else "") + (f"; cor divergente {erradas[:4]}" if erradas else ""), not sem_cod and not erradas))
    out.append(("[duro] verde só com base: V-pilar no ESCOPO['centrais']; V-prova central e com prova/HY 1" +
                (f": {verde_sem_base[:4]}" if verde_sem_base else ""), not verde_sem_base))
    out.append(("[duro] organizador verde só se a classificação é pilar (V-pilar)" + (f": {org_verde[:4]}" if org_verde else ""), not org_verde))
    out.append((f"[duro] diversidade de cores: verde {verde:.0%} dos cards que não são HY (máximo {MAX_VERDE:.0%})", verde <= MAX_VERDE))
    return out


def inducao_clozes(plan):
    iniciais = []
    organizadores_ruins = []
    for e in plan.get("entries", []):
        if e.get("origin") == "AnKing":
            continue
        txt = e.get("fields", {}).get("Text", "")
        if int(plan.get("pipeline_versao") or 1) >= 16:
            for _, corpo in _CLOZE_FULL.findall(txt):
                partes = corpo.split("::")
                if len(partes) > 1 and re.fullmatch(r"[A-Za-zÀ-ÿ]…", partes[1].strip()):
                    iniciais.append(e["key"])
                    break
        # F-20261020-CODEX-05: organizadores são listas verticais e economizam notas
        # usando irmãos (índices diferentes). Contrastes complementares são a exceção:
        # usam o mesmo índice para um lado não entregar o outro.
        if e.get("organizador"):
            itens = _CLOZE_FULL.findall(txt)
            indices = {n for n, _ in itens}
            vertical = len(re.findall(r"<br\s*/?>", txt, re.I)) >= max(1, len(itens) - 1)
            contraste = bool(e.get("contraste_complementar"))
            # F-20261023-CLAUDE-05 (v8): conjunto no mesmo índice; sem iniciais automáticas (08/11).
            v8 = int(plan.get("pipeline_versao") or 1) >= 8
            indices_ok = len(indices) == 1 if (contraste or v8) else len(indices) >= min(2, len(itens))
            if int(plan.get("pipeline_versao") or 1) >= 9 and e.get("organizacao_preferencia_davi"):
                indices_ok = bool(indices)  # exceção explícita; revisor julga recuperação e vazamento
            if len(itens) < 2 or not vertical or not indices_ok:
                organizadores_ruins.append(e["key"])
    return [("[duro] indução: sem pistas de inicial nas novas autorias" + (f": {iniciais[:4]}" if iniciais else ""), bool(plan.get("entries")) and not iniciais),
            ("[duro] organizador: tópicos verticais e clozes distintos; contraste complementar usa um só índice"
             + (f": {organizadores_ruins[:4]}" if organizadores_ruins else ""), not organizadores_ruins)]


def organizadores_com_fonte(run, plan):
    """Organizadores autorais v9 precisam de um recorte verificável da fonte."""
    import unicodedata

    def normalizar(s):
        s = unicodedata.normalize("NFKD", str(s))
        s = "".join(c for c in s if not unicodedata.combining(c))
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip().casefold()

    ruins = []
    raiz = Path(run).resolve()
    for e in plan.get("entries", []):
        if e.get("origin") != "Autoral" or not e.get("organizador"):
            continue
        fonte, trecho = e.get("organizacao_fonte"), e.get("organizacao_trecho")
        try:
            arquivo = (raiz / fonte).resolve() if fonte else None
            valido = (arquivo is not None and arquivo.is_file()
                      and raiz in arquivo.parents and len(normalizar(trecho)) >= 35
                      and normalizar(trecho) in normalizar(arquivo.read_text(encoding="utf-8")))
        except (OSError, UnicodeError, TypeError):
            valido = False
        if not valido:
            ruins.append(e.get("key", "?"))
    return [("[duro] organizador autoral tem fonte local e trecho literal que sustenta a organização"
             + (f": {ruins[:4]}" if ruins else ""), not ruins)]


def author_volume_supported(plan):
    """High authorship is acceptable only with a traceable search per card."""
    entries = plan.get("entries", [])
    authored = [e for e in entries if e.get("origin") == "Autoral"]
    cards = lambda es: sum(len(e.get("cards", [])) or 1 for e in es)
    if cards(authored) <= MAX_AUTORAL * max(1, cards(entries)):
        return True
    return bool(plan.get("busca_externos")) and all(
        str(e.get("busca", "")).strip() and len(e.get("espelhos") or []) >= 2
        for e in authored)


def _sem_tab():
    """Tab fora da entrega: NEBLI_SEM_TAB=1 ou config/tabs-pausados.json (F-20261119-CLAUDE-01: "não precisa rodar tabs para nenhum card sendo feito por agora")."""
    return os.environ.get("NEBLI_SEM_TAB") == "1" or (Path(__file__).resolve().parents[1] / "config" / "tabs-pausados.json").exists()


def live_checks(plan, run=None):
    from nebli import ordem, rotulos
    from nebli.decks import Anki
    call = Anki()
    if run and 9 <= int(plan.get('pipeline_versao') or 1) < 22:  # v22 (04/12): um revisor só, antes de instalar
        from nebli.formatacao_final import verificar as verificar_formato_final
        formato_final = sugestao_apos_tres_rodadas(run, verificar_formato_final(run,plan,call))
    else:
        formato_final = []
    tag = f"NEBLI::{plan['lesson_id']}"
    notes, others = ordem._live(tag)
    try:
        plan = dict(plan, _faixas=json.loads((Path(run) / "escopo.json").read_text(encoding="utf-8")).get("ordem_da_fala") or [])
    except (OSError, ValueError, NameError):
        pass
    problems, _, _ = ordem.check(tag, notes, others, plan)
    out = [("ordem no Anki confere com o plano (coluna 'Ordem da aula')", bool(notes) and not problems)] + formato_final
    # 11/10: gates passaram com Extras do plano que a delta recusou gravar; texto visível vivo tem de bater com o plano
    receipt = RUN.get("dir") and Path(RUN["dir"]) / "receipt.json"
    if receipt and receipt.exists():
        nid = {x["key"]: x["nid"] for x in json.loads(receipt.read_text())["notes"]}
        seen = lambda v: re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", v or "")))
        want = {nid[e["key"]]: e for e in plan["entries"] if e["key"] in nid}
        live = {n["noteId"]: n for n in call("notesInfo", notes=list(want)) if n}
        bad = [e["key"] for n, e in want.items() if n not in live or any(
            k in live[n]["fields"] and seen(live[n]["fields"][k]["value"]) != seen(v) for k, v in e["fields"].items() if k in ("Text", "Extra", "Front", "Back"))]
        out.append(("Text/Extra vivos conferem com o plano" + (f": divergem {len(bad)} ({bad[:3]})" if bad else ""), not bad))
    # F-16: a etimologia ficou num "NEBLI-deck::" órfão, fora da árvore, e Davi a perdeu de vista.
    out.append(("nenhum deck NEBLI fora da árvore NEBLI (etimologia incluída)",
                not [n for n in call("deckNames") if n.startswith("NEBLI") and not rotulos.in_tree(n)
                     and rotulos.canonical(n) != "NEBLI Teste gestos"]))
    from nebli import explicacoes
    if _sem_tab():  # F-20261015-CLAUDE-06 e F-20261119-CLAUDE-01: "não gera com tab ainda, vou pedir pro codex gerar depois"
        out.append(("Tab pendente por decisão de Davi (Codex gera depois)", True))
        return out
    try:
        coverage = explicacoes.cobertura(f'"tag:{tag}"', call=call)
        out.append(("Tab em 100% dos cards", coverage.get("atual", 0) > 0 and coverage.get("faltando", 1) == 0 and coverage.get("desatualizada", 1) == 0 and coverage.get("revisar", 1) == 0))
        out.append(("Tab em texto corrido, do princípio ao card, em cada card",
                    coverage.get("formato_incompleto", 1) == 0))
    except AttributeError:
        out.append(("Tab: verificação indisponível; corrigir antes de entregar", False))
    return out


def drive_checks(data):
    # F-20261110-CLAUDE-01 (Davi: “não precisa mais ir upando pro drive, depois upamos tudo”): upload por deck adiado.
    return [("Drive: upload por deck adiado (F-20261110-CLAUDE-01; sobe tudo depois)", True)]
    from nebli import entrega
    folder = entrega.ROOT / data.get("drive_pasta", "_")
    names = entrega.names(data.get("nome", "_"))
    scope = data.get("escopo", "e1+cards")
    if scope not in ("cards", "e1+cards"):
        return [("escopo reconhecido: cards ou e1+cards", False)]
    # F-20261011-CLAUDE-02: um só .apkg por UC no Drive (NEBLI - UCxx.apkg); .apkg por aula não sobe mais
    kinds = ("slides",) if scope == "cards" else ("e1", "slides")
    if data.get("sem_laminas"):  # F-20261016-CLAUDE-05: aula sem lâminas não tem PDF de slides a entregar
        kinds = tuple(k for k in kinds if k != "slides")
    checks = [(f"Drive: {names[k]}", (folder / names[k]).is_file()) for k in kinds]
    parts = Path(data.get("drive_pasta", "_")).parts
    if parts:
        uc_pkg = entrega.ROOT / parts[0] / f"NEBLI - {parts[0]}.apkg"
        checks.append((f"Drive: pacote único da UC ({uc_pkg.name})", uc_pkg.is_file()))
    return checks


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("corrida"); parser.add_argument("--sem-anki", action="store_true"); parser.add_argument("--sem-drive", action="store_true")
    parser.add_argument("--fontes", action="store_true", help="somente gate duro de fontes, antes da seleção/instalação")
    args = parser.parse_args(argv)
    run = Path(args.corrida)
    if args.fontes:
        require_sources(run)
        print("ok: fontes com evidências rastreáveis; revisão semântica continua obrigatória")
        return 0
    checks = []
    plan_v20 = None
    if (run / "plan.json").exists():
        plan_v20 = json.loads((run / "plan.json").read_text(encoding="utf-8"))
        if int(plan_v20.get("pipeline_versao") or 1) < 20:
            plan_v20 = None
    if plan_v20 is None and not (run / "plan.json").exists():
        from nebli.etapa import versao as _versao
        if _versao(run) >= 20:
            print("FALHA plan.json ausente: monte a lista (nebli.lista), o spec e rode python3 build.py na corrida")
            return 1
    if plan_v20 is not None:  # reforma v20 (12/11): só os 12 gates funcionais + frentes
        from nebli import gates_v20
        RUN["dir"] = run
        fase = "pos" if (run / "receipt.json").exists() else "pre"
        checks = gates_v20.verificar(run, plan_v20, fase=fase, com_anki=not args.sem_anki)
        for label, ok in checks:
            print({True: "ok   ", False: "FALHA", None: "?    "}[ok], label)
        failed = [label for label, ok in checks if ok is not True]
        print(f"\n{len(checks) - len(failed)} de {len(checks)} gates v20 ({fase})." + ("" if not failed else " Não entregar."))
        return 1 if failed else 0
    if not (run / "fontes.json").exists():
        checks.append(("fontes.json na corrida", False)); data = {}
    else:
        data = json.loads((run / "fontes.json").read_text(encoding="utf-8")); checks += sources(run, data)
    if not (run / "plan.json").exists():
        checks.append(("plan.json na corrida", False))
    else:
        RUN["dir"] = run
        plan = json.loads((run / "plan.json").read_text(encoding="utf-8")); checks += plan_checks(run, plan)
        if not args.sem_anki:
            checks += live_checks(plan, run)
    if data and not args.sem_drive:
        checks += drive_checks(data)
    for label, ok in checks:
        print({True: "ok   ", False: "FALHA", None: "?    "}[ok], label)
    failed = [label for label, ok in checks if ok is not True]
    print(f"\n{len(checks) - len(failed)} de {len(checks)} passos com evidência." + ("" if not failed else " Não entregar."))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
