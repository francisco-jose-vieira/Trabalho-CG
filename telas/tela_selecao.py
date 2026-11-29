import arquivos
from entrada.mouse import mouse_em_cima
from graficos.shaders import shader
from graficos.desenho import desenhar_imagem
from graficos.vao_vbo.geometria import quadrado, quadrado_gigante
from graficos.vao_vbo.vao import criar_vao
from telas import medidas


class TelaSelecao:

    def __init__(self, linhas, colunas):
        centro_x = colunas / 2
        centro_y = linhas / 2

        self.vao_sombra = criar_vao(quadrado_gigante(linhas, colunas))

        painel_esquerda = centro_x - medidas.SELECAO_LARGURA / 2
        painel_topo = centro_y - medidas.SELECAO_ALTURA / 2
        self.vao_painel = criar_vao(quadrado(painel_esquerda, painel_topo,
                                             centro_x + medidas.SELECAO_LARGURA / 2,
                                             centro_y + medidas.SELECAO_ALTURA / 2))

        self.cartoes_esquerda = []
        self.cartoes_direita = []
        self.cartoes_topo = []
        self.cartoes_base = []
        self.vaos_cartoes = []
        self.vaos_personagens = []

        for k in range(len(arquivos.PERSONAGENS)):
            esquerda = painel_esquerda + medidas.CARTAO_MARGEM_ESQUERDA + k * (medidas.CARTAO_LARGURA + medidas.CARTAO_ESPACO)
            direita = esquerda + medidas.CARTAO_LARGURA
            topo = painel_topo + medidas.CARTAO_DISTANCIA_DO_TOPO
            base = topo + medidas.CARTAO_ALTURA

            self.cartoes_esquerda.append(esquerda)
            self.cartoes_direita.append(direita)
            self.cartoes_topo.append(topo)
            self.cartoes_base.append(base)
            self.vaos_cartoes.append(criar_vao(quadrado(esquerda, topo, direita, base)))

            # personagem com 2 x 2 células no meio do cartão
            meio_x = (esquerda + direita) / 2
            meio_y = (topo + base) / 2
            self.vaos_personagens.append(criar_vao(quadrado(meio_x - 1, meio_y - 1, meio_x + 1, meio_y + 1)))

    def mouse_no_cartao(self, estado, k):
        return mouse_em_cima(estado, self.cartoes_esquerda[k], self.cartoes_topo[k],
                             self.cartoes_direita[k], self.cartoes_base[k])

    def desenhar(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_sombra, texturas.sombra)
        desenhar_imagem(self.vao_painel, texturas.painel_selecao)

        for k in range(len(self.vaos_cartoes)):
            if k == estado.personagem_escolhido:
                desenhar_imagem(self.vaos_cartoes[k], texturas.cartao_selecionado)
            else:
                desenhar_imagem(self.vaos_cartoes[k], texturas.cartao)
            desenhar_imagem(self.vaos_personagens[k], texturas.personagens[k])

    def tratar_mouse(self, estado):
        for k in range(len(self.vaos_cartoes)):
            # só escolhe ao passar o mouse se ele mexeu, para não atrapalhar as setas do teclado
            if self.mouse_no_cartao(estado, k) and estado.mouse_mexeu:
                estado.personagem_escolhido = k

            if self.mouse_no_cartao(estado, k) and estado.clicou:
                estado.tela_atual = "jogo"
