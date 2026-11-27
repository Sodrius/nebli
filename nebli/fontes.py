"""Passo 2 do pipeline v20 — fontes amplas, Drive pessoal primeiro (F-20261112-CLAUDE-03: “sempre veja o meu drive pessoal”;
“as fontes todas que já enunciei (prova, material extra, bibliografia, slides...) sejam sempre cobertas”).

    python3 -m nebli.fontes <corrida> --uc UC01 --componente "Fisiologia de membranas" --aula "01" [--turma-componente Biofísica]
                                       [--turma-aula "Aula 01"] [--slug fisio-01-introducao] [--livro "Lehninger"]

Procura, nesta ordem: (1) Drive pessoal — pasta da aula, arquivos soltos da matéria e da UC, `Outros/` (resumos, apostilas);
(2) `Não compartilhar/Provas/<UC>` (provas, compilados, resumos de veteranos); (3) Drive da turma — pasta da aula e pastas de
material/bibliografia da matéria; (4) banco de questões classificado na aula (`--slug`). Copia para `<corrida>/fontes/`, extrai o
texto (PDF, DOCX, PPTX; OCR em PDF/PNG de imagem) e grava `fontes.json`, com cada arquivo em `estado: "extraido"`. O executor lê e
marca cada um como `"lido"` ou `"descartado"` (com `motivo`); o gate `fontes` (v20) recusa arquivo sem decisão. Provas, resumos e
livros ficam em cache por UC (`.cache/fontes/<UC>/`): baixados e extraídos uma vez. Sem lâmina, avisa (UC01: aula sem lâmina não é feita).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
import unicodedata
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CACHE = RAIZ / ".cache" / "fontes"
PESSOAL = Path.home() / "Library/CloudStorage/GoogleDrive-dpbdes@gmail.com/Mon Drive/MEGA DRIVE/Medicina"
TURMA = Path.home() / "Library/CloudStorage/GoogleDrive-davi.sousa@fm.usp.br/Drive partagés/TURMA 114/1º ano"
EXT = {".pdf", ".docx", ".pptx", ".png", ".jpg", ".jpeg", ".txt", ".md"}
GRANDE = 30_000_000  # livro inteiro: só extrai com --livro


def _norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def _drive_aberto():
    if subprocess.run(["pgrep", "-f", "Google Drive"], capture_output=True).returncode != 0:
        subprocess.run(["open", "-g", "-j", "-a", "Google Drive"])
        for _ in range(30):
            time.sleep(2)
            if subprocess.run(["pgrep", "-f", "Google Drive"], capture_output=True).returncode == 0:
                break
        time.sleep(10)


def _copiar(src: Path, dst: Path, tentativas=20):
    dst.parent.mkdir(parents=True, exist_ok=True)
    for _ in range(tentativas):
        try:
            with open(src, "rb") as a, open(dst, "wb") as b:
                shutil.copyfileobj(a, b)
            if dst.stat().st_size > 0:
                return True
        except OSError:
            pass
        time.sleep(6)
    return False


def _ocr_imagem(png: Path) -> str:
    r = subprocess.run(["tesseract", str(png), "stdout", "-l", "por+eng"], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def extrair(arq: Path, tmp: Path) -> tuple[str, int]:
    """Texto e número de páginas; OCR quando o PDF é imagem."""
    suf = arq.suffix.lower()
    if suf in (".txt", ".md"):
        return arq.read_text(encoding="utf-8", errors="replace"), 1
    if suf in (".png", ".jpg", ".jpeg"):
        return _ocr_imagem(arq), 1
    if suf in (".docx", ".pptx"):
        with zipfile.ZipFile(arq) as z:
            partes = sorted(n for n in z.namelist() if re.match(r"(word/document|ppt/slides/slide\d+)\.xml$", n))
            partes.sort(key=lambda n: int(re.search(r"(\d+)\.xml$", n).group(1)) if re.search(r"\d+\.xml$", n) else 0)
            txt = [f"\n===== página {i} =====\n" + re.sub(r"<[^>]+>", " ", re.sub(r"</a:p>|</w:p>", "\n", z.read(n).decode("utf-8", "replace")))
                   for i, n in enumerate(partes, 1)]
        return "".join(txt), len(partes)
    import fitz
    d = fitz.open(arq)
    out = []
    for i, p in enumerate(d, 1):
        t = p.get_text()
        if len(t.strip()) < 40:  # página de imagem → OCR
            png = tmp / "ocr.png"
            p.get_pixmap(dpi=200).save(png)
            t = _ocr_imagem(png)
        out.append(f"\n===== página {i} =====\n{t}")
    return "".join(out), d.page_count


def _registrar(run, arquivos, origem, categoria, src: Path, cache_uc: Path | None, livro=False):
    if src.suffix.lower() not in EXT or src.name.startswith("."):
        return
    tamanho = src.stat().st_size if src.exists() else 0
    rid = f"F{len(arquivos) + 1}"
    item = {"id": rid, "origem": origem, "categoria": categoria, "original": str(src), "tamanho": tamanho,
            "local": None, "texto": None, "paginas": 0, "estado": "extraido", "motivo": ""}
    if tamanho > GRANDE and categoria == "material" and not livro:
        item.update(estado="extraido", motivo="arquivo grande (livro): extrair só a seção da aula com --livro e ler a seção")
        arquivos.append(item)
        return
    chave = hashlib.sha1(f"{src}|{tamanho}".encode()).hexdigest()[:12]
    base = (cache_uc / f"{chave}-{src.stem[:60]}") if cache_uc else (run / "fontes" / categoria / src.stem[:80])
    if not cache_uc and len(src.stem) > 80:
        # 27/11: nomes longos que só diferem no fim (… aos Fungos / … aos Vírus) colidiam no truncamento
        base = run / "fontes" / categoria / f"{src.stem[:66]}-{chave[:8]}"
    local, texto = base.with_suffix(src.suffix.lower()), base.with_suffix(".txt")
    if not (texto.exists() and local.exists()):
        if not _copiar(src, local):
            item.update(estado="falhou", motivo="download do Drive falhou após várias tentativas")
            arquivos.append(item)
            return
        t, n = extrair(local, run)
        texto.write_text(t, encoding="utf-8")
    t = texto.read_text(encoding="utf-8")
    item.update(local=str(local.relative_to(RAIZ)) if cache_uc else str(local.relative_to(run)),
                texto=str(texto.relative_to(RAIZ)) if cache_uc else str(texto.relative_to(run)),
                paginas=t.count("===== página") or 1, caracteres=len(t))
    arquivos.append(item)


def _achar_pasta(pai: Path, chave: str):
    if not chave or not pai.is_dir():
        return None
    alvo = _norm(chave)
    cands = [d for d in pai.iterdir() if d.is_dir() and (_norm(d.name).startswith(alvo) or alvo in _norm(d.name))]
    return sorted(cands, key=lambda d: len(d.name))[0] if cands else None


def _uc_turma(uc):
    if not TURMA.is_dir():
        return None
    num = re.sub(r"\D", "", uc).zfill(2)
    return next((d for d in TURMA.iterdir() if d.is_dir() and re.match(rf"UC0?{int(num)}\b", d.name.replace("UC", "UC"))), None)


def coletar(run: Path, uc: str, componente: str, aula: str, turma_componente=None, turma_aula=None, slug=None, livro=None):
    _drive_aberto()
    run = Path(run)
    (run / "fontes").mkdir(parents=True, exist_ok=True)
    cache_uc = CACHE / uc
    cache_uc.mkdir(parents=True, exist_ok=True)
    arquivos, buscas = [], []
    uc_pessoal = PESSOAL / "Material de estudo" / "A - Primeiro ano (2026)" / uc
    if not uc_pessoal.is_dir() and (PESSOAL / "Não compartilhar" / "Menores" / uc).is_dir():
        uc_pessoal = PESSOAL / "Não compartilhar" / "Menores" / uc  # UC21 (DIC): um caso por pasta, "Caso NN - …" (20/11)
    comp = _achar_pasta(uc_pessoal, componente) if componente else uc_pessoal  # UC sem nível de matéria (UC19: UC19/02 - Aula)
    pasta_aula = _achar_pasta(comp, aula) if comp else None
    buscas.append({"onde": "drive pessoal: pasta da aula", "caminho": str(pasta_aula or (comp or uc_pessoal) / aula), "existe": bool(pasta_aula)})
    for f in sorted(pasta_aula.rglob("*")) if pasta_aula else []:
        if f.is_file():
            _registrar(run, arquivos, "pessoal", "aula", f, None)
    soltos = [f for base in dict.fromkeys(x for x in (uc_pessoal, comp) if x) if base.is_dir() for f in base.iterdir() if f.is_file()]
    outros = [f for f in (uc_pessoal / "Outros").rglob("*") if f.is_file()] if (uc_pessoal / "Outros").is_dir() else []
    buscas.append({"onde": "drive pessoal: arquivos da matéria/UC e Outros", "caminho": str(uc_pessoal), "existe": uc_pessoal.is_dir(),
                   "arquivos": len(soltos) + len(outros)})
    for f in soltos + outros:
        _registrar(run, arquivos, "pessoal", "uc", f, cache_uc)
    provas = PESSOAL / "Não compartilhar" / "Provas" / uc
    buscas.append({"onde": "drive pessoal: provas da UC", "caminho": str(provas), "existe": provas.is_dir()})
    for f in sorted(provas.rglob("*")) if provas.is_dir() else []:
        if f.is_file():
            _registrar(run, arquivos, "pessoal", "prova", f, cache_uc)
    tu = _uc_turma(uc)
    tcomp = _achar_pasta(tu, turma_componente or componente) if tu else None
    taula = _achar_pasta(tcomp, turma_aula or aula) if tcomp else None
    buscas.append({"onde": "drive da turma: pasta da aula", "caminho": str(taula or tcomp or tu or TURMA), "existe": bool(taula)})
    for f in sorted(taula.rglob("*")) if taula else []:
        if f.is_file():
            _registrar(run, arquivos, "turma", "aula", f, None)
    mats = [d for d in (tcomp.iterdir() if tcomp else []) if d.is_dir() and re.search(r"material|bibliografia|estudo", _norm(d.name))]
    buscas.append({"onde": "drive da turma: material e bibliografia da matéria", "caminho": str(tcomp), "existe": bool(mats)})
    for d in mats:
        for f in sorted(d.rglob("*")):
            if f.is_file():
                _registrar(run, arquivos, "turma", "material", f, cache_uc, livro=bool(livro and _norm(livro) in _norm(f.name)))
    if slug:
        qs = [q for q in sorted((RAIZ / "banco" / "questoes").glob("q-*.md")) if re.search(rf"^aula:\s*{re.escape(slug)}\s*$", q.read_text(encoding="utf-8"), re.M)]
        alvo = run / "fontes" / "banco-questoes.txt"
        alvo.write_text("".join(f"\n===== {q.stem} =====\n" + q.read_text(encoding="utf-8") for q in qs), encoding="utf-8")
        buscas.append({"onde": f"banco de questões (aula: {slug})", "caminho": "banco/questoes", "existe": bool(qs), "arquivos": len(qs)})
        if qs:
            arquivos.append({"id": f"F{len(arquivos) + 1}", "origem": "banco", "categoria": "prova", "original": "banco/questoes",
                             "local": None, "texto": str(alvo.relative_to(run)), "paginas": len(qs), "estado": "extraido", "motivo": ""})
    slides = [a for a in arquivos if a["categoria"] == "aula" and str(a["original"]).lower().endswith((".pdf", ".pptx"))
              and (re.search(r"slide|aula|lamina", _norm(Path(a["original"]).name)) or a["origem"] == "turma")
              and not re.search(r"etapas|exercic|lista|gabarito", _norm(Path(a["original"]).name))]
    # UC21 (DIC, 20/11): a "aula" é o texto oficial do caso; ele faz o papel das lâminas (uma linha da lista por página)
    oficiais = [a for a in arquivos if a["categoria"] == "aula" and re.search(r"caso clinico oficial", _norm(Path(a["original"]).name))]
    slide = oficiais[0] if oficiais else next((a for a in slides if a["origem"] == "pessoal"), slides[0] if slides else None)
    if slide and slide.get("local"):
        src = run / slide["local"]
        if src.suffix == ".pptx":  # 13/11 (BM24): lâminas só em .pptx eram tratadas como "aula sem lâmina"
            soffice = shutil.which("soffice") or next((p for p in ("/Applications/LibreOffice.app/Contents/MacOS/soffice",
                                                                   str(Path.home() / "homebrew/bin/soffice")) if Path(p).exists()), None)
            if soffice:
                import subprocess
                tmp = run / "fontes" / "_pptx"
                tmp.mkdir(exist_ok=True)
                shutil.copy(src, tmp / "slides.pptx")
                subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(tmp / "slides.pptx")],
                               capture_output=True, timeout=600)
                if (tmp / "slides.pdf").exists():
                    shutil.move(tmp / "slides.pdf", run / "fontes" / "slides.pdf")
                    import fitz
                    (run / "fontes" / "slides.txt").write_text("".join(
                        f"\n===== página {i} =====\n" + (p.get_text() or "") for i, p in enumerate(fitz.open(run / "fontes" / "slides.pdf"), 1)),
                        encoding="utf-8")
                shutil.rmtree(tmp, ignore_errors=True)
            src = run / "fontes" / "slides.pdf"
        if src.suffix == ".pdf" and src.exists():
            if src != run / "fontes" / "slides.pdf":
                shutil.copy(src, run / "fontes" / "slides.pdf")
                shutil.copy(run / slide["texto"], run / "fontes" / "slides.txt")
            import fitz
            (run / "visual").mkdir(exist_ok=True)
            for i, p in enumerate(fitz.open(run / "fontes" / "slides.pdf"), 1):
                p.get_pixmap(dpi=60).save(run / "visual" / f"lamina-{i:02d}.png")
        slide["slides"] = True
    data = {"aula": {"uc": uc, "componente": componente, "aula": aula, "slug": slug}, "gerado_em": time.strftime("%Y-%m-%d %H:%M"),
            "buscas": buscas, "slides": "fontes/slides.pdf" if (run / "fontes" / "slides.pdf").exists() else None, "arquivos": arquivos}
    (run / "fontes.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return data


def buscar(run, termos):
    """Procura os termos da aula em todas as fontes da UC inteira (provas, resumos, compilados) já extraídas; registra em
    fontes.json › busca_uc os termos e os achados (arquivo, página, trecho). Os arquivos achados têm de ser lidos (estado "lido");
    os demais da UC ficam cobertos pela busca registrada (gate `fontes`)."""
    run = Path(run)
    d = json.loads((run / "fontes.json").read_text(encoding="utf-8"))
    achados = []
    for a in d["arquivos"]:
        if a.get("categoria") not in ("prova", "uc") or not a.get("texto"):
            continue
        p = (RAIZ / a["texto"]) if not (run / a["texto"]).exists() else run / a["texto"]
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"===== (?:página )?(\S+) =====\n(.*?)(?=\n===== |\Z)", txt, re.S):
            pag, corpo = m.group(1), m.group(2)
            hits = [t for t in termos if _norm(t) and _norm(t) in _norm(corpo)]
            if hits:
                i = _norm(corpo).find(_norm(hits[0]))
                achados.append({"arquivo": a["id"], "pagina": pag, "termos": hits, "trecho": re.sub(r"\s+", " ", corpo)[max(0, i - 80):i + 160]})
    d["busca_uc"] = {"termos": list(termos), "achados": achados, "em": time.strftime("%Y-%m-%d %H:%M")}
    (run / "fontes.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    por = {}
    for x in achados:
        por.setdefault(x["arquivo"], []).append(x["pagina"])
    nomes = {a["id"]: Path(str(a["original"])).name for a in d["arquivos"]}
    for f, pags in por.items():
        print(f"{f} {nomes.get(f, '')[:50]}: páginas {', '.join(pags[:12])}")
    print(f"{len(achados)} trechos em {len(por)} arquivos — ler esses arquivos (estado 'lido') e levar cada ponto à lista")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["buscar"]:
        if len(argv) < 4:
            raise SystemExit("uso: python3 -m nebli.fontes buscar <corrida> <termo> <termo> [<termo>…] (≥ 3 termos da aula)")
        buscar(argv[1], argv[2:])
        return 0
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corrida"); ap.add_argument("--uc", required=True); ap.add_argument("--componente", required=True)
    ap.add_argument("--aula", required=True); ap.add_argument("--turma-componente"); ap.add_argument("--turma-aula")
    ap.add_argument("--slug"); ap.add_argument("--livro")
    a = ap.parse_args(argv)
    d = coletar(Path(a.corrida), a.uc, a.componente, a.aula, a.turma_componente, a.turma_aula, a.slug, a.livro)
    for b in d["buscas"]:
        print(("ok    " if b["existe"] else "vazio ") + b["onde"] + f"  ({b['caminho']})")
    por = {}
    for x in d["arquivos"]:
        por[x["categoria"]] = por.get(x["categoria"], 0) + 1
    print(f"{len(d['arquivos'])} arquivos: {por}; falhas: {sum(x['estado'] == 'falhou' for x in d['arquivos'])}")
    print("lâminas: " + (d["slides"] or "NENHUMA (UC01: aula sem lâmina não é feita; demais: só com transcrição)"))
    return 0 if d["slides"] else 2


if __name__ == "__main__":
    sys.exit(main())
