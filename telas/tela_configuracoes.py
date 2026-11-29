"""Tela de configurações (aberta pela tela inicial): ligar/desligar música e sons."""
from graficos.shaders import shader
from graficos.desenho import desenhar_botao, desenhar_imagem
from graficos.vao_vbo.geometria import quadrado, quadrado_gigante
from graficos.vao_vbo.vao import criar_vao
from som import sons
from telas.botao import Botao, botoes_de_som_lado_a_lado, imagens_do_botao_de_som
from telas import medidas


class TelaConfiguracoes:

    def __init__(self, linhas, colunas):
        centro_x = colunas / 2
        centro_y = linhas / 2

        self.vao_fundo = criar_vao(quadrado(0, 0, colunas, linhas))
        self.vao_sombra = criar_vao(quadrado_gigante(linhas, colunas))

        painel_topo = centro_y - medidas.CONFIGURACOES_ALTURA / 2
        self.vao_painel = criar_vao(quadrado(centro_x - medidas.CONFIGURACOES_LARGURA / 2, painel_topo,
                                             centro_x + medidas.CONFIGURACOES_LARGURA / 2,
                                             centro_y + medidas.CONFIGURACOES_ALTURA / 2))

        self.musica, self.efeitos = botoes_de_som_lado_a_lado(centro_x,
                                                              painel_topo + medidas.CONFIGURACOES_BOTOES_DE_SOM_TOPO)
        self.voltar = Botao("voltar", centro_x - medidas.BOTAO_LARGURA / 2,
                            painel_topo + medidas.CONFIGURACOES_VOLTAR_TOPO, medidas.BOTAO_LARGURA)

    def desenhar(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_fundo, texturas.fundo_inicio)
        desenhar_imagem(self.vao_sombra, texturas.sombra)
        desenhar_imagem(self.vao_painel, texturas.painel_configuracoes)

        for botao in [self.musica, self.efeitos]:
            normal, em_cima = imagens_do_botao_de_som(texturas, botao.nome)
            desenhar_botao(botao.vao, normal, em_cima, botao.mouse_em_cima(estado))

        desenhar_botao(self.voltar.vao, texturas.botao_voltar, texturas.botao_voltar_em_cima,
                       self.voltar.mouse_em_cima(estado))

    def tratar_mouse(self, estado):
        if not estado.clicou:
            return

        if self.musica.mouse_em_cima(estado):
            sons.ligar_ou_desligar_musica()

        if self.efeitos.mouse_em_cima(estado):
            sons.ligar_ou_desligar_efeitos()
            # ao ligar, toca a explosão para mostrar como é o som
            sons.tocar_explosao()

        if self.voltar.mouse_em_cima(estado):
            estado.tela_atual = "inicio"
