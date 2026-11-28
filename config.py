"""Configurações do jogo: mude os valores aqui e rode o jogo de novo."""

# ---------------- JANELA
TITULO_DA_JANELA = "Aventuras na Floresta"
CELULA = 64                 # pixels por célula quando a janela abre

# ---------------- SOM
VOLUME_DA_MUSICA = 0.5      # de 0.0 (sem música) até 1.0 (volume máximo)
VOLUME_DOS_EFEITOS = 0.35   # som da explosão, de 0.0 até 1.0

# ---------------- PERSONAGEM E VELOCIDADE
INICIO = (1, 1)             # (linha, coluna) onde o personagem começa
TEMPO_ENTRE_PASSOS = 0.22   # segundos entre passos (menor = mais rápido)
VELOCIDADE_INICIAL = 1
VELOCIDADE_MAXIMA = 5
REDUCAO_POR_PODER = 0.03    # segundos tirados do TEMPO_ENTRE_PASSOS por nível de velocidade
QUANTIDADE_PODERES_VELOCIDADE = 4

# ---------------- VIDAS
VIDAS_INICIAIS = 3          # também é o máximo de corações
CORACOES_POR_MAPA = 1       # escondidos embaixo de arbustos
TEMPO_INVENCIVEL = 1.5      # segundos sem levar dano depois de perder uma vida

# ---------------- BOMBAS
BOMBAS_INICIAIS = 1         # bombas ao mesmo tempo no começo de cada fase
BOMBAS_MAXIMO = 5
TEMPO_PARA_EXPLODIR = 2.0   # segundos
ALCANCE_EXPLOSAO = 1        # células para cada lado
CHANCE_DE_ITEM = 0.35       # chance (0 a 1) de um arbusto deixar item de bomba

# ---------------- INIMIGOS
TEMPO_PASSO_INIMIGO = 0.5   # segundos entre passos (menor = mais rápido)

# ---------------- ANIMAÇÕES
ALTURA_DO_PULINHO = 0.12    # translação, em células
INCLINACAO_DO_PASSO = 0.18  # rotação, em radianos
PULSO_DA_BOMBA = 0.1        # escala (0.1 = 10%)
PULSOS_POR_SEGUNDO = 2
BATIDA_DO_CORACAO = 0.08    # escala
BATIDAS_POR_SEGUNDO = 1.5
PISCADAS_POR_SEGUNDO = 5

# ---------------- TRANSPARÊNCIAS
TEMPO_DA_EXPLOSAO = 1.0     # segundos até a explosão sumir
TEMPO_EXPLOSAO_FORTE = 0.3  # segundos em que a explosão fica inteira antes de começar a sumir
OPACIDADE_PORTAL_FECHADO = 0.55
TEMPO_AVISO_DE_FASE = 2.0   # segundos

# ---------------- VALORES DA MATRIZ DO MAPA
CHAO = 0
MURO = 1
ARBUSTO = 2
PORTAL = 3
PASSAVEL = (CHAO, PORTAL)

# ---------------- BARRA DO TOPO (em células)
HUD_ALTURA = 1
CORACAO_TAMANHO = 0.8
ICONE_TAMANHO = 0.8
NUMERO_TAMANHO = 0.8
FASE_LARGURA = 2.0
FASE_ALTURA = 0.8

# ---------------- POSIÇÕES DAS TELAS (em células)
LOGO_LARGURA = 12
LOGO_ALTURA = 4.2
LOGO_TOPO = 1.6
BOTAO_LARGURA = 4
BOTAO_ALTURA = 1
BOTAO_JOGAR_TOPO = 7.15
BOTAO_COMO_JOGAR_TOPO = 8.35
BOTAO_CONFIGURACOES_TOPO = 9.55

CONFIGURACOES_LARGURA = 7
CONFIGURACOES_ALTURA = 5.6
CONFIGURACOES_BOTOES_DE_SOM_TOPO = 2.3   # células abaixo do topo do painel
CONFIGURACOES_VOLTAR_TOPO = 3.9

COMO_JOGAR_LARGURA = 14
COMO_JOGAR_ALTURA = 9
VOLTAR_DISTANCIA_DO_TOPO = 7.6

SELECAO_LARGURA = 16
SELECAO_ALTURA = 8
CARTAO_LARGURA = 3
CARTAO_ALTURA = 4.25
CARTAO_ESPACO = 0.6
CARTAO_MARGEM_ESQUERDA = 1.1
CARTAO_DISTANCIA_DO_TOPO = 1.5

VITORIA_LARGURA = 12
VITORIA_ALTURA = 7

PAUSA_LARGURA = 7
PAUSA_ALTURA = 8.1
PAUSA_PRIMEIRO_BOTAO = 2.0          # células entre o topo do painel e o primeiro botão
PAUSA_ESPACO_ENTRE_BOTOES = 1.3     # distância do topo de uma linha de botões até o topo da próxima
BOTAO_PEQUENO_LARGURA = 2.7         # botões de música e sons, lado a lado
ESPACO_ENTRE_BOTOES_PEQUENOS = 0.3

FIM_DE_JOGO_LARGURA = 12
FIM_DE_JOGO_ALTURA = 7
BOTOES_FIM_DISTANCIA_DO_TOPO = 5.05
