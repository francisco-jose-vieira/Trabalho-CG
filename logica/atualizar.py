import random

import config
from logica.fases import verificar_portal
from logica.inimigos import criar_inimigos, mover_inimigos
from logica.mapa import calcular_explosao
from som.sons import tocar_explosao
from graficos.animacoes import animacao
from logica import regras


def atualizar_jogo(estado, direcao, agora):
    """Roda uma vez por quadro durante o jogo. 'direcao' é a seta apertada (ou None)."""
    mover_personagem(estado, direcao, agora)
    pegar_coracao(estado)

    if not estado.inimigos_criados:
        estado.inimigos = criar_inimigos(estado.personagem_escolhido, estado.linhas, estado.colunas)
        estado.inimigos_criados = True
        estado.hora_inicio_da_fase = agora

    mover_inimigos(estado, agora)
    verificar_contato_com_inimigos(estado, agora)
    explodir_bombas(estado, agora)
    apagar_explosoes_antigas(estado, agora)

    if estado.vidas <= 0:
        estado.tela_atual = "fim_de_jogo"
        return

    verificar_portal(estado)


def perder_vida(estado, agora):
    if agora >= estado.invencivel_ate:
        estado.vidas = estado.vidas - 1
        estado.invencivel_ate = agora + regras.TEMPO_INVENCIVEL


def mover_personagem(estado, direcao, agora):
    """Anda uma célula a cada 'tempo_entre_passos' enquanto a tecla estiver apertada."""
    tempo_entre_passos = regras.TEMPO_ENTRE_PASSOS - (estado.nivel_velocidade - 1) * regras.REDUCAO_POR_PODER

    if direcao is None:
        return
    if agora - estado.hora_ultimo_passo < tempo_entre_passos:
        return

    nova_linha = estado.personagem[0] + direcao[0]
    nova_coluna = estado.personagem[1] + direcao[1]

    # [REQUISITO] COLISÃO com muros e arbustos
    if estado.matriz[nova_linha][nova_coluna] not in regras.PASSAVEL:
        return

    estado.personagem_antes = [estado.personagem[0], estado.personagem[1]]
    estado.duracao_do_passo = tempo_entre_passos

    if direcao[1] < 0:
        estado.espelho_personagem = -1
    if direcao[1] > 0:
        estado.espelho_personagem = 1

    estado.personagem = [nova_linha, nova_coluna]
    estado.hora_ultimo_passo = agora

    pegar_item_de_bomba(estado)
    pegar_poder_de_velocidade(estado)


def pegar_item_de_bomba(estado):
    for item in estado.itens:
        if item[0] == estado.personagem[0] and item[1] == estado.personagem[1]:
            estado.itens.remove(item)
            if estado.maximo_de_bombas < config.BOMBAS_MAXIMO:
                estado.maximo_de_bombas = estado.maximo_de_bombas + 1
            return


def pegar_poder_de_velocidade(estado):
    for poder in estado.poderes_velocidade:
        if poder[0] == estado.personagem[0] and poder[1] == estado.personagem[1]:
            estado.poderes_velocidade.remove(poder)
            if estado.nivel_velocidade < config.VELOCIDADE_MAXIMA:
                estado.nivel_velocidade = estado.nivel_velocidade + 1
            return


def pegar_coracao(estado):
    """Com os corações cheios, o coração fica no chão para pegar depois."""
    for coracao in estado.coracoes_no_chao:
        if coracao[0] == estado.personagem[0] and coracao[1] == estado.personagem[1]:
            if estado.vidas < config.VIDAS_INICIAIS:
                estado.vidas = estado.vidas + 1
                estado.coracoes_no_chao.remove(coracao)
            return


def verificar_contato_com_inimigos(estado, agora):
    """[REQUISITO] COLISÃO entre personagem e inimigo"""
    for inimigo in estado.inimigos:
        if inimigo[0] == estado.personagem[0] and inimigo[1] == estado.personagem[1]:
            perder_vida(estado, agora)


def explodir_bombas(estado, agora):
    bombas_que_continuam = []
    for bomba in estado.bombas:
        if agora - bomba[2] >= config.TEMPO_PARA_EXPLODIR:
            explodir(estado, bomba, agora)
        else:
            bombas_que_continuam.append(bomba)
    estado.bombas = bombas_que_continuam


def explodir(estado, bomba, agora):
    celulas, arbustos_destruidos = calcular_explosao(estado.matriz, bomba[0], bomba[1], config.ALCANCE_EXPLOSAO)
    estado.explosoes.append([celulas, agora])
    tocar_explosao()

    for arbusto in arbustos_destruidos:
        revelar_o_que_tinha_no_arbusto(estado, arbusto)

    # [REQUISITO] COLISÃO da explosão com o personagem
    for celula in celulas:
        if celula[0] == estado.personagem[0] and celula[1] == estado.personagem[1]:
            perder_vida(estado, agora)
            break

    # [REQUISITO] COLISÃO da explosão com os inimigos
    inimigos_que_sobraram = []
    for inimigo in estado.inimigos:
        foi_atingido = False
        for celula in celulas:
            if celula[0] == inimigo[0] and celula[1] == inimigo[1]:
                foi_atingido = True
        if not foi_atingido:
            inimigos_que_sobraram.append(inimigo)
    estado.inimigos = inimigos_que_sobraram


def revelar_o_que_tinha_no_arbusto(estado, arbusto):
    """Portal, coração ou (às vezes) um item de bomba."""
    if arbusto[0] == estado.portal_escondido[0] and arbusto[1] == estado.portal_escondido[1]:
        estado.matriz[arbusto[0]][arbusto[1]] = regras.PORTAL
        return

    for coracao in estado.coracoes_escondidos:
        if coracao[0] == arbusto[0] and coracao[1] == arbusto[1]:
            estado.coracoes_no_chao.append(arbusto)
            return

    # só cria item se ainda der para chegar no máximo de bombas
    if estado.maximo_de_bombas + len(estado.itens) < config.BOMBAS_MAXIMO:
        if random.random() < regras.CHANCE_DE_ITEM:
            estado.itens.append(arbusto)


def apagar_explosoes_antigas(estado, agora):
    explosoes_que_continuam = []
    for explosao in estado.explosoes:
        if agora - explosao[1] < animacao.TEMPO_DA_EXPLOSAO:
            explosoes_que_continuam.append(explosao)
    estado.explosoes = explosoes_que_continuam


def soltar_bomba(estado, agora):
    if len(estado.bombas) >= estado.maximo_de_bombas:
        return

    for bomba in estado.bombas:
        if bomba[0] == estado.personagem[0] and bomba[1] == estado.personagem[1]:
            return

    estado.bombas.append([estado.personagem[0], estado.personagem[1], agora])
