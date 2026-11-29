import arquivos
import config
from logica.mapa import ler_mapa, sortear_arbustos, sortear_poderes_de_velocidade
from logica import regras


def preparar_fase(estado, indice):
    """Carrega o mapa e recomeça a fase. Os poderes voltam ao início; as vidas continuam."""
    estado.mapa_atual = indice
    estado.maximo_de_bombas = config.BOMBAS_INICIAIS
    estado.nivel_velocidade = config.VELOCIDADE_INICIAL

    novo_mapa = ler_mapa(arquivos.MAPAS[indice])
    for i in range(estado.linhas):
        for j in range(estado.colunas):
            estado.matriz[i][j] = novo_mapa[i][j]

    estado.inimigos = []
    estado.inimigos_criados = False
    estado.invencivel_ate = 0
    estado.itens = []
    estado.bombas = []
    estado.explosoes = []
    estado.coracoes_no_chao = []

    # poderes suficientes para ir do nível inicial até o máximo
    quantidade_de_poderes = config.VELOCIDADE_MAXIMA - config.VELOCIDADE_INICIAL
    estado.poderes_velocidade = sortear_poderes_de_velocidade(estado.matriz, quantidade_de_poderes)

    # o primeiro arbusto sorteado esconde o portal, os outros escondem corações
    lugares = sortear_arbustos(estado.matriz, 1 + config.CORACOES_POR_MAPA)
    estado.portal_escondido = lugares[0]
    estado.coracoes_escondidos = lugares[1:]

    estado.personagem = list(regras.INICIO)
    estado.personagem_antes = list(regras.INICIO)


def reiniciar_fase(estado):
    estado.vidas = config.VIDAS_INICIAIS
    preparar_fase(estado, estado.mapa_atual)


def reiniciar_jogo(estado):
    estado.vidas = config.VIDAS_INICIAIS
    preparar_fase(estado, 0)


def portal_esta_aberto(estado):
    """O portal só abre depois que todos os inimigos forem derrotados."""
    if estado.inimigos_criados and len(estado.inimigos) == 0:
        return True
    return False


def verificar_portal(estado):
    """Pisou no portal aberto: próxima fase, ou vitória se for a última."""
    if not portal_esta_aberto(estado):
        return

    linha = estado.personagem[0]
    coluna = estado.personagem[1]
    if estado.matriz[linha][coluna] != regras.PORTAL:
        return

    if estado.mapa_atual + 1 < len(arquivos.MAPAS):
        preparar_fase(estado, estado.mapa_atual + 1)
    else:
        reiniciar_jogo(estado)
        estado.tela_atual = "vitoria"
