# -*- coding: utf-8 -*-
"""Cabecalho do spec.py da 55 (Pratica de micologia)."""

HEADER = '''# Especificacao — 55 Pratica de micologia (UC03 P3, Microbiologia; 53 laminas da aula introdutoria + roteiro, fotos e Micopratica).
# Pipeline v21: todo card aponta os itens da lista congelada que faz lembrar.
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 22
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = "106 secoes de recurso onde caiu o ranking AnKing da aula, lidas inteiras (busca/secoes) e decididas card a card"
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-mi55-20261130a"
SHORT = "mi55"
LESSON = "2026-uc03-microbiologia-55-pratica-de-micologia"
DECK = "NEBLI::Primeiro ano::Segundo semestre::UC03::P3::Microbiologia::55 Pratica de micologia"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v21, 30/11/2026"
MEDIA = {
 "mi55-aspergillus-colonia.png": "img/mi55-aspergillus-colonia.png",
 "mi55-aspergillus-micro.png": "img/mi55-aspergillus-micro.png",
 "mi55-candida-clamidoconidio.png": "img/mi55-candida-clamidoconidio.png",
 "mi55-candida-pseudohifa.png": "img/mi55-candida-pseudohifa.png",
 "mi55-cryptococcus-colonia.png": "img/mi55-cryptococcus-colonia.png",
 "mi55-cryptococcus-nanquim.png": "img/mi55-cryptococcus-nanquim.png",
 "mi55-cryptococcus-tecido.png": "img/mi55-cryptococcus-tecido.png",
 "mi55-dermatofito-koh.png": "img/mi55-dermatofito-koh.png",
 "mi55-ectothrix-mosaico.png": "img/mi55-ectothrix-mosaico.png",
 "mi55-endothrix.png": "img/mi55-endothrix.png",
 "mi55-histoplasma-estalagmosporo.png": "img/mi55-histoplasma-estalagmosporo.png",
 "mi55-levedura-base-larga.png": "img/mi55-levedura-base-larga.png",
 "mi55-malassezia-cacho-de-uva.png": "img/mi55-malassezia-cacho-de-uva.png",
 "mi55-microsporum-canis-colonia.png": "img/mi55-microsporum-canis-colonia.png",
 "mi55-microsporum-canis-macroconidio.png": "img/mi55-microsporum-canis-macroconidio.png",
 "mi55-microsporum-gypseum-colonia.png": "img/mi55-microsporum-gypseum-colonia.png",
 "mi55-microsporum-gypseum-macroconidio.png": "img/mi55-microsporum-gypseum-macroconidio.png",
 "mi55-paracoccidioides-roda-de-leme.png": "img/mi55-paracoccidioides-roda-de-leme.png",
 "mi55-penicillium-colonia.png": "img/mi55-penicillium-colonia.png",
 "mi55-penicillium-micro.png": "img/mi55-penicillium-micro.png",
 "mi55-rhizopus-esquema.png": "img/mi55-rhizopus-esquema.png",
 "mi55-rhizopus-micro.png": "img/mi55-rhizopus-micro.png",
 "mi55-sporothrix-dimorfismo.png": "img/mi55-sporothrix-dimorfismo.png",
 "mi55-sporothrix-margarida.png": "img/mi55-sporothrix-margarida.png",
 "mi55-trichophyton-mentagrophytes-colonia.png": "img/mi55-trichophyton-mentagrophytes-colonia.png",
 "mi55-trichophyton-mentagrophytes-espiral.png": "img/mi55-trichophyton-mentagrophytes-espiral.png",
 "mi55-trichophyton-mentagrophytes-micro.png": "img/mi55-trichophyton-mentagrophytes-micro.png",
 "mi55-trichophyton-rubrum-micro.png": "img/mi55-trichophyton-rubrum-micro.png",
 "mi55-trichophyton-rubrum-reverso.png": "img/mi55-trichophyton-rubrum-reverso.png",
 "mi55-tubo-germinativo-mev.png": "img/mi55-tubo-germinativo-mev.png",
 "mi55-tubo-germinativo-micro.png": "img/mi55-tubo-germinativo-micro.png",
 "mi55-urease-tubos.png": "img/mi55-urease-tubos.png"
}
BUSCA = ("Tres caminhos (30/11): 135 consultas por item em todos os acervos (busca/semantica.jsonl); 106 secoes de recurso do AnKing "
         "lidas inteiras (busca/secoes); 1215 decisoes card a card em busca/decisoes.json, 319 entram, 850 vao para a aula onde moram "
         "e 46 nao se relacionam ao material.")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-B1"
'''

RETIRADOS = ['ak-1789584206084', 'ak-1789584170373', 'ak-1680461059715', 'ak-1509919991343', 'ak-1789584182749', 'ak-1789584209014',  # 04/12: fora do tema, entravam só pela semelhança
             'org-alvo-antifungico', 'org-classes-antifungicos', 'org-metabolito-fungico', 'org-micose-por-tecido', 'org-sensibilidade-tecnicas', 'org-esporo-subdivisao', 'org-candida-x-cryptococcus', 'ak-1555459950781', 'ak-1509755342899', 'ak-1509752272021', 'ak-1509744794419', 'ak-1509745802661', 'ak-1402352728938', 'ak-1506204288113', 'ak-1510260795329', 'ak-1499971667817', ]            # chaves de autoral retiradas depois da revisao
RETIRADOS_ASSOCIADAS = [] # nids de associada retirados depois da revisao
RETIRADOS_MOTIVO = {'org-alvo-antifungico': 'duplicata de org-alvo-por-classe pelo teste da lacuna tapada (03/12)', 'org-classes-antifungicos': 'duplicata de org-alvo-por-classe pelo teste da lacuna tapada (03/12)', 'org-metabolito-fungico': 'duplicata de org-metabolito-antibiotico-enzima pelo teste da lacuna tapada (03/12)', 'org-micose-por-tecido': 'duplicata de org-micose-por-tecido-agentes pelo teste da lacuna tapada (03/12)', 'org-sensibilidade-tecnicas': 'duplicata de org-tecnicas-dermatofitose pelo teste da lacuna tapada (03/12)', 'org-esporo-subdivisao': 'duplicata de org-micelio-tres-tipos pelo teste da lacuna tapada (03/12)', 'org-candida-x-cryptococcus': 'duplicata de org-identificacao-leveduras pelo teste da lacuna tapada (03/12)', 'ak-1555459950781': 'repete a resposta de ak-1552904429659 (gate 9)', 'ak-1509755342899': 'repete a resposta de ak-1509743670062 (gate 9)', 'ak-1509752272021': 'repete a resposta de ak-1509743284999 (gate 9)', 'ak-1509744794419': 'repete a resposta de ak-1509743670062 (gate 9)', 'ak-1509745802661': 'repete a resposta de au-perfil-nao-albicans (gate 9)', 'ak-1402352728938': 'repete a resposta de ak-1402352742276 (gate 9)', 'ak-1506204288113': 'repete a resposta de ak-1402352742276 (gate 9)', 'ak-1510260795329': 'repete a resposta de ak-1500753112928 (gate 9)', 'ak-1499971667817': 'repete a resposta de ak-1499974137216 (gate 9)', }

# 01/12: os dois cards de meningoencefalite criptococica ficam porque a pista e outra — ak-1552904429659 parte do achado de
# laboratorio (levedura encapsulada na coloracao do liquor, que e o angulo desta pratica) e ak-1504658704338 parte do quadro
# (HIV mal controlado, cefaleia subaguda, papiledema, RM normal). Nesta aula a clinica e tema (motivo_clinica da lista), e a
# busca do item L41/L46 achou os dois com similaridade >= 0,78, o que impede manda-los para outra aula (gates_v21.SIM_PROPRIO).
DUPLICACAO = {
 'ak-1556238737112': 'outra figura e outro achado: a identificacao pelo tubo germinativo, nao pela colonia ou lamina do card irmao',
 'au-perfil-nao-albicans': 'a resposta coincide, a relacao e outra: especie nao albicans muda o farmaco, nao o tratamento da esofagite','ak-1556238858660': 'mesma resposta de ak-1789584201928 por outra via: aqui a identificacao vem da FOTO (levedura pequena dentro do macrofago), que e a leitura que esta pratica cobra; la vem do nome da doenca', 'ak-1504658704338': 'mesma resposta de ak-1552904429659 com pista diferente: aqui o quadro clinico, la o achado de laboratorio'}
