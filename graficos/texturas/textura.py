"""[REQUISITO] APLICAÇÃO DE TEXTURAS"""
from OpenGL.GL import *
from PIL import Image


def carregar_textura(arquivo):
    imagem = Image.open(arquivo).convert("RGBA")

    textura = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, textura)
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, imagem.width, imagem.height, 0,
                 GL_RGBA, GL_UNSIGNED_BYTE, imagem.tobytes())

    # mipmap: as imagens são reduzidas na tela sem ficar serrilhadas
    glGenerateMipmap(GL_TEXTURE_2D)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)

    return textura
