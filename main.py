import glfw

import arquivos
from entrada import mouse, teclado
from graficos.janela import criar_janela, limpar_tela
from graficos.shaders import shader
from graficos.texturas.texturas_do_jogo import Texturas
from graficos.transformacoes import projecao
from logica.atualizar import atualizar_jogo
from logica.estado import Estado
from logica.fases import preparar_fase
from logica.mapa import ler_mapa
from logica.pausa import tempo_de_jogo
from som.sons import atualizar_musica, encerrar_som, iniciar_som
from telas.hud import Hud
from telas.tela_como_jogar import TelaComoJogar
from telas.tela_configuracoes import TelaConfiguracoes
from telas.tela_fim_de_jogo import TelaFimDeJogo
from telas.tela_inicio import TelaInicio
from telas.tela_jogo import TelaJogo
from telas.tela_pausa import TelaPausa
from telas.tela_selecao import TelaSelecao
from telas.tela_vitoria import TelaVitoria
from telas import medidas


def main():
    matriz = ler_mapa(arquivos.MAPAS[0])
    linhas = len(matriz)
    colunas = len(matriz[0])

    janela = criar_janela(colunas * medidas.CELULA, linhas * medidas.CELULA, medidas.TITULO_DA_JANELA)
    shader.criar_programa()
    texturas = Texturas()
    iniciar_som()

    estado = Estado(matriz)
    preparar_fase(estado, 0)

    tela_jogo = TelaJogo(linhas, colunas)
    hud = Hud(linhas, colunas)
    tela_inicio = TelaInicio(linhas, colunas)
    tela_como_jogar = TelaComoJogar(linhas, colunas)
    tela_selecao = TelaSelecao(linhas, colunas)
    tela_vitoria = TelaVitoria(linhas, colunas)
    tela_fim_de_jogo = TelaFimDeJogo(linhas, colunas)
    tela_pausa = TelaPausa(linhas, colunas)
    tela_configuracoes = TelaConfiguracoes(linhas, colunas)

    teclado.configurar_teclado(janela, estado)

    while not glfw.window_should_close(janela) and not estado.fechar_jogo:
        # o relógio do jogo não anda durante a pausa
        agora = tempo_de_jogo(estado)
        shader.mudar_tempo(agora)

        mostrar_barra = estado.tela_atual == "jogo" or estado.tela_atual == "pausa"
        area = projecao.ajustar_camera(janela, linhas, colunas, mostrar_barra)
        limpar_tela()

        mouse.atualizar_mouse(estado, janela, area)

        # o mapa fica atrás de todas as telas
        tela_jogo.desenhar_mapa(estado, texturas)

        if estado.tela_atual == "jogo":
            direcao = teclado.direcao_apertada(janela)
            atualizar_jogo(estado, direcao, agora)

        if estado.tela_atual == "jogo":
            tela_jogo.desenhar_objetos(estado, texturas, agora)
            hud.desenhar(estado, texturas, agora)

        elif estado.tela_atual == "pausa":
            # o jogo aparece congelado atrás do painel
            tela_jogo.desenhar_objetos(estado, texturas, agora)
            hud.desenhar(estado, texturas, agora)
            tela_pausa.desenhar(estado, texturas)
            tela_pausa.tratar_mouse(estado)

        elif estado.tela_atual == "inicio":
            tela_inicio.desenhar(estado, texturas)
            tela_inicio.tratar_mouse(estado)

        elif estado.tela_atual == "como_jogar":
            tela_como_jogar.desenhar(estado, texturas)
            tela_como_jogar.tratar_mouse(estado)

        elif estado.tela_atual == "configuracoes":
            tela_configuracoes.desenhar(estado, texturas)
            tela_configuracoes.tratar_mouse(estado)

        elif estado.tela_atual == "selecao":
            tela_selecao.desenhar(estado, texturas)
            tela_selecao.tratar_mouse(estado)

        elif estado.tela_atual == "vitoria":
            tela_vitoria.desenhar(estado, texturas)
            tela_vitoria.tratar_mouse(estado)

        elif estado.tela_atual == "fim_de_jogo":
            tela_fim_de_jogo.desenhar(estado, texturas)
            tela_fim_de_jogo.tratar_mouse(estado)

        atualizar_musica(estado.tela_atual)

        glfw.swap_buffers(janela)
        glfw.poll_events()

    encerrar_som()
    glfw.terminate()


if __name__ == "__main__":
    main()
