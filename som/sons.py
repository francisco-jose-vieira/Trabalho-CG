"""Música de fundo e efeitos sonoros com o pygame.mixer (o pygame é usado só para o áudio)."""
import os

import arquivos
import config

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"   # esconde a mensagem que o pygame escreve ao abrir
try:
    import pygame
except ImportError:
    pygame = None   # sem pygame o jogo roda sem som

som_ligado = False
som_explosao = None

# ligados e desligados pelos botões da tela de pausa
musica_ligada = True
efeitos_ligados = True

# "parada", "tocando" ou "pausada"
situacao_da_musica = "parada"


def iniciar_som():
    global som_ligado, som_explosao
    if pygame is None:
        return
    try:
        pygame.mixer.init()
    except pygame.error:
        return   # computador sem saída de áudio

    pygame.mixer.music.load(arquivos.MUSICA)
    pygame.mixer.music.set_volume(limitar_volume(config.VOLUME_DA_MUSICA))

    som_explosao = pygame.mixer.Sound(arquivos.SOM_EXPLOSAO)
    som_explosao.set_volume(limitar_volume(config.VOLUME_DOS_EFEITOS))

    som_ligado = True


def limitar_volume(volume):
    if volume < 0:
        return 0
    if volume > 1:
        return 1
    return volume


def atualizar_musica(tela_atual):
    """Toca no mapa, pausa (sem voltar para o começo) na tela de pausa ou se estiver desligada,
    e para nas outras telas.
    """
    global situacao_da_musica
    if not som_ligado:
        return

    if tela_atual == "jogo" and musica_ligada:
        if situacao_da_musica == "parada":
            pygame.mixer.music.play(loops=-1)   # -1 = repete para sempre
        if situacao_da_musica == "pausada":
            pygame.mixer.music.unpause()
        situacao_da_musica = "tocando"

    elif tela_atual == "jogo" or tela_atual == "pausa":
        if situacao_da_musica == "tocando":
            pygame.mixer.music.pause()
            situacao_da_musica = "pausada"

    elif situacao_da_musica != "parada":
        pygame.mixer.music.stop()
        situacao_da_musica = "parada"


def ligar_ou_desligar_musica():
    global musica_ligada
    musica_ligada = not musica_ligada


def ligar_ou_desligar_efeitos():
    global efeitos_ligados
    efeitos_ligados = not efeitos_ligados


def tocar_explosao():
    if som_ligado and efeitos_ligados:
        som_explosao.play()


def encerrar_som():
    if som_ligado:
        pygame.mixer.quit()
