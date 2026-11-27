# Especificação — 85 Telômeros e defeitos de reparo do DNA (UC03 P4, Biologia Molecular; 27 lâminas + transcrição de 52 páginas,
# cruzadas com gabarito, apostila de BM, UC3.pdf, apostila de Patologia, Robbins cap. 7 e 8 provas). Pipeline v21: todo card aponta
# os itens da lista.json que faz lembrar; as evidências (fala, livro, prova, apostila) entram pelo campo `mesma_relacao` da lista.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas → autoral (au, filho de Modelo).
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # noqa: F401

PIPELINE_VERSAO = 21
REESCRITA_MOTIVOS = {
 "ak-hr-atm-fa": {"Text": "sublinhado dentro das lacunas trocado por negrito na resposta (padrão aprovado por Davi em 25/11)", "Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "ak-bloom-blm": {"Extra": "nota sem verso: acrescentada uma linha com a consequência (quebras cromossômicas e cânceres precoces), Robbins p. 324"},
 "ak-mcat-ttaggg": {"Extra": "a limpeza do crédito levou junto a frase da heterocromatina; a frase volta como linha do verso"},
 "ak-t1418": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "ak-igh-constitutivo": {"Text": "sublinhado dentro da lacuna trocado por negrito na resposta (padrão aprovado por Davi em 25/11)"},
 "ak-fl-indolente": {"Text": "a pergunta dava as duas alternativas (aggressive ou indolent), o que entrega a resposta (MODELOS-AUTORAL B5); virou frase com lacuna na resposta", "Extra": "créditos das figuras retirados de baixo das imagens (MODELOS-AUTORAL C5); acrescentada uma linha com o porquê (Robbins p. 317)"},
 "ak-ber-ciclo": {"Text": "lacuna de quatro palavras (Throughout the cell cycle) reduzida à palavra que se decora (MODELOS-AUTORAL B4)", "Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "ak-erro-replicacao": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "ak-ner-g1": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "ak-mmr-s": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "ak-hr-brca-cancer": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "ak-vorinostat-ctcl": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "ak-fanconi-dsdna": {"Text": "sublinhado dentro da lacuna trocado por negrito na resposta (padrão aprovado por Davi em 25/11)", "Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5); conteúdo preservado"},
 "sh-1792117384149": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792117386296": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792117386546": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792117383346": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1791625429657": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792240993367": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1794544519092": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1794544523666": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792240993866": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1795105949460": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792241905673": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792241903896": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1795231899629": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1791730470358": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1795105948704": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792786398382": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792241904671": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1794420135631": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1795205213229": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1795205213550": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792241905171": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1792241904921": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1791631346617": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "sh-1791631347641": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula, puxa a nota para o deck (F-20261127-CLAUDE-01) e não muda o campo"},
 "ak-fl-shm": {"Extra": "quebra de linha vazia do fim retirada pela normalização do build; conteúdo preservado"},
 "ak-p53-cdk4": {"Extra": "duas figuras lado a lado em largura fixa (321 px) ficavam pequenas no celular; ficou a ilustração AnKing p53 → p21 ⊣ CDK4 → Rb/E2F em largura responsiva; a da OpenStax repete o card associado do E2F; crédito retirado"},
 "ak-mmr-pol-ligase": {"Extra": "figura original era de reparo por excisão de dímero (NER), não de MMR; trocada pela ressíntese do MMR da lâmina 17 (revisor único, 27/11)"},
 "sh-1795185232953": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1792117386797": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1792240993017": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1792240994116": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1792241906173": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1795231899007": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1795205213905": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1792241903545": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1792241903296": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1792241904246": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1795185235447": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1795205209626": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1794420146313": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1791627547302": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1791631344492": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
 "sh-1791631347467": {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"},
}
SECOES_MOTIVO = ("Seções do tema varridas inteiras e decididas card a card em busca/varredura-anking.json: B&B DNA_Repair, First Aid "
                 "DNA_repair (HR, NHEJ, BER, MMR, NER, xeroderma), Telomerase, apoptose intrínseca e extrínseca, Limitless_Replicative_"
                 "Potential, DNA_methylation, Histone_acetylation e Histone_deacetylation; a maior parte já tem cópia NEBLI viva nas UC01, "
                 "UC02 e UC03 e entra associada, puxada para o deck desta aula (F-20261127-CLAUDE-01). Refação de 27/11: mais 9 seções "
                 "lidas inteiras (B&B Apoptosis e Cell Cycle, FA P53, Follicular Lymphoma, Bcl-2, BRCA, Lynch, Chromatin, HDAC inhibitors, "
                 "Physeo/Sketchy/Pixorize DNA repair) e os 21 não-HY das seções originais.")
SECOES_DA_AULA = _json.loads((HERE / "busca" / "secoes-escolhidas.json").read_text())
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-bm85-20261127a"
SHORT = "bm85"
LESSON = "2026-uc03-biologia-molecular-85-telomeros-reparo-dna"
DECK = "NEBLI::UC03::P4::Biologia Molecular::85 Telômeros e reparo do DNA"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes A-I) + GUIA-4 + pipeline v21, 27/11/2026"
IMGS = ("bm85-curva-imortal.png", "bm85-uncapping-b.png", "bm85-ponte-b.png", "bm85-ber-b.png", "bm85-ber-long.png", "bm85-ner-b.png", "bm85-ner-c.png", "bm85-ber-c.png", "bm85-mmr-b.png", "bm85-mmr-futil.png", "bm85-hr-b.png", "bm85-chk-cascata.png", "bm85-mmr-ressintese.png", "bm85-curva.png", "bm85-uncapping.png", "bm85-ponte.png", "bm85-poliploidia.png", "bm85-ber.png", "bm85-ner.png",
        "bm85-mmr.png", "bm85-nhej.png", "bm85-hr.png", "bm85-epigenoma.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
BUSCA = ("Três caminhos (27/11/2026): seções de recurso do AnKing (16 seções do tema, decisão por card); significado + palavra em "
         "todos os acervos com uma consulta por item da lista (201 consultas, busca/semantica.jsonl); cópias NEBLI vivas achadas pela "
         "tag NEBLI::source e pelo acervo NEBLI-vivo nas aulas UC01 BM21/BC41, UC02 BM12, UC03 Pt09/Pt13/75/76/78/79 entram associadas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

CARDS = [
 # ── B1 Evasão da apoptose (L2) ───────────────────────────────────────────────────────────────────────────────────────────
 # F-20261127-CLAUDE-01: o AnKing da via intrínseca (Pt09, UC01 BC41, 45, 76) carrega o bloco; autoral só para a lista da lâmina 2
 au("au-evasao-org",
    ORG("How <b>cancer cells</b> switch off <u>intrinsic apoptosis</u>:<br><br>- <b>sensor</b> lost: {{c1::<b>p53</b>}}<br>- <b>blockers</b> gained: {{c1::<b>BCL2</b>}} and {{c1::<b>MCL1</b>}}"),
    "V-pilar", "A-B1", "três mecanismos da lâmina 2", 2, "lâmina 2 (lista do professor) e fala p. 8",
    extra="Without p53 (gene TP53), PUMA and NOXA are not made<br>BCL2 and MCL1 hold BAX and BAK, so cytochrome c stays in the mitochondria",
    itens=["L2"], porque_no_card="BCL2 and MCL1 hold BAX and BAK, so cytochrome c stays in the mitochondria",
    lacuna="AnKing tem BCL-2 e p53 em cards soltos; nenhum reúne os três mecanismos da lâmina nem cita MCL1"),
 au("au-marcas-moleculas",
    ORG("<b>Hallmark</b> each molecule sustains:<br><br>- <u>telomerase</u> reactivated: replicative {{c1::<b>immortality</b>}}<br>- <u>mismatch repair</u> lost: genomic {{c1::<b>instability</b>}}<br>- <u>BCL2</u> overexpressed: resisting cell {{c1::<b>death</b>}}"),
    "A-aula", "A-B1", "marca do câncer → molécula (P4 2017 Q4.1)", 2, "abertura da aula (fala p. 4 e 6) e P4 2017 Q4.1",
    extra="Telomerase lets cells pass senescence and crisis<br>Without mismatch repair, replication errors accumulate<br>BCL2 keeps damaged cells alive",
    itens=["F57p14-Q4.1-telo", "F57p14-Q4.1-MMR", "F57p14-Q4.1-apoptose", "F3p4", "F3p6"],
    porque_no_card="Without mismatch repair, replication errors accumulate",
    lacuna="FirstAid Hallmarks_of_cancer tem cards soltos por marca; nenhum liga marca → molécula como a prova pede"),
 sh(1792117384149, "verde", "A-B1", "via intrínseca = inativação do BCL-2", 2, "AnKing HY 1 (FA Intrinsic pathway), cópia da Pt09", itens=["L2a"]),
 sh(1795185232953, "azul", "A-B1", "BCL-2/BCL-xL estabilizam a membrana mitocondrial externa", 2, "cópia viva da aula 76; HY da seção intrínseca", itens=["L2a"]),
 sh(1792117386296, "verde", "A-B1", "BAX e BAK são pró-apoptóticas", 2, "AnKing HY 1 (FA Intrinsic pathway), cópia da Pt09", itens=["L2a"]),
 sh(1792117386546, "verde", "A-B1", "BCL-2 e BCL-xL são antiapoptóticas", 2, "AnKing HY 1 (FA Intrinsic pathway), cópia da Pt09", itens=["L2a"]),
 sh(1792117386797, "azul", "A-B1", "p53 ativa BAX e BAK, que formam poro na membrana externa", 2, "cópia viva da Pt09; HY da seção intrínseca", itens=["L2a", "L2c"]),
 sh(1795115396792, "verde", "A-B1", "p53: dano reparável → p21; dano persistente → apoptose (BAX, PUMA)", 2, "cópia viva da aula 75; fala p. 8", itens=["L2c"]),
 sh(1794545466437, "rosa", "A-B1", "citocromo c + Apaf1 = apoptossomo → caspase 9", 2, "cópia viva da UC01 BC41", itens=["L2b"]),
 sh(1792117383346, "azul", "A-B1", "caspases ativam proteases e endonucleases", 2, "AnKing HY 1 (FA Apoptosis), cópia da Pt09", itens=["L2b"]),
 sh(1794545466941, "rosa", "A-B1", "extrínseca × intrínseca pelo que as inicia", 2, "cópia viva da UC01 BC41", itens=["L2d"]),
 sh(1791625429657, "verde", "A-B1", "via extrínseca: FasL–CD95 ou TNF-α", 2, "AnKing HY 1 (FA Extrinsic pathway), cópia da aula 45", itens=["L2d"]),
 sh(1794545468812, "rosa", "A-B1", "caspase 8 cliva Bid e liga as duas vias", 2, "cópia viva da UC01 BC41; Robbins p. 316", itens=["L2e"]),
 # ── B2 Exemplos: BCL2 no linfoma folicular, E6/E7 do HPV (L3) ─────────────────────────────────────────────────────────────
 ak("ak-fl-t1418", 1481335315008, "R-detalhe", "A-B2", "linfoma folicular = t(14;18)", 3, "exemplo da lâmina 3; HY da busca", itens=["L3"]),
 ak("ak-t1418", 1481335336072, "A-aula", "A-B2", "t(14;18) superexpressa BCL-2", 3, "exemplo da lâmina 3; seção do linfoma", itens=["L3"]),
 ak("ak-igh-constitutivo", 1481335328926, "R-detalhe", "A-B2", "o locus IgH é expresso o tempo todo", 3, "Robbins p. 317 (BCL2 ao lado do locus IgH); seção FA Follicular lymphoma", itens=["L3"]),
 ak("ak-fl-indolente", 1481335444447, "R-detalhe", "A-B2", "linfoma folicular é indolente", 3, "lâmina 3 e Robbins p. 317 (acumula por não morrer)", itens=["L3"]),
 ak("ak-fl-shm", 1496162849677, "R-detalhe", "A-B2", "no linfoma folicular, B defeituosas não morrem na hipermutação", 3, "AnKing HY 3 (B&B Apoptosis); Robbins p. 317", itens=["L3"]),
 sh(1794844464398, "azul", "A-B2", "HPV: E6 degrada p53, E7 inativa pRb", 3, "cópia viva da aula 78; provas P3 2015 Q18 e 2016 Q1.3", itens=["L3a", "L3b"]),
 # ── B3 Telômeros: estrutura, encurtamento, telomerase (L4–L5) ─────────────────────────────────────────────────────────────
 au("au-telomero-quebra",
    "A critically short <b>telomere</b> loses its <u>cap</u>, so the cell reads the end as a {{c1::<b>double-strand break</b>}} and stops dividing",
    "V-pilar", "A-B3", "telômero curto = quebra de dupla fita", 4, "lâminas 4 e 7 e Robbins p. 317",
    extra="An intact telomere is heterochromatin that keeps the end from degradation and fusion<br>p53 and RB then hold the cycle",
    itens=["L4"], porque_no_card="so the cell reads the end as a",
    lacuna="AnKing diz que o encurtamento leva à senescência, não por que a ponta curta para o ciclo"),
 sh(1794622128859, "azul", "A-B3", "último primer da fita descontínua não é reposto: a ponta encurta", 4, "cópia viva da UC01 BM21; apostila p. 58", itens=["L4a"]),
 au("au-telomerase-germinativa",
    "<u>Germ cells</u> must divide for a lifetime, so they keep {{c1::<b>telomerase</b>}} active, whereas most somatic cells switch it off after birth",
    "A-aula", "A-B3", "quem expressa telomerase e por quê", 4, "lâmina 4 e fala p. 12 e 14",
    extra="Some stem cells keep low activity<br>In other cells telomeres shorten with each division",
    itens=["L4b"], porque_no_card="must divide for a lifetime, so they keep",
    lacuna="o HY de telomerase diz só que é transcriptase reversa; nenhum card liga a expressão à necessidade de dividir"),
 ak("ak-mcat-ttaggg", 1722600715295, "A-aula", "A-B3", "telômero = repetições TTAGGG", 5, "MCAT; lâmina 5", origin="MCAT", itens=["L5"]),
 sh(1792240993017, "verde", "A-B3", "telomerase adiciona TTAGGG às pontas 3'", 5, "cópia viva da aula 75; HY da seção Telomerase", itens=["L5"]),
 sh(1792240993367, "verde", "A-B3", "telomerase = DNA polimerase dependente de RNA (transcriptase reversa)", 5, "AnKing HY 2 (FA Telomerase), cópia da Pt13", itens=["L5b"]),
 au("au-tloop",
    "The telomere's 3′ overhang folds back into the duplex as a {{c1::<b>T-loop</b>}}, which with <u>shelterin</u> hides the end so it is not taken for a break",
    "A-aula", "A-B3", "alça T e shelterina protegem a ponta", 5, "lâmina 5 (complexo shelterina) e apostila p. 58",
    extra="Shelterin is a six-protein complex that also controls telomerase access<br>TRF2 and POT1 are two of its proteins",
    itens=["L5a"], porque_no_card="hides the end so it is not taken for a break",
    lacuna="nenhum acervo tem a alça T nem a shelterina"),
 au("au-tert",
    "In <b>telomerase</b>, the <u>protein</u> that synthesizes DNA is {{c1::<b>TERT</b>}}, and the <u>RNA</u> carrying the TTAGGG template is {{c1::<b>TERC</b>}}",
    "V-pilar", "A-B3", "TERT = subunidade catalítica; TERC = RNA molde", 5, "lâmina 5, apostila p. 58 e P4 2024 Q1.6",
    extra="TERT = telomerase reverse transcriptase<br>Raised TERT keeps tumor telomeres stable, so cells keep dividing",
    itens=["L5b"], porque_no_card="Raised TERT keeps tumor telomeres stable, so cells keep dividing",
    lacuna="AnKing tem telomerase como transcriptase reversa, sem os nomes TERT/TERC que a P4 2024 cobra"),
 au("au-ciclo-telomerase",
    ORG("<b>Telomerase</b> cycle on the 3′ end:<br><br>- {{c1::<b>binding</b>}} to the <b>end</b><br>- {{c1::<b>elongation</b>}} by one <b>TTAGGG</b><br>- {{c2::<b>translocation</b>}} to the <b>new</b> end<br>- {{c2::<b>dissociation</b>}} from the <b>longer</b> end"),
    "A-aula", "A-B3", "quatro passos da telomerase", 5, "lâmina 5 e apostila p. 59",
    extra="Translocation frees the template for the next repeat, so one enzyme adds many TTAGGG in a row",
    itens=["L5c"], porque_no_card="so one enzyme adds many TTAGGG in a row",
    lacuna="nenhum acervo tem os passos do ciclo da telomerase"),
 au("au-kb",
    "Human <u>telomeres</u> measure about {{c1::<b>8 to 12</b>}} kb at birth and lose roughly {{c1::<b>2 to 4</b>}} kb over a lifetime",
    "R-detalhe", "A-B3", "números do telômero", 5, "lâmina 5 e fala p. 14",
    extra="Each division leaves the last primer gap unfilled, so length falls with every round",
    itens=["L5d"], lacuna="nenhum acervo traz o comprimento em kb"),
 # ── B3 Senescência, crise, uncapping (L6–L9) ─────────────────────────────────────────────────────────────────────────────
 au("au-curva",
    "On the <b>telomere length</b> curve, the barrier at about 5 kb is {{c1::<b>senescence</b>}}, and after <u>bypass</u> the next one is {{c2::<b>crisis</b>}}",
    "V-pilar", "A-B3", "curva: senescência e crise", 6, "lâmina 6 (gráfico), fala p. 16 e Robbins p. 317",
    extra="Senescent cells live but stop dividing<br>Below 1 to 3 kb the ends fuse, so most cells die" + IMG("bm85-curva.png", 760),
    itens=["L6", "L6a"], porque_no_card="Below 1 to 3 kb the ends fuse, so most cells die",
    lacuna="AnKing e cópias vivas param na senescência; nenhum card tem a crise nem a leitura da curva"),
 sh(1792240994116, "azul", "A-B3", "limite de Hayflick; potencial replicativo ilimitado", 6, "cópia viva da aula 75; HY da seção", itens=["L6b"]),
 au("au-bypass",
    "A cell with short telomeres that loses <u>p53 or RB</u> keeps dividing past {{c1::<b>senescence</b>}}, so its telomeres erode toward crisis",
    "V-pilar", "A-B3", "bypass da senescência", 6, "lâmina 6, fala p. 16 e 18",
    extra="Raised CDK4 has the same effect<br>The bypass does not fix the ends<br>It only removes the brake",
    itens=["L7b"], porque_no_card="so its telomeres erode toward crisis",
    lacuna="a cópia do Hayflick só cita o bypass no verso, sem a consequência"),
 au("au-promotor",
    "Tumor cells switch <b>telomerase</b> back on when a translocation or mutation places its gene under a strong {{c1::<b>promoter</b>}}",
    "A-aula", "A-B3", "como a telomerase volta", 6, "fala p. 16",
    extra="Shortening then stops, so telomeres stay short but stable at 1 to 3 kb" + IMG("bm85-curva-imortal.png", 760),
    itens=["F3p16", "L6", "F3p26"], porque_no_card="Shortening then stops, so telomeres stay short but stable",
    lacuna="nenhum card de AnKing ou dos externos diz como a telomerase é reativada (busca por telomerase promoter/reactivation)"),
 au("au-uncapping",
    ORG("<b>Uncapped telomere</b>:<br><br>- <u>TRF2</u> lost: {{c1::<b>ATM</b>}} → CHK2<br>- <u>POT1</u> lost: {{c1::<b>ATR</b>}} → CHK1"),
    "A-aula", "A-B3", "TRF2→ATM→CHK2; POT1→ATR→CHK1", 7, "lâmina 7 (a apostila e o UC3.pdf trocam os CHKs; vale a lâmina)",
    extra="TRF2 loss exposes a double-strand end, so ATM answers<br>POT1 loss exposes single-stranded DNA, so ATR answers<br>CHK = checkpoint kinase, ATM = ataxia telangiectasia mutated, ATR = ATM and Rad3-related" + IMG("bm85-uncapping-b.png", 760),
    itens=["L7"], porque_no_card="TRF2 loss exposes a double-strand end, so ATM answers",
    lacuna="AnKing liga ATM a quebra de dupla fita, mas não a desproteção telomérica nem o par ATR–CHK1"),
 au("au-p16",
    "Besides <u>p53 and p21</u>, short telomeres stop the cycle through {{c1::<b>p16</b>}}, which blocks CDK4/6, so RB stays unphosphorylated",
    "A-aula", "A-B3", "p21 e p16/INK4A impõem a senescência", 7, "lâmina 7 e apostila p. 59",
    extra="Unphosphorylated RB holds E2F, so S-phase genes stay off<br>p16 is encoded by INK4A (CDKN2A)",
    itens=["L7a"], porque_no_card="which blocks CDK4/6, so RB stays unphosphorylated",
    lacuna="as cópias vivas tratam p16 e Rb no ciclo celular, não como freio da senescência telomérica"),
 ak("ak-p53-cdk4", 1496161812272, "A-aula", "A-B3", "p53 inibe CDK4 e mantém o Rb hipofosforilado", 7, "AnKing HY 1 (FA P53); lâmina 7 (p53 → p21)", itens=["L7a"]),
 sh(1794544519092, "azul", "A-B3", "Rb hipofosforilado sequestra E2F", 7, "AnKing HY 2 (B&B Cell cycle), cópia da UC01 BC40", itens=["L7a"]),
 sh(1794544523666, "verde", "A-B3", "Rb mutado deixa E2F livre: ciclo sem freio", 7, "AnKing HY 1 (B&B Cell cycle), cópia da UC01 BC40; lâmina 6–7 (perda de RB)", itens=["L7b"]),
 sh(1794420135631, "azul", "A-B7", "checkpoint G1 regulado por p53 e Rb", 21, "AnKing HY 1 (FA P53), cópia da aula 75; lâmina 21", itens=["L21a"]),
 au("au-disfuncao-causas",
    ORG("<b>Telomere dysfunction</b> comes from:<br><br>- {{c1::<b>replicative</b>}} stress driven by <b>oncogenes</b><br>- defective telomere {{c1::<b>maintenance</b>}} (telomerase, <b>shelterin</b>)<br>- {{c1::<b>genotoxic</b>}} damage, <b>oxidative</b> or UV"),
    "R-org", "A-B3", "três origens da disfunção telomérica", 8, "lâmina 8 (três caixas do topo)",
    extra="Each one exposes a chromosome end, which leads to a DNA damage response",
    itens=["L8"], porque_no_card="exposes a chromosome end, which leads to a DNA damage response",
    lacuna="nenhum acervo reúne as causas de disfunção telomérica"),
 au("au-p53-competente",
    "<u>Dysfunctional telomeres</u> stop the cell only while {{c1::<b>p53</b>}} works, and without it the exposed ends fuse and destabilize the genome",
    "V-pilar", "A-B3", "p53 decide entre parada e instabilidade", 8, "lâmina 8 (Trp53+/+ × −/−) e fala p. 20",
    extra="With p53 the result is ageing of stem cells<br>Without it, transformation becomes possible",
    itens=["L8a"], porque_no_card="without it the exposed ends fuse and destabilize the genome",
    lacuna="nenhum card liga o estado do p53 ao destino da célula com telômero disfuncional"),
 au("au-cura-telomerica",
    ORG("<b>Telomere healing</b> after p53 loss:<br><br>- <u>enzyme</u> rebuilds the ends: {{c1::<b>telomerase</b>}}<br>- <u>recombination</u> copies them: {{c1::<b>ALT</b>}}<br>- another chromosome <u>donates</u> one: {{c1::<b>translocation</b>}}"),
    "R-org", "A-B3", "três formas de cura telomérica da lâmina 8", 8, "lâmina 8 (telomere healing) e Robbins p. 318",
    extra="ALT, alternative lengthening of telomeres, serves the few tumors without telomerase<br>Each route stops the fusion cycles, so new clones survive",
    itens=["L8b"], porque_no_card="Each route stops the fusion cycles, so new clones survive",
    lacuna="nenhum acervo tem a cura telomérica, o ALT nem as translocações não recíprocas"),
 au("au-bfb",
    "Fusing two short telomeres makes a {{c1::<b>dicentric</b>}} chromosome that anaphase tears apart, so the new broken ends restart the <u>breakage–fusion–bridge</u> cycle",
    "V-pilar", "A-B3", "ciclo ponte-fusão-quebra", 9, "lâmina 9, fala p. 22 e Robbins p. 317",
    extra="Checkpoints are off, so NHEJ joins the unprotected ends<br>NHEJ = nonhomologous end joining" + IMG("bm85-ponte-b.png", 760),
    itens=["L9"], porque_no_card="anaphase tears apart, so the new broken ends restart",
    lacuna="nenhum acervo tem cromossomo dicêntrico nem ponte de anáfase"),
 au("au-pleomorfismo",
    "<u>Anaphase bridges</u> split chromosomes unevenly, which leads to aneuploidy and the nuclear {{c1::<b>pleomorphism</b>}} of anaplasia",
    "A-aula", "A-B3", "pontes → aneuploidia e pleomorfismo", 9, "lâmina 9 e fala p. 20 e 22",
    extra="Polyploid nuclei (arrow) are larger and irregular" + IMG("bm85-poliploidia.png", 760),
    itens=["L9a"], porque_no_card="split chromosomes unevenly, which leads to aneuploidy",
    lacuna="AnKing tem aneuploidia por não disjunção meiótica, não pela ponte telomérica"),
 # ── B4 Telomerase como alvo (L10) ──────────────────────────────────────────────────────────────────────────────────────
 sh(1792240993866, "azul", "A-B4", "cânceres aumentam a telomerase", 10, "AnKing (FA Limitless replicative potential), cópia da aula 75", itens=["L10"]),
 au("au-alvo-telomerase",
    "<b>Telomerase</b> is a cancer target because most normal tissues have <u>little or none</u>, while {{c1::<b>85 to 95</b>}}% of cancers reactivate it",
    "A-aula", "A-B4", "por que a telomerase é alvo", 10, "lâmina 10, fala p. 24, Robbins p. 318 e P4 2024 Q1.4",
    extra="Tumors depend on it to keep dividing, so blocking it spares most normal cells",
    itens=["L10"], porque_no_card="because most normal tissues have little or none",
    lacuna="a cópia viva diz que câncer aumenta telomerase, não por que isso a torna alvo específico"),
 au("au-estrategias",
    ORG("<b>Anti-telomerase</b> strategies:<br><br>- {{c2::<b>direct inhibition</b>}} of the RNA template: {{c1::<b>imetelstat</b>}}<br>- {{c2::<b>active immunotherapy</b>}} with a DNA vaccine: {{c1::<b>INVAC-1</b>}}<br>- agents that change {{c2::<b>telomere structure</b>}}"),
    "R-org", "A-B4", "três estratégias e os dois exemplos", 10, "lâmina 10, fala p. 24 e apostila UC3.pdf p. 579",
    extra="Imetelstat binds TERC, so telomerase loses its template",
    itens=["L10a", "F26p579-imetelstat", "F26p579-INVAC1"], porque_no_card="Imetelstat binds TERC, so telomerase loses its template",
    lacuna="busca por telomerase inhibitor/imetelstat/INVAC em AnKing e externos: nenhum card"),
 # ── B5 Integração: imortalidade (L11) ──────────────────────────────────────────────────────────────────────────────────
 au("au-imortalidade-seq",
    ORG("Path to replicative <b>immortality</b>:<br><br>- each division <b>shortens</b> telomeres<br>- {{c1::<b>checkpoint</b>}} <b>lost</b>: division goes on<br>- fusions <b>kill</b> most cells: {{c1::<b>crisis</b>}}<br>- <b>survivors</b> reactivate {{c1::<b>telomerase</b>}}"),
    "V-pilar", "A-B5", "sequência da lâmina 11", 11, "lâmina 11, Robbins Fig. 7-35 e provas (P3 2016 Q2.5, P3 sub 2015 Q2.4, P4 2017 Q4.1)",
    extra="Telomerase stabilizes the ends, so the surviving clone keeps dividing<br>Regenerating hepatocytes in cirrhosis follow this path",
    itens=["L11"], porque_no_card="Telomerase stabilizes the ends, so the surviving clone keeps dividing",
    lacuna="a cópia viva diz que o câncer aumenta telomerase, sem a sequência que chega a ela"),
 au("au-cariotipo",
    "Telomerase reactivated after <u>crisis</u> stops the fusion cycles, but the rearrangements gained stay, so carcinomas show {{c1::<b>complex karyotypes</b>}}",
    "A-aula", "A-B5", "instabilidade prévia fica no genoma", 11, "fala p. 16 e 26 e Robbins p. 318",
    extra="Early colon adenomas are unstable with little telomerase<br>Carcinomas have high telomerase",
    itens=["L11"], porque_no_card="stops the fusion cycles, but the rearrangements gained stay, so carcinomas show",
    lacuna="nenhum acervo liga a crise ao cariótipo complexo"),
 # ── B6 Dano e vias de reparo (L12–L20) ─────────────────────────────────────────────────────────────────────────────────
 au("au-fontes-dano",
    ORG("<b>DNA damage</b> by source:<br><br>- <u>oxidation</u>: {{c1::<b>8-oxoguanine</b>}}<br>- <u>alkylation</u> of guanine O6: {{c1::<b>O6-methylguanine</b>}}<br>- <u>UV radiation</u>: {{c1::<b>pyrimidine dimers</b>}}<br>- <u>cytosine deamination</u>: {{c2::<b>uracil</b>}}<br>- <u>replication errors</u>: {{c2::<b>mismatches</b>}}"),
    "R-org", "A-B6", "fontes de dano da lâmina 12", 12, "lâmina 12 e fala p. 28",
    extra="Each lesion has its own repair pathway, so the source predicts the route",
    itens=["L12a"], porque_no_card="Each lesion has its own repair pathway, so the source predicts the route",
    lacuna="AnKing tem desaminação, dímero e erro de replicação em cards soltos; nenhum reúne as fontes"),
 sh(1795105949460, "verde", "A-B6", "radiação não ionizante gera dímeros de pirimidina", 12, "AnKing HY 1 (B&B DNA repair), cópia da UC02 BM12", itens=["L12a"]),
 sh(1792241905673, "rosa", "A-B6", "desaminação espontânea, pelo calor ou nitritos", 12, "AnKing HY 3 (B&B DNA repair), cópia da UC02 V(D)J", itens=["L12a"]),
 au("au-malpareamento",
    "<u>O6-methylguanine</u> pairs with {{c1::<b>thymine</b>}} and <u>8-oxoguanine</u> with {{c1::<b>adenine</b>}}, so after replication a point mutation replaces the guanine",
    "A-aula", "A-B6", "pareamentos errados das bases lesadas", 12, "lâminas 12 e 15 (a apostila chama a 8-oxoguanina de metilação; é oxidação)",
    extra="O6-methylguanine is fixed by direct repair (MGMT)<br>8-oxoguanine is fixed by base excision (OGG1)",
    itens=["L12b"], porque_no_card="so after replication a point mutation replaces the guanine",
    lacuna="a cópia viva cita O6-metilguanina com timina; nenhum card tem a 8-oxoguanina"),
 au("au-via-lesao",
    ORG("<b>Lesion</b>: pathway<br><br>- <b>alkylated</b> guanine: {{c1::<b>direct</b>}}<br>- <b>oxidized</b> base: {{c1::<b>BER</b>}}<br>- <b>bulky</b> adduct: {{c1::<b>NER</b>}}<br>- wrong base <b>pair</b>: {{c2::<b>MMR</b>}}<br>- break, <b>no template</b>: {{c2::<b>NHEJ</b>}}<br>- break, <b>sister chromatid</b>: {{c2::<b>HR</b>}}"),
    "V-pilar", "A-B6", "lesão → via (as cinco classes da aula, quebra dupla em NHEJ e HR)", 13, "lâminas 12–13 e fala p. 30",
    extra="BER, NER: base, nucleotide excision repair<br>NHEJ, HR: end joining, homologous recombination<br>Break: double-strand",
    itens=["L12", "L13"], porque_no_card="BER, NER: base, nucleotide excision",
    lacuna="AnKing tem cada via em card solto (B&B DNA_Repair, First Aid DNA_repair); nenhum organizador lesão → via com as cinco classes da aula"),
 sh(1792241903896, "verde", "A-B6", "quebra dupla: NHEJ e recombinação homóloga", 13, "AnKing HY 2 (B&B DNA repair), cópia da UC02 V(D)J", itens=["L13"]),
 sh(1795105950783, "verde", "A-B6", "MGMT transfere o metil para a própria cisteína", 14, "cópia viva da UC02 BM12; lâmina 14", itens=["L14"]),
 sh(1795231899629, "verde", "A-B6", "BER corrige lesão que não deforma a hélice", 15, "MCAT (Kaplan), cópia da UC02 BM12; lâmina 15", itens=["L15"]),
 sh(1792241906173, "azul", "A-B6", "glicosilases removem a base e criam sítio AP", 15, "cópia viva da UC02 V(D)J; HY da seção BER", itens=["L15"]),
 au("au-ogg1-ape1",
    "In <b>base excision repair</b> of oxidized guanine, the glycosylase {{c1::<b>OGG1</b>}} removes 8-oxoguanine, so an empty <u>AP site</u> remains for the endonuclease",
    "A-aula", "A-B6", "OGG1 remove a 8-oxoguanina", 15, "lâmina 15 e fala p. 34",
    extra="APE1, the AP endonuclease, then cuts the backbone<br>AP = apurinic or apyrimidinic" + IMG("bm85-ber-b.png", 760),
    itens=["L15b"], porque_no_card="removes 8-oxoguanine, so an empty",
    lacuna="AnKing tem glicosilase e AP-endonuclease genéricas, sem OGG1"),
 sh(1795231898402, "azul", "A-B6", "AP-endonuclease corta na ponta 5'", 15, "AnKing HY 2 (B&B DNA repair), cópia da UC02 BM12", itens=["L15b"]),
 ak("ak-polb-ligase", 1467819815746, "A-aula", "A-B6", "BER: polimerase β preenche, ligase sela", 15, "HY da seção BER; lâmina 15", itens=["L15"]),
 au("au-short-long",
    "<u>Short-patch</u> base excision repair replaces {{c1::<b>1</b>}} nucleotide, whereas <u>long-patch</u> repair replaces up to about {{c1::<b>13</b>}} because a polymerase displaces the strand ahead",
    "R-detalhe", "A-B6", "short × long patch", 15, "lâmina 15",
    extra="Polymerase β fills the single gap<br>Pol δ or ε with PCNA make the longer flap, which FEN1 cuts" + IMG("bm85-ber-long.png", 760),
    itens=["L15a"], porque_no_card="because a polymerase displaces the strand ahead",
    lacuna="AnKing tem as enzimas do BER, não os dois modos de reparo da lâmina"),
 ak("ak-ber-ciclo", 1467819819593, "R-detalhe", "A-B6", "BER ocorre em todo o ciclo", 15, "AnKing HY 2 (B&B DNA repair); lâmina 15", itens=["L15"]),
 au("au-parp1",
    "{{c1::<b>PARP1</b>}} binds <u>single-strand breaks</u> and builds ADP-ribose chains, so repair proteins gather at the site",
    "A-aula", "A-B6", "PARP1 sinaliza a quebra simples", 15, "lâmina 15 e apostila p. 59",
    extra="PARP1 = poly(ADP-ribose) polymerase 1<br>Unrepaired single-strand breaks become double-strand breaks at replication",
    itens=["L15c"], porque_no_card="builds ADP-ribose chains, so repair proteins gather at the site",
    lacuna="a cópia viva de PARP é a da letalidade sintética, sem a função normal"),
 sh(1795185241131, "rosa", "A-B6", "PARP + BRCA: letalidade sintética", 15, "cópia viva da aula 76", itens=["L15c", "L19a"]),
 sh(1795231899007, "verde", "A-B6", "NER corrige lesões que deformam a hélice (dímeros)", 16, "cópia viva da UC02 BM12; HY da seção NER", itens=["L16"]),
 sh(1791730470358, "verde", "A-B6", "endonuclease de excisão reconhece e excisa o dímero", 16, "AnKing HY 1 (B&B DNA repair), cópia da UC01 BM34", itens=["L16"]),
 sh(1795105948704, "azul", "A-B6", "NER: polimerase e ligase ressintetizam", 16, "AnKing HY 2 (B&B DNA repair), cópia da UC02 BM12", itens=["L16"]),
 ak("ak-ner-g1", 1467819713749, "R-detalhe", "A-B6", "NER ocorre em G1", 16, "AnKing HY 2 (B&B DNA repair); lâmina 16", itens=["L16"]),
 au("au-tc-gg-ner",
    "A bulky lesion that stalls <u>RNA polymerase II</u> is repaired by {{c1::<b>transcription-coupled</b>}} NER, and one anywhere else by {{c1::<b>global-genome</b>}} NER",
    "A-aula", "A-B6", "TC-NER × GG-NER", 16, "lâmina 16 e fala p. 36",
    extra="Stalled RNA polymerase II flags the lesion, so transcribed genes are repaired first<br>NER = nucleotide excision repair" + IMG("bm85-ner-c.png", 760),
    itens=["L16a", "L16"], porque_no_card="Stalled RNA polymerase II flags the lesion, so transcribed genes are repaired first",
    lacuna="nenhum acervo separa TC-NER de GG-NER"),
 ak("ak-erro-replicacao", 1467819727512, "A-aula", "A-B6", "erro de replicação gera mismatch", 17, "HY da seção MMR; lâmina 12", itens=["L17", "L12a"]),
 sh(1795087768370, "verde", "A-B6", "erro de replicação é corrigido pelo MMR", 17, "AnKing HY 2 (B&B DNA repair), cópia da UC02 V(D)J", itens=["L17", "L12a"]),
 sh(1795105946885, "verde", "A-B6", "MMR remove nucleotídeos só da fita nova", 17, "cópia viva da UC02 BM12; lâmina 17 (fita-específico)", itens=["L17"]),
 ak("ak-mmr-s", 1467819757446, "R-detalhe", "A-B6", "MMR ocorre sobretudo na fase S", 17, "AnKing HY 3 (B&B DNA repair); lâmina 17 (fita recém-sintetizada)", itens=["L17"]),
 ak("ak-mmr-pol-ligase", 1467819747337, "R-detalhe", "A-B6", "MMR: polimerase e ligase depois da excisão", 17, "HY da seção MMR; lâmina 17", itens=["L17"]),
 sh(1795205213905, "azul", "A-B6", "MSH2 e MLH1 reconhecem e excisam", 17, "cópia viva da aula 79; HY da seção MMR", itens=["L17a"]),
 au("au-msh6",
    "In <u>mismatch repair</u>, MSH2 pairs with {{c1::<b>MSH6</b>}} in order to spot a single wrong base, and with {{c1::<b>MSH3</b>}} to spot small loops",
    "R-detalhe", "A-B6", "parceiros do MSH2", 17, "lâmina 17",
    extra="MLH1 with PMS2 then guides excision of the new strand<br>MSH = MutS homolog" + IMG("bm85-mmr-b.png", 760),
    itens=["L17a"], porque_no_card="in order to spot a single wrong base",
    lacuna="AnKing tem MSH2 e MLH1, sem MSH6/MSH3"),
 au("au-mmr-futil",
    "If O6-methylguanine stays in the <u>template</u>, mismatch repair keeps cutting the new strand opposite it, and these futile cycles end in {{c1::<b>cell death</b>}}",
    "R-detalhe", "A-B6", "MGMT ausente + MMR = ciclos fúteis", 17, "lâmina 17 (painel do reparo direto)",
    extra="MMR can only replace the new strand, so the template base is never repaired" + IMG("bm85-mmr-futil.png", 760),
    itens=["L17b"], porque_no_card="MMR can only replace the new strand, so the template base is never repaired",
    lacuna="busca por MGMT + mismatch em AnKing e externos: nenhum card liga as duas vias"),
 au("au-ku",
    "In <b>NHEJ</b>, the {{c1::<b>Ku70/80</b>}} ring grabs both broken ends and recruits DNA-PKcs, so ligase IV can seal them without a template",
    "A-aula", "A-B6", "maquinaria do NHEJ", 18, "lâmina 18 e fala p. 40",
    extra="The ends are trimmed before joining, so small deletions remain<br>NHEJ = nonhomologous end joining" + IMG("bm85-nhej.png", 760),
    itens=["L18", "L20"], porque_no_card="The ends are trimmed before joining, so small deletions remain",
    lacuna="a cópia viva do NHEJ cita ATM, MRN e Artemis, sem Ku e DNA-PK"),
 sh(1792241903545, "rosa", "A-B6", "NHEJ: ATM, MRN, Artemis", 18, "cópia viva da UC02 V(D)J; HY da seção NHEJ", itens=["L18"]),
 sh(1795087766395, "rosa", "A-B6", "RAG + NHEJ na diversidade de imunoglobulinas", 18, "cópia viva da UC02 V(D)J; fala p. 28 e 40", itens=["F3p28", "F3p40", "L18"]),
 sh(1792241903296, "azul", "A-B6", "NHEJ ocorre em todo o ciclo", 18, "cópia viva da UC02 V(D)J; HY da seção NHEJ", itens=["L18a"]),
 sh(1792786398382, "verde", "A-B6", "NHEJ é propenso a erro", 18, "AnKing HY 2 (B&B DNA repair), cópia da UC01 BM54", itens=["L20"]),
 au("au-hr-brca2",
    "In <b>homologous recombination</b>, {{c1::<b>BRCA2</b>}} loads RAD51 onto the resected ends, so they can invade the <u>sister chromatid</u> and copy the lost sequence",
    "V-pilar", "A-B6", "HR: ressecção, RAD51/BRCA2, invasão da irmã", 19, "lâmina 19 e fala p. 42",
    extra="BRCA1 acts earlier, committing the break to resection<br>RAD51 is the recombinase" + IMG("bm85-hr-b.png", 760),
    itens=["L19", "L19a"], porque_no_card="so they can invade the sister chromatid",
    lacuna="AnKing diz que BRCA1/2 medeiam HR, não o que cada um faz nem os passos"),
 ak("ak-hr-atm-fa", 1516937404658, "A-aula", "A-B6", "ATM e complexo FA ativam BRCA1/2 na HR", 19, "HY da seção HR; lâmina 19", itens=["L19a"]),
 sh(1792241904246, "azul", "A-B6", "HR depois da fase S, molde = cromátide irmã", 19, "cópia viva da UC02 V(D)J; HY da seção HR", itens=["L19"]),
 sh(1792241904671, "verde", "A-B6", "HR não é propensa a erro", 20, "AnKing HY 2 (B&B DNA repair), cópia da UC02 V(D)J", itens=["L20"]),
 sh(1795185235447, "verde", "A-B6", "BRCA1/2 medeiam HR", 19, "cópia viva da aula 76; HY da seção HR", itens=["L19a"]),
 # ── B7 Checkpoint e fenótipo mutador (L21–L22) ─────────────────────────────────────────────────────────────────────────
 au("au-chk-cdc25",
    "After <b>DNA damage</b>, CHK1 and CHK2 inhibit the <u>phosphatase</u> {{c1::<b>CDC25</b>}}, so CDKs stay inactive and the cycle pauses for repair",
    "A-aula", "A-B7", "ATM/ATR → CHK → CDC25 → CDK", 21, "lâmina 21 e fala p. 46",
    extra="ATM and ATR activate the CHKs<br>p53 and p21 add the G1/S brake" + IMG("bm85-chk-cascata.png", 760),
    itens=["L21", "L21a"], porque_no_card="so CDKs stay inactive and the cycle pauses for repair",
    lacuna="busca por CHK1/CHK2/CDC25 em AnKing e externos: só cards sem relação"),
 sh(1794625860899, "rosa", "A-B7", "sem p53 a célula não para nem morre e acumula mutações", 21, "cópia viva da UC01 BC41", itens=["L21b"]),
 sh(1795205214252, "verde", "A-B7", "perder gene de reparo aumenta a taxa de mutação", 22, "cópia viva da aula 79; P3 2015 Q2.2", itens=["L22"]),
 au("au-reparo-indireto",
    "<u>Repair genes</u> behave as tumor suppressors with both copies lost, but act {{c1::<b>indirectly</b>}}, because they let mutations pile up in growth genes",
    "V-pilar", "A-B7", "reparo × supressor clássico", 22, "Robbins p. 323, fala p. 52 e P4 2025 Q2.3",
    extra="So MSH2 is a repair gene, unlike classic suppressors such as TP53",
    itens=["L22"], porque_no_card="because they let mutations pile up",
    lacuna="as cópias vivas dizem que perder reparo aumenta mutação, não como ele difere de um supressor do ciclo"),
 sh(1795205213229, "azul", "A-B7", "microssatélites são repetições não codificantes", 22, "AnKing HY 3 (B&B DNA repair), cópia da aula 79", itens=["L22b"]),
 au("au-microssatelite",
    "<b>Microsatellites</b> are tandem repeats of {{c1::<b>1 to 6</b>}} nucleotides whose <u>length</u> changes when mismatch repair is lost",
    "A-aula", "A-B7", "definição de microssatélite", 22, "Robbins p. 323 e cruzadas 17",
    extra="The polymerase slips on repeats, and only mismatch repair corrects it",
    itens=["L22b"], lacuna="AnKing diz só que são repetições não codificantes"),
 sh(1795205212979, "verde", "A-B7", "sem MMR, repetições escorregam: instabilidade de microssatélites", 22, "cópia viva da aula 79; cruzadas 17", itens=["L22a"]),
 sh(1795205213550, "verde", "A-B7", "MSI por mutação ou metilação dos genes do MMR", 22, "AnKing HY 1 (B&B DNA repair), cópia da aula 79", itens=["L22a", "L25"]),
 sh(1795205209626, "azul", "A-B7", "Lynch = defeito herdado de MMR", 22, "cópia viva da aula 79; HY", itens=["L22a", "L22d"]),
 au("au-sindromes",
    ORG("<b>Inherited repair defects</b>:<br><br>- <u>Lynch</u>: {{c1::<b>mismatch</b>}} repair<br>- <u>BRCA</u> genes: {{c1::<b>homologous</b>}} recombination<br>- <u>xeroderma pigmentosum</u>: {{c2::<b>nucleotide excision</b>}} repair<br>- <u>ataxia-telangiectasia</u>: {{c2::<b>ATM</b>}} gene"),
    "V-pilar", "A-B7", "tabela de síndromes", 22, "lâmina 22 (tabela) e Robbins p. 323–324",
    extra="Less repair leads to more mutation, and the defect is in every cell, so cancer starts earlier",
    itens=["L22c"], porque_no_card="Less repair leads to more mutation",
    lacuna="AnKing tem cada síndrome em card solto; nenhum reúne a tabela da aula"),
 ak("ak-lynch-tumores", 1482959713090, "A-aula", "A-B7", "Lynch: cólon, endométrio, ovário", 22, "lâmina 22; HY", itens=["L22d"]),
 ak("ak-hr-brca-cancer", 1516937636586, "A-aula", "A-B7", "HR defeituosa nos cânceres de mama/ovário com BRCA", 22, "AnKing HY 1 (B&B DNA repair); lâmina 22", itens=["L22e"]),
 sh(1794420146313, "azul", "A-B7", "BRCA1/2 no câncer de mama hereditário", 22, "cópia viva da aula 75; P3 sub 2015 Q2.3", itens=["L22e"]),
 ak("ak-at-atm", 1487727704876, "A-aula", "A-B7", "ataxia-telangiectasia = defeito do ATM", 22, "tabela da lâmina 22", itens=["L22f"]),
 sh(1792241905171, "azul", "A-B7", "ataxia-telangiectasia: falha no reparo de quebra dupla", 22, "AnKing (B&B DNA repair), cópia da UC02 V(D)J", itens=["L22f"]),
 ak("ak-at-linfoma", 1487727723705, "A-aula", "A-B7", "ataxia-telangiectasia: linfoma e leucemia", 22, "lâmina 22", itens=["L22f"]),
 sh(1792241904921, "rosa", "A-B7", "quebra dupla mal reparada: ataxia-telangiectasia, Fanconi", 22, "AnKing HY 3 (B&B DNA repair), cópia da UC02 V(D)J; Robbins p. 324", itens=["L22c"]),
 ak("ak-fanconi-dsdna", 1478995517219, "R-detalhe", "A-B7", "anemia de Fanconi = defeito de reparo de dupla fita", 22, "Robbins p. 324 (Fanconi entre as síndromes de reparo); B&B DNA repair", itens=["L22c"]),
 ak("ak-bloom-blm", 1521223587517, "R-detalhe", "A-B7", "Bloom: helicase BLM da HR", 22, "Robbins p. 324; HY da busca", itens=["L22c"]),
 sh(1795105949710, "azul", "A-B7", "xeroderma: NER defeituoso, dímeros persistem", 22, "cópia viva da UC02 BM12; cruzadas 3", itens=["L22g"]),
 # ── B8 Epigenética (L23–L26) ───────────────────────────────────────────────────────────────────────────────────────────
 au("au-epigenoma",
    "In the normal epigenome, <u>active</u> promoters carry {{c1::<b>H3K4me3</b>}} and histone acetylation, whereas repressed chromatin carries H3K27me3 and H3K9me3",
    "A-aula", "A-B8", "marcas de cromatina ativa × reprimida", 23, "lâmina 23 (Baylin e Jones)",
    extra="H3K9me3 recruits HP1, which leads to compact heterochromatin" + IMG("bm85-epigenoma.png", 760),
    itens=["L23", "L23a"], porque_no_card="H3K9me3 recruits HP1, which leads to compact heterochromatin",
    lacuna="AnKing diz que metilação de histona reprime, sem separar os resíduos"),
 sh(1794623200028, "azul", "A-B8", "heterocromatina inacessível, genes silenciosos", 23, "cópia viva da UC01 BC38", itens=["L23"]),
 sh(1791631344666, "rosa", "A-B8", "metilação de histona depende do resíduo", 23, "cópia viva da UC01 BM52", itens=["L23a"]),
 sh(1791631346967, "azul", "A-B8", "epigenética sem mudar a sequência", 24, "cópia viva da UC02 BC02", itens=["L24"]),
 sh(1791631346617, "verde", "A-B8", "metilação em ilhas CpG reprime a transcrição", 25, "AnKing HY 3 (FA DNA methylation), cópia da UC02 BC02", itens=["L25"]),
 sh(1794420125876, "verde", "A-B8", "metilação de promotor silencia supressor", 25, "cópia viva da aula 75; lâmina 25", itens=["L25"]),
 au("au-metilacao-global",
    "Cancer genomes are globally {{c1::<b>hypomethylated</b>}} yet {{c1::<b>hypermethylated</b>}} at the <u>CpG-island promoters</u> of tumor suppressors, so those genes are silenced",
    "A-aula", "A-B8", "hipo global × hiper focal", 25, "lâmina 25",
    extra="Global loss destabilizes repeats<br>Focal gain switches off single genes",
    itens=["L25a"], porque_no_card="of tumor suppressors, so those genes are silenced",
    lacuna="nenhum acervo tem a hipometilação global no câncer"),
 sh(1791627547302, "azul", "A-B8", "acetilação de histona ativa a transcrição", 25, "cópia viva da UC01 BM46 (a lâmina 25 inverte; vale a cópia)", itens=["L25b"]),
 sh(1791631344492, "azul", "A-B8", "desacetilação pela HDAC enrola o DNA e silencia", 25, "cópia viva da UC01 BM52", itens=["L25b"]),
 au("au-epigenetica-ambiente",
    ORG("<b>Epigenetic marks</b> shift during life with three factors:<br><br>- <b>tobacco</b>, pollution: {{c1::<b>environment</b>}}<br>- <b>fasting</b>, folate: {{c1::<b>diet</b>}}<br>- <b>hypoxia</b>, DNA damage: {{c1::<b>cellular stress</b>}}"),
    "R-detalhe", "A-B8", "fatores que modulam a epigenética", 25, "lâmina 25",
    extra="Because they leave the sequence intact, these changes are reversible, which makes them drug targets",
    itens=["L25c"], porque_no_card="Because they leave the sequence intact",
    lacuna="nenhum acervo lista os fatores da lâmina"),
 au("au-terapia-epigenetica",
    ORG("<b>Epigenetic therapy</b> by target:<br><br>- DNA <b>methylation</b>: {{c1::<b>azacitidine</b>}}, {{c1::<b>decitabine</b>}}<br>- histone <b>deacetylases</b>: {{c2::<b>vorinostat</b>}}, {{c2::<b>romidepsin</b>}}"),
    "R-org", "A-B8", "fármacos da lâmina 26", 26, "lâmina 26",
    extra="Both block a silencing mark, so silenced tumor suppressor genes can be expressed again",
    itens=["L26"], porque_no_card="Both block a silencing mark, so silenced tumor suppressor genes",
    lacuna="AnKing tem vorinostat; nenhum card tem os inibidores de metilação"),
 sh(1791631347467, "verde", "A-B8", "inibidor de HDAC mantém supressores transcritos (Modelo HDAC)", 26, "cópia viva da UC01 BM52; Modelo §T1", itens=["L26a"]),
 sh(1791631347641, "rosa", "A-B8", "panobinostat e vorinostat inibem HDAC", 26, "AnKing HY 2 (FA HDAC inhibitors), cópia da UC01 BM52; lâmina 26", itens=["L26"]),
 ak("ak-vorinostat-ctcl", 1495601490444, "R-detalhe", "A-B8", "vorinostat no linfoma T cutâneo", 26, "lâmina 26 (HDACi no linfoma T); FA Histone deacetylase inhibitors", itens=["L26"]),
]


# ── Parecer do revisor único (27/11, revisao-parecer-27b.json): textos corrigidos e três cards de faltas ──────────────────────
CARDS += [
 au("au-intrinseca",
    "In neoplasias the apoptosis pathway most often switched off is the {{c1::<b>intrinsic</b>}} one, because it has many <u>secondary mediators</u> that can fail",
    "V-pilar", "A-B1", "via intrínseca é a mais desativada nas neoplasias", 2, "lâmina 2 (Via intrínseca, mais desativada), fala p. 8 e cruzada 14",
    extra="The extrinsic pathway activates caspases 8 and 10 more directly, so it is harder to disable",
    itens=["L2d"], porque_no_card="because it has many secondary mediators that can fail",
    lacuna="AnKing e cópias vivas definem as duas vias; nenhum diz qual o câncer mais desliga nem por quê (falta grave do revisor)"),
 au("au-estagios-mutacao",
    "<u>Oncogene mutations</u> arise in the {{c1::<b>early</b>}} stages of neoplastic transformation, whereas <u>telomere loss</u> and genomic instability arise in the {{c1::<b>advanced</b>}} stages",
    "A-aula", "A-B3", "mutações de oncogênese cedo, instabilidade tarde", 9, "fala p. 22",
    extra="Instability keeps adding mutations, so malignant tumors reach higher grades of anaplasia",
    itens=["L9"], porque_no_card="Instability keeps adding mutations, so malignant tumors reach higher grades of anaplasia",
    lacuna="nenhum acervo traz a ordem temporal das mutações (falta leve do revisor, fala p. 22)"),
 au("au-brca-nhej",
    "When <u>BRCA1 and BRCA2</u> (breast cancer genes) are lost, homologous recombination fails and breaks are joined by the error-prone {{c1::<b>NHEJ</b>}}, so mutations accumulate",
    "V-pilar", "A-B6", "sem BRCA, NHEJ predomina e acumula mutação", 20, "lâmina 20 e fala p. 44 e 50",
    extra="NHEJ is nonhomologous end joining<br>It is also the most used route, because it is fast and needs no template",
    itens=["L20", "L22e"], porque_no_card="It is also the most used route, because it is fast and needs no template",
    lacuna="AnKing diz que NHEJ erra e que BRCA medeia HR, nenhum liga a perda de HR ao uso de NHEJ (falta grave do revisor)"),
]
_FIX = _json.loads((HERE / "revisao-fix-27b.json").read_text())
_NOVA_CHAVE = {"au-curva": "au-curva-telomero", "au-estrategias": "au-anti-telomerase", "au-ogg1-ape1": "au-ogg1"}  # lacunas mudaram: nota nova, a antiga é retirada
for _c in CARDS:
    _f = _FIX.get(_c["key"])
    if not _f:
        continue
    _c["text"] = _f["text"]
    _c["extra"] = _f["extra"] + (IMG(_f["img"], 760) if _f["img"] else "")
    _c["porque_no_card"] = _f["porque"]
    _c["key"] = _NOVA_CHAVE.get(_c["key"], _c["key"])

# ── Busca ampla de 27/11 (F-20261127-CLAUDE-02): achados exigidos pela trava nova que entram ──────────────────────────────
# “forçado pela trava ≥0,78” = achado por item desta aula com similaridade ≥ 0,78 (gates_v21.SIM_PROPRIO); não há motivo fechado
# que o deixe fora, então entra como rosa e vai no relato como falso positivo para Davi decidir.
AMPLIAR = [
 sh(1792117384397, 'verde', 'A-B1', 'BCL-2 mantém a membrana externa impermeável', 2, 'busca ampla 27/11: achado por L2a (sim 0.79), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L2a']),
 sh(1792117384997, 'rosa', 'A-B1', 'via extrínseca também pela célula T CD8', 2, 'busca ampla 27/11: achado por L2d (sim 0.82), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L2d']),
 sh(1792117387647, 'verde', 'A-B1', 'sem reparo possível, p53 induz apoptose', 2, 'busca ampla 27/11: achado por L2c (sim 0.81), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L2c']),
 sh(1792117371171, 'verde', 'A-B1', 'membrana permeável solta citocromo c, que ativa caspases iniciadoras', 2, 'busca ampla 27/11: achado por L2b (sim 0.83), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L2b']),
 sh(1794544523419, 'azul', 'A-B1', 'perda de p53 em mais de metade dos cânceres', 2, 'busca ampla 27/11: achado por L3b (sim 0.74), AnKing; cópia NEBLI viva puxada para esta aula', itens=['F50p7-Q2.3']),
 sh(1794420130280, 'azul', 'A-B1', 'célula tumoral foge da apoptose por splicing do Fas (e MHC I)', 2, 'busca ampla 27/11: achado por L2 (sim 0.82), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L2']),
 sh(1792695029189, 'verde', 'A-B2', 'E6 do HPV destrói p53', 3, 'busca ampla 27/11: achado por L3a (sim 0.87), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L3a']),
 sh(1792695028840, 'verde', 'A-B2', 'E7 do HPV destrói Rb', 3, 'busca ampla 27/11: achado por L3b (sim 0.86), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L3b']),
 ak('ak-amp-1481335348264', 1481335348264, 'R-detalhe', 'A-B2', 'linfoma folicular pode progredir para DLBCL (forçado pela trava ≥0,78)', 3, 'busca ampla 27/11: achado por L3 (sim 0.78), AnKing', itens=['L3']),
 ak('ak-amp-1481335362225', 1481335362225, 'R-detalhe', 'A-B2', 'linfoma folicular sem macrófagos de corpos tingíveis (forçado pela trava ≥0,78)', 3, 'busca ampla 27/11: achado por L3 (sim 0.79), AnKing', itens=['L3']),
 ak('ak-amp-1481335391975', 1481335391975, 'R-detalhe', 'A-B2', 'BCL-2 nos folículos separa linfoma folicular de hiperplasia reativa', 3, 'busca ampla 27/11: achado por L3 (sim 0.86), AnKing', itens=['L3']),
 ak('ak-amp-1481335465309', 1481335465309, 'R-detalhe', 'A-B2', 'manto = t(11;14)', 3, 'busca ampla 27/11: achado por L3 (sim 0.78), AnKing', itens=['L3']),
 sh(1795185230825, 'rosa', 'A-B2', 't(11;14) superexpressa ciclina D1 e empurra G1/S', 3, 'busca ampla 27/11: achado por L3 (sim 0.77), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L3']),
 ak('ak-amp-1481335541845', 1481335541845, 'R-detalhe', 'A-B2', 'Burkitt = t(8;14)', 3, 'busca ampla 27/11: achado por L3 (sim 0.80), AnKing', itens=['L3']),
 sh(1794844468849, 'rosa', 'A-B2', 't(8;14) superexpressa c-myc', 3, 'busca ampla 27/11: achado por L3 (sim 0.77), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L3']),
 sh(1794844463397, 'rosa', 'A-B2', 'HPV de alto risco codificam E6 e E7', 3, 'busca ampla 27/11: achado por L3b (sim 0.83), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L3a']),
 sh(1794420135127, 'azul', 'A-B2', 'Rb hiperfosforilado libera E2F e a fase S começa', 3, 'busca ampla 27/11: achado por L3b (sim 0.78), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L3b']),
 ak('ak-amp-1496162832611', 1496162832611, 'A-aula', 'A-B2', 'BCL-2 ativado de forma constitutiva no linfoma folicular e no DLBCL', 3, 'busca ampla 27/11: achado por L3 (sim 0.88), AnKing', itens=['L3']),
 ak('ak-amp-1519267330463', 1519267330463, 'R-detalhe', 'A-B2', 'DLBCL por alteração de BCL-2 ou BCL-6', 3, 'busca ampla 27/11: achado por L3 (sim 0.81), AnKing', itens=['L3']),
 ak('ak-amp-1582491321467', 1582491321467, 'R-detalhe', 'A-B2', 'BCL-2 alto também na LLC', 3, 'busca ampla 27/11: achado por L2 (sim 0.79), AnKing', itens=['L3']),
 sh(1792240993615, 'azul', 'A-B3', 'telomerase aumentada no câncer', 4, 'busca ampla 27/11: achado por L4b (sim 0.79), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L4b']),
 sh(1792240994442, 'rosa', 'A-B3', 'telomerase diminuída na progeria', 4, 'busca ampla 27/11: achado por L4b (sim 0.79), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L4b']),
 ak('ak-amp-1554353457143', 1554353457143, 'R-detalhe', 'A-B3', 'telômeros na ponta dos cromossomos, ricos em GC', 4, 'busca ampla 27/11: achado por L4 (sim 0.84), AnKing-MCAT', itens=['L4']),
 ak('ak-amp-1467771917029', 1467771917029, 'A-aula', 'A-B3', 'telomerase = transcriptase reversa endógena', 5, 'busca ampla 27/11: achado por L5b (sim 0.81), AnKing', itens=['L5b']),
 ak('ak-amp-1496161494571', 1496161494571, 'R-detalhe', 'A-B3', 'CCND1 codifica ciclina D1, que empurra o ciclo', 7, 'busca ampla 27/11: achado por L21 (sim 0.78), AnKing', itens=['L7b']),
 ak('ak-amp-1496161581366', 1496161581366, 'A-aula', 'A-B3', 'CDK4 é proto-oncogene que empurra o ciclo', 7, 'busca ampla 27/11: achado por L21 (sim 0.76), AnKing', itens=['L7b']),
 sh(1794420134830, 'azul', 'A-B3', 'ciclinas + CDKs hiperfosforilam Rb', 7, 'busca ampla 27/11: achado por L3b (sim 0.70), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L7a']),
 sh(1794544517667, 'azul', 'A-B3', 'p16 (CDKN2A) inibe CDK4/6 e mantém o ponto de restrição', 7, 'busca ampla 27/11: achado por L21a (sim 0.76), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L7a']),
 ak('ak-amp-1518966791812', 1518966791812, 'R-detalhe', 'A-B3', 'palbociclibe (inibidor de CDK4/6) segura em G1/S', 7, 'busca ampla 27/11: achado por L21a (sim 0.78), AnKing', itens=['L7a']),
 ak('ak-amp-1554046202726', 1554046202726, 'R-detalhe', 'A-B3', 'telófase (forçado pela trava ≥0,78)', 9, 'busca ampla 27/11: achado por L9 (sim 0.81), AnKing-MCAT', itens=['L9']),
 ak('ak-amp-1554048098955', 1554048098955, 'R-detalhe', 'A-B3', 'não disjunção na anáfase gera aneuploidia', 9, 'busca ampla 27/11: achado por L9a (sim 0.78), AnKing-MCAT', itens=['L9a']),
 ak('ak-amp-1467683757507', 1467683757507, 'A-aula', 'A-B6', 'desaminação da citosina dá uracila', 12, 'busca ampla 27/11: achado por L12a (sim 0.73), AnKing', itens=['L12a']),
 sh(1795231897501, 'rosa', 'A-B6', 'depurinação perde a base púrica', 12, 'busca ampla 27/11: achado por seção (sim 0.00), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L12a']),
 sh(1795231897805, 'azul', 'A-B6', 'desaminação da 5-metilcitosina dá timina', 12, 'busca ampla 27/11: achado por L12b (sim 0.76), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L12a']),
 sh(1794532896710, 'rosa', 'A-B6', 'A-T 2 pontes de H, G-C 3 (forçado pela trava ≥0,78)', 12, 'busca ampla 27/11: achado por L12b (sim 0.79), AnKing-MCAT; cópia NEBLI viva puxada para esta aula', itens=['L12b']),
 ak('ak-amp-1554351670584', 1554351670584, 'R-detalhe', 'A-B6', 'DNA polimerase revisa e retira bases mal pareadas', 12, 'busca ampla 27/11: achado por L17 (sim 0.75), AnKing-MCAT', itens=['L12a']),
 sh(1792241905921, 'verde', 'A-B6', 'desaminação → reparo por excisão de base', 15, 'busca ampla 27/11: achado por L12 (sim 0.79), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L15']),
 sh(1795231898702, 'rosa', 'A-B6', 'liase no BER', 15, 'busca ampla 27/11: achado por L15 (sim 0.81), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L15']),
 ak('ak-amp-1554351126753', 1554351126753, 'R-detalhe', 'A-B6', 'DNA ligase sela a fita', 15, 'busca ampla 27/11: achado por L18 (sim 0.73), AnKing-MCAT', itens=['L15']),
 sh(1791730470233, 'verde', 'A-B6', 'UV → reparo por excisão de nucleotídeo', 16, 'busca ampla 27/11: achado por L22g (sim 0.80), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L16']),
 sh(1795231900153, 'rosa', 'A-B6', 'metilação marca a fita velha no MMR de procariotos', 17, 'busca ampla 27/11: achado por L12 (sim 0.78), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L17']),
 sh(1791730466835, 'rosa', 'A-B6', 'SSB evita reanelamento (forçado pela trava ≥0,78)', 17, 'busca ampla 27/11: achado por L17 (sim 0.81), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L17']),
 sh(1795231897078, 'azul', 'A-B6', 'deslizamento na fita molde → deleção', 17, 'busca ampla 27/11: achado por L17 (sim 0.78), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L17']),
 sh(1795231896778, 'azul', 'A-B6', 'deslizamento na fita nova → inserção', 17, 'busca ampla 27/11: achado por L17 (sim 0.79), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L17']),
 ak('ak-amp-1554351860178', 1554351860178, 'A-aula', 'A-B6', 'MMR com MSH2 e MLH1', 17, 'busca ampla 27/11: achado por L17 (sim 0.80), AnKing-MCAT', itens=['L17']),
 ak('ak-amp-1516939735510', 1516939735510, 'A-aula', 'A-B6', 'NHEJ defeituoso na ataxia-telangiectasia e na SCID', 18, 'busca ampla 27/11: achado por L18 (sim 0.81), AnKing', itens=['L18']),
 sh(1794544522568, 'verde', 'A-B7', 'p53 primeiro para o ciclo e ajuda o reparo', 21, 'busca ampla 27/11: achado por L21 (sim 0.78), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L21']),
 ak('ak-amp-1554010329182', 1554010329182, 'R-detalhe', 'A-B7', 'no checkpoint G1/S a célula decide se divide', 21, 'busca ampla 27/11: achado por L21b (sim 0.79), AnKing-MCAT', itens=['L21b']),
 ak('ak-amp-1554010453996', 1554010453996, 'R-detalhe', 'A-B7', 'checkpoint G2 confere a replicação', 21, 'busca ampla 27/11: achado por L21 (sim 0.75), AnKing-MCAT', itens=['L21a']),
 ak('ak-amp-1585400293499', 1585400293499, 'R-detalhe', 'A-B7', 'carcinoma anaplásico de tireoide perde o checkpoint p53 (forçado pela trava ≥0,78)', 21, 'busca ampla 27/11: achado por L21a (sim 0.81), AnKing', itens=['L21a']),
 ak('ak-amp-1463172506951', 1463172506951, 'R-detalhe', 'A-B7', 'p53 mutado no carcinoma de endométrio esporádico (forçado pela trava ≥0,78)', 22, 'busca ampla 27/11: achado por L22d (sim 0.78), AnKing', itens=['L8a']),
 ak('ak-amp-1463443100523', 1463443100523, 'R-detalhe', 'A-B7', 'câncer de mama masculino e BRCA (forçado pela trava ≥0,78)', 22, 'busca ampla 27/11: achado por L22e (sim 0.81), AnKing', itens=['L22e']),
 sh(1791730470611, 'verde', 'A-B7', 'xeroderma = NER defeituoso', 22, 'busca ampla 27/11: achado por L22g (sim 0.83), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L22g']),
 ak('ak-amp-1467819753003', 1467819753003, 'V-pilar', 'A-B7', 'deficiência de MMR = Lynch', 22, 'busca ampla 27/11: achado por L22a (sim 0.90), AnKing', itens=['L22a']),
 ak('ak-amp-1478995524469', 1478995524469, 'R-detalhe', 'A-B7', 'anemia de Fanconi aumenta o risco de câncer', 22, 'busca ampla 27/11: achado por L22a (sim 0.71), AnKing', itens=['L22c']),
 sh(1795205214502, 'azul', 'A-B7', 'pólipo serrilhado: hipermetilação de CpG com MSI', 22, 'busca ampla 27/11: achado por L25 (sim 0.80), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L25']),
 sh(1795205207446, 'rosa', 'A-B7', 'FAP pela via de instabilidade cromossômica (contraste com MSI)', 22, 'busca ampla 27/11: achado por L22a (sim 0.79), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L22a']),
 sh(1795205209304, 'verde', 'A-B7', 'Lynch e parte dos esporádicos pela via da instabilidade de microssatélites', 22, 'busca ampla 27/11: achado por L22a (sim 0.88), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L22a']),
 ak('ak-amp-1482959698585', 1482959698585, 'R-detalhe', 'A-B7', 'Lynch = HNPCC', 22, 'busca ampla 27/11: achado por L22d (sim 0.85), AnKing', itens=['L22d']),
 sh(1794420126352, 'verde', 'A-B7', 'mutações rompem os sistemas reguladores e levam à progressão', 22, 'busca ampla 27/11: achado por L22 (sim 0.83), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L22']),
 ak('ak-amp-1505252664327', 1505252664327, 'R-detalhe', 'A-B7', 'xeroderma é autossômico recessivo', 22, 'busca ampla 27/11: achado por L22g (sim 0.79), AnKing', itens=['L22g']),
 ak('ak-amp-1521223909886', 1521223909886, 'R-detalhe', 'A-B7', 'Bloom: helicase BLM defeituosa → câncer', 22, 'busca ampla 27/11: achado por L22e (sim 0.73), AnKing', itens=['L22c']),
 ak('ak-amp-1554351594137', 1554351594137, 'A-aula', 'A-B7', 'supressores freiam o ciclo ou promovem reparo', 22, 'busca ampla 27/11: achado por L25 (sim 0.75), AnKing-MCAT', itens=['F61p10-Q2.3']),
 sh(1795205214851, 'azul', 'A-B7', 'MMR silenciado por metilação de CpG → MSI', 22, 'busca ampla 27/11: achado por L22a (sim 0.74), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L25']),
 ak('ak-amp-1582845073230', 1582845073230, 'R-detalhe', 'A-B7', 'BRCA1 no cromossomo 17 (forçado pela trava ≥0,78)', 22, 'busca ampla 27/11: achado por L22e (sim 0.81), AnKing', itens=['L22e']),
 ak('ak-amp-1582845183586', 1582845183586, 'R-detalhe', 'A-B7', 'BRCA2 no cromossomo 13 (forçado pela trava ≥0,78)', 22, 'busca ampla 27/11: achado por L22e (sim 0.81), AnKing', itens=['L22e']),
 ak('ak-amp-1789584196101', 1789584196101, 'R-detalhe', 'A-B7', 'Lynch e câncer colorretal hereditário (Osler; forçado pela trava ≥0,78)', 22, 'busca ampla 27/11: achado por L22c (sim 0.80), Osler 2024 (com irmãos)', itens=['L22c']),
 ak('ak-amp-1789584209084', 1789584209084, 'R-detalhe', 'A-B7', 'BRCA1/2 autossômico dominante (Osler; forçado pela trava ≥0,78)', 22, 'busca ampla 27/11: achado por L22e (sim 0.78), Osler 2024 (com irmãos)', itens=['L22e']),
 sh(1791631345492, 'azul', 'A-B8', 'heterocromatina é a mais condensada', 23, 'busca ampla 27/11: achado por L23 (sim 0.84), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L23']),
 sh(1791627547178, 'azul', 'A-B8', 'heterocromatina é inativa e inacessível', 23, 'busca ampla 27/11: achado por L23 (sim 0.81), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L23']),
 sh(1795151222881, 'azul', 'A-B8', 'metilação de histona costuma reprimir', 23, 'busca ampla 27/11: achado por L23a (sim 0.80), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L23a']),
 ak('ak-amp-1554352696311', 1554352696311, 'R-detalhe', 'A-B8', 'cromatina compacta e ainda acessível', 23, 'busca ampla 27/11: achado por L23 (sim 0.80), AnKing-MCAT', itens=['L23']),
 ak('ak-amp-1561073770623', 1561073770623, 'V-pilar', 'A-B8', 'epigenética = herança sem mudar a sequência', 24, 'busca ampla 27/11: achado por L24 (sim 0.76), AnKing-MCAT', itens=['L24']),
 sh(1791631343467, 'rosa', 'A-B8', 'histonas ricas em lisina e arginina (é a lisina que se acetila)', 25, 'busca ampla 27/11: achado por L23a (sim 0.74), AnKing; cópia NEBLI viva puxada para esta aula', itens=['L25b']),
 ak('ak-amp-1495600999571', 1495600999571, 'V-pilar', 'A-B8', 'histona acetilada solta o DNA para transcrição', 25, 'busca ampla 27/11: achado por L25b (sim 0.80), AnKing', itens=['L25b']),
 ak('ak-amp-1554573240374', 1554573240374, 'A-aula', 'A-B8', 'acetilação de histona aumenta a acessibilidade', 25, 'busca ampla 27/11: achado por L25b (sim 0.87), AnKing-MCAT', itens=['L25b']),
 sh(1795151222455, 'azul', 'A-B8', 'metilação do DNA reduz a acessibilidade', 25, 'busca ampla 27/11: achado por L24 (sim 0.77), AnKing-MCAT; cópia NEBLI viva puxada para esta aula', itens=['L25']),
]
CARDS += AMPLIAR
_AJ = _json.loads((HERE / "ampliar-ajustes.json").read_text())
for _c in AMPLIAR:
    if _c["key"] in _AJ["fields_override"]:
        _c.setdefault("fields_override", {}).update(_AJ["fields_override"][_c["key"]])
REESCRITA_MOTIVOS.update(_AJ["motivos"])
DUPLICACAO_AMPLIAR = {
    "ak-amp-1582491321467": "mesma resposta (BCL-2) em outra neoplasia B: a LLC mostra que BCL-2 alto não é só do linfoma folicular",
    "ak-amp-1585400293499": "mesma resposta (p53) que au-p53-competente, mas aqui é a perda do checkpoint num tumor; entrou forçado pela trava ≥0,78",
}
for _c in AMPLIAR:
    if _c["key"] in DUPLICACAO_AMPLIAR:
        _c["duplicacao_ok"] = DUPLICACAO_AMPLIAR[_c["key"]]


# Evidências da lista (fala, livro, prova, apostila) entram no card da relação-base que reconstroem (`mesma_relacao`).
_L = _json.loads((HERE / "lista.json").read_text())
_ev = {}
for _i in _L["itens"]:
    if _i.get("fora") or not _i.get("mesma_relacao"):
        continue
    for _b in (_i["mesma_relacao"] if isinstance(_i["mesma_relacao"], list) else [_i["mesma_relacao"]]):
        _ev.setdefault(_b, []).append(_i["id"])
for _c in CARDS:
    _base = list(_c.get("itens", []))
    for _b in _base:
        _c["itens"] = list(dict.fromkeys(_c["itens"] + _ev.get(_b, [])))

finalizar(CARDS, HERE, BUSCA)


VERSO = {"ak-bloom-blm": "Bloom syndrome cells break chromosomes easily, so cancers of many types start early",
         "ak-fl-indolente": "BCL2 lets the B cells pile up by escaping apoptosis, not by dividing faster",
         "ak-mcat-ttaggg": "Like centromeres, telomeres are made of heterochromatin"}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
    "bm85-curva-imortal.png": "lâmina 6, metade inferior direita: crise a ~1–3 kb e a caixa da ativação da telomerase que imortaliza e estabiliza",
    "bm85-uncapping-b.png": "lâmina 7: TRF2→ATM→CHK2→p53→p21 e POT1→ATR→CHK1→p53→p21, recorte até p21 sem a borda cortada",
    "bm85-ponte-b.png": "lâmina 9: micrografia da ponte de anáfase com a seta, sem a letra do painel",
    "bm85-ber-b.png": "lâmina 15, coluna esquerda: 8-oxoG, OGG1/APE1, sítio AP, Pol β, ligação (short patch)",
    "bm85-ber-long.png": "lâmina 15, coluna direita: long patch com Pol δ/ε, PCNA, FEN1 e LIG1",
    "bm85-ner-c.png": "lâmina 16: TC-NER e GG-NER até a ligação; caixa de legenda e resto de crédito da borda apagados (conferência de formatação 27/11)",
    "bm85-ber-c.png": "lâmina 15, coluna esquerda: 8-oxoG, OGG1/APE1, sítio AP, Pol β, ligação; fragmento de crédito do canto apagado (conferência de formatação 27/11)",
    "bm85-ner-b.png": "lâmina 16: TC-NER e GG-NER com os dois ramos de reconhecimento até a excisão",
    "bm85-mmr-b.png": "lâmina 17: MSH2/MSH6 no mismatch e MSH2/MSH3 na alça, MLH1/PMS2",
    "bm85-mmr-futil.png": "lâmina 17, painel b: MGMT e, sem ela, MMR na fita nova até morte na fase S seguinte",
    "bm85-hr-b.png": "lâmina 19: BRCA2/RAD51 e invasão da cromátide irmã",
    "bm85-chk-cascata.png": "lâmina 21: ATM/ATR → CHK2/CHK1 → CDC25/WEE1 → CDKs e paradas G1/S, S e G2/M",
    "bm85-mmr-ressintese.png": "lâmina 17: excisão e ressíntese do MMR (RPA, PCNA, Pol δ/ε, FEN1, LIG1)",
    "bm85-curva.png": "lâmina 6: gráfico comprimento × divisões com senescência (~5 kb) e crise (~1–3 kb); é a leitura que o card cobra",
    "bm85-uncapping.png": "lâmina 7, metade direita: TRF2→ATM→CHK2 e POT1→ATR→CHK1 até senescência/apoptose",
    "bm85-ponte.png": "lâmina 9: micrografia da ponte de anáfase com a seta",
    "bm85-poliploidia.png": "lâmina 9: micrografia de núcleos poliploides e pleomórficos",
    "bm85-ber.png": "lâmina 15, coluna esquerda: 8-oxoG, OGG1/APE1, sítio AP, Pol β, ligação (short patch)",
    "bm85-ner.png": "lâmina 16: TC-NER com RNA Pol II parada e GG-NER, excisão e ressíntese",
    "bm85-mmr.png": "lâmina 17: MSH2/MSH6 no reconhecimento, MLH1/PMS2 e excisão da fita nova",
    "bm85-nhej.png": "lâmina 18: quebra de dupla fita, Ku70/80, DNA-PKcs, Artemis e ligase IV",
    "bm85-hr.png": "lâmina 19: ressecção, BRCA2/RAD51 e invasão da cromátide irmã",
    "bm85-epigenoma.png": "lâmina 23: eucromatina com H3K4me3/acetilação e heterocromatina com H3K9me3/H3K27me3",
}
REVISAO = {}
ESCOPO = {"objetivo": "como a célula neoplásica escapa da apoptose, do limite telomérico e do reparo do DNA, e o que isso causa",
          "centrais": ["via intrínseca", "telômero/telomerase", "senescência e crise", "vias de reparo", "fenótipo mutador", "epigenética"],
          "exemplos": ["linfoma folicular", "HPV E6/E7", "síndromes de reparo"], "outras_aulas": ["76", "78", "79", "UC02 BM12"]}
for _c in CARDS:
    if _c["key"] == "ak-mmr-pol-ligase":
        _c.setdefault("fields_override", {}).update({"Extra": '<div><img src="bm85-mmr-ressintese.png" style="width:100%;max-width:520px;height:auto"></div>'})
    if _c["key"] == "ak-igh-constitutivo":
        _c.setdefault("fields_override", {}).update({"Text": '<div>The <b>Ig heavy chain</b> genes on chromosome 14 are {{c1::<b>constitutively</b>}} expressed</div>'})
    if _c["key"] == "ak-fl-indolente":
        _c.setdefault("fields_override", {}).update({"Text": '<u>Follicular lymphoma</u> typically follows an {{c1::<b>indolent</b>}} course'})
    if _c["key"] == "ak-ber-ciclo":
        _c.setdefault("fields_override", {}).update({"Text": '<u>Base</u> excision repair occurs {{c1::<b>throughout</b>}} the cell cycle'})
    if _c["key"] == "ak-p53-cdk4":
        _c.setdefault("fields_override", {}).update({"Extra": '<b>CDK4-Cyclin D1 activation</b>: <div>When stimulated, CDK4 binds <b>Cyclin D1</b></div><div>This leads to <b>hyperphosphorylation of Rb</b>, causing it to release E2F</div><div>E2F acts as a transcription factor for genes required for the S phase</div><br><img src="edd4ce28ec93c49d2939c863f8c6bef0.webp" style="width:100%;max-width:520px;height:auto">'})
    if _c["key"] == "ak-fanconi-dsdna":
        _c.setdefault("fields_override", {}).update({"Text": '<b>Aplastic anemia</b> may be caused by {{c2::<b>Fanconi</b>}} anemia, which occurs due to a(n) <u>{{c1::<b>dsDNA repair</b>}} defect</u>, resulting in bone marrow failure'})
    if _c["key"] == "ak-hr-atm-fa":
        _c.setdefault("fields_override", {}).update({"Text": 'In <b>homologous recombination</b>, <u>dsDNA breaks</u> are recognized by the {{c2::<b>ATM</b>}} protein and the {{c2::<b>FA core</b>}} complex, which activate {{c1::<b>BRCA1/2</b>}} to recruit enzymes to repair the break'})
_pil = {}
for _c in CARDS:
    if str(_c.get("motivo", "")).startswith("V-pilar"):
        _pil.setdefault(_c["bloco"], []).append(_c["key"])
ESCOPO["centrais"] = [(f"núcleo do bloco {_b}", *_ks) for _b, _ks in _pil.items()]
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
