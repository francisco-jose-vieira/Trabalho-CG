import glfw
from OpenGL.GL import *


def criar_janela(largura, altura, titulo):
    glfw.init()
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
    janela = glfw.create_window(largura, altura, titulo, None, None)
    glfw.make_context_current(janela)

    # transparência das imagens
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    return janela


def limpar_tela():
    glClear(GL_COLOR_BUFFER_BIT)
