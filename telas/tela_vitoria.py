"""[REQUISITO] CONDIÇÃO DE VITÓRIA"""
from graficos.shaders import shader
from graficos.desenho import desenhar_imagem
from graficos.vao_vbo.geometria import quadrado, quadrado_gigante
from graficos.vao_vbo.vao import criar_vao
from telas import medidas


class TelaVitoria:

    def __init__(self, linhas, colunas):
        centro_x = colunas / 2
        centro_y = linhas / 2

        self.vao_fundo = criar_vao(quadrado(0, 0, colunas, linhas))
        self.vao_sombra = criar_vao(quadrado_gigante(linhas, colunas))

        painel_topo = centro_y - medidas.VITORIA_ALTURA / 2
        self.vao_painel = criar_vao(quadrado(centro_x - medidas.VITORIA_LARGURA / 2, painel_topo,
                                             centro_x + medidas.VITORIA_LARGURA / 2,
                                             centro_y + medidas.VITORIA_ALTURA / 2))

        self.vao_personagem = criar_vao(quadrado(centro_x - 1.25, painel_topo + 1.6,
                                                 centro_x + 1.25, painel_topo + 4.1))

    def desenhar(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_fundo, texturas.fundo_inicio)
        desenhar_imagem(self.vao_sombra, texturas.sombra)
        desenhar_imagem(self.vao_painel, texturas.painel_vitoria)
        desenhar_imagem(self.vao_personagem, texturas.personagens[estado.personagem_escolhido])

    def tratar_mouse(self, estado):
        if estado.clicou:
            estado.tela_atual = "inicio"
