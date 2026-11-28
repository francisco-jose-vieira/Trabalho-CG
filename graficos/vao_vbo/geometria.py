"""
[REQUISITO] REPRESENTAÇÃO DE OBJETOS
Todo objeto é um quadrado feito de 2 triângulos (GL_TRIANGLES).
Cada vértice tem 4 números: x, y (posição em células) e u, v (coordenada de textura).
"""


def quadrado(esquerda, topo, direita, base):
    """6 vértices (x, y, u, v). (u, v) = (0, 0) é o canto de cima à esquerda da imagem."""
    vertices = [
        esquerda, topo, 0, 0,
        direita, topo, 1, 0,
        direita, base, 1, 1,

        esquerda, topo, 0, 0,
        direita, base, 1, 1,
        esquerda, base, 0, 1,
    ]
    return vertices


def quadrado_gigante(linhas, colunas):
    """Quadrado bem maior que o mapa, para o fundo e a sombra.
    O (u, v) é igual à posição, então a imagem se repete uma vez por célula.
    """
    m = 100
    vertices = []
    cantos = [(-m, -m), (colunas + m, -m), (colunas + m, linhas + m),
              (-m, -m), (colunas + m, linhas + m), (-m, linhas + m)]
    for canto in cantos:
        x = canto[0]
        y = canto[1]
        vertices = vertices + [x, y, x, y]
    return vertices
