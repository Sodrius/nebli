// Cole em script.google.com, com os escopos do appsscript.json ao lado.
// Executar aplicarCoresPrimeiroAno() na conta dona das pastas.
const AULAS = [
  {
    "id": "1dz75sCpz8MBjRpdxxZ0wPWzIcvaBujyX",
    "cor": "vermelho",
    "pasta": "UC01/Biologia celular/01 - Membrana plasmática"
  },
  {
    "id": "1FadPnC13geszb8pmbZjV1RTOjYPgAS-i",
    "cor": "vermelho",
    "pasta": "UC01/Biologia celular/02 - Citoesqueleto"
  },
  {
    "id": "1ZUmh68Sqxjhp_58llHl8O23hRwo650Wy",
    "cor": "vermelho",
    "pasta": "UC01/Biologia celular/03 - Compartimentos intracelulares I"
  },
  {
    "id": "1D6zwErpWwTnG1nQxyzb5yLF4vSqZrHbw",
    "cor": "vermelho",
    "pasta": "UC01/Biologia celular/04 - Compartimentos intracelulares II"
  },
  {
    "id": "1sobMikGIwnEGUe9ShreMdImxBHa2bJcq",
    "cor": "vermelho",
    "pasta": "UC01/Biologia celular/05 - Compartimentos intracelulares III "
  },
  {
    "id": "1GfIfyrrshPJD4HAVfZ69mrj8MVg43ezH",
    "cor": "vermelho",
    "pasta": "UC01/Biologia celular/06 - Núcleo"
  },
  {
    "id": "1gxrk49CGANIi14KKBZiy99uaQ_aH4Ne3",
    "cor": "vermelho",
    "pasta": "UC01/Biologia celular/07 - Divisão celular, células interfásicas e mitóticas"
  },
  {
    "id": "1j9E3oqlnTjP7-aNBGn9nvecZE_8IClGK",
    "cor": "vermelho",
    "pasta": "UC01/Biologia celular/08 - Morte celular"
  },
  {
    "id": "11vkQ1_s87tmmL-T9uCor5HsSb8O6kgJH",
    "cor": "vermelho",
    "pasta": "UC01/Biologia molecular/01 - Estrutura dos ácidos nucleicos"
  },
  {
    "id": "174ZYluzHty1ZvBTRsyxEK9GnAggQ4XpF",
    "cor": "vermelho",
    "pasta": "UC01/Biologia molecular/02 - Replicação"
  },
  {
    "id": "1t62eQWEOqak1Lc9yPhtEYmG123rO-Zky",
    "cor": "vermelho",
    "pasta": "UC01/Biologia molecular/03 - Transcrição"
  },
  {
    "id": "1R4fTQLBmL8mQXrxLmt3wqcpdLl7SryMx",
    "cor": "vermelho",
    "pasta": "UC01/Biologia molecular/04 - Tradução e código genético"
  },
  {
    "id": "10FQpKGroy2em69mG6Qu02GiK0uZL3uV6",
    "cor": "vermelho",
    "pasta": "UC01/Biologia molecular/05 - Regulação da expressão gênica"
  },
  {
    "id": "1vV0qsFG2QTtbNZwwsv8tW1ImJdLVBIlk",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /01 - Cinética (não encontrei o slide) "
  },
  {
    "id": "134c2oovNEncE7bvci2NcpH_ktDPi7kD6",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /02 - pH e tampões"
  },
  {
    "id": "1fFRtPYGMfE6d8-K3aBWWc9d_mI6y95DF",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /03 - Lipídeos"
  },
  {
    "id": "1xUtkKZi5W3HJWFI-btqwOM0jFRmQs3gf",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /04 - Aminoácidos"
  },
  {
    "id": "1n47oaDAhgVaeVrlv81Fw2iFalt1fpvLr",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /05 - Proteínas I "
  },
  {
    "id": "1cY2gn2xeE9lQLwX2uSYcddodHS_nF7xA",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /06 - Proteínas II"
  },
  {
    "id": "14DABUTky088IozajWyKMkQ4ZGtLcS9av",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /07 - Purificação de proteínas"
  },
  {
    "id": "1jEjZTCIaoYO9d4dGQmvbkIQXtG-RGsP6",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /08 e 09 - Hemoglobina I e II"
  },
  {
    "id": "1vo7zoikc2JWNfSySFKtBTTij4OaE5arA",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /10 - Enzimas I"
  },
  {
    "id": "1viuP6CBRt7AFNFxYWdCQrt8Nh7pn7Dnl",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /11 - Enzimas II"
  },
  {
    "id": "13dv2hsKn_DjOU6p8ZSDBIE5MzTKfMg5l",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /13 - Carboidratos"
  },
  {
    "id": "1eWZRtOehpOGKKM5uLZExa5xPtqknXJ4-",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /14 - Glicólise"
  },
  {
    "id": "1Wlne7cxyAX0xAcDk_bm7QbrMdkwhzN-M",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /15 - Introdução ao metabolismo"
  },
  {
    "id": "1N_1m38ga-fzoBnLLO1-msdFW4Cvxo9qu",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /16 - Gliconeogênese"
  },
  {
    "id": "1CTJVMJ8L5tWNf5H_eLw3zNCdNYZAVTl8",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /17 - Ciclo de Krebs"
  },
  {
    "id": "1JT9XXUNUXT5a2l0D4TkynwsS4DtNotzq",
    "cor": "vermelho",
    "pasta": "UC01/Bioquímica /18 - Cadeia Respiratória"
  },
  {
    "id": "1gn-iRnc4STaFCht5AG1quca7NHvZlSae",
    "cor": "vermelho",
    "pasta": "UC01/Fisiologia de membranas /01 - Compartimentos e homeostase"
  },
  {
    "id": "17Yl61gDOhteEW-bBcI5kkRaiugNDiA_4",
    "cor": "vermelho",
    "pasta": "UC01/Fisiologia de membranas /02 - Sistemas de transporte na membrana"
  },
  {
    "id": "1fduCInLuYJcp7tvRba0x0Tssg09Rq1zY",
    "cor": "vermelho",
    "pasta": "UC01/Fisiologia de membranas /03 - Potencial de repouso"
  },
  {
    "id": "1CglBt_8ERFdHq-k2Aa_7kyQphE6HDAec",
    "cor": "vermelho",
    "pasta": "UC01/Fisiologia de membranas /04 - Propriedades passivas da membrana plasmática "
  },
  {
    "id": "1dbhXrhWreAEDajxAH-G9QfklF25Y3wUT",
    "cor": "vermelho",
    "pasta": "UC01/Fisiologia de membranas /05 - Condução do impulso nervoso e potencial de ação"
  },
  {
    "id": "1hR9mHV9LNot2ihfkpK1jpMA5456lROju",
    "cor": "vermelho",
    "pasta": "UC01/Fisiologia de membranas /06 - Transmissão sináptica"
  },
  {
    "id": "17nJDfClPzBC8TYY3HObL1-P-fPTsMK-S",
    "cor": "vermelho",
    "pasta": "UC01/Fisiologia de membranas /08 - Sinalização celular I e II"
  },
  {
    "id": "1qfulOOLJczPmS6rZPlz_uRskBP41bd0O",
    "cor": "vermelho",
    "pasta": "UC01/Fisiologia de membranas /09 - Transporte de água"
  },
  {
    "id": "1c4GAv1ozzrKjQDKxDoj96p1BlWu3SWeM",
    "cor": "vermelho",
    "pasta": "UC02/Anatomia/01 - Introdução à anatomia"
  },
  {
    "id": "1a_SJPhLLIzD4OimYwdz6bgdDzdMCpVuN",
    "cor": "vermelho",
    "pasta": "UC02/Anatomia/02 - Generalidade dos ossos"
  },
  {
    "id": "10biHbDi6mLZpLlMRMjm1x0l-SLzqawX3",
    "cor": "vermelho",
    "pasta": "UC02/Anatomia/03 - Generalidade das articulações"
  },
  {
    "id": "1ZGIiswndl5qVUYrlNHrb-zmjHUrwCQwl",
    "cor": "vermelho",
    "pasta": "UC02/Anatomia/04 - Generalidade dos músculos"
  },
  {
    "id": "1A6O7P5qYwPfFTY8AUX-0UscmhqmxNpEd",
    "cor": "vermelho",
    "pasta": "UC02/Anatomia/05 - Sistema circulatório e linfático I"
  },
  {
    "id": "1PdmRo70GfF1KsZsjbIvQZgc-1-j9-XvA",
    "cor": "vermelho",
    "pasta": "UC02/Anatomia/06 - Sistema circulatório e linfático II"
  },
  {
    "id": "1cN50V4dWbbMvFdUXyxaQZ3zxTLkkllo3",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/01 - Células do sangue"
  },
  {
    "id": "1RoF1Q_gUSzT0ivXhZjUgogfauAIT4JKx",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/02 - Diferenciação Celular"
  },
  {
    "id": "1J-aOATkEQoQ4FDLbVqjXzqV6fWCt9hJy",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/03 - Tecido epitelial"
  },
  {
    "id": "1tpwVTDDsxlPMQlfZFwRNd4yzD8gR28dG",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/04 - Tecido conjuntivo"
  },
  {
    "id": "1w9JLcwFIzlv4Tp13OGl5Ev9pPNOuRz2Y",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/05 - Tecido adiposo"
  },
  {
    "id": "1vwj71uKRr2L87Xu_Nbn-tQIvhyDsLEzd",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/06 - Tecido cartilaginoso e ósseo - 2 aulas"
  },
  {
    "id": "1s9M4T2j6OLJmWQ41TGk9kdHf6Tjjpmpt",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/07 - Tecido muscular"
  },
  {
    "id": "14O_0PMPH2NS0UsJTOMrqLuEsQ2wJ_0QC",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/08 - Tecido dos vasos"
  },
  {
    "id": "1c5GYM7Fd1O-RGOKr5MP8Aw9o6ogDsCzZ",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/09 - Tecido nervoso"
  },
  {
    "id": "1p2YA7ZI1k863X-9Ple2TCrFUq8hTNart",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/10 - Tecido linfoide"
  },
  {
    "id": "1rlexn0pf98kfiNAILRXoSBeQcdmh327P",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/11 - Embriologia I"
  },
  {
    "id": "13zI7Sp8VgGlBkBWNkWGlbEEDQQVxOamk",
    "cor": "vermelho",
    "pasta": "UC02/Biologia Celular, tecidual e imunologia/12 - Embriologia II e III"
  },
  {
    "id": "19oKn6q3yjSB4ynejOHBFpUY7e_0Q_lk8",
    "cor": "vermelho",
    "pasta": "UC02/Bioquímica e biologia molecular/01 - Via das pentoses"
  },
  {
    "id": "1syRyFq6UvBGoRsBuuADnDhKIpZeiQiBi",
    "cor": "vermelho",
    "pasta": "UC02/Bioquímica e biologia molecular/02 - DNA mutação, lesão e reparo"
  },
  {
    "id": "1kO14SGni0Pb8eJwrDMrwUVhBc-0gRMvC",
    "cor": "vermelho",
    "pasta": "UC02/Bioquímica e biologia molecular/03 - DNA recombinante"
  },
  {
    "id": "1s7inPtFo_RhyKOcQtP67b9LrD6znAUP4",
    "cor": "vermelho",
    "pasta": "UC02/Bioquímica e biologia molecular/04 - Metabolismo dos lipídeos"
  },
  {
    "id": "1uK7mg2BA1pQj1OYsPBzA65YLBd6y5BWM",
    "cor": "vermelho",
    "pasta": "UC02/Bioquímica e biologia molecular/05 - Metabolismo do glicogênio"
  },
  {
    "id": "1GUeuz8wZWV24hcmPLBDYAH7ynbrF7gSP",
    "cor": "vermelho",
    "pasta": "UC02/Bioquímica e biologia molecular/06 - Metabolismo dos aminoácidos"
  },
  {
    "id": "1PCf5dGzGOeZ5j40OeGa3IhKHYUoSagje",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/10 - Ação hormonal"
  },
  {
    "id": "1nvnF6NaWe3NjfXsSZB6IAYEiU3XT8qiO",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/16 - Regulação hormonal e massa corpórea"
  },
  {
    "id": "1nSj-yBBiFN9B2FLlBPU_eF5aPjvXM_Yv",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/18 - Recombinação"
  },
  {
    "id": "17uAjldg_6z9SETsCJbE6FGAS02bz8LL8",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/25 - Integração metabólica I"
  },
  {
    "id": "1sK3dJZib1MwbLBcr4GjVO7AAYq5IxG12",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/29 - Expressão gênica em procariotos"
  },
  {
    "id": "1swoYlr089PFE-iXrhG0AjMVTsT6JVeMX",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/33 - Integração metabólica II"
  },
  {
    "id": "1uvwnmA0FHKQ3ZtMJap39TR8p7WuzojdH",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/46 - Expressão gênica em eucariotos I"
  },
  {
    "id": "1KCB5-rYgm34D6fs78SGAhd9-trjdvtmZ",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/52 - Expressão gênica em eucariotos II"
  },
  {
    "id": "11tSXfEzp83jT0s3g5M7qbN7qObcyB5Up",
    "cor": "preto",
    "pasta": "UC03/Bioquímica e biologia molecular/54 - RNAs não codificadores"
  },
  {
    "id": "17ISOIvGYLZQHig_zQ_zk8sQXwoEQTz62",
    "cor": "vermelho",
    "pasta": "UC03/Bioquímica e biologia molecular/83 - Metabolismo das células neoplásicas"
  },
  {
    "id": "1U7Bdh1d615uF-h3o7CHVMVXvuizLp6-a",
    "cor": "vermelho",
    "pasta": "UC03/Bioquímica e biologia molecular/85 - Telômeros e reparo do DNA"
  },
  {
    "id": "1GJCIXbJX_kfpqtcDZErQr_hd59KUiLKi",
    "cor": "preto",
    "pasta": "UC03/Imunologia/07 - Organização do sistema imune"
  },
  {
    "id": "1JuWVSf9fu2YPIipFLK8McChD2eSakYYj",
    "cor": "preto",
    "pasta": "UC03/Imunologia/08 - Reconhecimento imune inato"
  },
  {
    "id": "1bF3WA_R1PkdfJ4DPrvyF_kLWAx-BDA1I",
    "cor": "preto",
    "pasta": "UC03/Imunologia/17 - Reconhecimento imune adaptativo"
  },
  {
    "id": "1YGn7SQypjXHe6rcHZhPHaCrPoh5bZOfn",
    "cor": "preto",
    "pasta": "UC03/Imunologia/20 - MHC e apresentação de antígenos"
  },
  {
    "id": "1LL00ADbW9Meih7ocleN54eFSHQWCicmd",
    "cor": "preto",
    "pasta": "UC03/Imunologia/22 - Mecanismos efetores imunes"
  },
  {
    "id": "1fZVGjGZOv_6hPfPaIpqtG5sz2Q-c0LHu",
    "cor": "preto",
    "pasta": "UC03/Imunologia/31 - Sistema complemento"
  },
  {
    "id": "1saNqGX0T8J3XMb8KvHmH-83l6urgLXK3",
    "cor": "preto",
    "pasta": "UC03/Imunologia/37 - Inflamação — início e resolução"
  },
  {
    "id": "1Tt4Et3s5yufQ78RF6ndeQEO6dFa54TQf",
    "cor": "preto",
    "pasta": "UC03/Imunologia/45 - Ativação de linfócitos T"
  },
  {
    "id": "17T9jKki-o79s7BRTcd_2MrKlBH01zAhK",
    "cor": "preto",
    "pasta": "UC03/Imunologia/49 - Ativação de células B"
  },
  {
    "id": "16tl1cjuyLNi_XPAr-MB5Ch28hvdZ9lA9",
    "cor": "preto",
    "pasta": "UC03/Imunologia/51 - Distúrbios do sistema imune"
  },
  {
    "id": "1PEVKSKGuCANFUd0O0vYbNZgwZmW-zyeF",
    "cor": "vermelho",
    "pasta": "UC03/Imunologia/63 - Resposta imune a vírus e fungos"
  },
  {
    "id": "1KfFbk-hGNnB0IHUISFbguYdteY0Nx_Dk",
    "cor": "vermelho",
    "pasta": "UC03/Imunologia/64 - Hipersensibilidade"
  },
  {
    "id": "1bJH54NfIVHLrCF4E1p3RW2xKSJHrvbd0",
    "cor": "vermelho",
    "pasta": "UC03/Imunologia/66 - Bases imunes dos transplantes"
  },
  {
    "id": "1SxVXDo9OlIIPQ6Hxnf2xyhiqstEy1GUg",
    "cor": "vermelho",
    "pasta": "UC03/Imunologia/67 - Imunidade de mucosas"
  },
  {
    "id": "1GAHbgSv4CAajJI3JXhGbssYkMAo5x02i",
    "cor": "vermelho",
    "pasta": "UC03/Imunologia/72 - Regulação do sistema imune"
  },
  {
    "id": "1wderBW9PFixntYcH5qthVHfUCeXa8_oc",
    "cor": "vermelho",
    "pasta": "UC03/Imunologia/81 - Imunologia dos tumores"
  },
  {
    "id": "1NhpC53KR6Cqs-zuiscw2N7uYN3xmji1m",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/26 - Morfologia bacteriana"
  },
  {
    "id": "1QuVP0yRMhvsndc2qqrcFSJXHuj9v9hyN",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/27 - Fisiologia bacteriana"
  },
  {
    "id": "1llqrkIzwUk8phMiNuybRDHCH_oQCY315",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/28 - Prática 1 — morfologia e assepsia"
  },
  {
    "id": "1ajeBjzmCaOgA76m_R3b6WW9CNBSPGLh_",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/30 - Controle microbiológico"
  },
  {
    "id": "1dPnHcdaq3C5F-M5nkWJ-izaRudRjbomA",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/32 - Antibióticos e resistência"
  },
  {
    "id": "1QA6lT8-_jXYr_iGZg_JuiyPPZw_Xotam",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/34 - Genética bacteriana"
  },
  {
    "id": "1Q2l0Z4i64BrDD3cxsC1mWGUZP2wmXXaz",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/35 - Patogenicidade bacteriana"
  },
  {
    "id": "1qnJ62GiHG82qmtBfk1A7n_cHSUdTx-a9",
    "cor": "vermelho",
    "pasta": "UC03/Microbiologia/36 - Prática 2 — crescimento bacteriano"
  },
  {
    "id": "1KZay7oW3H-lkPE2IXwcaYOVraGVOu5MQ",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/39 - Homem, ambiente e microrganismo"
  },
  {
    "id": "1pTejBqxhZ3wH9rEYR298Buck61UycueS",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/40 - Prática 3 — identificação bacteriana"
  },
  {
    "id": "1zRMrMmvDeomMxH4yPeeAg01W6V3RwmkB",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/43 - Biologia dos fungos"
  },
  {
    "id": "1QAkCr8FyDqfeRjofNi0nF1EudD5kIr3C",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/44 - Micoses cutâneas"
  },
  {
    "id": "1fsO6Fp8vkj8gc5Kidf1KNS2acsKB-NDt",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/48 - Micoses subcutâneas"
  },
  {
    "id": "10cBhWU3_1oTnvNTU2vFXJWfYRV3ieZBB",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/50 - Micoses sistêmicas"
  },
  {
    "id": "1N-rs9keHqSO0qsP286bZ85RUJu5WlBOx",
    "cor": "vermelho",
    "pasta": "UC03/Microbiologia/55 - Prática de micologia"
  },
  {
    "id": "1KLs8M4uxZ94yJjSrOOON6xK3_MjRfvGX",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/57 - Princípios gerais dos vírus"
  },
  {
    "id": "1ecgaeNk9vrqu91zPJhuQKGQqxDX4OuQn",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/58 - Multiplicação viral e antivirais"
  },
  {
    "id": "1-GhGq0FLSt3g4BNvpm9xkYKSt3y-AQCs",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/59 - Patogênese da infecção viral"
  },
  {
    "id": "1370UgGAVComUgHYCqR02t4dYRYte0dYo",
    "cor": "preto",
    "pasta": "UC03/Microbiologia/60 - Prática de virologia — drylab"
  },
  {
    "id": "1xZ4rLqHJ0jkm2I9fw3sLj1e0DWeGTbhO",
    "cor": "vermelho",
    "pasta": "UC03/Outros/01 - Apresentação do curso"
  },
  {
    "id": "1ubz6axxPorZHIuaPnpOJ3niBFdokwxnV",
    "cor": "preto",
    "pasta": "UC03/Outros/15 - Grand Round 1"
  },
  {
    "id": "1jmTPtmHS84BC5z-yasPU7kWxin1EuI2F",
    "cor": "preto",
    "pasta": "UC03/Outros/21 - Grand Round 2"
  },
  {
    "id": "1vC7ho5H4on8GKFti0YXROL1bPUE_0Q03",
    "cor": "vermelho",
    "pasta": "UC03/Outros/42 - Grand Round 3"
  },
  {
    "id": "1wktpLYDEGCM0brumStA9PEMy0qD_0j7q",
    "cor": "vermelho",
    "pasta": "UC03/Outros/53 - Grand Round 4"
  },
  {
    "id": "1TqB5_OG7qyEnFUunRYpkh8RX1UFSLZrn",
    "cor": "vermelho",
    "pasta": "UC03/Outros/68 - Grand Round 5"
  },
  {
    "id": "1lXe41SG4Q0iDKivAwYPmFQZEo8vIR3G9",
    "cor": "vermelho",
    "pasta": "UC03/Outros/71 - Grand Round 6"
  },
  {
    "id": "14I66XqlccDKuelXp5CTB7EY8gX-k_UqR",
    "cor": "vermelho",
    "pasta": "UC03/Outros/73 - Grand Round 7"
  },
  {
    "id": "1Bayc8R-R8gkTUPX2UyyCrIn2EhqC2xJ9",
    "cor": "vermelho",
    "pasta": "UC03/Outros/80 - Grand Round 8"
  },
  {
    "id": "1QOk64cJ8Oc6FRuTPUqzrSuewwFw3fBd9",
    "cor": "preto",
    "pasta": "UC03/Patologia/03 - Diagnóstico patológico"
  },
  {
    "id": "1aFGnc02JBf7BByJ_sBixPuZ_dt6DqIri",
    "cor": "preto",
    "pasta": "UC03/Patologia/06 - Correlação patológica-radiológica 1"
  },
  {
    "id": "1wib-VlXRXEX0xJYn1MWdJRxMkJg3wIXL",
    "cor": "preto",
    "pasta": "UC03/Patologia/09 - Lesão celular, necrose e apoptose"
  },
  {
    "id": "1M25PaBExfbu7oKJkEPyWf56O_5CrLBmB",
    "cor": "preto",
    "pasta": "UC03/Patologia/11 - Acúmulos e adaptação celular"
  },
  {
    "id": "13HJOjQS_x-e0qgZyW8VoPl1qtiebqAPA",
    "cor": "preto",
    "pasta": "UC03/Patologia/13 - Envelhecimento celular e tecidual"
  },
  {
    "id": "1n4_UcwzNimglGidoDOQIqclzy1uhUAFw",
    "cor": "preto",
    "pasta": "UC03/Patologia/14 - Declaração de óbito"
  },
  {
    "id": "1L7Sn3Najefnwdwqv4fjmMvq-Nx8ooyo5",
    "cor": "preto",
    "pasta": "UC03/Patologia/19 - Correlação patológica-radiológica 2"
  },
  {
    "id": "19ioIh10BJvh6nllTZfBcn0-2k8Auovrj",
    "cor": "preto",
    "pasta": "UC03/Patologia/23 - Edema e congestão"
  },
  {
    "id": "1MQdz2wZ5_SjhJtvbcYZG8UhLvPgzYM2z",
    "cor": "preto",
    "pasta": "UC03/Patologia/24 - Patologia ambiental"
  },
  {
    "id": "1apmeYFBAs8fHkc1wMw7AIsGdHUOtIxT3",
    "cor": "preto",
    "pasta": "UC03/Patologia/38 - Inflamação aguda"
  },
  {
    "id": "1KxfdKWf_o89U90Eb3QMPZIPrE9yp4UU4",
    "cor": "preto",
    "pasta": "UC03/Patologia/47 - Inflamação granulomatosa"
  },
  {
    "id": "1aTdnrKfsL_p__fl2faKdRu24wSPQOPH_",
    "cor": "preto",
    "pasta": "UC03/Patologia/61 - Patologia da infecção viral"
  },
  {
    "id": "1MEAa_-4pyuO6LRU92jsOmwA5co3_Q_eo",
    "cor": "preto",
    "pasta": "UC03/Patologia/62 - Inflamação crônica"
  },
  {
    "id": "1DhPVv4msE01VSIFAzWiLln_IA1Z0wVae",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/65 - Reparo tecidual e cicatrização"
  },
  {
    "id": "1FUKXekSdIqwL-TPNTDA8U5WTKv4g_9s8",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/69 - Hemostasia, trombose, embolia e infarto"
  },
  {
    "id": "1E6rMLS4H9w-Qt0iNLbCC3TlpFLaayZEc",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/70 - Choque e CIVD"
  },
  {
    "id": "1Vdby-IjE0v18UpFYifcAKHqt11r-E82o",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/74 - Epidemiologia dos tumores"
  },
  {
    "id": "1iFUNDB8HfF2L45HvURxtaFZwr-CRvUT4",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/75 - Biologia e crescimento tumoral"
  },
  {
    "id": "1xNlrx9FDV98cPQm5B1L23tCBxRGFLIBA",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/76 - Oncogenes e supressores tumorais"
  },
  {
    "id": "1X_Auw84SqGfVS2QUy7l0RZCLr6NCz8tY",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/77 - Carcinógenos físicos e químicos"
  },
  {
    "id": "1JM10KPcki7A5oCkIpAo5-yv1kyvQvX41",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/78 - Carcinógenos biológicos"
  },
  {
    "id": "1BInPPD5sRETPg1rjoQL53oT4aEJ0tarJ",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/79 - Carcinogênese sequencial"
  },
  {
    "id": "1icTzvscYswenp5E3r5XfcMxUHC0Y1Try",
    "cor": "vermelho",
    "pasta": "UC03/Patologia/82 - Angiogênese e metástases"
  },
  {
    "id": "1V1eOhgusmUH8mdfLDSNjhNbFKslfEpiT",
    "cor": "preto",
    "pasta": "UC03/Radiologia/02 - Diagnóstico radiológico"
  },
  {
    "id": "1vrkI5LuDnRsbJPsZAVtEwxP66058pTKb",
    "cor": "preto",
    "pasta": "UC03/Radiologia/04 - Radiografia e ultrassom"
  },
  {
    "id": "1Adhrs4FzfvW5u-iU0BXmYvtP53Zm0cjw",
    "cor": "preto",
    "pasta": "UC03/Radiologia/05 - Tomografia computadorizada"
  },
  {
    "id": "1pfoqAALnaAxBoquB8zkGwQjhW9wUBC2H",
    "cor": "preto",
    "pasta": "UC03/Radiologia/12 - Ressonância magnética"
  },
  {
    "id": "1LR5w_w_mAP_jDYFll-9L11Dec5E0KTy6",
    "cor": "vermelho",
    "pasta": "UC03/Radiologia/56 - Contrastes radiológicos"
  },
  {
    "id": "1LQ2ThSaHcPQsVfdmAuwHUcPpYPGTndOD",
    "cor": "vermelho",
    "pasta": "UC03/Radiologia/84 - Princípios da radioterapia"
  },
  {
    "id": "1irUlpcVUfgx-v9lrwc0Oq9zAs0ztGfA7",
    "cor": "preto",
    "pasta": "UC07/01 - Construção morfofuncional do SN e sua importância no diagnóstico topográfico"
  },
  {
    "id": "1f3S9_hD8y7WRoN3ITtm-Ku0ANfXdwRW0",
    "cor": "vermelho",
    "pasta": "UC07/02 - Comunicação celular no SN — arco reflexo como modelo de rede neural"
  },
  {
    "id": "1cfYELGufga6jv-17BJspEn3zZGeiQkOQ",
    "cor": "preto",
    "pasta": "UC07/03 - Medula espinhal, plexos, nervos, tronco encefálico, nervos cranianos e cerebelo"
  },
  {
    "id": "1DZQJgqvAXfPR0L9ZLYP0BfQerYh03xwt",
    "cor": "vermelho",
    "pasta": "UC07/04 - Aula prática de neuroanatomia I"
  },
  {
    "id": "1zfdgzP4XKVTAJ_kv3p5iyVQ2NFeIJhYj",
    "cor": "preto",
    "pasta": "UC07/05 - Diencéfalo, núcleos da base, telencéfalo e irrigação do SNC"
  },
  {
    "id": "19Wp8y6sREDn3QFObH5uvX7ALNvk-a8DP",
    "cor": "preto",
    "pasta": "UC07/06 - Sistemas neurovegetativos"
  },
  {
    "id": "1yBBkG-YPeLfJmFY_HiMTVaG139vpB1Ao",
    "cor": "preto",
    "pasta": "UC07/07 - Meninges e líquor"
  },
  {
    "id": "1R1jwp0TWl8bniyWoWbeCXoWP05k8s5DG",
    "cor": "preto",
    "pasta": "UC07/08 - Cortes seriados do SNC — implicações"
  },
  {
    "id": "130Obj_BSKy0AeQdE2sdGKQLjwN9ZYTfV",
    "cor": "vermelho",
    "pasta": "UC07/09 - Aula prática de neuroanatomia II"
  },
  {
    "id": "1R8WtdqFaPIdpEVcYLL_366qaMpGDvMg7",
    "cor": "preto",
    "pasta": "UC07/10 - Sistema límbico"
  },
  {
    "id": "1wIoLAXJxciiVdMfjBOrLdCYCurDaDuma",
    "cor": "preto",
    "pasta": "UC07/11 - Organização morfofuncional do córtex cerebral"
  },
  {
    "id": "1KFEBMECwfx7QIiVxZPy86uYshax4XExJ",
    "cor": "vermelho",
    "pasta": "UC07/12 - Neuroimagem"
  },
  {
    "id": "1Jb8hr-U1gqmER9BUiySqUxwSWAlxSSvs",
    "cor": "vermelho",
    "pasta": "UC07/13 - Neuroimagem integrada à neuroanatomia e à neurofisiologia no diagnóstico de doenças do SN"
  },
  {
    "id": "1ugRRldI-zTO6mn6w537ZPpt0ICh7LxyD",
    "cor": "vermelho",
    "pasta": "UC07/14 - Discussão integrada"
  },
  {
    "id": "1sg4WMtpGzA3LhdZg9M8sXXM0MJkP0llG",
    "cor": "preto",
    "pasta": "UC08/Anatomia/01 - Esôfago, estômago e delgado"
  },
  {
    "id": "1GATNLKY4BG7oR-iCUBtWpuKXjkRA03Pi",
    "cor": "preto",
    "pasta": "UC08/Anatomia/02 - Intestino grosso e canal anal"
  },
  {
    "id": "1anr09zp44SG100cQsQ-4jMVk6b0rcM2W",
    "cor": "preto",
    "pasta": "UC08/Anatomia/07 - Vascularização das vísceras"
  },
  {
    "id": "1g2MAvaZlq8SuvTr1DPSDYtxlM5BVz2bp",
    "cor": "preto",
    "pasta": "UC08/Anatomia/11 - Fígado, pâncreas e vias biliares"
  },
  {
    "id": "1OWV6s-dry8hV4a_HoRYNyKWA0Y9eYh84",
    "cor": "vermelho",
    "pasta": "UC08/Anatomia/13 - Cavidade abdominal e peritônio"
  },
  {
    "id": "1YLZmqgZVGJmXNNe58tSt2oLSK0VJhH72",
    "cor": "vermelho",
    "pasta": "UC08/Anatomia/14 - Inervação do digestório"
  },
  {
    "id": "1TJmcKg6jftonBaEJY7cggHnlQKCYFNG-",
    "cor": "preto",
    "pasta": "UC08/Biologia Celular/10 - Fígado e pâncreas — embrio"
  },
  {
    "id": "1ujdOnueUeBz9uVGzmBRFwCLSX08a_rCG",
    "cor": "preto",
    "pasta": "UC08/Biologia Tecidual/03 - Estrutura do estômago"
  },
  {
    "id": "1GSN_lBnaYQh4d1zdMUjQfYnWeXVFs5vd",
    "cor": "preto",
    "pasta": "UC08/Biologia Tecidual/04 - Intestinos"
  },
  {
    "id": "1dLEyYNKkmu8TMsdKcYrlEboKAOu3yIxp",
    "cor": "preto",
    "pasta": "UC08/Fisiologia/05 - Esôfago e estômago — secreções"
  },
  {
    "id": "1qgRJjxVc1bWaCqw4AnsdWK83Wji-sVN_",
    "cor": "preto",
    "pasta": "UC08/Fisiologia/06 - Intestino — secreções e digestão"
  },
  {
    "id": "1sDVPs-kjaAw7VFzYHZkiLfU3Ozm_rXxb",
    "cor": "preto",
    "pasta": "UC08/Fisiologia/08 - Motilidade e absorção intestinal I"
  },
  {
    "id": "1fdb4ci7o_gRURac8DVZFEfc_9FeSKiFk",
    "cor": "preto",
    "pasta": "UC08/Fisiologia/09 - Motilidade e absorção intestinal II"
  },
  {
    "id": "1WAJMD5RO1AbxclEVOvEGHOAArZd9PkGb",
    "cor": "vermelho",
    "pasta": "UC08/Fisiologia/12 - Função hepatobiliar e metabolismo"
  },
  {
    "id": "1p-9K7nbK0eCFDDOwB4wMPUvCtm5M-kBa",
    "cor": "preto",
    "pasta": "UC19/01 - Introdução à Farmacologia e mecanismos de ação dos fármacos"
  },
  {
    "id": "1f4MAC8u3ROQ_Ceq-AqIT8PfnHt_1w3t8",
    "cor": "preto",
    "pasta": "UC19/02 - Farmacocinética I"
  },
  {
    "id": "1jvQu7fATCSkGUhnLAl6T62FJ9eqbUs0j",
    "cor": "preto",
    "pasta": "UC19/03 - Farmacocinética II"
  },
  {
    "id": "1W1hPUf4Xr_gOHxMyJ_Q6Z_mUuLrrZ1bd",
    "cor": "vermelho",
    "pasta": "UC19/04 - Farmacodinâmica — agonistas e antagonistas"
  },
  {
    "id": "1IUZinmRMfv_kjhBYjs7onM06FBoXcP2p",
    "cor": "vermelho",
    "pasta": "UC19/05 - Farmacocinética III"
  },
  {
    "id": "1ZwF6QxHO1MIRlGvdDhaawTgDIr8_ba7y",
    "cor": "vermelho",
    "pasta": "UC19/06 - Farmacocinética IV"
  }
];

function chamadaDrive(caminho, metodo, corpo) {
  const resposta = UrlFetchApp.fetch('https://www.googleapis.com/drive/v3/' + caminho, {
    method: metodo,
    headers: {Authorization: 'Bearer ' + ScriptApp.getOAuthToken()},
    contentType: 'application/json',
    payload: corpo === null ? undefined : JSON.stringify(corpo),
    muteHttpExceptions: true
  });
  if (resposta.getResponseCode() >= 300) {
    throw new Error(resposta.getResponseCode() + ' ' + resposta.getContentText());
  }
  return JSON.parse(resposta.getContentText());
}

function distancia(a, b) {
  const va = a.match(/[0-9a-f]{2}/gi).map(x => parseInt(x, 16));
  const vb = b.match(/[0-9a-f]{2}/gi).map(x => parseInt(x, 16));
  return va.reduce((s, v, i) => s + (v - vb[i]) ** 2, 0);
}

function aplicarCoresPrimeiroAno() {
  const paleta = chamadaDrive('about?fields=folderColorPalette', 'get', null).folderColorPalette;
  const maisProxima = alvo => paleta.reduce((a, b) => distancia(b, alvo) < distancia(a, alvo) ? b : a);
  const cores = {preto: maisProxima('#000000'), vermelho: maisProxima('#ff0000')};
  Logger.log('Cores usadas: ' + JSON.stringify(cores));
  const erros = [];
  for (const aula of AULAS) {
    try {
      const resposta = chamadaDrive('files/' + encodeURIComponent(aula.id) + '?fields=id,name,folderColorRgb',
                                   'patch', {folderColorRgb: cores[aula.cor]});
      if (resposta.folderColorRgb.toLowerCase() !== cores[aula.cor].toLowerCase()) {
        throw new Error('Cor devolvida: ' + resposta.folderColorRgb);
      }
    } catch (e) {
      erros.push(aula.pasta + ': ' + e.message);
    }
  }
  Logger.log('Aulas: ' + AULAS.length + '; falhas: ' + erros.length);
  if (erros.length) throw new Error(erros.join('\n'));
}
