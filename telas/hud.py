"""[REQUISITO] SISTEMA DE PROGRESSO: barra do topo (vidas, fase, velocidade e bombas) e aviso "FASE X"."""
import config
from graficos.shaders import shader
from graficos.desenho import desenhar_imagem
from graficos.vao_vbo.geometria import quadrado
from graficos.vao_vbo.vao import criar_vao
from graficos.animacoes import animacao
from telas import medidas


class Hud:

    def __init__(self, linhas, colunas):
        topo_da_barra = -medidas.HUD_ALTURA
        self.vao_barra = criar_vao(quadrado(0, topo_da_barra, colunas, 0))

        self.vaos_coracoes = []
        for k in range(config.VIDAS_INICIAIS):
            esquerda = 0.3 + k * (medidas.CORACAO_TAMANHO + 0.1)
            topo = topo_da_barra + (medidas.HUD_ALTURA - medidas.CORACAO_TAMANHO) / 2
            self.vaos_coracoes.append(criar_vao(quadrado(esquerda, topo,
                                                         esquerda + medidas.CORACAO_TAMANHO,
                                                         topo + medidas.CORACAO_TAMANHO)))

        icone_topo = topo_da_barra + (medidas.HUD_ALTURA - medidas.ICONE_TAMANHO) / 2
        numero_topo = topo_da_barra + (medidas.HUD_ALTURA - medidas.NUMERO_TAMANHO) / 2

        bomba_esquerda = colunas - 2.2
        self.vao_icone_bomba = criar_vao(quadrado(bomba_esquerda, icone_topo,
                                                  bomba_esquerda + medidas.ICONE_TAMANHO,
                                                  icone_topo + medidas.ICONE_TAMANHO))
        numero_bombas_esquerda = bomba_esquerda + medidas.ICONE_TAMANHO + 0.1
        self.vao_numero_bombas = criar_vao(quadrado(numero_bombas_esquerda, numero_topo,
                                                    numero_bombas_esquerda + medidas.NUMERO_TAMANHO,
                                                    numero_topo + medidas.NUMERO_TAMANHO))

        raio_esquerda = bomba_esquerda - 2.3
        self.vao_icone_velocidade = criar_vao(quadrado(raio_esquerda, icone_topo,
                                                       raio_esquerda + medidas.ICONE_TAMANHO,
                                                       icone_topo + medidas.ICONE_TAMANHO))
        numero_velocidade_esquerda = raio_esquerda + medidas.ICONE_TAMANHO + 0.1
        self.vao_numero_velocidade = criar_vao(quadrado(numero_velocidade_esquerda, numero_topo,
                                                        numero_velocidade_esquerda + medidas.NUMERO_TAMANHO,
                                                        numero_topo + medidas.NUMERO_TAMANHO))

        largura_do_indicador = medidas.FASE_LARGURA + 0.1 + medidas.NUMERO_TAMANHO
        fase_esquerda = colunas / 2 - largura_do_indicador / 2
        fase_topo = topo_da_barra + (medidas.HUD_ALTURA - medidas.FASE_ALTURA) / 2
        self.vao_texto_fase = criar_vao(quadrado(fase_esquerda, fase_topo,
                                                 fase_esquerda + medidas.FASE_LARGURA,
                                                 fase_topo + medidas.FASE_ALTURA))
        numero_fase_esquerda = fase_esquerda + medidas.FASE_LARGURA + 0.1
        self.vao_numero_fase = criar_vao(quadrado(numero_fase_esquerda, numero_topo,
                                                  numero_fase_esquerda + medidas.NUMERO_TAMANHO,
                                                  numero_topo + medidas.NUMERO_TAMANHO))

        # a imagem "FASE" tem formato 2.5 x 1
        aviso_largura = 6.25
        aviso_altura = 2.5
        aviso_esquerda = colunas / 2 - (aviso_largura + aviso_altura) / 2
        aviso_topo = linhas / 2 - aviso_altura / 2
        self.vao_aviso_fase = criar_vao(quadrado(aviso_esquerda, aviso_topo,
                                                 aviso_esquerda + aviso_largura, aviso_topo + aviso_altura))
        self.vao_aviso_numero = criar_vao(quadrado(aviso_esquerda + aviso_largura, aviso_topo,
                                                   aviso_esquerda + aviso_largura + aviso_altura,
                                                   aviso_topo + aviso_altura))

    def desenhar(self, estado, texturas, agora):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_barra, texturas.barra)

        for k in range(config.VIDAS_INICIAIS):
            if k < estado.vidas:
                desenhar_imagem(self.vaos_coracoes[k], texturas.coracao)
            else:
                desenhar_imagem(self.vaos_coracoes[k], texturas.coracao_vazio)

        desenhar_imagem(self.vao_icone_velocidade, texturas.velocidade)
        desenhar_imagem(self.vao_numero_velocidade, texturas.numeros[estado.nivel_velocidade])

        desenhar_imagem(self.vao_icone_bomba, texturas.bombas[estado.personagem_escolhido])
        desenhar_imagem(self.vao_numero_bombas, texturas.numeros[estado.maximo_de_bombas])

        numero_da_fase = estado.mapa_atual + 1
        desenhar_imagem(self.vao_texto_fase, texturas.fase)
        desenhar_imagem(self.vao_numero_fase, texturas.numeros[numero_da_fase])

        tempo_do_aviso = agora - estado.hora_inicio_da_fase
        if tempo_do_aviso < animacao.TEMPO_AVISO_DE_FASE:
            shader.mudar_opacidade(animacao.opacidade_do_aviso_de_fase(tempo_do_aviso))
            desenhar_imagem(self.vao_aviso_fase, texturas.fase)
            desenhar_imagem(self.vao_aviso_numero, texturas.numeros[numero_da_fase])
            shader.mudar_opacidade(1)
