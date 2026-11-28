"""
[REQUISITO] TRANSFORMAÇÕES GEOMÉTRICAS: matrizes 4x4 de translação, rotação e escala.
A matriz final de cada objeto (matriz modelo) é montada em matriz_do_objeto e enviada
para o vertex shader pela função posicionar() em graficos/shaders/shader.py.
"""
import math
import numpy as np

ALTURA_DOS_PES = 0.45


def matriz_identidade():
    return np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ], dtype=np.float32)


def matriz_translacao(tx, ty):
    return np.array([
        [1, 0, 0, tx],
        [0, 1, 0, ty],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ], dtype=np.float32)


def matriz_rotacao(angulo):
    c = math.cos(angulo)
    s = math.sin(angulo)
    return np.array([
        [c, -s, 0, 0],
        [s, c, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ], dtype=np.float32)


def matriz_escala(sx, sy):
    """sx negativo espelha o objeto."""
    return np.array([
        [sx, 0, 0, 0],
        [0, sy, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ], dtype=np.float32)


def matriz_do_objeto(x, y, angulo, escala, espelho):
    """Matriz modelo. Aplicada no vértice nesta ordem: escala, rotação em volta dos pés, translação."""
    escalar = matriz_escala(escala * espelho, escala)
    levar_pe_para_origem = matriz_translacao(0, -ALTURA_DOS_PES)
    girar = matriz_rotacao(angulo)
    voltar_pe = matriz_translacao(0, ALTURA_DOS_PES)
    mover = matriz_translacao(x, y)

    modelo = matriz_identidade()
    modelo = np.dot(modelo, mover)
    modelo = np.dot(modelo, voltar_pe)
    modelo = np.dot(modelo, girar)
    modelo = np.dot(modelo, levar_pe_para_origem)
    modelo = np.dot(modelo, escalar)
    return modelo
