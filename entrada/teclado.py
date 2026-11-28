"""[REQUISITO] CONTROLE DO JOGADOR: setas/WASD andam, ESPAÇO solta bomba, ENTER/BACKSPACE navegam,
ESC pausa durante o jogo (e fecha o jogo nos menus)."""
import glfw

import arquivos
from logica.atualizar import soltar_bomba
from logica.fases import reiniciar_fase, reiniciar_jogo
from logica.pausa import continuar, pausar, tempo_de_jogo

# tecla -> (linha, coluna)
MOVIMENTOS = {
    glfw.KEY_UP: (-1, 0), glfw.KEY_W: (-1, 0),
    glfw.KEY_DOWN: (1, 0), glfw.KEY_S: (1, 0),
    glfw.KEY_LEFT: (0, -1), glfw.KEY_A: (0, -1),
    glfw.KEY_RIGHT: (0, 1), glfw.KEY_D: (0, 1),
}


def direcao_apertada(janela):
    """Lida a cada quadro, para o personagem andar enquanto a tecla estiver segurada."""
    for tecla in MOVIMENTOS:
        if glfw.get_key(janela, tecla) == glfw.PRESS:
            return MOVIMENTOS[tecla]
    return None


def configurar_teclado(janela, estado):
    quantidade_de_personagens = len(arquivos.PERSONAGENS)

    def ao_teclar(janela, tecla, scancode, acao, mods):
        apertou = acao == glfw.PRESS

        if acao == glfw.RELEASE:
            return

        if tecla == glfw.KEY_ESCAPE and apertou:
            if estado.tela_atual == "jogo":
                pausar(estado)
            elif estado.tela_atual == "pausa":
                continuar(estado)
            else:
                glfw.set_window_should_close(janela, True)
            return

        if estado.tela_atual == "pausa":
            return

        if estado.tela_atual == "inicio":
            if tecla == glfw.KEY_ENTER and apertou:
                estado.tela_atual = "selecao"
            return

        if estado.tela_atual == "como_jogar" or estado.tela_atual == "configuracoes":
            if (tecla == glfw.KEY_ENTER or tecla == glfw.KEY_BACKSPACE) and apertou:
                estado.tela_atual = "inicio"
            return

        if estado.tela_atual == "vitoria":
            if tecla == glfw.KEY_ENTER and apertou:
                estado.tela_atual = "inicio"
            return

        if estado.tela_atual == "fim_de_jogo":
            if tecla == glfw.KEY_ENTER and apertou:
                reiniciar_fase(estado)
                estado.tela_atual = "jogo"
            if tecla == glfw.KEY_BACKSPACE and apertou:
                reiniciar_jogo(estado)
                estado.tela_atual = "inicio"
            return

        if estado.tela_atual == "selecao":
            if tecla == glfw.KEY_LEFT or tecla == glfw.KEY_A:
                if estado.personagem_escolhido > 0:
                    estado.personagem_escolhido = estado.personagem_escolhido - 1
            if tecla == glfw.KEY_RIGHT or tecla == glfw.KEY_D:
                if estado.personagem_escolhido < quantidade_de_personagens - 1:
                    estado.personagem_escolhido = estado.personagem_escolhido + 1
            if tecla == glfw.KEY_ENTER and apertou:
                estado.tela_atual = "jogo"
            return

        if tecla == glfw.KEY_SPACE and apertou:
            soltar_bomba(estado, tempo_de_jogo(estado))

    glfw.set_key_callback(janela, ao_teclar)
