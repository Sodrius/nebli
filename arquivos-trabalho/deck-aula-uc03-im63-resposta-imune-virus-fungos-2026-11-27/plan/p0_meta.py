# -*- coding: utf-8 -*-
META = {
 "o_que_a_aula_ensina": (
  "Como o sistema imune se organiza contra dois patogenos que vivem em lugares diferentes. Virus sao obrigatoriamente "
  "intracelulares: a defesa precoce e o interferon tipo I (estado antiviral via PKR e RNase L) e a celula NK; a tardia e o "
  "CTL CD8 pelo MHC I, com anticorpos que neutralizam na fase extracelular. Os virus escapam tirando MHC I, imitando citocinas "
  "e receptores (decoy, IL-10 do EBV), bloqueando complemento e IFN, trocando antigenos (drift/shift) e entrando em latencia. "
  "Fungos sao intra e extracelulares e tem parede de acucares: dectina, TLR e inflamassoma reconhecem beta-glucana e manana, e o "
  "padrao de citocina inata decide o linfocito: Th1 (IFN-gama, macrofago M1, granuloma com TNF) e Th17 (IL-17, neutrofilo, NET) "
  "protegem; Th2 e Treg (via TLR2) favorecem a disseminacao, como mostra o espectro da paracoccidioidomicose."),
 "onde_se_encaixa": (
  "Fecha a sequencia de imunidade a patogenos da UC03 P3: usa reconhecimento inato (07-08), MHC e apresentacao cruzada (20), "
  "mecanismos efetores (22), complemento (31) e ativacao de T e B (45, 49); prepara hipersensibilidade (64), mucosas (67) e "
  "imunologia dos tumores (81); dialoga com virologia (57-59) e micologia (43-50) da Microbiologia."),
 "o_que_lembrar": (
  "Virus: IFN tipo I leva ao estado antiviral e ativa NK nos primeiros dias; CTL e anticorpo vem depois; perder MHC I escapa do "
  "CTL mas expoe a NK; cada evasao com seu exemplo (ICP47/TAP do HSV, remocao de classe I pelo CMV, IL-10 do EBV, drift e shift "
  "da influenza). Fungos: parede doce lida por dectina-1, TLR e inflamassoma; Th1 e Th17 protegem, Th2 e Treg pioram; TNF mantem "
  "o granuloma; anticorpo alto indica doenca menos controlada (PCM juvenil Th2 versus infeccao Th1 com DTH positiva)."),
 "ordem_logica": (
  "O deck segue a ordem do professor. Primeiro o quadro comum a qualquer patogeno: a balanca entre patogenicidade e resposta "
  "(o dano pode vir do micro-organismo ou da propria resposta), a localizacao que decide o efetor, os PRRs e o inflamassoma em "
  "dois sinais. Depois virus em ordem temporal: reconhecimento, IFN tipo I e NK, CTL e anticorpos, e so entao as evasoes, cada "
  "uma colocada depois do mecanismo que ela derruba, terminando na influenza como caso de variacao antigenica. Por fim fungos, do "
  "reconhecimento da parede ao padrao de linfocito que a inata dita (Th1, Th17, CD8, Treg, anticorpos e complemento), e o espectro "
  "da paracoccidioidomicose como exemplo que junta tudo. Assim as frentes lidas em sequencia contam a aula como processo."),
}
BLOCOS = [
 {"id": "G1", "titulo": "Balanca patogenicidade x resposta imune; dano pelo patogeno e dano pela resposta", "papel": "principio"},
 {"id": "G2", "titulo": "Localizacao do patogeno decide o mecanismo efetor; via geral da resposta no tecido e no linfonodo", "papel": "principio"},
 {"id": "G3", "titulo": "Reconhecimento: TLRs, NOD-like e inflamassoma em dois sinais (IL-1beta e IL-18)", "papel": "principio"},
 {"id": "V1", "titulo": "Virus: por que a defesa e intracelular; reconhecimento por TLR3/7/8/9 e RLR", "papel": "principio"},
 {"id": "V2", "titulo": "Imunidade inata antiviral: IFN tipo I, estado antiviral e celula NK", "papel": "principio"},
 {"id": "V3", "titulo": "Imunidade adquirida antiviral: CTL CD8, CD4 Th1 e anticorpos (neutralizacao, complemento, ADCC)", "papel": "principio"},
 {"id": "V4", "titulo": "Evasao viral: apresentacao, citocinas, efetores, imunossupressao e latencia", "papel": "principio"},
 {"id": "V5", "titulo": "Influenza e variacao antigenica (drift e shift); virus e cancer", "papel": "exemplo", "ilustra": "V4"},
 {"id": "F1", "titulo": "Fungos: onde vivem, oportunista x patogeno primario, parede de acucares e PRRs", "papel": "principio"},
 {"id": "F2", "titulo": "Inata antifungica: neutrofilo, ROS, NET e inflamassoma NLRP3", "papel": "principio"},
 {"id": "F3", "titulo": "A inata dita o padrao adaptativo: Th1 e Th17 protetores, Th2 e Treg deleterios", "papel": "principio"},
 {"id": "F4", "titulo": "Efetores adaptativos antifungicos: macrofago M1, granuloma, CD8, anticorpos e complemento", "papel": "principio"},
 {"id": "F5", "titulo": "Paracoccidioidomicose: espectro clinico pelo padrao de resposta", "papel": "exemplo", "ilustra": "F3"},
]
