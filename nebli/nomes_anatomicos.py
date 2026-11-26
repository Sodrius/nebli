"""Nomes mínimos inequívocos aprovados; nunca encurtar por limite de palavras.

F-20261109-CODEX-01. O contexto anatômico continua registrado no nome completo,
na fonte e na imagem. Isto não autoriza fundir estruturas diferentes cujo nome
curto coincide (por exemplo, sulcos do bulbo e da medula).
"""
import re

# Qualificadores regionais redundantes nestes nomes de identificação.
MEDULA = {
    'funículo anterior', 'funículo lateral', 'funículo posterior',
    'fissura mediana anterior', 'sulco anterolateral', 'sulco posterolateral',
    'sulco mediano posterior', 'sulco intermédio posterior',
    'corno anterior', 'corno lateral', 'corno posterior',
    'septo mediano posterior', 'canal central',
    'núcleo marginal', 'substância gelatinosa', 'núcleo próprio',
    'núcleo intermediolateral', 'núcleos motores mediais', 'núcleos motores laterais',
}


EXATOS = {
 'Artérla dorsal da língua': 'Artéria dorsal da língua',
 'Arco tendídneo da fáscia pélvica': 'Arco tendíneo da fáscia pélvica',
 'Pleno venoso vertebral posterior externo': 'Plexo venoso vertebral posterior externo',
 'Tendáo do músculo flexor superficial dos dedos': 'Tendão do músculo flexor superficial dos dedos',
 'Ramo digital palmar comuns do nervo ulnar': 'Ramo digital palmar comum do nervo ulnar',
 'Ramos transverso da artéria circunflexa femoral lateral': 'Ramo transverso da artéria circunflexa femoral lateral',
 'Arco posterior do áxis': 'Arco vertebral do áxis',
 'Músculo constritor superior da farínge': 'Músculo constritor superior da faringe',
 'Parte tireofaríngea do músculo constritor inferior da farínge': 'Parte tireofaríngea do músculo constritor inferior da faringe',
 'Sustentáculo do tálus do osso calcâneo': 'Sustentáculo do tálus',
 'Fossa do olécrano do úmero': 'Fossa do olécrano',
 'Hâmulo pterigóideo do osso esfenoide': 'Hâmulo pterigóideo',
 'Núcleo pulposo do disco intervertebral': 'Núcleo pulposo',
 'Fase proliferativa precoce do útero': 'Fase proliferativa precoce',
 'Fase proliferativa tardia do útero': 'Fase proliferativa tardia',
}


def _completos():
    from nebli.kenhub.io_contexto import nomes_completos
    return nomes_completos()


def nome_minimo(nome):
    """Mapa fechado: qualificador necessário e nome genérico ficam para julgamento.
    F-20261125-CLAUDE-G12 (Davi 25/11: “tem que voltar … funículo anterior da medula espinal ao invés de só funículo anterior”):
    nome completo registrado em nebli/kenhub/io_contexto.json (núcleo + contexto visível) não é encurtado."""
    if re.sub(r'\s+', ' ', nome).strip().casefold() in _completos():
        return re.sub(r'\s+', ' ', nome).strip()
    if nome == 'Camada profunda da fáscia superficial de revestimento (fáscia de Camper)':
        return 'Fáscia de Camper'
    if nome == 'Camada superficial da fáscia superficial de revestimento (fáscia de Scarpa)':
        return 'Fáscia de Scarpa'
    plain = re.sub(r'\s+', ' ', nome).strip()
    plain = EXATOS.get(plain, plain)
    # Remover a categoria redundante, conservando o nome do osso discriminante.
    plain = re.sub(r' do osso (esfenoide|etmoide|temporal|occipital|frontal|palatino|zigomático|hioide)\b', r' do \1', plain)
    stem = re.sub(r' da medula espin(?:al|hal)$', '', plain, flags=re.I)
    if stem.casefold() in MEDULA:
        return stem
    if re.fullmatch(r'Lâmina (?:I|II|III|IV|V|VI|VII|VIII|IX|X)', plain):
        return plain + ' de Rexed'
    if plain == 'Núcleo espinal acessório':
        return 'Núcleo espinal do acessório'
    if plain == 'Pirâmides do bulbo raquidiano':
        return 'Pirâmides do bulbo'
    if plain == 'Sulco intermédio dorsal da medula espinal':
        return 'Sulco intermédio posterior'
    if plain == 'Nervos espinais S1-S5':
        return 'Nervos sacrais (S1–S5)'
    if plain in ('Nervos espinais L1-L4', 'Nervos espinais L1-L5'):
        return plain.replace('Nervos espinais ', 'Nervos lombares (').replace('-', '–') + ')'
    return plain


def problemas(nomes):
    """Gate duro, inclusive no vazio; não prova julgamento de nomes não mapeados."""
    nomes = list(nomes)
    if not nomes:
        return ['F-20261109-CODEX-01: nenhum nome inspecionado']
    return [f'F-20261109-CODEX-01: {key}: {name!r} → {nome_minimo(name)!r}'
            for key, name in nomes if name != nome_minimo(name)]
