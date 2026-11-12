"""Evidência por família de fonte da UC08 FI12 (roda depois de `nebli.corrida fontes`)."""
import json, hashlib, unicodedata
H = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
T = sorted({t["id"] for t in json.load(open("planejamento.json")).get("alvos", [])})
C = lambda arq, loc, contrib: {"estado": "consultada", "arquivo": arq, "sha256": H(arq), "leitura": "integral", "localizador": loc, "contribuicao": contrib, "lida_antes_da_selecao": True, "alvos": T}
NL = lambda busca, impacto: [{"estado": "não localizada", "essencial": False, "busca": busca, "impacto": impacto}]
for f in ("fontes.json", "fontes-decl.json"):
    d = json.load(open(f))
    ev = d.setdefault("evidencias", {})
    ev["slides"] = [C("fontes/slides.txt", "7 lâminas da Profa. Fran Goulart, texto e imagem (visual/hi2, hi3, hi6)", "duodeno, ácino, ducto, fases, exercício da autodigestão, bile e êntero-hepática, exercício do sequestrante")]
    ev["bibliografia"] = [C("livros/aires-cap61-pancreas-bile.txt", "Aires cap. 61 pp. 924–943 inteiras", "confirma e aprofunda cada lâmina: CFTR, colipase, proteções contra autodigestão, volumes da bile, êntero-hepática")]
    ev["provas"] = [C("fontes/provas-fi12.txt", "exercícios das lâminas 4 e 7 com gabarito; P1 2026 TA/TB sem questão do tema", "autodigestão; sequestrante e colesterolemia")]
    ev["exercicios"] = [C("fontes/provas-fi12.txt", "exercícios das lâminas 4 e 7", "perguntas de reconstrução da professora")]
    ev["youtube"] = [dict(C("canais/ninjanerd-bile-synthesis.txt", "Ninja Nerd, Bile Synthesis, inteiro em 12/11", "CYP7A1 limitante, conjugação, secundários bacterianos"), canal="Ninja Nerd", url="https://youtu.be/-L4i_2EHWQU"),
                     dict(C("canais/armando-pancreas.txt", "Armando Hasudungan, Pancreas, inteiro em 12/11", "células S e I, secretina e CCK"), canal="Armando Hasudungan", url="https://youtu.be/9TSt9IuozMg")]
    ev["caoc"] = NL("pasta da turma da UC08 (Fisiologia vazia), pasta pessoal (só o slide), sem material do CAOC para esta aula", "nenhum: as lâminas, os exercícios e o Aires cobrem a aula")
    ev["veteranos"] = NL("pasta pessoal UC08 e Não compartilhar/Provas/UC08, pasta da turma (Material para Estudos só de anatomia)", "sem resumo de veterano da fisiologia hepatobiliar; lista do que cobrir vem das lâminas, exercícios e Aires")
    m = d.setdefault("materiais_uc", {})
    m[unicodedata.normalize("NFC", "Função hepatobiliar e metabolismo - aula 5.pdf")] = {"descartado": "é o próprio slide da aula, lido inteiro como fontes/slides.pdf"}
    json.dump(d, open(f, "w"), ensure_ascii=False, indent=1)
print("fontes ok", len(T))
