"""
Cada inimigo é uma lista:
    [linha, coluna, personagem, momento do último passo, linha de onde veio, coluna de onde veio, espelho]
"""
import random

import arquivos
import config
from logica import regras


def pode_andar(matriz, linha, coluna, bombas):
    if matriz[linha][coluna] not in regras.PASSAVEL:
        return False
    for bomba in bombas:
        if bomba[0] == linha and bomba[1] == coluna:
            return False
    return True


def proximo_passo_ate(matriz, saida, destino, bombas):
    """Busca em largura: devolve a primeira célula do caminho mais curto, ou None se não houver caminho."""
    if saida[0] == destino[0] and saida[1] == destino[1]:
        return None

    fila = [[saida[0], saida[1]]]
    veio_de = {}
    veio_de[(saida[0], saida[1])] = None
    achou = False

    while len(fila) > 0:
        atual = fila.pop(0)
        if atual[0] == destino[0] and atual[1] == destino[1]:
            achou = True
            break

        for direcao in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
            i = atual[0] + direcao[0]
            j = atual[1] + direcao[1]
            if (i, j) in veio_de:
                continue
            if not pode_andar(matriz, i, j, bombas):
                continue
            veio_de[(i, j)] = (atual[0], atual[1])
            fila.append([i, j])

    if not achou:
        return None

    # volta do destino até a célula logo depois da saída
    celula = (destino[0], destino[1])
    while veio_de[celula] != (saida[0], saida[1]):
        celula = veio_de[celula]
    return [celula[0], celula[1]]


def passo_aleatorio(matriz, linha, coluna, bombas):
    opcoes = []
    for direcao in [[-1, 0], [1, 0], [0, -1], [0, 1]]:
        i = linha + direcao[0]
        j = coluna + direcao[1]
        if pode_andar(matriz, i, j, bombas):
            opcoes.append([i, j])
    if len(opcoes) == 0:
        return None
    return random.choice(opcoes)


def criar_inimigos(personagem_escolhido, linhas, colunas):
    """Os personagens não escolhidos começam nos outros cantos do mapa."""
    cantos = [[1, colunas - 2], [linhas - 2, 1], [linhas - 2, colunas - 2]]
    inimigos = []
    canto = 0
    for k in range(len(arquivos.PERSONAGENS)):
        if k == personagem_escolhido:
            continue
        if canto < len(cantos):
            linha = cantos[canto][0]
            coluna = cantos[canto][1]
            inimigos.append([linha, coluna, k, 0, linha, coluna, 1])
            canto = canto + 1
    return inimigos


def mover_inimigos(estado, agora):
    """Vão atrás do personagem; sem caminho, andam para um lado qualquer.
    Não enxergam as bombas (lista vazia), então não desviam delas.
    """
    bombas_que_o_inimigo_enxerga = []

    for inimigo in estado.inimigos:
        if agora - inimigo[3] < config.TEMPO_PASSO_INIMIGO:
            continue

        passo = proximo_passo_ate(estado.matriz, inimigo, estado.personagem, bombas_que_o_inimigo_enxerga)
        if passo is None:
            passo = passo_aleatorio(estado.matriz, inimigo[0], inimigo[1], bombas_que_o_inimigo_enxerga)

        inimigo[4] = inimigo[0]
        inimigo[5] = inimigo[1]

        if passo is not None:
            if passo[1] < inimigo[1]:
                inimigo[6] = -1
            if passo[1] > inimigo[1]:
                inimigo[6] = 1
            inimigo[0] = passo[0]
            inimigo[1] = passo[1]

        inimigo[3] = agora
