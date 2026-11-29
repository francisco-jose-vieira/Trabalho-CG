"""[REQUISITO] ANIMAÇÃO GRÁFICA: valores que mudam com o tempo e viram transformações ou opacidade."""
import math

import config
from logica import regras

# detalhes das animações (o tamanho do pulinho, da inclinação e do pulso fica no config.py)
PULSOS_POR_SEGUNDO = 2      # bomba aumentando e diminuindo
BATIDA_DO_CORACAO = 0.08    # escala do coração no chão
BATIDAS_POR_SEGUNDO = 1.5
TEMPO_DA_EXPLOSAO = 1.0     # segundos até a explosão sumir
TEMPO_EXPLOSAO_FORTE = 0.3  # segundos em que a explosão fica inteira antes de começar a sumir
TEMPO_AVISO_DE_FASE = 2.0   # segundos do aviso "FASE X"


def progresso_do_passo(hora_do_passo, duracao, agora):
    """0 = acabou de sair da célula, 1 = chegou na nova."""
    progresso = (agora - hora_do_passo) / duracao
    if progresso > 1:
        progresso = 1
    if progresso < 0:
        progresso = 0
    return progresso


def posicao_suave(linha_antes, coluna_antes, linha_agora, coluna_agora, hora_do_passo, duracao, agora):
    """TRANSLAÇÃO: interpolação linear entre a célula de antes e a nova. Devolve o centro (x, y)."""
    progresso = progresso_do_passo(hora_do_passo, duracao, agora)
    linha = linha_antes + (linha_agora - linha_antes) * progresso
    coluna = coluna_antes + (coluna_agora - coluna_antes) * progresso
    return coluna + 0.5, linha + 0.5


def efeito_de_caminhada(linha_antes, coluna_antes, linha_agora, coluna_agora, hora_do_passo, duracao, agora):
    """Devolve (pulo, ângulo): TRANSLAÇÃO para cima e ROTAÇÃO para um lado a cada passo."""
    if linha_antes == linha_agora and coluna_antes == coluna_agora:
        return 0, 0

    progresso = progresso_do_passo(hora_do_passo, duracao, agora)

    # sin de 0 a pi: 0 no começo, máximo no meio do passo, 0 no fim
    altura = math.sin(progresso * math.pi)
    pulo = altura * config.ALTURA_DO_PULINHO

    # o lado troca a cada célula (linha + coluna alterna entre par e ímpar)
    if (linha_agora + coluna_agora) % 2 == 0:
        lado = 1
    else:
        lado = -1
    angulo = altura * config.INCLINACAO_DO_PASSO * lado

    return pulo, angulo


def escala_da_bomba(tempo_desde_que_soltou):
    onda = math.sin(tempo_desde_que_soltou * PULSOS_POR_SEGUNDO * 2 * math.pi)
    return 1 + onda * config.PULSO_DA_BOMBA


def escala_do_coracao(agora):
    batida = math.sin(agora * BATIDAS_POR_SEGUNDO * 2 * math.pi)
    return 1 + batida * BATIDA_DO_CORACAO


def opacidade_da_explosao(tempo_passado):
    if tempo_passado < TEMPO_EXPLOSAO_FORTE:
        return 1

    tempo_sumindo = tempo_passado - TEMPO_EXPLOSAO_FORTE
    duracao_sumindo = TEMPO_DA_EXPLOSAO - TEMPO_EXPLOSAO_FORTE
    opacidade = 1 - tempo_sumindo / duracao_sumindo
    if opacidade < 0:
        opacidade = 0
    return opacidade


def opacidade_do_aviso_de_fase(tempo_do_aviso):
    """Inteiro na primeira metade do tempo, sumindo na segunda."""
    metade = TEMPO_AVISO_DE_FASE / 2
    if tempo_do_aviso <= metade:
        return 1
    return 1 - (tempo_do_aviso - metade) / metade


def forca_do_vermelho(agora, invencivel_ate):
    """Força do efeito de dano (vai para o fragment shader): forte logo depois do dano
    e diminuindo até 0 no fim do tempo invencível.
    """
    tempo_que_falta = invencivel_ate - agora
    if tempo_que_falta <= 0:
        return 0
    parte_que_falta = tempo_que_falta / regras.TEMPO_INVENCIVEL
    if parte_que_falta > 1:
        parte_que_falta = 1
    return parte_que_falta * config.INTENSIDADE_DO_VERMELHO
