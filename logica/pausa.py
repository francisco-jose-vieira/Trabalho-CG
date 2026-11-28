"""
Relógio do jogo: é o tempo do glfw sem contar o tempo em que o jogo ficou pausado.
Assim, bombas, inimigos e animações congelam durante a pausa e continuam de onde pararam.
"""
import glfw


def tempo_de_jogo(estado):
    if estado.tela_atual == "pausa":
        return estado.hora_da_pausa - estado.tempo_pausado
    return glfw.get_time() - estado.tempo_pausado


def pausar(estado):
    estado.hora_da_pausa = glfw.get_time()
    estado.tela_atual = "pausa"


def continuar(estado):
    estado.tempo_pausado = estado.tempo_pausado + (glfw.get_time() - estado.hora_da_pausa)
    estado.tela_atual = "jogo"
