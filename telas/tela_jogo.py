import config
from graficos.shaders import shader
from graficos.desenho import desenhar_imagem, desenhar_quadrado_numero
from graficos.vao_vbo.geometria import quadrado, quadrado_gigante
from graficos.vao_vbo.vao import criar_vao
from graficos.animacoes import animacao
from logica.fases import portal_esta_aberto
from logica import regras


class TelaJogo:

    def __init__(self, linhas, colunas):
        self.linhas = linhas
        self.colunas = colunas

        # um quadrado por célula, todos no mesmo VAO
        vertices = []
        for i in range(linhas):
            for j in range(colunas):
                vertices = vertices + quadrado(j, i, j + 1, i + 1)
        self.vao_mapa = criar_vao(vertices)

        self.vao_fundo = criar_vao(quadrado_gigante(linhas, colunas))

        # centrados em (0, 0) para girar e escalar em volta do meio; a translação leva até a célula
        self.vao_personagem = criar_vao(quadrado(-0.5, -0.5, 0.5, 0.5))
        self.vao_bomba = criar_vao(quadrado(-0.4, -0.4, 0.4, 0.4))

    def desenhar_mapa(self, estado, texturas):
        shader.posicionar(0, 0)
        desenhar_imagem(self.vao_fundo, texturas.mapa[regras.CHAO])

        portal_aberto = portal_esta_aberto(estado)
        no_mapa = estado.tela_atual == "jogo" or estado.tela_atual == "pausa"

        numero_da_celula = 0
        for i in range(self.linhas):
            for j in range(self.colunas):
                valor = estado.matriz[i][j]

                if valor == regras.PORTAL and no_mapa and not portal_aberto:
                    shader.mudar_opacidade(config.OPACIDADE_PORTAL_FECHADO)

                desenhar_quadrado_numero(self.vao_mapa, numero_da_celula, texturas.mapa[valor])
                shader.mudar_opacidade(1)
                numero_da_celula = numero_da_celula + 1

    def desenhar_objetos(self, estado, texturas, agora):
        escolhido = estado.personagem_escolhido

        for item in estado.itens:
            shader.posicionar(item[1] + 0.5, item[0] + 0.5)
            desenhar_imagem(self.vao_bomba, texturas.itens_de_bomba[escolhido])

        for poder in estado.poderes_velocidade:
            shader.posicionar(poder[1] + 0.5, poder[0] + 0.5)
            desenhar_imagem(self.vao_bomba, texturas.item_velocidade)

        escala_do_coracao = animacao.escala_do_coracao(agora)
        for coracao in estado.coracoes_no_chao:
            shader.posicionar(coracao[1] + 0.5, coracao[0] + 0.5, escala=escala_do_coracao)
            desenhar_imagem(self.vao_bomba, texturas.coracao)

        # [REQUISITO] TRANSFORMAÇÃO DINÂMICA: escala da bomba
        for bomba in estado.bombas:
            escala = animacao.escala_da_bomba(agora - bomba[2])
            shader.posicionar(bomba[1] + 0.5, bomba[0] + 0.5, escala=escala)
            desenhar_imagem(self.vao_bomba, texturas.bombas[escolhido])

        for explosao in estado.explosoes:
            shader.mudar_opacidade(animacao.opacidade_da_explosao(agora - explosao[1]))
            for celula in explosao[0]:
                shader.posicionar(celula[1] + 0.5, celula[0] + 0.5)
                desenhar_imagem(self.vao_personagem, texturas.explosoes[escolhido])
        shader.mudar_opacidade(1)

        for inimigo in estado.inimigos:
            x, y = animacao.posicao_suave(inimigo[4], inimigo[5], inimigo[0], inimigo[1],
                                          inimigo[3], config.TEMPO_PASSO_INIMIGO, agora)
            pulo, angulo = animacao.efeito_de_caminhada(inimigo[4], inimigo[5], inimigo[0], inimigo[1],
                                                        inimigo[3], config.TEMPO_PASSO_INIMIGO, agora)
            shader.posicionar(x, y - pulo, angulo=angulo, espelho=inimigo[6])
            desenhar_imagem(self.vao_personagem, texturas.personagens[inimigo[2]])

        self.desenhar_personagem(estado, texturas, agora)

    def desenhar_personagem(self, estado, texturas, agora):
        """[REQUISITO] TRANSFORMAÇÃO DINÂMICA: translação, rotação e espelho.
        [DESAFIO ADICIONAL] depois de levar dano, o fragment shader deixa o personagem vermelho.
        """
        antes = estado.personagem_antes
        agora_em = estado.personagem
        x, y = animacao.posicao_suave(antes[0], antes[1], agora_em[0], agora_em[1],
                                      estado.hora_ultimo_passo, estado.duracao_do_passo, agora)
        pulo, angulo = animacao.efeito_de_caminhada(antes[0], antes[1], agora_em[0], agora_em[1],
                                                    estado.hora_ultimo_passo, estado.duracao_do_passo, agora)
        shader.posicionar(x, y - pulo, angulo=angulo, espelho=estado.espelho_personagem)

        shader.mudar_vermelho(animacao.forca_do_vermelho(agora, estado.invencivel_ate))
        desenhar_imagem(self.vao_personagem, texturas.personagens[estado.personagem_escolhido])
        shader.mudar_vermelho(0)
