import config
from logica import regras


class Estado:
    """Tudo que muda enquanto o jogo roda."""

    def __init__(self, matriz):
        self.matriz = matriz
        self.linhas = len(matriz)
        self.colunas = len(matriz[0])
        self.mapa_atual = 0               # 0 = fase 1

        # "inicio", "como_jogar", "configuracoes", "selecao", "jogo", "pausa", "vitoria" ou "fim_de_jogo"
        self.tela_atual = "inicio"
        self.personagem_escolhido = 0
        self.fechar_jogo = False          # botão SAIR da tela inicial

        self.tempo_pausado = 0            # soma do tempo que o jogo ficou pausado
        self.hora_da_pausa = 0

        self.personagem = list(regras.INICIO)        # [linha, coluna]
        self.personagem_antes = list(regras.INICIO)  # célula de onde saiu no último passo
        self.hora_ultimo_passo = -10
        self.duracao_do_passo = regras.TEMPO_ENTRE_PASSOS
        self.espelho_personagem = 1       # 1 = normal, -1 = virado
        self.vidas = config.VIDAS_INICIAIS
        self.invencivel_ate = 0

        self.maximo_de_bombas = config.BOMBAS_INICIAIS
        self.nivel_velocidade = config.VELOCIDADE_INICIAL

        self.bombas = []                  # [linha, coluna, momento em que foi solta]
        self.explosoes = []               # [células atingidas, momento em que explodiu]
        self.itens = []                   # [linha, coluna]
        self.poderes_velocidade = []      # [linha, coluna]
        self.portal_escondido = [0, 0]
        self.coracoes_escondidos = []
        self.coracoes_no_chao = []

        self.inimigos = []                # formato em logica/inimigos.py
        self.inimigos_criados = False
        self.hora_inicio_da_fase = -100

        self.mouse_x = 0                  # em células da grade
        self.mouse_y = 0
        self.clicou = False
        self.mouse_mexeu = False
        self.mouse_estava_apertado = False
