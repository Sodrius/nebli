"""Correções auditáveis da rodada de comentários de 03/11/2026."""
import base64
import json
from datetime import datetime
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

HERE = Path(__file__).resolve().parent
A = Anki()
DATE = "03, 11, 26"
IMG = 'style="width:100%;max-width:850px;height:auto"'

edits = {
 1791014714525: {"Text": "During the {{c1::gastric}} phase, <b>stomach distension and nutrients</b> stimulate <b>acid secretion</b> through neural reflexes and gastrin."},
 1791625436032: {"Text": "With <b>TGF-β</b> present during naïve CD4+ T-cell differentiation, {{c1::IL-6}} favors <b>Th17</b> over induced Tregs."},
 1791629595197: {"Extra": "IgG is the main neutralizing antibody in blood; IgA acts on mucosae.<br><br><img src=\"im49-neutralizacao-slide43-20261103.png\" " + IMG + "><br><small>Aula IM49, slide 43: anticorpos impedem a ligação ao receptor da célula.</small>"},
 1791630172920: {"Extra": "Example: a riboswitch that binds S-adenosylmethionine (SAM).<br><br><img src=\"bm54-riboswitch-traducao-slide11-20261103.png\" " + IMG + "><br><small>Aula BM54, slide 11: ligante muda a dobra do RNA.</small>"},
 1791630174044: {"Extra": "Other riboswitches form a transcriptional terminator instead.<br><br><img src=\"bm54-riboswitch-traducao-slide11-20261103.png\" " + IMG + "><br><small>Aula BM54, slide 11: a dobra cobre o sítio de ligação do ribossomo.</small>"},
 1792695020938: {"Extra": "HA binds sialic acid on the host cell, enabling entry by endocytosis.<br><br><img src=\"mb58-ha-na-slide134-20261103.png\" " + IMG + "><br><small>Aula MB58, slide 134: HA liga; NA cliva o ácido siálico na saída.</small>"},
 1792753608593: {"Extra": "On reactivation it travels back down the axon to the epithelium.<br><br><img src=\"mb59-hsv-latencia.png\" " + IMG + ">"},
 1792753616942: {"Text": "In severe <b>influenza</b> and COVID-19, the host immune response can contribute to tissue damage: {{c1::<b>immunopathology</b>}}.", "Extra": "Direct viral injury can also occur; the proportion varies by disease and phase. In hepatitis B, virus-specific T cells are a major cause of hepatocyte injury."},
 1792786396137: {"Text": "<b>Bacterial trp attenuation</b> works because a ribosome translates the leader while its RNA is still being {{c1::transcribed}}. The eukaryotic {{c2::nucleus}} separates these processes."},
 1792786398632: {"Text": "After a <b>Cas9 cut</b>, repair by NHEJ can insert or delete bases ({{c1::indels}}). A coding indel that shifts the reading frame may cause {{c2::loss of function}}."},
 1792786404060: {"Text": "<div data-nebli-organizacao=\"true\"><b>Guide–target pairing</b> in RNA silencing:<br>- Extensive pairing: {{c1::Argonaute cleavage}}<br>- Partial pairing: {{c1::translation repression}} and mRNA decay</div>"},
 1793199677071: {"Extra": "Normal cells stop growing when they touch and stay in a monolayer; a transformed cell keeps dividing over its neighbors.<br>Each focus, like each plaque, comes from one infectious event.<br><br><img src=\"mb60-foco-slide22-legivel-20261103.png\" " + IMG + "><br><small>Aula MB60, slide 22: monolayer versus focus.</small>"},
 1793301692166: {"Text": "<div data-nebli-organizacao=\"true\"><b>Viral syncytium vs. granuloma giant cell</b>:<br>- Viral fusion creates a {{c1::syncytium}} of infected cells.<br>- Macrophage fusion within organized inflammation creates a {{c1::granuloma giant cell}}.</div>", "Extra": "A syncytium can form in epithelium after viral fusion proteins join adjacent cells. A granuloma contains activated macrophages and a lymphocyte rim; necrosis is possible but not required.<br><br><img src=\"pt61-sincicio.png\" style=\"width:100%;max-width:650px;height:auto\">"},
 1793301693666: {"Extra": "Innate IFN-I and NK responses act early. T cells then kill infected cells, while antibodies neutralize extracellular virions.<br><br><img src=\"pt61-curva2.png\" " + IMG + ">"},
}

ack = {
 1792170505326: "Conferi os dois cards de equinocandinas: o duplicado já está suspenso; preservei o outro para revisão.",
 1792176896658: "Registrei a imagem à direita como referência para novos cards de brotamento de base larga; entre os cards vivos, este é o alvo visual direto.",
 1792695019915: "O organizador HA × NA foi incorporado aos exemplares: entrada por ligação versus saída por clivagem.",
 1792695033091: "Conferi a família Reoviridae no acervo: mantive os cards que cobrem o recorte da aula; o restante trata de clínica de rotavírus ou de outro recorte.",
 1792713410955: "Conferi os cards AnKing de varizes gastrointestinais; os mecanismos anatômicos pertinentes estão representados. Alguns cards clínicos específicos já estavam suspensos.",
 1792753624591: "Registrei como exemplar: duas proteínas da influenza recuperadas juntas no contexto da variação antigênica.",
 1792788316281: "Análise incorporada ao guia e à rubrica do revisor: negrito situa contexto/ação visível, sublinhado marca contraste útil e a lacuna fica limpa.",
}

stale = {
 1792695022241: "Reavaliei a frente atual: o par early/late e seus verbos visíveis orientam as duas respostas curtas no mesmo card.",
 1792695033836: "Reavaliei a frente atual: os três termos curtos saem juntos em um único índice, preservando a sequência.",
 1792695057292: "Reavaliei a frente atual: os quatro limites estão em duas recuperações de duas lacunas curtas, com contexto em cada linha.",
 1792756972610: "Reavaliei a frente atual: NSP4 e perda de lactase ficam visíveis e induzem os dois componentes secretor/osmótico.",
 1792786399910: "Reavaliei a frente atual e a figura Dicer/RISC: a sequência e a imagem já estão legíveis no verso.",
}

media = {
 "im49-neutralizacao-slide43-20261103.png": "im49-neutralizacao-slide43.png",
 "bm54-riboswitch-traducao-slide11-20261103.png": "bm54-riboswitch-traducao-slide11.png",
 "mb58-ha-na-slide134-20261103.png": "mb58-ha-na-slide134.png",
 "mb60-foco-slide22-legivel-20261103.png": "mb60-foco-slide22-legivel.png",
}

def append(old, new):
    return old + ("<br><br>" if old.strip() else "") + new

def main():
    all_ids = sorted(set(edits) | set(ack) | set(stale))
    notes = {n["noteId"]: n for n in A("notesInfo", notes=all_ids)}
    backup = {str(k): {"fields": {f: v["value"] for f, v in n["fields"].items()}, "tags": n["tags"]} for k, n in notes.items()}
    (HERE / "backup-antes-lote.json").write_text(json.dumps(backup, ensure_ascii=False, indent=1))
    done = []
    with escrita(A, "comentarios-2026-11-03", sync=False):
        for name, src in media.items():
            data = base64.b64encode((HERE / "figuras" / src).read_bytes()).decode("ascii")
            A("storeMediaFile", filename=name, data=data)
        for nid in all_ids:
            if nid in em_tela(A):
                print("PULADO EM TELA", nid)
                continue
            n = A("notesInfo", notes=[nid])[0]
            vals = {f: v["value"] for f, v in n["fields"].items()}
            fields = edits.get(nid, {}).copy()
            if nid in ack:
                fields["NEBLI_Resposta"] = append(vals.get("NEBLI_Resposta", ""), ack[nid])
                fields["NEBLI_Comentario"] = append(vals.get("NEBLI_Comentario", ""), f"VISTO, {DATE} (Codex).")
            else:
                if nid in stale:
                    fields["NEBLI_Resposta"] = append(vals.get("NEBLI_Resposta", ""), stale[nid])
                if vals.get("NEBLI_Comentario", "").strip():
                    fields["NEBLI_Comentario"] = append(vals["NEBLI_Comentario"], f"CORRIGIDO, {DATE} (Codex).")
            if fields:
                A("updateNoteFields", note={"id": nid, "fields": fields})
            cmds = [t for t in n["tags"] if t.startswith("NEBLI::comando::")]
            if cmds:
                A("removeTags", notes=[nid], tags=" ".join(cmds))
            done.append(nid)
    (HERE / "lote-aplicado.json").write_text(json.dumps({"em": datetime.now().isoformat(), "nids": done}, indent=1))
    print("Aplicados", len(done), done)

if __name__ == "__main__": main()
