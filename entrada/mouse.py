"""[REQUISITO] CONTROLE DO JOGADOR (mouse nos botões e cartões)"""
import glfw


def ponto_dentro_do_retangulo(x, y, esquerda, topo, direita, base):
    if x >= esquerda and x <= direita and y >= topo and y <= base:
        return True
    return False


def mouse_em_cima(estado, esquerda, topo, direita, base):
    return ponto_dentro_do_retangulo(estado.mouse_x, estado.mouse_y, esquerda, topo, direita, base)


def atualizar_mouse(estado, janela, area):
    # pixels da janela -> células da grade
    mouse_x, mouse_y = glfw.get_cursor_pos(janela)
    janela_largura, janela_altura = glfw.get_window_size(janela)
    if janela_largura < 1 or janela_altura < 1:
        return   # janela minimizada
    grade_x = area.esquerda + mouse_x / janela_largura * area.largura
    grade_y = area.topo + mouse_y / janela_altura * area.altura

    estado.mouse_mexeu = False
    if grade_x != estado.mouse_x or grade_y != estado.mouse_y:
        estado.mouse_mexeu = True
    estado.mouse_x = grade_x
    estado.mouse_y = grade_y

    # o clique só conta no quadro em que o botão desce
    apertado = glfw.get_mouse_button(janela, glfw.MOUSE_BUTTON_LEFT) == glfw.PRESS
    estado.clicou = False
    if apertado and not estado.mouse_estava_apertado:
        estado.clicou = True
    estado.mouse_estava_apertado = apertado
