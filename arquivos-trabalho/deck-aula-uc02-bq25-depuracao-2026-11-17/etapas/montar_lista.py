import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
d = json.loads((R / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("O conceito de depuração (clearance): a capacidade de um órgão remover uma substância do plasma é a inclinação da reta massa removida × "
  "concentração plasmática (MR/P), tem dimensão de fluxo (mL/min) e vale para rim, fígado, pulmão e células; no estado estacionário P = produção/clearance, "
  "então quando o clearance cai a concentração sobe; o rim é o único órgão cujo clearance se mede direto (U×V/P), e a creatinina estima a filtração; "
  "soluto não regulado (ureia, creatinina, ácido úrico) simplesmente sobe, soluto regulado (Na, K, H+, glicose, CO2, NH3) dispara adaptação, possível só se a perda é lenta.")
d["onde_se_encaixa"] = "Usa a ureia e a amônia do metabolismo de aminoácidos e a glicose da insulina; prepara fisiologia renal, hepática e farmacocinética (UC19)."
d["o_que_lembrar"] = "CLR = MR/P em mL/min; P = produção/CLR (relação recíproca); clearance renal = U×V/P; creatinina ≈ TFG, PAH ≈ fluxo plasmático renal; regulado × não regulado; adaptação só se a perda é lenta."
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "papel": "motivacao", "titulo": "Casos de retenção: o que têm em comum"},
 {"id": "B2", "papel": "principio", "titulo": "Conceito e medida do clearance"},
 {"id": "B3", "papel": "principio", "titulo": "Clearance no estado estacionário e no rim"},
 {"id": "B4", "papel": "principio", "titulo": "Defeitos de depuração: regulado × não regulado e adaptação"},
 {"id": "B5", "papel": "exemplo", "ilustra": "B4", "titulo": "Exemplos: DPOC, cirrose, diabetes, doença renal crônica"},
]
def L(n, b, t, s, p=""): return {"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": b, "saber": s, "tipo": t, "fora": "", "porque": p}
I = [
 L(2, "B1", "T1", "Depurar substâncias potencialmente tóxicas é uma função vital de vários órgãos", "sem remoção, produtos do metabolismo se acumulam e intoxicam"),
 L(3, "B1", "T7", "Caso 1: uremia (ureia 460 mg/dL) em insuficiência renal; caso 2: amônia alta em cirrose; caso 3: hiperglicemia; caso 4: CO2 retido na doença pulmonar", "cada órgão falho deixa acumular a substância que ele depurava"),
 L(11, "B1", "T1", "Pergunta: o que os casos têm em comum (retenção por falta de depuração)", "a falha de um órgão depurador acumula sua substância"),
 L(13, "B1", "T4", "Em cada caso faliu um depurador: rins (ureia), fígado (NH3), células dependentes de insulina (glicose), pulmões (CO2)", "a substância retida aponta o órgão que falhou"),
 L(14, "B1", "T4", "Pulmões depuram CO2; fígado NH3, derivados do heme e fármacos; músculo, hepatócito e adipócito depuram glicose; rins ureia, creatinina, Na, K, fósforo e fármacos", "vários órgãos mantêm a homeostase removendo substâncias diferentes"),
 L(15, "B2", "T1", "Para comparar órgãos é preciso medir a capacidade de depuração de cada um", "massa removida sozinha não compara órgãos"),
 L(16, "B2", "T5", "Depuração é o mesmo que clearance (limpeza)", "nome técnico usado em fisiologia e farmacologia"),
 L(17, "B2", "T1", "Analogia: o clearance do rio Pinheiros é o volume de água que fica limpo por unidade de tempo", "mede-se volume limpo, não massa retirada"),
 L(20, "B2", "T1", "A capacidade não pode ser a massa removida, porque ela varia com a concentração plasmática", "com mais soluto no plasma o mesmo órgão remove mais"),
 L(21, "B2", "T3", "Um órgão mais eficiente remove mais massa com a mesma concentração", "a eficiência é a massa removida por unidade de concentração"),
 L(22, "B2", "T1", "A capacidade de depuração é a inclinação da reta massa removida × concentração plasmática (MR/P)", "a inclinação não depende da concentração"),
 L(23, "B2", "T5", "Clearance = taxa de remoção (mg/min) dividida pela concentração plasmática (mg/mL)", "normaliza a remoção pela oferta"),
 L(24, "B2", "T1", "O clearance tem dimensão de fluxo (mL/min): é o volume de plasma inteiramente limpo da substância por minuto", "mg/min dividido por mg/mL dá mL/min"),
 L(25, "B2", "T1", "O clearance tem de ser proporcional às dimensões da estrutura a ser depurada (casa × galpão; vila × metrópole)", "estrutura maior exige mais volume limpo por minuto"),
 L(29, "B2", "T1", "A concentração plasmática cai mais rápido quanto maior o clearance e mais devagar quanto maior o volume de distribuição (P = P0·10^(−CLR/V·t))", "a mesma remoção dilui-se num volume maior"),
 L(30, "B2", "T5", "Clearance vale para qualquer estrutura que remova substâncias do plasma, endógenas ou exógenas: fígado, células, rins", "conceito geral de remoção"),
 L(31, "B2", "T4", "Clearances típicos: amônia (fígado) ~700 mL/min, CO2 (pulmões) ~500, glicose metabólica ~350, creatinina ~120, ureia ~40, sódio 0,0007, glicose renal 0", "o clearance é propriedade de cada órgão para cada soluto"),
 L(32, "B3", "T1", "No estado estacionário a massa removida iguala a massa produzida, então P = produção/clearance", "o que entra tem de sair para a concentração ficar estável"),
 L(33, "B3", "T1", "P e clearance têm relação recíproca (hipérbole): metade do clearance dobra a concentração", "produção constante dividida por clearance menor"),
 L(34, "B3", "T1", "Medir o clearance pede a massa removida, que é difícil de medir na maioria dos órgãos", "a concentração plasmática se mede fácil, mas a massa removida não"),
 L(36, "B3", "T5", "Rins e fígado são os grandes órgãos excretores", "removem a maior parte dos solutos indesejáveis"),
 L(37, "B3", "T1", "O rim é o único órgão excretor cujo clearance se mede diretamente, porque a urina coletada dá a massa removida", "massa removida = concentração urinária × fluxo urinário"),
 L(38, "B3", "T5", "Clearance renal = U × V / P", "U×V é a massa excretada por minuto"),
 L(39, "B3", "T4", "Clearances renais típicos: PAH ~600 mL/min (= fluxo plasmático renal), creatinina ~120 (≈ filtração glomerular), ureia 40, fósforo 20, potássio 10, cálcio 1,5, sódio 0,0007, albumina ~0, glicose 0",
   "o que é secretado se aproxima do fluxo plasmático; o filtrado e não reabsorvido, da filtração; o reabsorvido fica bem abaixo"),
 L(40, "B3", "T1", "Na prática clínica só se mede o clearance de creatinina, para estimar a filtração glomerular e a função renal", "a creatinina é filtrada e quase não reabsorvida"),
 L(43, "B4", "T1", "Com clearance renal ou hepático reduzido os fármacos ficam mais tempo no corpo e a dose tem de ser reduzida", "a eliminação mais lenta acumula o fármaco"),
 L(44, "B4", "T1", "Substâncias eliminadas pelo órgão defeituoso podem ter a concentração aumentada", "com produção constante, menos remoção acumula a substância no plasma"),
 L(45, "B4", "T1", "A concentração plasmática sobe conforme o clearance cai, de forma recíproca", "hipérbole: queda grande do clearance no fim eleva muito P"),
 L(46, "B4", "T3", "Soluto não regulado (ureia, creatinina, ácido úrico) simplesmente sobe quando o clearance cai", "nada no corpo corrige sua concentração"),
 L(48, "B4", "T4", "Solutos regulados: sódio, potássio, cálcio, glicose, H+", "há sensor e resposta que os mantêm"),
 L(49, "B5", "T1", "Soluto regulado com clearance em queda provoca adaptação: na DPOC o CO2 retido leva a taquipneia e hipertrofia muscular", "o corpo tenta restaurar o clearance perdido"),
 L(50, "B5", "T1", "Na cirrose a NH3 retida causa encefalopatia; a adaptação é hipertrofia do parênquima restante e aumento da capacidade intrínseca", "o órgão remanescente trabalha mais"),
 L(51, "B5", "T1", "Diabetes é deficiência do clearance metabólico de glicose pelas células: no tipo 1 não há adaptação (falta insulina), no tipo 2 há resistência à insulina", "a glicose depende da insulina para entrar nas células"),
 L(52, "B5", "T1", "Na doença renal crônica o H+ retido causa acidose, desmineralização óssea e alteração cardíaca; o rim restante gera mais bicarbonato", "adaptação intrínseca do parênquima restante"),
 L(53, "B5", "T1", "Na doença renal crônica o K+ retido causa arritmias; o rim restante aumenta a capacidade de excretar K+", "cada néfron restante excreta mais"),
 L(54, "B5", "T1", "Adaptação cruzada: na doença renal crônica a acidose é compensada pelos pulmões, que hiperventilam para baixar a pCO2", "outro órgão compensa o que falha"),
 L(55, "B5", "T1", "Adaptação cruzada do K+ na doença renal crônica: aumento do clearance de K+ por outra via (intestino)", "outro órgão excretor assume parte"),
 L(56, "B4", "T1", "Adaptações só ocorrem se a perda do clearance for lenta; na lesão renal aguda, hepatite fulminante ou insuficiência respiratória aguda não há tempo", "a hipertrofia e a mudança de capacidade levam tempo"),
]
M = [
 {"id": "M1", "fonte": "livro", "ref": "Berne & Levy cap. 32 p. 584-585 (PDF)", "arquivo": "F40", "paginas": [584, 585], "bloco": "B3", "tipo": "T1",
  "saber": "Depuração renal vem do balanço de massa (Fick): Pa×D = U×V, então D = U×V/P, o volume de plasma inteiramente livre da substância por minuto", "fora": "",
  "porque": "o que entra pela artéria sai pela urina ou pela veia; a parte da urina define a depuração"},
 {"id": "M2", "fonte": "livro", "ref": "Berne & Levy cap. 32 p. 586-587 (PDF)", "arquivo": "F40", "paginas": [586, 587], "bloco": "B3", "tipo": "T1",
  "saber": "A depuração de uma substância livremente filtrada e não reabsorvida nem secretada (inulina; creatinina na prática) mede a filtração glomerular", "fora": "",
  "porque": "tudo o que é filtrado sai na urina, então a depuração iguala o volume filtrado"},
 {"id": "M3", "fonte": "livro", "ref": "Berne & Levy cap. 32 p. 585 (PDF)", "arquivo": "F40", "paginas": [585], "bloco": "B2", "tipo": "T5",
  "saber": "Exemplo do livro: urina com 100 mg/mL a 1 mL/min e plasma com 1 mg/mL dão depuração de 100 mL/min", "fora": "",
  "porque": "100 mg/min removidos dividem-se por 1 mg/mL de plasma: 100 mL limpos por minuto"},
]
d["itens"] = I + M
d["laminas_sem_conteudo"] = {"1": "capa", **{str(n): "repete o painel dos casos da L3 com outro destaque" for n in (4, 5, 6, 7, 8, 9, 10, 12)},
  "18": "repete a foto do rio da L17", "19": "repete a pergunta da L15", "26": "figura de casa e galpão que ilustra a L25", "27": "foto de vila que ilustra a L25", "28": "foto de metrópole que ilustra a L25",
  "35": "título com fígado, células, rins e farmacocinética (repete L30)", "41": "título do bloco de defeitos", "42": "pergunta que abre L43–L46", "47": "pergunta que abre L48", "57": "fim"}
d["paginas_sem_conteudo"] = {}
d["trechos"] = {"F40": "584-587"}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(d["itens"]))
