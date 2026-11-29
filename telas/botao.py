"""Botão com posição e VAO próprios, e as imagens dos botões de música e sons (usados na pausa e nas configurações)."""
from entrada.mouse import mouse_em_cima
from graficos.vao_vbo.geometria import quadrado
from graficos.vao_vbo.vao import criar_vao
from som import sons
from telas import medidas


class Botao:

    def __init__(self, nome, esquerda, topo, largura):
        self.nome = nome
        self.esquerda = esquerda
        self.topo = topo
        self.direita = esquerda + largura
        self.base = topo + medidas.BOTAO_ALTURA
        self.vao = criar_vao(quadrado(self.esquerda, self.topo, self.direita, self.base))

    def mouse_em_cima(self, estado):
        return mouse_em_cima(estado, self.esquerda, self.topo, self.direita, self.base)


def botoes_de_som_lado_a_lado(centro_x, topo):
    """Cria os botões de música (esquerda) e sons (direita), centralizados em centro_x."""
    metade_do_espaco = medidas.ESPACO_ENTRE_BOTOES_PEQUENOS / 2
    musica = Botao("musica", centro_x - metade_do_espaco - medidas.BOTAO_PEQUENO_LARGURA, topo,
                   medidas.BOTAO_PEQUENO_LARGURA)
    efeitos = Botao("sons", centro_x + metade_do_espaco, topo, medidas.BOTAO_PEQUENO_LARGURA)
    return musica, efeitos


def imagens_do_botao_de_som(texturas, nome):
    """Verde quando ligado, cinza quando desligado."""
    if nome == "musica":
        if sons.musica_ligada:
            return texturas.botoes["botao_musica_ligada"]
        return texturas.botoes["botao_musica_desligada"]
    if sons.efeitos_ligados:
        return texturas.botoes["botao_sons_ligados"]
    return texturas.botoes["botao_sons_desligados"]
