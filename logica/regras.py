"""Valores internos das regras do jogo (os mais importantes ficam no config.py)."""

INICIO = (1, 1)             # (linha, coluna) onde o personagem começa

TEMPO_ENTRE_PASSOS = 0.22   # segundos entre passos do personagem no nível de velocidade 1
REDUCAO_POR_PODER = 0.03    # segundos a menos entre passos a cada nível de velocidade

TEMPO_INVENCIVEL = 1.5      # segundos sem levar dano depois de perder uma vida
CHANCE_DE_ITEM = 0.35       # chance (0 a 1) de um arbusto destruído deixar item de bomba

# valores da matriz do mapa
CHAO = 0
MURO = 1
ARBUSTO = 2
PORTAL = 3
PASSAVEL = (CHAO, PORTAL)
