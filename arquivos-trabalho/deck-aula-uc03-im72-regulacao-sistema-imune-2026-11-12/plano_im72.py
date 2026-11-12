"""72 Regulação do sistema imune — plano na ordem da fala (páginas da transcrição). Tipos como no plano da AN06:
sh(nid, p)  nota NEBLI viva de outra aula: associa (tags) sem mover; cards suspensos dela vêm para este deck dessuspensos (puxar_suspensos)
ak(src, p, cor, text, extra)  AnKing traduzido (inglês, como o AnKing)
au(chave, p, cor, text, extra)  autoral filho de modelo (REVISAO-AUTORAIS.md)
"""
P = []
sh = lambda nid, p: P.append(dict(t="sh", nid=nid, p=p))
ak = lambda src, p, cor, text, extra: P.append(dict(t="ak", src=src, p=p, cor=cor, text=text, extra=extra, ativo=True))
au = lambda k, p, cor, text, extra: P.append(dict(t="au", key=k, p=p, cor=cor, text=text, extra=extra, ativo=True))

# p.2–10 por que regular; regulação da inata
au("inata-tempo-org", 8, "verde",
   "<b>Innate response mediators</b> over time:<br><br>- early: prostaglandins, leukotrienes, IL-1, IL-6 and TNF<br>- days later, lipid mediators that end inflammation: {{c1::lipoxins}}<br>- days later, cytokines that switch off macrophages: {{c1::IL-10}} and TGF-β",
   "Activated macrophages switch their own output after about three days, so the same cells that start inflammation also help end it.")
sh(1791743349160, 8)   # IL-10 e TGF-β suprimem macrófagos (65)
sh(1791625435657, 8)   # IL-10 atenua a inflamação (45)
sh(1794313587889, 4)   # câmara anterior do olho, sítio imunoprivilegiado (67)

# p.12–16 IgG bloqueia B naive; anti-D
au("igg-fcgr2b", 12, "verde",
   "Once specific <b>IgG</b> exists, antigen coated by it binds both the BCR and the inhibitory {{c1::FcγRIIB}} on a naive B cell, which shuts the B cell off",
   "No new B-cell clones start while specific IgG is present.<br>This is also why maternal antibody can blunt some infant vaccines.")
ak(1516061727087, 14, "verde",
   "<b>Rh- mothers</b> are given {{c1::anti-D}} immunoglobulin (RhoGAM) to prevent formation of their own anti-D IgG",
   "Anti-D coats the fetal Rh+ red cells, so maternal naive B cells meet IgG-coated antigen and are blocked through FcγRIIB.")

# p.16–20 AICD
sh(1791625429533, 16)  # AICD por Fas/FasL (45)
sh(1792166975493, 20)  # Fas-FasL defeituoso → ALPS (51)

# p.22–24 CTLA-4 e PD-1
sh(1791625428782, 22)  # CTLA-4 receptor inibitório liga B7 (45)
au("ctla4-afinidade", 22, "verde",
   "On activated T cells, <b>CTLA-4</b> binds B7 with higher affinity than {{c1::CD28}}, turning the costimulatory signal into an inhibitory one",
   "It appears only after several rounds of activation, so it brakes clones that are already expanding.")
au("checkpoints-org", 22, "verde",
   "<b>T-cell brakes</b>:<br><br>- takes B7 away from CD28 during activation: {{c1::CTLA-4}}<br>- binds PD-L1 and slows effector activity: {{c1::PD-1}}",
   "Blocking either releases T cells, which helps against tumors but can trigger autoimmunity.")
sh(1791625428907, 22)  # ipilimumabe liga CTLA-4 (45)
ak(1582764819566, 22, "verde",
   "<b>Nivolumab</b> is an anti-checkpoint monoclonal antibody that binds to {{c1::PD-1}} on T cells",
   "Blocking PD-1 removes a brake on effector T cells, restoring their attack on tumor cells.")
ak(1582764939400, 22, "verde",
   "<b>Atezolizumab</b>, durvalumab, and avelumab are checkpoint inhibitors that bind to {{c1::PD-L1}} on tumor cells",
   "They block the ligand rather than the receptor, with the same result: PD-1 stops receiving its inhibitory signal.")
ak(1495599620681, 22, "verde",
   "<b>Tumor cells</b> upregulate {{c1::PD-L1}} to evade anti-tumor {{c2::T cells}}",
   "The tumor exploits a normal brake that limits effector T cells in healthy tissue.")
au("abatacepte", 22, "rosa",
   "The fusion protein <b>CTLA-4-Ig (abatacept)</b> occupies {{c1::B7}} on antigen-presenting cells and prevents T-cell costimulation",
   "It is the opposite of a checkpoint inhibitor: it adds a brake, which is why it treats rheumatoid arthritis.")

# p.24–47 Treg
sh(1791625435108, 24)  # Treg suprime funções efetoras (45)
sh(1791625434757, 24)  # CD25 e FOXP3 (45)
sh(1791625434632, 26)  # naturais no timo × induzidas na periferia (45)
sh(1791625423932, 29)  # AIRE (45)
sh(1791625424057, 29)  # deficiência de AIRE → APS-1 (45)
sh(1791625435783, 29)  # IPEX por FOXP3 (45)
au("treg-mecanismos-org", 37, "verde",
   "How <b>Tregs</b> suppress other T cells:<br><br>- soak up IL-2 through the high-affinity receptor chain: {{c1::CD25}}<br>- strip B7 from dendritic cells: {{c1::CTLA-4}}<br>- secrete inhibitory cytokines such as TGF-β, IL-35 and {{c1::IL-10}}",
   "CD25 and CTLA-4 deprive effector T cells of IL-2 and costimulation; the cytokines suppress them directly and by dampening dendritic cells.")
sh(1791625434983, 37)  # Treg expressa CTLA-4 e tira B7 (45)
sh(1791625435233, 39)  # Treg produz IL-10, IL-35, TGF-β (45)
sh(1791625432907, 45)  # Treg induzida por TGF-β e IL-2, inibida por IL-6 (45)
sh(1791625433083, 45)  # Treg induzida por TGF-β + ácido retinoico (67)

# p.49–59 inter-regulação Th
sh(1791625433432, 51)  # Th2 inibido por IFN-γ (45)
sh(1791625433608, 51)  # Th1 inibido por IL-4 e IL-10 (45)
ak(1473628103469, 51, "verde",
   "<b>Asthma pathogenesis</b>: Th2 cells secrete IL-{{c1::4}} and IL-{{c1::10}}, which stimulate Th2 cells and inhibit Th1 cells",
   "IL-4 and IL-10 push naive cells toward Th2 and away from Th1, so an established Th2 pattern reinforces itself, as in lifelong asthma.")
ak(1520300403523, 59, "rosa",
   "Differentiation of helper T cells to {{c2::Th17}} is inhibited by {{c1::IFN-γ}} and {{c1::IL-4}}",
   "Th1 and Th2 cytokines both keep naive cells away from the Th17 path.")
sh(1794313587358, 59)  # TGF-β sozinho → Treg; com IL-6 → Th17 (67)

# p.61–65 eixo neuroendócrino
au("cortisol-eixo", 63, "verde",
   "In the neuroendocrine loop of inflammation, IL-1 and IL-6 drive the hypothalamus (CRH) and the pituitary ({{c2::ACTH}}), and the adrenal releases {{c1::cortisol}}, which dampens the immune response",
   "The loop is self-limiting: the stronger the inflammation, the more cortisol brakes it.<br>This is why corticosteroids are strong immunosuppressants.")
