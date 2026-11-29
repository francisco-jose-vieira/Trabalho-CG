from entrada.mouse import mouse_em_cima
from graficos.shaders import shader
from graficos.desenho import desenhar_botao, desenhar_imagem
from graficos.vao_vbo.geometria import quadrado, quadrado_gigante
from graficos.vao_vbo.vao import criar_vao
from telas import medidas


class TelaComoJogar:

    def __init__(self, linhas, colunas):
        centro_x = colunas / 2
        centro_y = linhas / 2

        self.vao_fundo = criar_vao(quadrado(0, 0, colunas, linhas))
        self.vao_sombra = criar_vao(quadrado_gigante(linhas, colunas))

        painel_topo = centro_y - medidas.COMO_JOGAR_ALTURA / 2
        self.vao_painel = criar_vao(quadrado(centro_x - medidas.COMO_JOGAR_LARGURA / 2, painel_topo,
                                             centro_x + medidas.COMO_JOGAR_LARGURA / 2,
                                             centro_y + medidas.COMO_JOGAR_ALTURA / 2))

        self.voltar_esquerda = centro_x - medidas.BOTAO_LARGURA / 2
        self.voltar_direita = centro_x + medidas.BOTAO_LARGURA / 2
        self.voltar_topo = painel_topo + medidas.VOLTAR_DISTANCIA_DO_TOPO
        self.voltar_base = self.voltar_topo + medidas.BOTAO_ALTURA
        self.vao_voltar = criar_vao(quadrado(self.voltar_esquerda, self.voltar_topo,
                                             self.voltar_direita, self.voltar_base))

    def mouse_no_voltar(self, estado):
        return mouse_em_cima(estado, self.voltar_esquerda, self.voltar_topo, self.voltar_direita, self.voltar_base)

    def desenhar(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_fundo, texturas.fundo_inicio)
        desenhar_imagem(self.vao_sombra, texturas.sombra)
        desenhar_imagem(self.vao_painel, texturas.painel_como_jogar)
        desenhar_botao(self.vao_voltar, texturas.botao_voltar, texturas.botao_voltar_em_cima,
                       self.mouse_no_voltar(estado))

    def tratar_mouse(self, estado):
        if self.mouse_no_voltar(estado) and estado.clicou:
            estado.tela_atual = "inicio"
