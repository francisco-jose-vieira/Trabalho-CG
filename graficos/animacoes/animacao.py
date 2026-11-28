"""[REQUISITO] ANIMAÇÃO GRÁFICA: valores que mudam com o tempo e viram transformações ou opacidade."""
import math

import config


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
    onda = math.sin(tempo_desde_que_soltou * config.PULSOS_POR_SEGUNDO * 2 * math.pi)
    return 1 + onda * config.PULSO_DA_BOMBA


def escala_do_coracao(agora):
    batida = math.sin(agora * config.BATIDAS_POR_SEGUNDO * 2 * math.pi)
    return 1 + batida * config.BATIDA_DO_CORACAO


def opacidade_da_explosao(tempo_passado):
    if tempo_passado < config.TEMPO_EXPLOSAO_FORTE:
        return 1

    tempo_sumindo = tempo_passado - config.TEMPO_EXPLOSAO_FORTE
    duracao_sumindo = config.TEMPO_DA_EXPLOSAO - config.TEMPO_EXPLOSAO_FORTE
    opacidade = 1 - tempo_sumindo / duracao_sumindo
    if opacidade < 0:
        opacidade = 0
    return opacidade


def opacidade_do_aviso_de_fase(tempo_do_aviso):
    """Inteiro na primeira metade do tempo, sumindo na segunda."""
    metade = config.TEMPO_AVISO_DE_FASE / 2
    if tempo_do_aviso <= metade:
        return 1
    return 1 - (tempo_do_aviso - metade) / metade


def personagem_aparece(agora, invencivel_ate):
    """Pisca enquanto está invencível."""
    if agora >= invencivel_ate:
        return True
    if int(agora * config.PISCADAS_POR_SEGUNDO * 2) % 2 == 1:
        return False
    return True
