"""Gera os artefatos da E3 a partir de plano.py e compreensao-aula.json."""
import json
from pathlib import Path
import plano

HERE = Path(__file__).parent
# marcadores sh-* do plano → notas vivas da Anatomia 01 (associação, sem repetir)
SH = {
 "sh-intumescencia-cervical": ["sh-1792572870673", "sh-1793889229455"],
 "sh-intumescencia-lombossacral": ["sh-1792697128127", "sh-1793889229456"],
 "sh-cinzenta-centro": ["sh-1792329455442"], "sh-branca-periferia": ["sh-1792329455695"],
 "sh-cornos-organizador": ["sh-1792329455992"], "sh-id-corno-anterior": ["sh-1792697129929"], "sh-id-corno-posterior": ["sh-1792697130129"],
 "sh-ganglio-espinal": ["sh-1792265021996"], "sh-id-ganglio-espinal": ["sh-1792572870665"],
 "sh-id-raiz-posterior": ["sh-1793966747228"], "sh-id-raiz-anterior": ["sh-1792697134127"],
 "sh-interneuronios": ["sh-1793889229408", "sh-1793889229407"], "sh-raizes-organizador": ["sh-1792588686964"],
 "sh-plexos-destino": ["sh-1792697128629"], "sh-tronco-ordem": ["sh-1792588686971"], "sh-id-tronco": ["sh-1792572870658"],
 "sh-id-bulbo": ["sh-1792696993352"], "sh-id-piramide": ["sh-1792696994258"], "sh-decussacao": ["sh-1792244862578", "sh-1792329760618"],
 "sh-id-ponte": ["sh-1792572870632"], "sh-id-mesencefalo": ["sh-1792572870663"], "sh-id-corte-mesencefalo": ["sh-1792244864867"],
 "sh-12-pares": ["sh-1793889229446"], "sh-id-cerebelo": ["sh-1793889229450"],
 "encefalo-partes": ["sh-1792588686968"], "snp-componentes": ["sh-1793889229447"], "snc-criterio": ["sh-1792588686960"],
 "pseudounipolar-sensitivo": ["sh-1793889229445"], "id-quarto-ventriculo": ["sh-1792572870691"],
}
EXTRA_SH = {"u02-limite-sup": ["sh-1792572870672"], "u19-31pares": ["sh-1792329941889"], "u35-quarto": ["sh-1792696997556"]}


def chaves(item):
    out = []
    for k in item[6]:
        out += SH.get(k, [k])
    return out + EXTRA_SH.get(item[1], [])


def main():
    comp = json.loads((HERE / "compreensao-aula.json").read_text())
    blocos = comp["blocos"]
    bloco_de = lambda u: next(b for b in blocos if b["laminas"][0] <= u <= b["laminas"][1])
    # ---- mapa ----
    passos = []
    for b in blocos:
        its = [i for i in plano.ITENS if b["laminas"][0] <= i[0] <= b["laminas"][1]]
        if not its:
            continue
        passos.append({"passo": b["titulo"], "laminas": b["laminas"], "itens": [
            {"id": i[1], "tipo": i[2], "o_que": i[3], "fonte": f"unidade {i[0]}; {i[4]}", "termos": i[5], "cards": chaves(i)} for i in its]})
    basicos = []
    for i in plano.ITENS:
        for k in chaves(i):
            if k.startswith("id-"):
                basicos.append({"alvo": k[3:].replace("-", " "), "fonte": f"unidade {i[0]}; {i[4]}", "cards": [k], "estado": "agora",
                                "modalidade": "identificacao", "kenhub_disponivel": True})
    mapa = {"objetivos_da_aula": comp["o_que_a_aula_ensina"],
            "cronograma": {"aulas_vizinhas": ["01 Construção morfofuncional (13/10)", "02 Fisiologia: comunicação celular e arco reflexo (13/10)",
                                               "04 Diencéfalo, núcleos da base, telencéfalo e irrigação (27/10)", "05 Fisiologia: sistemas neurovegetativos (03/11)",
                                               "06 Meninges, ventrículos e líquor (04/11)", "Vias neurais e fisiologia do cerebelo (aulas futuras)"],
                           "conferido": "Cronograma 2026 UC07 Turma B lido; AN01 ao vivo (148 notas) lida inteira para associar em vez de repetir; vias/tratos, núcleos e circulação liquórica completa ficam nas aulas próprias."},
            "passos": passos,
            "fora": [{"o_que": "Tratos ascendentes/descendentes dentro dos funículos", "motivo": "outra aula: vias neurais (o professor: 'vocês vão ter uma aula depois só sobre isso')"},
                     {"o_que": "Núcleos individuais dos nervos cranianos", "motivo": plano.DESTINO_AN01["Núcleos dos nervos cranianos (III, VI, XII e demais)"]},
                     {"o_que": "Componentes funcionais (aferente/eferente somático/visceral geral/especial) dos nervos cranianos", "motivo": "Machado cap11 §2 aprofunda além da aula; a aula pede origem, saída e função"},
                     {"o_que": "Circulação completa do líquor e cisternas", "motivo": "outra aula: 06 Meninges, ventrículos e líquor"},
                     {"o_que": "Fibras musgosas e trepadeiras, circuitos cerebelares", "motivo": "o professor remete à fisiologia do cerebelo"},
                     {"o_que": "17 lóbulos e 8 fissuras do cerebelo", "motivo": "Machado: só nódulo, flóculo, tonsila, fissuras posterolateral e prima precisam ser memorizados"}],
            "extras_fora_da_aula": [],
            "uc07_basico_e_destino": {"basicos": basicos, "destinos_an01": plano.DESTINO_AN01}}
    (HERE / "mapa-de-profundidade.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1))
    # ---- inventário (SLIDES) ----
    titulos = {}
    for line in (HERE / "fontes" / "slides.txt").read_text().split("===== página ")[1:]:
        n, rest = line.split(" =====\n", 1)
        titulos[int(n)] = rest.split("\n", 1)[0]
    slides = []
    for u in range(1, 63):
        its = [i for i in plano.ITENS if i[0] == u]
        if u in plano.REPETICAO:
            slides.append((u, "repeticao", f"Unidade {u}: {titulos[u]}", []))
        else:
            slides.append((u, "conteudo", f"Unidade {u}: {titulos[u]}", [(i[1], i[3], chaves(i)) for i in its]))
    inv = (HERE / "inventario.py").read_text().split("SLIDES = [")[0]
    inv = inv.replace('"<curto>"', '"u7an03"').replace('"<Aula (UC Pn; professor)>"', '"UC07 Anatomia 03 — medula, plexos, nervos, tronco, nervos cranianos e cerebelo (14/10/2026; Jacomo e equipe)"')
    body = "SLIDES = " + json.dumps(slides, ensure_ascii=False, indent=0) + "\nJUSTIFICATIVAS = {}\nFIGURA_SEM_CARD = {}\n"
    body += 'CAPITULO = [("Machado 3ed cap4, 5 e 11", [])]\nEXERCICIOS = [("Provas UC07: não localizadas (Davi 05/11)", []), ("Monitoria Neuroanato 2 (aula 03)", []), ("Apostila guia aulas 2–3", [])]\n'
    (HERE / "inventario.py").write_text(inv + body)
    # ---- motivações ----
    razoes = {"explicar": "Sem a causa, o nome vira decoreba que se perde; com ela Davi reconstrói a anatomia e prevê a consequência clínica nas aulas seguintes.",
              "e-se": "É a pergunta que a clínica topográfica faz (onde está a lesão, onde entra a agulha); saber prever é o que dura além da prova.",
              "distinguir": "São vizinhos que se confundem na peça e na prova; o critério que separa precisa ser recuperado junto com os nomes.",
              "organizar": "O conjunto é cobrado como tabela/mapa; recuperar a composição inteira evita lembrar itens soltos sem lugar.",
              "decorar": "É marco anatômico que o médico usa para se orientar no SNC e nas imagens; precisa ser reconhecido de imediato."}
    mot = {"motivacoes": [{"id": f"m-{i[1]}", "item_mapa": i[1], "reconstruir": i[3], "por_que_dura": razoes[i[2]], "depois_de": "",
                           "atendida_por": []} for i in plano.ITENS]}
    (HERE / "motivacoes.json").write_text(json.dumps(mot, ensure_ascii=False, indent=1))
    print(len(passos), "passos;", sum(len(p["itens"]) for p in passos), "itens;", len(basicos), "identificações;", len(slides), "unidades")


if __name__ == "__main__":
    main()
