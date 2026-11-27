"""Identificação situada: o contexto fica visível; só o termo discriminante é resposta.
Exemplar literal de Davi: gânglio inferior do nervo {{c1::glossofaríngeo}}.
Não generalizar para todo nome: ramos do mesmo nervo cobram o ramo, não repetem o nervo.
"""
import re

def contexto(nome):
    if nome == 'Núcleo espinal do acessório':return 'Núcleo espinal do nervo …','Acessório (XI)'
    ganglio=re.fullmatch(r'(Gânglio (?:inferior|superior)) do nervo (glossofaríngeo|vago)',nome)
    if ganglio:return ganglio[1]+' do nervo …',ganglio[2].capitalize()
    nucleo=re.fullmatch(r'(Núcleo (?:espinal|motor|mesencefálico|principal)) do nervo (trigêmeo|facial)',nome)
    if nucleo:return nucleo[1]+' do nervo …',nucleo[2].capitalize()
    branch=re.fullmatch(r'(Ramo|Ramos) (.+) do nervo (vago|facial|glossofaríngeo|oculomotor|mandibular|maxilar|oftálmico)',nome)
    if branch and len(branch[2].split())<=3:return branch[1]+' do '+branch[3]+' …',branch[2].capitalize()
    return '',nome
