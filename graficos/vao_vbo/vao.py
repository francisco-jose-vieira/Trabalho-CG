"""[REQUISITO] VAO (Vertex Array Object): guarda como ler o VBO (onde fica a posição e onde fica o uv)."""
import ctypes
from OpenGL.GL import *

from graficos.vao_vbo.vbo import criar_vbo


def criar_vao(vertices):
    vao = glGenVertexArrays(1)
    glBindVertexArray(vao)

    # o VBO criado com o VAO ligado fica guardado nesse VAO
    criar_vbo(vertices)

    # 4 floats de 4 bytes por vértice
    tamanho_do_vertice = 16

    # atributo 0 = posição (x, y)
    glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, tamanho_do_vertice, ctypes.c_void_p(0))
    glEnableVertexAttribArray(0)

    # atributo 1 = textura (u, v), começa no byte 8
    glVertexAttribPointer(1, 2, GL_FLOAT, GL_FALSE, tamanho_do_vertice, ctypes.c_void_p(8))
    glEnableVertexAttribArray(1)

    return vao
