"""Planeja a separação UC07/Referência Kenhub sem escrever no Anki.

Critério conservador: uma estrutura Kenhub só pode ser duplicada para uma aula
quando seu nome (ou sinônimo nominal) aparece no texto corrido de uma
transcrição ou da apostila-guia. O OCR da apostila ilustrada não é usado para
selecionar estruturas, pois seus rótulos de figuras não constituem menção no
texto. A aplicação será feita por outro comando, em uma única escrita curta.
"""
from __future__ import annotations

import html
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = Path(__file__).resolve().parent
SNAP = ROOT / "arquivos-trabalho/uc07-selecao-longo-prazo-2026-10-20/anki-antes.json"
GUIDE = ROOT / "arquivos-trabalho/uc07-fontes-veteranos-2026-10-19/apostila-guia-neuroanatomia-paginas.txt"
TRANS = ROOT / "Aulas UC07/transcricoes"

LESSONS = {
    "guia-1": "13-10 Construção morfofuncional do sistema nervoso",
    "guia-2": "14-10 Medula espinal, plexos e nervos",
    "guia-3": "14-10 Estrutura do tronco encefálico e nervos cranianos",
    "guia-4": "27-10 Diencéfalo",
    "guia-5": "03-11 Sistemas neurovegetativos",
    "guia-6": "27-10 Núcleos da base e telencéfalo",
    "guia-7": "04-11 Meninges e líquor",
    "trans-tronco": "14-10 Tronco encefálico",
    "trans-nervos": "14-10 Nervos cranianos",
    "trans-cerebelo": "14-10 Cerebelo",
    "trans-medula": "14-10 Medula espinal, plexos e nervos",
}


def routed_lesson(old_decks: list[str]) -> str:
    """Converte a unidade Kenhub na aula real do cronograma."""
    deck = " ".join(old_decks)
    if "Cerebelo" in deck:
        return "14-10 Cerebelo"
    if "Nervos cranianos" in deck or "Via da gustação" in deck:
        return "14-10 Nervos cranianos"
    if "Tronco encefálico" in deck:
        return "14-10 Tronco encefálico"
    if any(x in deck for x in ("Medula espinal", "Tratos piramidais", "Via coluna posterior", "Dermátomos e miótomos")):
        return "14-10 Medula espinal, plexos e nervos"
    if "Sistema nervoso autônomo" in deck:
        return "03-11 Sistemas neurovegetativos"
    if "Meninges, ventrículos e líquor" in deck:
        return "04-11 Meninges e líquor"
    if "Vascularização do encéfalo" in deck:
        return "27-10 Irrigação do SNC"
    if "Corte horizontal" in deck or "Corte coronal" in deck:
        return "04-11 Cortes seriados do SNC"
    if "Hipocampo, fórnice" in deck:
        return "18-11 Sistema límbico"
    if "Áreas de Brodmann" in deck or "Homúnculo" in deck:
        return "18-11 Organização do córtex cerebral"
    if "Telencéfalo e córtex cerebral" in deck or "Núcleos da base" in deck:
        return "27-10 Núcleos da base e telencéfalo"
    if any(x in deck for x in ("diencéfalo", "Tálamo", "Hipotálamo", "Hipófise")):
        return "27-10 Diencéfalo"
    return "13-10 Construção morfofuncional do sistema nervoso"


def evidence_supports(target: str, hit_lesson: str) -> bool:
    aliases = {
        "14-10 Tronco encefálico": {"14-10 Tronco encefálico", "14-10 Estrutura do tronco encefálico e nervos cranianos"},
        "14-10 Nervos cranianos": {"14-10 Nervos cranianos", "14-10 Estrutura do tronco encefálico e nervos cranianos"},
        "18-11 Sistema límbico": {"27-10 Núcleos da base e telencéfalo"},
        "18-11 Organização do córtex cerebral": {"27-10 Núcleos da base e telencéfalo"},
        "27-10 Irrigação do SNC": {"27-10 Núcleos da base e telencéfalo", "04-11 Meninges e líquor"},
        "04-11 Cortes seriados do SNC": {"27-10 Diencéfalo", "27-10 Núcleos da base e telencéfalo"},
    }
    return hit_lesson == target or hit_lesson in aliases.get(target, set())


def fold(value: str) -> str:
    value = html.unescape(re.sub(r"<[^>]+>", " ", value or ""))
    value = "".join(c for c in unicodedata.normalize("NFKD", value) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()


def morph(value: str) -> str:
    """Normalização mínima de plural, sem transformar busca nominal em busca vaga."""
    words = []
    for word in fold(value).split():
        if len(word) > 5 and word.endswith("oes"):
            word = word[:-3] + "ao"
        elif len(word) > 4 and word.endswith("is"):
            word = word[:-2] + "l"
        elif len(word) > 4 and word.endswith("s") and not word.endswith("us"):
            word = word[:-1]
        words.append(word)
    return " ".join(words)


def guide_sections() -> list[dict]:
    text = GUIDE.read_text(encoding="utf-8")
    # O sumário termina antes da segunda ocorrência de Aula 1.
    start = text.find("Aula 1: Introdução à Neurociência", text.find("Aula 1: Introdução à Neurociência") + 1)
    body = text[start:]
    marks = list(re.finditer(r"(?m)^Aula\s+([1-7]):[^\n]+", body))
    out = []
    for i, match in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        chunk = body[match.start():end]
        out.append({"source": f"guia-{match.group(1)}", "lesson": LESSONS[f"guia-{match.group(1)}"], "text": chunk})
    return out


def transcript_sections() -> list[dict]:
    mapping = {
        "01": "trans-tronco", "02": "trans-nervos", "03": "trans-cerebelo", "04": "trans-medula"
    }
    out = []
    for path in sorted(TRANS.glob("*.txt")):
        number = re.search(r" - (0[1-4]) - ", path.name).group(1)
        source = mapping[number]
        out.append({"source": source, "lesson": LESSONS[source], "text": path.read_text(encoding="utf-8")})
    return out


def nominal_forms(note: dict) -> list[str]:
    fields = note["fields"]
    values = []
    for key in ("Nome PT", "Sinonimos"):
        raw = fields.get(key, {}).get("value", "")
        values.extend(re.split(r"[;,/]", raw))
    forms = sorted({fold(x) for x in values if len(fold(x)) >= 4}, key=len, reverse=True)
    return forms


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    snap = json.loads(SNAP.read_text(encoding="utf-8"))
    sections = guide_sections() + transcript_sections()
    for section in sections:
        section["folded"] = f" {fold(section['text'])} "
        section["morphed"] = f" {morph(section['text'])} "
    cards = defaultdict(list)
    decks = defaultdict(set)
    for card in snap["cards"]:
        cards[int(card["note"])].append(int(card["cardId"]))
        decks[int(card["note"])].add(re.sub(r" \([^)]*\)", "", card["deckName"]))
    rows = []
    for note in snap["notes"]:
        if "NEBLI::fonte::kenhub" not in note["tags"]:
            continue
        forms = nominal_forms(note)
        hits = []
        for section in sections:
            matched = next((name for name in forms if f" {morph(name)} " in section["morphed"]), None)
            if matched:
                hits.append({"source": section["source"], "lesson": section["lesson"], "matched": matched})
        old_decks = sorted(decks[int(note["noteId"])])
        target = routed_lesson(old_decks)
        accepted_hits = [hit for hit in hits if evidence_supports(target, hit["lesson"])]
        lessons = [target] if accepted_hits else []
        fields = {key: value["value"] for key, value in note["fields"].items()}
        rows.append({
            "source_nid": int(note["noteId"]), "source_cards": sorted(cards[int(note["noteId"])]),
            "name": fields.get("Nome PT", ""), "forms": forms, "hits": accepted_hits, "lessons": lessons,
            "duplicate_to_course": bool(lessons), "old_decks": sorted(decks[int(note["noteId"])]),
            "reference_deck": "Referências::Referências Externas::Kenhub::Anatomia::12 Neuroanatomia",
        })
    manifest = {
        "version": 1,
        "policy": "menção nominal explícita em texto; rótulo apenas em imagem não conta",
        "ocr_illustrated_used_for_selection": False,
        "sources": [{"source": x["source"], "lesson": x["lesson"]} for x in sections],
        "notes": rows,
    }
    (RUN / "manifesto.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    by_lesson = Counter(lesson for row in rows for lesson in row["lessons"])
    summary = {
        "kenhub_notes": len(rows),
        "course_duplicates": sum(row["duplicate_to_course"] for row in rows),
        "reference_only": sum(not row["duplicate_to_course"] for row in rows),
        "by_lesson": dict(sorted(by_lesson.items())),
    }
    (RUN / "resumo.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
