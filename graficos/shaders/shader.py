"""
[REQUISITO] IMPLEMENTAÇÃO DE SHADERS
Lê vertex.glsl e fragment.glsl (nesta mesma pasta), compila e manda os valores (uniforms) para eles:
    posicionar()      -> uniform "modelo"     (transformações do objeto)
    usar_projecao()   -> uniform "projecao"   (projeção ortográfica)
    mudar_opacidade() -> uniform "opacidade"  (transparência, usada no fragment shader)
    mudar_vermelho()  -> uniform "vermelho"   (efeito de dano no fragment shader)
    mudar_tempo()     -> uniform "tempo"      (faz o vermelho pulsar)
"""
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader

import arquivos
import config
from graficos.transformacoes.matrizes import matriz_do_objeto

local_modelo = None
local_projecao = None
local_opacidade = None
local_vermelho = None
local_tempo = None


def ler_arquivo(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return arquivo.read()


def criar_programa():
    global local_modelo, local_projecao, local_opacidade, local_vermelho, local_tempo

    codigo_vertex = ler_arquivo(arquivos.VERTEX_SHADER)
    codigo_fragment = ler_arquivo(arquivos.FRAGMENT_SHADER)

    vertex_shader = compileShader(codigo_vertex, GL_VERTEX_SHADER)
    fragment_shader = compileShader(codigo_fragment, GL_FRAGMENT_SHADER)
    programa = compileProgram(vertex_shader, fragment_shader)
    glUseProgram(programa)

    local_modelo = glGetUniformLocation(programa, "modelo")
    local_projecao = glGetUniformLocation(programa, "projecao")
    local_opacidade = glGetUniformLocation(programa, "opacidade")
    local_vermelho = glGetUniformLocation(programa, "vermelho")
    local_tempo = glGetUniformLocation(programa, "tempo")

    # a velocidade do pulso não muda durante o jogo, então é enviada uma vez só
    glUniform1f(glGetUniformLocation(programa, "pulsos_do_vermelho"), config.PULSOS_DO_VERMELHO)

    posicionar(0, 0)
    mudar_opacidade(1)
    mudar_vermelho(0)
    mudar_tempo(0)
    return programa


def posicionar(x, y, angulo=0, escala=1, espelho=1):
    """[REQUISITO] TRANSFORMAÇÕES GEOMÉTRICAS: manda a matriz do objeto para o shader."""
    modelo = matriz_do_objeto(x, y, angulo, escala, espelho)
    # GL_TRUE: o numpy guarda a matriz por linhas e o OpenGL espera por colunas
    glUniformMatrix4fv(local_modelo, 1, GL_TRUE, modelo)


def usar_projecao(projecao):
    """[REQUISITO] PROJEÇÃO ORTOGRÁFICA"""
    glUniformMatrix4fv(local_projecao, 1, GL_TRUE, projecao)


def mudar_opacidade(valor):
    glUniform1f(local_opacidade, valor)


def mudar_vermelho(valor):
    """[DESAFIO ADICIONAL] 0 = cor normal, 1 = bem vermelho."""
    glUniform1f(local_vermelho, valor)


def mudar_tempo(segundos):
    glUniform1f(local_tempo, segundos)
