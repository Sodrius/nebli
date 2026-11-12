"""Gate duro da farmacologia UC19 (plano `flashcards/projeto/PLANO-FARMACO-2026-11-12.md`, preparo de 12/11).

Três garantias mecânicas; o julgamento continua na leitura das fontes, na matriz e no revisor:
1. Fonte derivada não é lâmina: os PDFs que o NEBLI compilou (excertos do deck-prova antigo, despejo de texto do pptx,
   junção de três aulas) não podem estar em `fontes/` da corrida — contariam lâminas em dobro ou sem figura.
2. Toda questão e objetivo da aula entra na matriz: `fontes-decl.json › uc19_aula` nomeia a aula (ex.
   `02-farmacocinetica-i`); `fontes/provas-uc19.txt` traz todo cabeçalho `── [fonte] id` do catálogo preparado para ela,
   salvo os movidos para outra aula em `questoes-movidas.json` ({id: {"para": aula, "motivo": ≥ 30 caracteres}}).
   O gate `matriz_fontes` então exige card ou motivo para cada um.
3. Conta só de cabeça: resposta de cloze com número de 3+ algarismos significativos reprova (0,693 e ln 2 são
   constantes aceitas); exceção pontual em `contas-excecoes.json` ({chave: motivo ≥ 30}).
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREPARO = ROOT / "arquivos-trabalho" / "uc19-farmaco-fontes-2026-11-12"
DERIVADOS = {
    "7c435fbc20dd9ca872a3321c1155df4d1c00aa1f59f9c357ba3f18b6ca1a11f6": "Farmacocinética I - slides.pdf (despejo de texto dos pptx, sem figuras)",
    "ef76e66dd2e48f6e81484e2a839fa6ef063c828f97938d69a54c03d059884d60": "Farmacocinética II - slides.pdf (junção via oral + tipos + Clearance II)",
    "d8051d8568155c2438c9dd1991add7d471cfc9755788b35002f98d2a911c47b2": "Farmacocinética quantitativa - slides (prova 3) (excertos do deck-prova antigo)",
    "9503f1cdb1005f277ff4ea4513e8e65a0d4f37581bf3d3ad51dcdbc4323fd06f": "Farmacocinética - slides (prova 2) (excertos do deck-prova antigo)",
    "c0bcc1c37253aff0250454d5a76da4be36b40d7a9d54e8b6dcab463afb71f524": "Farmacodinâmica - slides (prova 1) (excertos do deck-prova antigo)",
}
CONSTANTES = {"0693", "693"}
CABECALHO = re.compile(r"^── \[([^\]]+)\] (\S+)", re.M)


def _sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def derivados_usados(run):
    fontes = Path(run) / "fontes"
    if not fontes.exists():
        return []
    return [f"{p.relative_to(run)} = {DERIVADOS[h]}" for p in sorted(fontes.rglob("*.pdf"))
            if (h := _sha(p)) in DERIVADOS]


def questoes_faltando(run, preparo=PREPARO):
    run = Path(run)
    try:
        aula = json.loads((run / "fontes-decl.json").read_text(encoding="utf-8")).get("uc19_aula")
    except (OSError, ValueError):
        aula = None
    if not aula:
        return ["fontes-decl.json sem uc19_aula (ex. 02-farmacocinetica-i)"]
    alvo = preparo / "questoes" / f"provas-uc19-{aula}.txt"
    if not alvo.exists():
        return [f"aula {aula} sem catálogo preparado ({alvo.name})"]
    esperado = {f"{f} {i}" for f, i in CABECALHO.findall(alvo.read_text(encoding="utf-8"))}
    p = run / "fontes" / "provas-uc19.txt"
    tem = {f"{f} {i}" for f, i in CABECALHO.findall(p.read_text(encoding="utf-8"))} if p.exists() else set()
    try:
        movidas = json.loads((run / "questoes-movidas.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        movidas = {}
    ok_mov = {k for k, v in movidas.items()
              if isinstance(v, dict) and v.get("para") and len(str(v.get("motivo", "")).strip()) >= 30}
    falta = sorted(esperado - tem - ok_mov)
    return [f"{len(falta)} questões/objetivos da aula fora de fontes/provas-uc19.txt: {falta[:3]}"] if falta else []


def _algarismos(num):
    d = re.sub(r"\D", "", num).lstrip("0")
    return d.rstrip("0") if "," not in num and "." not in num else d


def _metades(num):
    """12,5 / 6,25 / 87,5: frações de meia-vida, contas de cabeça por metades sucessivas."""
    try:
        x = float(num.replace(".", "").replace(",", ".") if "," in num else num)
    except ValueError:
        return False
    return any(abs(x * 2 ** k - round(x * 2 ** k)) < 1e-9 for k in range(1, 5))


def contas_de_papel(run, plan):
    try:
        exc = json.loads((Path(run) / "contas-excecoes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        exc = {}
    ruins = []
    for e in plan.get("entries", []):
        if e.get("key") in exc and len(str(exc[e["key"]]).strip()) >= 30:
            continue
        campos = e.get("fields") or {}
        texto = " ".join(str(v) for v in (campos.values() if isinstance(campos, dict) else [campos]))
        texto += " " + str(e.get("text", ""))
        for resp in re.findall(r"\{\{c\d+::(.*?)(?:::[^}]*)?\}\}", texto):
            for num in re.findall(r"\d[\d.,]*\d|\d", re.sub(r"<[^>]+>", "", resp)):
                sig = _algarismos(num)
                if len(sig) >= 3 and sig not in CONSTANTES and not re.fullmatch(r"(19|20)\d\d", num) \
                        and not _metades(num):
                    ruins.append(f"{e.get('key')}: {num}")
    return ruins


def verificar(run, plan):
    if "uc19" not in str(plan.get("lesson_id", "")).lower() or int(plan.get("pipeline_versao") or 1) < 18 \
            or plan.get("modo") == "prova":
        return []
    out = []
    d = derivados_usados(run)
    out.append(("[duro] UC19: fonte derivada do NEBLI não é lâmina do professor" + (f": {d[:2]}" if d else ""), not d))
    q = questoes_faltando(run)
    out.append(("[duro] UC19: toda questão/objetivo da aula carregado para a matriz de fontes" + (f": {q[0]}" if q else ""), not q))
    c = contas_de_papel(run, plan)
    out.append(("[duro] UC19: conta só de cabeça (resposta sem número de 3+ algarismos)" + (f": {c[:3]}" if c else ""), not c))
    return out
