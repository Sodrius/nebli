"""G12: gera registro io_contexto.json, inventário, máscaras novas (só leitura do Anki) e previews."""
import json, re, sys
from pathlib import Path
from PIL import Image
from nebli.decks import Anki
from nebli.kenhub import io_contexto as ic
P = Path(__file__).parent
M = Path.home() / "Library/Application Support/Anki2/User 1/collection.media"
IMG = P / "img"
CS, CV, CC = "da medula espinal", "do quarto ventrículo", "do tálamo"
# (nid, nome completo, contexto, critério, motivo)
D = "desambigua"; P_ = "pedido_davi_qualificador_oficial"
T = []
def add(nids, nucleo, ctx, crit, motivo):
    for n in (nids if isinstance(nids, (list, tuple)) else [nids]):
        T.append((n, f"{nucleo} {ctx}", ctx, crit, motivo))
add([1792328824811, 1792697131706], "Sulco mediano posterior", CS, D, "mesmo nome existe no bulbo (tronco); Sinonimos traz 'da medula espinal'")
add([1792244814243, 1792572870643], "Sulco mediano posterior", "do bulbo", D, "card do tronco (visão geral); mesmo nome da medula; Latim sem qualificador, confirmar na figura")
add([1792328853316, 1792697131149], "Fissura mediana anterior", CS, D, "mesmo nome no bulbo; Davi 1792697131149 antes pediu curto, agora pede o oficial")
add(1792328874240, "Pia-máter", CS, D, "pia-máter craniana existe em 2 cards; Sinonimos 'Pia-máter da medula espinal'")
add(1792328884293, "Aracnoide", CS, D, "aracnoide craniana existe em 2 cards")
add([1792439732048, 1792572870743], "Pia-máter", "craniana", D, "contraste com a pia-máter da medula; deck Meninges cranianas")
add([1792439726023, 1792572870741], "Aracnoide", "craniana", D, "contraste com a aracnoide da medula; deck Meninges cranianas")
add([1792328889146, 1792697130528], "Corno lateral", CS, D, "'corno' também é do ventrículo lateral")
add([1792329748263, 1792697130129], "Corno posterior", CS, D, "'corno' também é do ventrículo lateral")
add([1792329749413, 1792697129929], "Corno anterior", CS, D, "existe 'Corno anterior do ventrículo lateral'")
add([1792329743638, 1793966747233], "Canal central", CS, D, "canal central também do bulbo fechado/abertura; Sinonimos oficial")
add([1792329755437, 1792697132916], "Funículo anterior", CS, D, "exemplo literal de Davi; há 'Funículo lateral do bulbo'")
add(1794329932835, "Funículo lateral", CS, D, "contraste com 'Funículo lateral do bulbo' (EN: of spinal cord)")
add(1792697131903, "Sulco anterolateral", CS, D, "sulco anterolateral também existe no bulbo (tronco)")
add(1792697132103, "Sulco posterolateral", CS, D, "idem, bulbo × medula")
add(1792697132305, "Sulco intermédio posterior", CS, D, "Sinonimos oficial 'da medula espinal'")
for n, nu in ((1792329714816, "Núcleo marginal"), (1792329719463, "Núcleo próprio"), (1792329721786, "Núcleo intermediolateral"),
              (1792329724062, "Núcleos motores mediais"), (1792329750587, "Núcleos motores laterais")):
    add(n, nu, CS, P_, "nome oficial do Kenhub em Sinonimos traz 'da medula espinal'; único na medula, mas Davi pediu o qualificador em todos")
add(1792329715983, "Substância gelatinosa", "do corno posterior", P_, "Latim 'cornu posterioris', EN 'of posterior horn'; Sinonimos diz 'da medula espinal'")
add(1792244824618, "Área vestibular", CV, D, "'área vestibular' também é do ouvido interno; Sinonimos oficial")
add(1792446782817, "Abertura mediana", CV, D, "genérico (aberturas do 4º ventrículo: mediana × lateral)")
add(1792696997757, "Recesso lateral", CV, D, "genérico; outro IO já traz 'Recesso lateral do 4.º ventrículo'")
add(1792696997953, "Abertura lateral", CV, D, "outro IO já traz 'Abertura lateral do quarto ventrículo'")
add(1792696998307, "Plexo corioide", CV, D, "pedido de Davi (1792696998307); há plexo corioide em 3 ventrículos")
add(1792348892384, "Recesso infundibular", "do terceiro ventrículo", P_, "EN/Sinonimos 'do 3.º ventrículo'")
add(1792440395820, "Recesso pineal", "do terceiro ventrículo", P_, "EN/Sinonimos 'do 3.º ventrículo'")
add([1792244827020], "Sulco mediano", "da fossa romboide", D, "'sulco mediano' é genérico (língua, medula)")
add(1792244828142, "Eminência medial", "da fossa romboide", D, "contraste com 'Eminência mediana do hipotálamo'")
add(1792244829420, "Sulco limitante", "da fossa romboide", D, "'sulco limitante' existe também na medula embrionária")
add(1792345644467, "Pulvinar", CC, P_, "Sinonimos oficial")
add([1792345975792, 1792345977592], None, CC, D, "")
T = [t for t in T if "None" not in t[1]]
add(1792345975792, "Núcleos anteriores", CC, D, "há núcleos anteriores do hipotálamo")
add(1792345977592, "Núcleos laterais", CC, D, "há área/núcleos laterais do hipotálamo")
add(1792345979717, "Núcleo ventral anterior", CC, P_, "Sinonimos oficial")
add(1792345987491, "Núcleos intralaminares", CC, P_, "mesmo grupo do tálamo; Sinonimos oficial")
add(1792345989291, "Núcleos medianos", CC, P_, "mesmo grupo do tálamo; Sinonimos oficial")
H = "do hipotálamo"
add(1792346376214, "Núcleo paraventricular", H, D, "há núcleo paraventricular do tálamo")
add(1792346381716, "Núcleo ventromedial", H, D, "há núcleos ventromediais no tálamo")
add(1792346383240, "Núcleo dorsomedial", H, D, "idem")
add(1792346386189, "Núcleo posterior", H, D, "nome genérico; tálamo também")
add(1792346802214, "Eminência mediana", H, D, "contraste com 'Eminência medial' da fossa romboide")
add(1794421451776, "Núcleo arqueado", H, D, "há 2 IO 'Núcleo arqueado do bulbo raquidiano'; este está no deck do diencéfalo")
HI = "da hipófise"
add(1792244787869, "Infundíbulo", HI, D, "infundíbulo também da tuba uterina/hipotálamo")
add(1792346789065, "Parte distal", HI, D, "'parte' genérico; Sinonimos oficial")
add(1792346790590, "Parte intermédia", HI, D, "idem")
add(1792346792089, "Parte tuberal", HI, D, "idem")
add(1792346800215, "Haste infundibular", "da neuro-hipófise", P_, "Sinonimos oficial")
add([1792346810265, 1792346811715], None, "", D, "")
T = [t for t in T if "None" not in t[1]]
add(1792346810265, "Rede capilar primária", "do sistema porta-hipofisário", D, "genérico; EN 'of hypophyseal portal system'")
add(1792346811715, "Rede capilar secundária", "do sistema porta-hipofisário", D, "idem")
GF = "do giro frontal inferior"
add(1792348470659, "Parte triangular", GF, D, "'parte' genérico; Sinonimos oficial")
add([1794421452012], "Parte opercular", GF, D, "irmão da parte triangular; qualificador pelo irmão e deck Telencéfalo")
add([1794421452013], "Parte orbital", GF, D, "idem; 'parte orbital' também em outras estruturas")
add(1792438789072, "Perna posterior", "da cápsula interna", D, "'perna' genérico; EN 'of internal capsule'")
add(1792438790250, "Perna anterior", "da cápsula interna", D, "idem")
add(1792439721823, "Camada periosteal", "da dura-máter", D, "genérico")
add(1792439723323, "Camada meníngea", "da dura-máter", D, "Sinonimos oficial")
add(1792328894044, "Ramo posterior", "do nervo espinal", D, "'ramo posterior' é genérico")
add(1792697134127, "Raiz anterior", "do nervo espinal", D, "raiz anterior × posterior; EN 'of spinal nerve'")
add(1792328902764, "Ramo comunicante cinzento", "do nervo espinal", P_, "Sinonimos oficial")
add(1792697441328, "Substância branca", "do cerebelo", D, "mesmo nome 'Substância branca' em outro IO; Davi 1792697441328 já pediu cloze curto, agora qualificador visível")
add(1792344666298, "Folium", "do vérmis", D, "'folium' isolado não situa")

FORCAR = {1792329755437, 1792697132916}   # pedido do coordenador: ponta dentro de um funículo, não na fissura


def ajustar_ponta(f, nid, N=10):
    """Se a ponta herdada não entra no verde (círculo de 14 px com <20% de verde, ou <=5 px de verde nos 20 px à frente) ou é um caso forçado,
    avança a ponta ao longo da própria direção até 10 px DENTRO da massa verde; sem verde à frente, usa planejar_seta e entra 10 px."""
    import numpy as np
    base = M / re.search(r'src="([^"]+)"', f["Imagem"]).group(1)
    try:
        m = ic.mascara.regiao(str(base), margem=0)
    except ValueError:
        return None, "sem_verde"
    for campo in ("MascaraP", "MascaraR"):
        try:
            ponta, cauda = ic.seta_da_mascara((M / re.search(r'src="([^"]+)"', f[campo]).group(1)).read_bytes()); break
        except Exception:
            continue
    else:
        return None, "sem_seta"
    px, py = ponta; dx, dy = px - cauda[0], py - cauda[1]; n = np.hypot(dx, dy); dx, dy = dx / n, dy / n
    H, W = m.shape
    yy, xx = np.ogrid[:H, :W]
    frac = m[(xx - px) ** 2 + (yy - py) ** 2 <= 14 ** 2].mean()
    dentro = lambda x, y: 0 <= int(round(y)) < H and 0 <= int(round(x)) < W and m[int(round(y)), int(round(x))]
    ahead = sum(dentro(px + dx * t, py + dy * t) for t in range(1, 21))
    if not (frac < 0.20 or ahead <= 5 or nid in FORCAR):
        return None, "ok"
    t0 = next((t for t in range(0, 61) if dentro(px + dx * t, py + dy * t)), None)
    if t0 is None:   # a seta aponta para o vazio: replaneja sobre a maior parte do verde
        pt, _, _ = ic.mascara.planejar_seta(ic.mascara.dilatar(m, 3), (200, 60))
        ang = np.arctan2(pt[1] - ic.mascara._componentes(m)[0][0].mean(), pt[0] - ic.mascara._componentes(m)[0][1].mean()); dx, dy = np.cos(ang), np.sin(ang)
        px, py = pt[0] - dx * 4, pt[1] - dy * 4; t0 = 0
    for fundo in range(N, -1, -1):
        x, y = px + dx * (t0 + fundo), py + dy * (t0 + fundo)
        if dentro(x, y):
            return {"ponta": [float(x), float(y)], "cauda": [float(x - dx * 170), float(y - dy * 170)]}, f"ajustada(frac={frac:.2f},a_frente={ahead})"
    return None, "sem_interior"


def main(aplicar_midia=True):
    A = Anki()
    ids = [t[0] for t in T]
    assert len(ids) == len(set(ids)), "nid repetido"
    notas = {n["noteId"]: {k: v["value"] for k, v in n["fields"].items()} for i in range(0, len(ids), 100) for n in A("notesInfo", notes=ids[i:i+100])}
    reg, inv, sim, falhas, ajustes = {}, [], [], [], {}
    for nid, nome, ctx, crit, motivo in T:
        f = notas[nid]
        try:
            seta_novo, status = ajustar_ponta(f, nid)
            ajustes[nid] = status
            novos, arqs, meta = ic.gerar(f, M, nome, ctx, seta=seta_novo, destino=IMG)
        except Exception as e:
            falhas.append({"nid": nid, "nome_completo": nome, "erro": f"{type(e).__name__}: {e}"})
            reg[str(nid)] = {"nucleo": ic.mascara.nucleo_de(nome, ctx), "contexto": ctx, "nome_completo": nome, "nome_pt_antes": re.sub("<[^>]+>", "", f["Nome PT"]), "seta": None}
            inv.append({"nid": nid, "nome_pt_atual": re.sub("<[^>]+>", "", f["Nome PT"]), "nome_completo": nome, "nucleo": reg[str(nid)]["nucleo"], "contexto": ctx, "criterio": crit, "motivo": motivo + " (figura-base já composta, sem verde: só Nome PT; máscara nova exige a figura Kenhub original)", "midia": []})
            sim.append({"nid": nid, "campos": {"Nome PT": nome}, "motivo": motivo + ". Só Nome PT; máscaras antigas mantidas.", "criterio": crit}); continue
        assert meta["ponta_na_mascara"], nid
        nucleo = meta["nucleo"]
        reg[str(nid)] = {"nucleo": nucleo, "contexto": ctx, "nome_completo": nome, "nome_pt_antes": re.sub("<[^>]+>", "", f["Nome PT"]),
                         "seta": {"ponta": meta["ponta"], "cauda": meta["cauda"]}}
        inv.append({"nid": nid, "nome_pt_atual": re.sub("<[^>]+>", "", f["Nome PT"]), "nome_completo": nome, "nucleo": nucleo, "contexto": ctx,
                    "criterio": crit, "motivo": motivo, "nome_en": re.sub("<[^>]+>", "", f["Nome EN"]), "latim": re.sub("<[^>]+>", "", f["Latim"]),
                    "midia": sorted(arqs), "seta": ajustes[nid]})
        sim.append({"nid": nid, "campos": {k: novos[k] for k in ("Nome PT", "MascaraP", "MascaraR") if k in novos} | ({"Sinonimos": novos["Sinonimos"]} if "Sinonimos" in novos else {}),
                    "motivo": f"{motivo}. Frente '{meta['texto_frente']}', verso '{nome}'.", "criterio": crit})
        # preview composto
        base = Image.open(M / re.search(r'src="([^"]+)"', f["Imagem"]).group(1)).convert("RGBA")
        for lado, arq in zip("qr", sorted(arqs)):
            o = Image.open(IMG / arq).convert("RGBA").resize(base.size); c = base.copy(); c.alpha_composite(o)
            c.convert("RGB").save(P / "preview-g12" / f"{nid}-{lado}.jpg", quality=80) if (P / "preview-g12").exists() else None
    (Path("/Users/davisousa/NEBLI/nebli/kenhub/io_contexto.json")).write_text(json.dumps(reg, ensure_ascii=False, indent=1))
    (P / "inventario-io-contexto-G12.json").write_text(json.dumps(inv, ensure_ascii=False, indent=1))
    (P / "similares-G12.json").write_text(json.dumps([s for s in sim if s["nid"] not in (1792696998307, 1792572870679)], ensure_ascii=False, indent=1))
    (P / "g12-ajustes.json").write_text(json.dumps({str(k): v for k, v in ajustes.items()}, indent=1)); (P / "g12-falhas.json").write_text(json.dumps(falhas, ensure_ascii=False, indent=1)); print(len(falhas), "falhas"); print(len(inv), "no inventário")
if __name__ == "__main__":
    main()
