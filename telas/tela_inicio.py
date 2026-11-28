"""[REQUISITO] TELA INICIAL"""
import config
from entrada.mouse import mouse_em_cima
from graficos.shaders import shader
from graficos.desenho import desenhar_botao, desenhar_imagem
from graficos.vao_vbo.geometria import quadrado
from graficos.vao_vbo.vao import criar_vao


class TelaInicio:

    def __init__(self, linhas, colunas):
        centro_x = colunas / 2

        self.vao_fundo = criar_vao(quadrado(0, 0, colunas, linhas))

        logo_esquerda = centro_x - config.LOGO_LARGURA / 2
        logo_direita = centro_x + config.LOGO_LARGURA / 2
        self.vao_logo = criar_vao(quadrado(logo_esquerda, config.LOGO_TOPO,
                                           logo_direita, config.LOGO_TOPO + config.LOGO_ALTURA))

        self.botao_esquerda = centro_x - config.BOTAO_LARGURA / 2
        self.botao_direita = centro_x + config.BOTAO_LARGURA / 2

        self.jogar_topo = config.BOTAO_JOGAR_TOPO
        self.jogar_base = self.jogar_topo + config.BOTAO_ALTURA
        self.vao_jogar = criar_vao(quadrado(self.botao_esquerda, self.jogar_topo,
                                            self.botao_direita, self.jogar_base))

        self.como_jogar_topo = config.BOTAO_COMO_JOGAR_TOPO
        self.como_jogar_base = self.como_jogar_topo + config.BOTAO_ALTURA
        self.vao_como_jogar = criar_vao(quadrado(self.botao_esquerda, self.como_jogar_topo,
                                                 self.botao_direita, self.como_jogar_base))

        self.configuracoes_topo = config.BOTAO_CONFIGURACOES_TOPO
        self.configuracoes_base = self.configuracoes_topo + config.BOTAO_ALTURA
        self.vao_configuracoes = criar_vao(quadrado(self.botao_esquerda, self.configuracoes_topo,
                                                    self.botao_direita, self.configuracoes_base))

    def mouse_no_jogar(self, estado):
        return mouse_em_cima(estado, self.botao_esquerda, self.jogar_topo, self.botao_direita, self.jogar_base)

    def mouse_no_como_jogar(self, estado):
        return mouse_em_cima(estado, self.botao_esquerda, self.como_jogar_topo,
                             self.botao_direita, self.como_jogar_base)

    def mouse_no_configuracoes(self, estado):
        return mouse_em_cima(estado, self.botao_esquerda, self.configuracoes_topo,
                             self.botao_direita, self.configuracoes_base)

    def desenhar(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_fundo, texturas.fundo_inicio)
        desenhar_imagem(self.vao_logo, texturas.logo)
        desenhar_botao(self.vao_jogar, texturas.botao_jogar, texturas.botao_jogar_em_cima,
                       self.mouse_no_jogar(estado))
        desenhar_botao(self.vao_como_jogar, texturas.botao_como_jogar, texturas.botao_como_jogar_em_cima,
                       self.mouse_no_como_jogar(estado))
        normal, em_cima = texturas.botoes["botao_configuracoes"]
        desenhar_botao(self.vao_configuracoes, normal, em_cima, self.mouse_no_configuracoes(estado))

    def tratar_mouse(self, estado):
        if self.mouse_no_jogar(estado) and estado.clicou:
            estado.tela_atual = "selecao"

        if self.mouse_no_como_jogar(estado) and estado.clicou:
            estado.tela_atual = "como_jogar"

        if self.mouse_no_configuracoes(estado) and estado.clicou:
            estado.tela_atual = "configuracoes"
