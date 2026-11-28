"""[REQUISITO] TEXTURAS: carrega todas as imagens do jogo uma vez só, no começo (usando textura.py)."""
import os

import arquivos
from graficos.texturas.textura import carregar_textura


def carregar_lista(lista_de_arquivos):
    texturas = []
    for arquivo in lista_de_arquivos:
        texturas.append(carregar_textura(arquivo))
    return texturas


class Texturas:

    def __init__(self):
        self.mapa = {}
        for valor in arquivos.IMAGENS_DO_MAPA:
            self.mapa[valor] = carregar_textura(arquivos.IMAGENS_DO_MAPA[valor])

        self.personagens = carregar_lista(arquivos.PERSONAGENS)
        self.bombas = carregar_lista(arquivos.BOMBAS)
        self.explosoes = carregar_lista(arquivos.EXPLOSOES)
        self.itens_de_bomba = carregar_lista(arquivos.ITENS_DE_BOMBA)
        self.item_velocidade = carregar_textura(arquivos.ITEM_VELOCIDADE)

        self.barra = carregar_textura(arquivos.BARRA)
        self.coracao = carregar_textura(arquivos.CORACAO)
        self.coracao_vazio = carregar_textura(arquivos.CORACAO_VAZIO)
        self.velocidade = carregar_textura(arquivos.VELOCIDADE)
        self.fase = carregar_textura(arquivos.FASE)
        self.numeros = []
        for numero in range(10):
            self.numeros.append(carregar_textura(os.path.join(arquivos.PASTA_NUMEROS, str(numero) + ".png")))

        self.sombra = carregar_textura(arquivos.SOMBRA)
        self.fundo_inicio = carregar_textura(arquivos.FUNDO_INICIO)
        self.logo = carregar_textura(arquivos.LOGO)
        self.botao_jogar = carregar_textura(arquivos.BOTAO_JOGAR)
        self.botao_jogar_em_cima = carregar_textura(arquivos.BOTAO_JOGAR_EM_CIMA)
        self.botao_como_jogar = carregar_textura(arquivos.BOTAO_COMO_JOGAR)
        self.botao_como_jogar_em_cima = carregar_textura(arquivos.BOTAO_COMO_JOGAR_EM_CIMA)
        self.painel_como_jogar = carregar_textura(arquivos.PAINEL_COMO_JOGAR)
        self.botao_voltar = carregar_textura(arquivos.BOTAO_VOLTAR)
        self.botao_voltar_em_cima = carregar_textura(arquivos.BOTAO_VOLTAR_EM_CIMA)
        self.painel_selecao = carregar_textura(arquivos.PAINEL_SELECAO)
        self.cartao = carregar_textura(arquivos.CARTAO)
        self.cartao_selecionado = carregar_textura(arquivos.CARTAO_SELECIONADO)
        self.painel_vitoria = carregar_textura(arquivos.PAINEL_VITORIA)
        self.painel_fim_de_jogo = carregar_textura(arquivos.PAINEL_FIM_DE_JOGO)
        self.botao_reiniciar = carregar_textura(arquivos.BOTAO_REINICIAR)
        self.botao_reiniciar_em_cima = carregar_textura(arquivos.BOTAO_REINICIAR_EM_CIMA)
        self.botao_inicio = carregar_textura(arquivos.BOTAO_INICIO)
        self.botao_inicio_em_cima = carregar_textura(arquivos.BOTAO_INICIO_EM_CIMA)

        self.painel_pausa = carregar_textura(arquivos.PAINEL_PAUSA)
        self.painel_configuracoes = carregar_textura(arquivos.PAINEL_CONFIGURACOES)

        # self.botoes["botao_continuar"] = (normal, em cima)
        self.botoes = {}
        for nome in arquivos.BOTOES:
            normal = carregar_textura(os.path.join(arquivos.PASTA_TELAS, nome + ".png"))
            em_cima = carregar_textura(os.path.join(arquivos.PASTA_TELAS, nome + "_em_cima.png"))
            self.botoes[nome] = (normal, em_cima)
