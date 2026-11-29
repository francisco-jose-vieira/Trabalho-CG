"""[REQUISITO] TELA INICIAL"""
from graficos.shaders import shader
from graficos.desenho import desenhar_botao, desenhar_imagem
from graficos.vao_vbo.geometria import quadrado
from graficos.vao_vbo.vao import criar_vao
from telas import medidas
from telas.botao import Botao


class TelaInicio:

    def __init__(self, linhas, colunas):
        centro_x = colunas / 2

        self.vao_fundo = criar_vao(quadrado(0, 0, colunas, linhas))

        logo_esquerda = centro_x - medidas.LOGO_LARGURA / 2
        logo_direita = centro_x + medidas.LOGO_LARGURA / 2
        self.vao_logo = criar_vao(quadrado(logo_esquerda, medidas.LOGO_TOPO,
                                           logo_direita, medidas.LOGO_TOPO + medidas.LOGO_ALTURA))

        # botões um embaixo do outro
        esquerda = centro_x - medidas.BOTAO_LARGURA / 2
        nomes = ["jogar", "como_jogar", "configuracoes", "sair"]
        self.botoes = []
        for k in range(len(nomes)):
            topo = medidas.PRIMEIRO_BOTAO_TOPO + k * medidas.ESPACO_ENTRE_BOTOES_DO_INICIO
            self.botoes.append(Botao(nomes[k], esquerda, topo, medidas.BOTAO_LARGURA))

    def imagens_do_botao(self, texturas, nome):
        if nome == "jogar":
            return texturas.botao_jogar, texturas.botao_jogar_em_cima
        if nome == "como_jogar":
            return texturas.botao_como_jogar, texturas.botao_como_jogar_em_cima
        if nome == "configuracoes":
            return texturas.botoes["botao_configuracoes"]
        return texturas.botoes["botao_sair"]

    def desenhar(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_fundo, texturas.fundo_inicio)
        desenhar_imagem(self.vao_logo, texturas.logo)

        for botao in self.botoes:
            normal, em_cima = self.imagens_do_botao(texturas, botao.nome)
            desenhar_botao(botao.vao, normal, em_cima, botao.mouse_em_cima(estado))

    def tratar_mouse(self, estado):
        if not estado.clicou:
            return

        for botao in self.botoes:
            if not botao.mouse_em_cima(estado):
                continue

            if botao.nome == "jogar":
                estado.tela_atual = "selecao"
            if botao.nome == "como_jogar":
                estado.tela_atual = "como_jogar"
            if botao.nome == "configuracoes":
                estado.tela_atual = "configuracoes"
            if botao.nome == "sair":
                estado.fechar_jogo = True
