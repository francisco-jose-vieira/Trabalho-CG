"""Caminhos dos arquivos do jogo (montados a partir desta pasta, para rodar de qualquer lugar)."""
import os

PASTA_DO_JOGO = os.path.dirname(os.path.abspath(__file__))


def caminho(relativo):
    return os.path.join(PASTA_DO_JOGO, relativo)


# na ordem das fases; todos com 21 colunas x 11 linhas
MAPAS = [
    caminho("mapas/mapa1.json"),
    caminho("mapas/mapa2.json"),
    caminho("mapas/mapa3.json"),
    caminho("mapas/mapa4.json"),
]

MUSICA = caminho("assets/sons/musica_floresta.wav")
SOM_EXPLOSAO = caminho("assets/sons/explosao.wav")

VERTEX_SHADER =caminho("graficos/shaders/vertex.glsl")
FRAGMENT_SHADER = caminho("graficos/shaders/fragment.glsl")

# valor da matriz -> imagem
IMAGENS_DO_MAPA = {
    0: caminho("assets/mapa/chao.png"),
    1: caminho("assets/mapa/muro.png"),
    2: caminho("assets/mapa/arbusto.png"),
    3: caminho("assets/mapa/portal.png"),
}

# as quatro listas abaixo estão na mesma ordem: Saci, Curupira, Cuca, Mula sem Cabeça
PERSONAGENS = [
    caminho("assets/personagens/saci.png"),
    caminho("assets/personagens/curupira.png"),
    caminho("assets/personagens/cuca.png"),
    caminho("assets/personagens/mula.png"),
]
BOMBAS = [
    caminho("assets/bombas/redemoinho.png"),
    caminho("assets/bombas/fruta.png"),
    caminho("assets/bombas/pocao.png"),
    caminho("assets/bombas/bola_de_fogo.png"),
]
EXPLOSOES = [
    caminho("assets/bombas/explosao_vento.png"),
    caminho("assets/bombas/explosao_folhas.png"),
    caminho("assets/bombas/explosao_magia.png"),
    caminho("assets/bombas/explosao_fogo.png"),
]
ITENS_DE_BOMBA = [
    caminho("assets/itens/item_redemoinho.png"),
    caminho("assets/itens/item_fruta.png"),
    caminho("assets/itens/item_pocao.png"),
    caminho("assets/itens/item_fogo.png"),
]
ITEM_VELOCIDADE = caminho("assets/itens/item_velocidade.png")

BARRA = caminho("assets/hud/barra.png")
CORACAO = caminho("assets/hud/coracao.png")
CORACAO_VAZIO = caminho("assets/hud/coracao_vazio.png")
VELOCIDADE = caminho("assets/hud/velocidade.png")
FASE = caminho("assets/hud/fase.png")
PASTA_NUMEROS = caminho("assets/hud/numeros")

SOMBRA = caminho("assets/telas/sombra.png")
FUNDO_INICIO = caminho("assets/telas/fundo_inicio.png")
LOGO = caminho("assets/telas/logo.png")
BOTAO_JOGAR = caminho("assets/telas/botao_jogar.png")
BOTAO_JOGAR_EM_CIMA = caminho("assets/telas/botao_jogar_em_cima.png")
BOTAO_COMO_JOGAR = caminho("assets/telas/botao_como_jogar.png")
BOTAO_COMO_JOGAR_EM_CIMA = caminho("assets/telas/botao_como_jogar_em_cima.png")
PAINEL_COMO_JOGAR = caminho("assets/telas/painel_como_jogar.png")
BOTAO_VOLTAR = caminho("assets/telas/botao_voltar.png")
BOTAO_VOLTAR_EM_CIMA = caminho("assets/telas/botao_voltar_em_cima.png")
PAINEL_SELECAO = caminho("assets/telas/painel_selecao.png")
CARTAO = caminho("assets/telas/cartao.png")
CARTAO_SELECIONADO = caminho("assets/telas/cartao_selecionado.png")
PAINEL_VITORIA = caminho("assets/telas/painel_vitoria.png")
PAINEL_FIM_DE_JOGO = caminho("assets/telas/painel_fim_de_jogo.png")
BOTAO_REINICIAR = caminho("assets/telas/botao_reiniciar.png")
BOTAO_REINICIAR_EM_CIMA = caminho("assets/telas/botao_reiniciar_em_cima.png")
BOTAO_INICIO = caminho("assets/telas/botao_inicio.png")
BOTAO_INICIO_EM_CIMA = caminho("assets/telas/botao_inicio_em_cima.png")

PAINEL_PAUSA = caminho("assets/telas/painel_pausa.png")
PAINEL_CONFIGURACOES = caminho("assets/telas/painel_configuracoes.png")
# cada botão tem a imagem normal e a "_em_cima" (mouse em cima)
BOTOES = [
    "botao_configuracoes",
    "botao_continuar",
    "botao_reiniciar_marrom",
    "botao_musica_ligada",
    "botao_musica_desligada",
    "botao_sons_ligados",
    "botao_sons_desligados",
    "botao_sair",
]
PASTA_TELAS = caminho("assets/telas")
