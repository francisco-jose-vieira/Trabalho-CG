"""[REQUISITO] VBO (Vertex Buffer Object): guarda os números dos vértices na memória da placa de vídeo."""
import numpy as np
from OpenGL.GL import *


def criar_vbo(vertices):
    vertices = np.array(vertices, dtype=np.float32)

    vbo = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

    return vbo
