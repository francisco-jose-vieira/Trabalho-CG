# Aventuras na Floresta

Jogo 2D no estilo "bomba e labirinto", feito em **Python com OpenGL moderno (3.3 core)**, para o Trabalho Final de Computação Gráfica (UFC – Campus de Russas).

Você escolhe um personagem do folclore brasileiro (Saci, Curupira, Cuca ou Mula sem Cabeça). Os outros três viram inimigos e vêm atrás de você. Use a "bomba" do seu personagem para abrir caminho entre os arbustos, derrotar os inimigos e encontrar o portal escondido que leva para a próxima fase.

**Integrantes:** _(preencher)_

---

## Dependências

| Biblioteca | Para que serve | Versão testada |
|---|---|---|
| Python | linguagem | 3.13.5 |
| PyOpenGL | chamadas do OpenGL (VAO, VBO, shaders, texturas) | 3.1.10 |
| glfw | janela, contexto OpenGL, teclado e mouse | 2.10.0 |
| numpy | vetores de vértices e matrizes 4x4 | 2.3.5 |
| Pillow | ler as imagens PNG das texturas | 12.0.0 |
| pygame | **só o áudio** (`pygame.mixer`): música e som da explosão | 2.6.1 |

O desenho é todo feito com OpenGL puro: nenhuma game engine nem biblioteca gráfica de alto nível. O pygame é usado apenas para tocar sons. Sem ele, o jogo roda normalmente, só que sem som.

Também é preciso uma placa de vídeo com suporte a **OpenGL 3.3**.

## Instalação

1. Instale o [Python 3](https://www.python.org/downloads/).
2. Abra um terminal na pasta do jogo e instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

Na pasta do jogo:

```bash
python main.py
```

## Controles

| Tecla | Ação |
|---|---|
| Setas ou W A S D | andar (segure para continuar andando) |
| ESPAÇO | soltar a bomba |
| ESC (no jogo) | pausar / continuar |
| ESC (nos menus) | fechar o jogo |
| ENTER | confirmar (começar, escolher personagem, reiniciar a fase no fim de jogo) |
| BACKSPACE | voltar (nas telas de ajuda e configurações; no fim de jogo, volta ao início) |
| Mouse | clicar nos botões e nos cartões dos personagens |

## Como jogar

- **Objetivo:** passar pelas 4 fases. Em cada uma, derrote os 3 inimigos e entre no portal.
- **Bomba:** explode depois de 2 segundos, em cruz. Destrói arbustos e derrota inimigos, mas também tira vida de você.
- **Portal:** fica escondido embaixo de um arbusto sorteado. Ele aparece transparente (fechado) e só funciona depois que todos os inimigos forem derrotados.
- **Vidas:** você tem 3 corações. Encostar num inimigo ou ser pego pela explosão tira 1. Depois disso, o personagem pisca e fica alguns instantes sem levar dano. Cada mapa tem 1 coração escondido num arbusto, que devolve 1 vida.
- **Poderes (perdidos ao trocar de fase):**
  - item de bomba: +1 bomba ao mesmo tempo, até 5;
  - raio: mais velocidade, até o nível 5.
- **Fim:** sem corações, aparece a tela de fim de jogo (REINICIAR a fase ou voltar ao INÍCIO). Depois da fase 4, aparece a tela de vitória.
- **Pausa (ESC):** continuar, reiniciar a fase, ligar/desligar música e sons, ou sair para a tela inicial. Música e sons também podem ser ligados e desligados em **CONFIGURAÇÕES**, na tela inicial.

---

## Recursos gráficos utilizados

No código, os pontos estão marcados com `[REQUISITO]`.

### Representação de objetos, VBO e VAO — `graficos/vao_vbo/`
Todo objeto (célula do mapa, personagem, bomba, botão) é um **quadrado formado por 2 triângulos** (`GL_TRIANGLES`). Cada vértice tem 4 números: posição `(x, y)` e coordenada de textura `(u, v)`.
- **`geometria.py`:** monta os vértices.
- **`vbo.py`:** envia os vértices para a placa de vídeo (`glGenBuffers`, `glBufferData`).
- **`vao.py`:** configura como ler o VBO, com o atributo 0 para a posição e o atributo 1 para o uv.

O mapa inteiro fica num VAO só, com um quadrado por célula.

### Shaders — `graficos/shaders/`
- **`vertex.glsl`:** aplica `gl_Position = projecao * modelo * vec4(pos, 0, 1)`.
- **`fragment.glsl`:** pega a cor da textura e multiplica o alfa pela `opacidade`. Isso é usado nos efeitos de transparência: explosão sumindo, portal fechado e aviso de fase.
- **`shader.py`:** lê e compila os dois shaders e envia os uniforms `modelo`, `projecao` e `opacidade`.

### Transformações geométricas — `graficos/transformacoes/matrizes.py`
Matrizes 4x4 de **translação, rotação e escala**, combinadas na matriz modelo de cada objeto: escala → rotação em volta dos pés → translação. São usadas de forma **dinâmica**, recalculadas a cada quadro:
- **Translação:** os personagens deslizam suavemente de uma célula para outra (interpolação linear) e dão um pulinho a cada passo.
- **Rotação:** o corpo inclina para um lado e para o outro ao andar.
- **Escala:** a bomba pulsa até explodir, o coração no chão "bate" e a escala negativa espelha o personagem para o lado em que ele anda.

### Coordenadas e projeção — `graficos/transformacoes/projecao.py`
- **Sistema de coordenadas:** 1 unidade = 1 célula do mapa; o x cresce para a direita e o y para baixo.
- **Projeção ortográfica:** a matriz é recalculada a cada quadro conforme o tamanho da janela. As células continuam quadradas e o mapa fica centralizado em qualquer formato de janela, com a textura de chão preenchendo a sobra.

### Texturas — `graficos/texturas/`
Mais de 60 texturas PNG são carregadas com o Pillow e enviadas com `glTexImage2D`, com **mipmap** e filtro linear, e **transparência** por alpha blending. Elas incluem o mapa (chão, muro, arbusto, portal), os personagens, as bombas e explosões, os itens, a barra do topo e as telas.

### Animação gráfica — `graficos/animacoes/animacao.py`
Tudo depende do tempo e é atualizado a cada quadro:
- caminhada suave com pulinho e inclinação;
- bomba pulsando e coração batendo;
- explosão sumindo aos poucos;
- personagem piscando quando invencível;
- aviso "FASE X" sumindo.

O jogo tem um relógio próprio que **congela durante a pausa**.

### Desafio adicional
_(a definir)_

---

## Estrutura do projeto

```
main.py          inicia o jogo e roda o loop principal
config.py        constantes principais (vidas, bombas, velocidade, animações, volumes)
arquivos.py      caminhos das imagens, mapas, sons e shaders
graficos/        OpenGL: vao_vbo/, shaders/, transformacoes/, texturas/, animacoes/, janela, desenho
logica/          regras: estado, fases, mapa, inimigos (busca em largura), pausa, atualização
telas/           cada tela do jogo (início, seleção, jogo, barra do topo, pausa, configurações...)
entrada/         teclado e mouse
som/             música de fundo e som da explosão
mapas/           mapas das 4 fases em JSON (0 chão, 1 muro, 2 arbusto)
assets/          imagens (mapa, personagens, bombas, itens, hud, telas) e sons
```

### Mudar o jogo
Os valores principais ficam em [config.py](config.py). Alguns exemplos:
- `TEMPO_PASSO_INIMIGO`: velocidade dos inimigos;
- `VELOCIDADE_MAXIMA`: nível máximo de velocidade do personagem;
- `BOMBAS_MAXIMO`: máximo de bombas;
- `VIDAS_INICIAIS`: corações;
- `PULSO_DA_BOMBA`: escala da bomba pulsando;
- `INCLINACAO_DO_PASSO`: rotação ao andar;
- `VOLUME_DA_MUSICA`: volume da música.

Valores secundários ficam em outros arquivos:
- **[logica/regras.py](logica/regras.py):** velocidade base do personagem (`TEMPO_ENTRE_PASSOS`), chance de item e tempo invencível.
- **[telas/medidas.py](telas/medidas.py):** tamanhos e posições de botões e painéis.
- **[graficos/animacoes/animacao.py](graficos/animacoes/animacao.py):** detalhes das animações.

Para criar um mapa novo, faça um JSON de 21 x 11 na pasta `mapas/` e adicione o caminho na lista `MAPAS` de `arquivos.py`.

---

## Licenças e fontes

- **Imagens:** todas as imagens (personagens, mapa, itens, telas, botões) foram **criadas para este projeto**, desenhadas por scripts em Python com a biblioteca Pillow. Não foram usadas imagens de terceiros.
- **Música e som da explosão:** **criados para este projeto**, gerados por código (síntese com numpy). Não foram usados áudios de terceiros.
- **Fontes:** os textos das imagens (títulos, botões e painéis) foram desenhados com as fontes *Arial Black* e *Segoe UI*, que vêm com o Windows. Elas foram usadas só para gerar as imagens PNG; o jogo não carrega nenhuma fonte.
- **Personagens:** Saci, Curupira, Cuca e Mula sem Cabeça são figuras do folclore brasileiro, de domínio público. Os desenhos são próprios.
- **Bibliotecas:** PyOpenGL (BSD), glfw (licença zlib/MIT), numpy (BSD), Pillow (licença HPND) e pygame (LGPL).
