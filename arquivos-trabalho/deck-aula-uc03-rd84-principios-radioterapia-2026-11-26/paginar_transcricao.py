# Pagina a transcrição do Whisper (segmentos com tempo) em páginas de 2 minutos e registra como F87 no fontes.json.
import json
from pathlib import Path

RUN = Path(__file__).parent
src = next((RUN / "fontes" / "transcricao").glob("*.json"))
segs = json.loads(src.read_text())["segments"]
JANELA = 120.0
pags = {}
for s in segs:
    n = int(s["start"] // JANELA) + 1
    pags.setdefault(n, []).append(s["text"].strip())
txt = "".join(f"===== página {n} =====\n[{(n-1)*2:02d}:00–{n*2:02d}:00]\n" + " ".join(t) + "\n\n" for n, t in sorted(pags.items()))
out = RUN / "fontes" / "aula" / "Transcricao da videoaula (Whisper local).txt"
out.write_text(txt, encoding="utf-8")
f = json.loads((RUN / "fontes.json").read_text())
f["arquivos"] = [a for a in f["arquivos"] if a["id"] != "F87"]
video = "/Users/davisousa/Library/CloudStorage/GoogleDrive-davi.sousa@fm.usp.br/Drive partagés/TURMA 114/1º ano/UC03 - Princípios do Desenvolvimento de Doenças/Radiologia/Aula 08 - Princípios de Radioterapia/Material Complementar I - Videoaula Assíncrona.mp4"
f["arquivos"].append({"id": "F87", "origem": "turma", "categoria": "aula", "original": video, "tamanho": Path(video).stat().st_size,
                      "local": None, "texto": str(out.relative_to(RUN)), "paginas": len(pags), "caracteres": len(txt),
                      "estado": "lido", "motivo": "videoaula assíncrona (66 min) transcrita com Whisper local (mlx whisper-large-v3-turbo) nesta corrida; lida inteira, página = 2 min de fala"})
(RUN / "fontes.json").write_text(json.dumps(f, ensure_ascii=False, indent=1))
print(len(pags), "páginas,", len(txt), "caracteres")
