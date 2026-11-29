"""[REQUISITO] CONDIÇÃO DE DERROTA e [REQUISITO] REINÍCIO DO JOGO"""
from entrada.mouse import mouse_em_cima
from graficos.shaders import shader
from graficos.desenho import desenhar_botao, desenhar_imagem
from graficos.vao_vbo.geometria import quadrado, quadrado_gigante
from graficos.vao_vbo.vao import criar_vao
from logica.fases import reiniciar_fase, reiniciar_jogo
from telas import medidas


class TelaFimDeJogo:

    def __init__(self, linhas, colunas):
        centro_x = colunas / 2
        centro_y = linhas / 2

        self.vao_sombra = criar_vao(quadrado_gigante(linhas, colunas))

        painel_topo = centro_y - medidas.FIM_DE_JOGO_ALTURA / 2
        self.vao_painel = criar_vao(quadrado(centro_x - medidas.FIM_DE_JOGO_LARGURA / 2, painel_topo,
                                             centro_x + medidas.FIM_DE_JOGO_LARGURA / 2,
                                             centro_y + medidas.FIM_DE_JOGO_ALTURA / 2))

        self.botoes_topo = painel_topo + medidas.BOTOES_FIM_DISTANCIA_DO_TOPO
        self.botoes_base = self.botoes_topo + medidas.BOTAO_ALTURA

        self.reiniciar_esquerda = centro_x - 0.3 - medidas.BOTAO_LARGURA
        self.reiniciar_direita = centro_x - 0.3
        self.vao_reiniciar = criar_vao(quadrado(self.reiniciar_esquerda, self.botoes_topo,
                                                self.reiniciar_direita, self.botoes_base))

        self.inicio_esquerda = centro_x + 0.3
        self.inicio_direita = centro_x + 0.3 + medidas.BOTAO_LARGURA
        self.vao_inicio = criar_vao(quadrado(self.inicio_esquerda, self.botoes_topo,
                                             self.inicio_direita, self.botoes_base))

    def mouse_no_reiniciar(self, estado):
        return mouse_em_cima(estado, self.reiniciar_esquerda, self.botoes_topo,
                             self.reiniciar_direita, self.botoes_base)

    def mouse_no_inicio(self, estado):
        return mouse_em_cima(estado, self.inicio_esquerda, self.botoes_topo,
                             self.inicio_direita, self.botoes_base)

    def desenhar(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_sombra, texturas.sombra)
        desenhar_imagem(self.vao_painel, texturas.painel_fim_de_jogo)
        desenhar_botao(self.vao_reiniciar, texturas.botao_reiniciar, texturas.botao_reiniciar_em_cima,
                       self.mouse_no_reiniciar(estado))
        desenhar_botao(self.vao_inicio, texturas.botao_inicio, texturas.botao_inicio_em_cima,
                       self.mouse_no_inicio(estado))

    def tratar_mouse(self, estado):
        # REINICIAR: mesma fase de novo; INÍCIO: volta ao menu e recomeça da fase 1
        if self.mouse_no_reiniciar(estado) and estado.clicou:
            reiniciar_fase(estado)
            estado.tela_atual = "jogo"

        if self.mouse_no_inicio(estado) and estado.clicou:
            reiniciar_jogo(estado)
            estado.tela_atual = "inicio"
