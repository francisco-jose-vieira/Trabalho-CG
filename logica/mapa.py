import json
import random

import config


def ler_mapa(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)["matriz"]


def calcular_explosao(matriz, linha, coluna, alcance):
    """Explosão em cruz. Arbustos viram chão; muros param a explosão naquela célula.
    Devolve as células atingidas e os arbustos destruídos.
    """
    linhas = len(matriz)
    colunas = len(matriz[0])

    celulas = [[linha, coluna]]
    arbustos_destruidos = []

    direcoes = [[-1, 0], [1, 0], [0, -1], [0, 1]]
    for direcao in direcoes:
        for passo in range(1, alcance + 1):
            i = linha + direcao[0] * passo
            j = coluna + direcao[1] * passo

            if i < 0 or i >= linhas or j < 0 or j >= colunas:
                break

            if matriz[i][j] == config.MURO:
                continue

            celulas.append([i, j])

            if matriz[i][j] == config.ARBUSTO:
                matriz[i][j] = config.CHAO
                arbustos_destruidos.append([i, j])

    return celulas, arbustos_destruidos


def longe_do_inicio(linha, coluna):
    distancia = abs(linha - config.INICIO[0]) + abs(coluna - config.INICIO[1])
    if distancia > 3:
        return True
    return False


def sortear_arbustos(matriz, quantidade):
    """Arbustos diferentes para esconder o portal e os corações."""
    arbustos = []
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if matriz[i][j] == config.ARBUSTO and longe_do_inicio(i, j):
                arbustos.append([i, j])

    escolhidos = []
    while len(escolhidos) < quantidade and len(arbustos) > 0:
        arbusto = random.choice(arbustos)
        arbustos.remove(arbusto)
        escolhidos.append(arbusto)
    return escolhidos


def sortear_poderes_de_velocidade(matriz, quantidade):
    lugares_livres = []
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if matriz[i][j] == config.CHAO and longe_do_inicio(i, j):
                lugares_livres.append([i, j])

    poderes = []
    while len(poderes) < quantidade and len(lugares_livres) > 0:
        lugar = random.choice(lugares_livres)
        lugares_livres.remove(lugar)
        poderes.append(lugar)
    return poderes
