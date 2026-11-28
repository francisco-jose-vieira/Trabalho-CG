from OpenGL.GL import *


def desenhar_imagem(vao, textura):
    glBindVertexArray(vao)
    glBindTexture(GL_TEXTURE_2D, textura)
    glDrawArrays(GL_TRIANGLES, 0, 6)


def desenhar_quadrado_numero(vao, numero, textura):
    """Desenha um dos quadrados de um VAO com vários (o quadrado 'numero' começa no vértice numero * 6)."""
    glBindVertexArray(vao)
    glBindTexture(GL_TEXTURE_2D, textura)
    glDrawArrays(GL_TRIANGLES, numero * 6, 6)


def desenhar_botao(vao, textura_normal, textura_em_cima, mouse_em_cima):
    if mouse_em_cima:
        desenhar_imagem(vao, textura_em_cima)
    else:
        desenhar_imagem(vao, textura_normal)
