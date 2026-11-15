# -*- coding: utf-8 -*-
"""Teste 4: separação limpa. Metade dos cards (por nid) alimenta os exemplos da rubrica; a outra metade é o teste.
Nenhum card do teste aparece na rubrica."""
import json, re, random, sys, html, hashlib
from pathlib import Path
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15'); sys.path.insert(0,str(B)); sys.path.insert(0,'/Users/davisousa/NEBLI')
from classificar import carregar, classificar, ELOGIO
from montar_teste3 import GATILHO, sa  # noqa (reexecuta o teste3; inofensivo)
