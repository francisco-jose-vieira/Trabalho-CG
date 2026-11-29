"""
[REQUISITO] COORDENADAS E PROJEÇÃO ORTOGRÁFICA
Sistema de coordenadas: 1 unidade = 1 célula. x cresce para a direita e y para baixo.
A célula (linha i, coluna j) vai de (j, i) até (j + 1, i + 1). A barra do topo fica em y de -1 a 0.
"""
import glfw
import numpy as np
from OpenGL.GL import *

from graficos.shaders import shader
from telas import medidas


class AreaVisivel:

    def __init__(self, esquerda, topo, largura, altura):
        self.esquerda = esquerda
        self.topo = topo
        self.largura = largura
        self.altura = altura


def matriz_ortografica(esquerda, direita, base, topo):
    """Leva o retângulo do mundo para a tela (-1 a 1). Como o y cresce para baixo, topo < base."""
    perto = -1
    longe = 1
    return np.array([
        [2 / (direita - esquerda), 0, 0, -(direita + esquerda) / (direita - esquerda)],
        [0, 2 / (topo - base), 0, -(topo + base) / (topo - base)],
        [0, 0, -2 / (longe - perto), -(longe + perto) / (longe - perto)],
        [0, 0, 0, 1],
    ], dtype=np.float32)


def ajustar_camera(janela, linhas, colunas, mostrar_barra_do_topo):
    """Calcula qual pedaço do mundo aparece na janela (mantendo as células quadradas)
    e manda a projeção ortográfica para o shader. Roda a cada quadro.
    """
    largura_em_pixels, altura_em_pixels = glfw.get_framebuffer_size(janela)

    # janela minimizada tem tamanho 0; usa 1 para não dividir por zero
    if largura_em_pixels < 1:
        largura_em_pixels = 1
    if altura_em_pixels < 1:
        altura_em_pixels = 1

    glViewport(0, 0, largura_em_pixels, altura_em_pixels)

    if mostrar_barra_do_topo:
        topo_do_mundo = -medidas.HUD_ALTURA
    else:
        topo_do_mundo = 0
    altura_do_mundo = linhas - topo_do_mundo

    pixels_por_celula = min(largura_em_pixels / colunas, altura_em_pixels / altura_do_mundo)

    celulas_na_largura = largura_em_pixels / pixels_por_celula
    celulas_na_altura = altura_em_pixels / pixels_por_celula
    esquerda = (colunas - celulas_na_largura) / 2
    topo = topo_do_mundo + (altura_do_mundo - celulas_na_altura) / 2
    direita = esquerda + celulas_na_largura
    base = topo + celulas_na_altura

    projecao = matriz_ortografica(esquerda, direita, base, topo)
    shader.usar_projecao(projecao)

    return AreaVisivel(esquerda, topo, celulas_na_largura, celulas_na_altura)
