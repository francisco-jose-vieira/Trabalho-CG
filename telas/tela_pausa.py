"""Tela de pausa (ESC durante o jogo): continuar, reiniciar, ligar/desligar música e sons, e sair para a tela inicial."""
from graficos.shaders import shader
from graficos.desenho import desenhar_botao, desenhar_imagem
from graficos.vao_vbo.geometria import quadrado, quadrado_gigante
from graficos.vao_vbo.vao import criar_vao
from logica.fases import reiniciar_fase, reiniciar_jogo
from logica.pausa import continuar
from som import sons
from telas.botao import Botao, botoes_de_som_lado_a_lado, imagens_do_botao_de_som
from telas import medidas


class TelaPausa:

    def __init__(self, linhas, colunas):
        centro_x = colunas / 2
        centro_y = linhas / 2

        self.vao_sombra = criar_vao(quadrado_gigante(linhas, colunas))

        painel_topo = centro_y - medidas.PAUSA_ALTURA / 2
        self.vao_painel = criar_vao(quadrado(centro_x - medidas.PAUSA_LARGURA / 2, painel_topo,
                                             centro_x + medidas.PAUSA_LARGURA / 2,
                                             centro_y + medidas.PAUSA_ALTURA / 2))

        # topo de cada uma das 4 linhas de botões
        linha = []
        for k in range(4):
            linha.append(painel_topo + medidas.PAUSA_PRIMEIRO_BOTAO + k * medidas.PAUSA_ESPACO_ENTRE_BOTOES)

        esquerda = centro_x - medidas.BOTAO_LARGURA / 2
        musica, efeitos = botoes_de_som_lado_a_lado(centro_x, linha[2])

        self.botoes = [
            Botao("continuar", esquerda, linha[0], medidas.BOTAO_LARGURA),
            Botao("reiniciar", esquerda, linha[1], medidas.BOTAO_LARGURA),
            musica,
            efeitos,
            Botao("sair", esquerda, linha[3], medidas.BOTAO_LARGURA),
        ]

    def imagem_do_botao(self, texturas, nome):
        if nome == "continuar":
            return texturas.botoes["botao_continuar"]
        if nome == "reiniciar":
            return texturas.botoes["botao_reiniciar_marrom"]
        if nome == "sair":
            return texturas.botoes["botao_sair"]
        return imagens_do_botao_de_som(texturas, nome)

    def desenhar(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_sombra, texturas.sombra)
        desenhar_imagem(self.vao_painel, texturas.painel_pausa)

        for botao in self.botoes:
            normal, em_cima = self.imagem_do_botao(texturas, botao.nome)
            desenhar_botao(botao.vao, normal, em_cima, botao.mouse_em_cima(estado))

    def tratar_mouse(self, estado):
        if not estado.clicou:
            return

        for botao in self.botoes:
            if not botao.mouse_em_cima(estado):
                continue

            if botao.nome == "continuar":
                continuar(estado)
            if botao.nome == "reiniciar":
                continuar(estado)
                reiniciar_fase(estado)
            if botao.nome == "musica":
                sons.ligar_ou_desligar_musica()
            if botao.nome == "sons":
                sons.ligar_ou_desligar_efeitos()
            if botao.nome == "sair":
                # volta para a tela inicial e o jogo recomeça do zero (fase 1)
                continuar(estado)
                reiniciar_jogo(estado)
                estado.tela_atual = "inicio"
