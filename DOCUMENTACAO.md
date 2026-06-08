# THE LAST RESISTANCE - Documentacao Completa

## Indice

1. [Visao Geral do Jogo](#1-visao-geral-do-jogo)
2. [Controles](#2-controles)
3. [Importacoes e Bibliotecas](#3-importacoes-e-bibliotecas)
4. [Inicializacao do Pygame](#4-inicializacao-do-pygame)
5. [Sistema de Cores (RGB)](#5-sistema-de-cores-rgb)
6. [Parametros Globais](#6-parametros-globais)
7. [Funcoes do Jogo](#7-funcoes-do-jogo)
8. [Game Loop - Coracao do Jogo](#8-game-loop-coracao-do-jogo)
9. [Conceitos de Computacao Grafica](#9-conceitos-de-computacao-grafica)

---

## 1. Visao Geral do Jogo

**The Last Resistance** e um jogo de sobrevivencia onde o jogador deve eliminar inimigos que o perseguem. O objetivo e sobreviver o maximo possivel e fazer a maior pontuacao.

### Mecanicas Principais:
- Inimigos vermelhos perseguem o jogador automaticamente
- O jogador pode usar espada (mata ao encostar) ou arco (atira flechas)
- A cada inimigo eliminado, ganha 1 ponto
- Conforme os pontos aumentam, inimigos ficam mais rapidos
- Novas ondas de inimigos aparecem periodicamente
- O jogo termina quando um inimigo encosta no jogador

---

## 2. Controles

| Tecla | Acao |
|-------|------|
| W | Move para cima |
| A | Move para esquerda |
| S | Move para baixo |
| D | Move para direita |
| Z | Alterna entre espada e arco |
| Mouse | Mira a arma na direcao do cursor |
| Clique Esquerdo | Atira flecha (quando usando arco) |

---

## 3. Importacoes e Bibliotecas

```python
import math
import random
import pygame
```

### O que sao bibliotecas?
Bibliotecas sao "caixas de ferramentas" prontas que outros programadores criaram. Em vez de escrever tudo do zero, usamos codigo ja testado e funcionando.

### Bibliotecas usadas:

| Biblioteca | Para que serve |
|------------|----------------|
| `math` | Funcoes matematicas como raiz quadrada (`hypot`), seno, cosseno |
| `random` | Gerar numeros aleatorios (posicao dos inimigos) |
| `pygame` | Criar janelas, desenhar graficos, detectar teclado/mouse, tocar sons |

---

## 4. Inicializacao do Pygame

```python
pygame.init()
pygame.display.set_caption("The Last Resistance")
largura = 1280
altura = 720
tela = pygame.display.set_mode((largura, altura))
```

### O que cada linha faz:

1. **`pygame.init()`**: "Liga" todos os modulos do pygame (graficos, som, entrada). E como ligar um videogame antes de jogar.

2. **`pygame.display.set_caption("The Last Resistance")`**: Define o titulo que aparece na barra da janela.

3. **`largura = 1280` e `altura = 720`**: Define o tamanho da janela em pixels. Um pixel e o menor ponto que a tela consegue mostrar.

4. **`pygame.display.set_mode((largura, altura))`**: Cria a janela do jogo com o tamanho especificado.

---

## 5. Sistema de Cores (RGB)

### Como funciona o RGB?

Cores no computador sao definidas por 3 numeros: **(Vermelho, Verde, Azul)**

Cada numero vai de **0** (nada dessa cor) ate **255** (maximo dessa cor).

### Exemplos:

| Cor | Codigo RGB | Explicacao |
|-----|------------|------------|
| Preto | (0, 0, 0) | Nenhuma cor |
| Branco | (255, 255, 255) | Todas as cores no maximo |
| Vermelho | (255, 0, 0) | So vermelho |
| Verde | (0, 255, 0) | So verde |
| Azul | (0, 0, 255) | So azul |
| Amarelo | (255, 255, 0) | Vermelho + Verde |
| Ciano | (0, 255, 255) | Verde + Azul |
| Magenta | (255, 0, 255) | Vermelho + Azul |

### Cores do jogo:

```python
WHITE = (255, 255, 255)       # Branco (textos)
BLACK = (10, 15, 30)          # Azul muito escuro (fundo)
GRAY = (160, 170, 180)        # Cinza (lamina da espada)
GRAY_DARK = (80, 90, 100)     # Cinza escuro (sombras)
GRAY_LIGHT = (200, 210, 220)  # Cinza claro (brilhos)
RED = (220, 80, 80)           # Vermelho (inimigos)
BLUE = (70, 130, 200)         # Azul (jogador)
BLUE_DARK = (40, 80, 140)     # Azul escuro (contorno do jogador)
BLUE_LIGHT = (120, 180, 255)  # Azul claro (brilho do jogador)
BROWN = (160, 100, 60)        # Marrom (arco)
YELLOW = (255, 220, 80)       # Amarelo (flechas)
YELLOW_GLOW = (255, 240, 150) # Amarelo claro (brilho das flechas)
GRID_COLOR = (30, 40, 60)     # Azul escuro (linhas do grid)
```

---

## 6. Parametros Globais

```python
velocidade = 15
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 36)
tamanho_soldado = 20
posicao_inicial = [largura / 2, altura / 2]
posicao_atual = list(posicao_inicial)
velocidade_player = [0, 0]
```

### Explicacao de cada parametro:

| Variavel | Valor | O que faz |
|----------|-------|-----------|
| `velocidade` | 15 | FPS (Frames Por Segundo) - quantas vezes a tela atualiza por segundo |
| `relogio` | Clock() | "Cronometro" que controla a velocidade do jogo |
| `fonte` | SysFont | Fonte de texto para mostrar pontuacao (tamanho 36) |
| `tamanho_soldado` | 20 | Raio do circulo do jogador e inimigos (em pixels) |
| `posicao_inicial` | [640, 360] | Posicao inicial do jogador (centro da tela) |
| `posicao_atual` | [640, 360] | Posicao atual do jogador (atualizada durante o jogo) |
| `velocidade_player` | [0, 0] | Direcao do movimento: [horizontal, vertical] |

### Sistema de coordenadas:

```
(0,0) ─────────────────────────────► X (largura)
  │
  │     Tela do jogo (1280 x 720)
  │
  │         ● Jogador (640, 360)
  │           (centro da tela)
  │
  ▼
  Y (altura)
```

- **X = 0**: Lado esquerdo da tela
- **X = 1280**: Lado direito da tela
- **Y = 0**: Topo da tela
- **Y = 720**: Base da tela

---

## 7. Funcoes do Jogo

### 7.1. gerar_soldado()

**Proposito**: Gera uma posicao aleatoria para um novo inimigo aparecer.

```python
def gerar_soldado():
    posicao_x = random.randint(0, largura - tamanho_soldado)
    posicao_y = random.randint(0, altura - tamanho_soldado)
    if posicao_atual[0] == posicao_x and posicao_atual[1] == posicao_y:
        return gerar_soldado()
    return posicao_x, posicao_y
```

**Como funciona**:
1. Sorteia um X aleatorio entre 0 e a largura da tela
2. Sorteia um Y aleatorio entre 0 e a altura da tela
3. Se por acaso for exatamente onde o jogador esta, tenta novamente (recursao)
4. Retorna as coordenadas (x, y)

**Conceito - Recursao**: Uma funcao que chama a si mesma. Aqui, se o inimigo nascer em cima do jogador, a funcao se chama de novo para tentar outra posicao.

---

### 7.2. desenhar_soldado_inimigo()

**Proposito**: Desenha um inimigo na tela com efeito visual de profundidade.

```python
def desenhar_soldado_inimigo(posicao_inimigo, tamanho_soldado):
    # Contorno escuro (circulo maior)
    pygame.draw.circle(tela, (150, 50, 50), [...], tamanho_soldado + 2)
    # Corpo principal (circulo medio)
    pygame.draw.circle(tela, RED, [...], tamanho_soldado)
    # Highlight (circulo pequeno)
    pygame.draw.circle(tela, (255, 130, 130), [...], tamanho_soldado // 3)
```

**Tecnica visual - Camadas sobrepostas**:

O inimigo e composto por 3 circulos desenhados um sobre o outro:

```
   Camada 1        Camada 2        Camada 3        Resultado
   (baixo)         (meio)          (cima)          Final

     ████           ▓▓▓▓            ░░              ████
    ██████         ▓▓▓▓▓▓          ░░░░            ░▓▓▓██
    ██████    +    ▓▓▓▓▓▓    +                  =  ▓▓▓▓▓██
    ██████         ▓▓▓▓▓▓                         ▓▓▓▓▓██
     ████           ▓▓▓▓                           ▓▓▓██

   Contorno         Corpo          Brilho         Aparencia
   escuro          vermelho        claro            3D
```

Isso cria a ilusao de que o circulo e uma esfera 3D com luz vindo do canto superior esquerdo.

---

### 7.3. desenhar_player()

**Proposito**: Desenha o jogador com efeito de "respiracao" (pulso).

```python
def desenhar_player(posicao_inicial, tamanho_soldado, pulso=0):
    tamanho_com_pulso = tamanho_soldado + int(pulso)
    # ... mesmo sistema de 3 camadas do inimigo, mas em azul
```

**Efeito de pulso**:

O parametro `pulso` varia de 0 a 2 continuamente, fazendo o jogador parecer "respirar":

```
Tempo 0:    ●     (tamanho normal)
Tempo 1:    ●     (tamanho + 1)
Tempo 2:    ●     (tamanho + 2)  <- maximo
Tempo 3:    ●     (tamanho + 1)
Tempo 4:    ●     (tamanho normal)
... repete ...
```

---

### 7.4. direcao()

**Proposito**: Calcula o vetor unitario de um ponto para outro.

```python
def direcao(origem, alvo):
    dx = alvo[0] - origem[0]
    dy = alvo[1] - origem[1]
    distancia = math.hypot(dx, dy)
    if distancia == 0:
        return None
    return dx / distancia, dy / distancia
```

**Conceito - Vetor Unitario**:

Um vetor e como uma seta que aponta de um lugar para outro. Um vetor **unitario** e uma seta com comprimento exatamente 1.

```
Origem (0,0)                    Alvo (10,0)
    ●─────────────────────────────►●

    Vetor normal: (10, 0) - comprimento 10
    Vetor unitario: (1, 0) - comprimento 1
```

**Por que usar vetor unitario?**

Porque depois podemos multiplicar pela velocidade desejada:
- Direcao (1, 0) * velocidade 5 = movimento (5, 0) para a direita
- Direcao (0, 1) * velocidade 5 = movimento (0, 5) para baixo
- Direcao (0.7, 0.7) * velocidade 5 = movimento diagonal

**A matematica**:

```
distancia = √(dx² + dy²)     <- Teorema de Pitagoras

vetor_unitario = (dx/distancia, dy/distancia)
```

---

### 7.5. desenhar_arma()

**Proposito**: Desenha a arma atual apontando para o mouse.

**Espada** - Tres linhas sobrepostas para efeito metalico:

```python
pygame.draw.line(tela, GRAY_DARK, frente, ponta, 5)   # Sombra
pygame.draw.line(tela, GRAY, frente, ponta, 3)        # Lamina
pygame.draw.line(tela, GRAY_LIGHT, frente, ponta, 1)  # Brilho
```

```
Resultado visual:
═══════════════  (linha grossa escura - sombra)
───────────────  (linha media - lamina)
───────────────  (linha fina clara - brilho)
```

**Arco** - Triangulo apontando para o mouse:

```python
pygame.draw.polygon(tela, BROWN, [canto1, canto2, ponta], 3)
```

```
        ponta
          △
         ╱ ╲
        ╱   ╲
       ╱     ╲
      ●───────●
   canto1   canto2

   (base perpendicular a direcao do mouse)
```

---

### 7.6. houve_colisao()

**Proposito**: Verifica se dois circulos estao se tocando.

```python
def houve_colisao(pos_a, pos_b, raio_a, raio_b):
    dx = pos_a[0] - pos_b[0]
    dy = pos_a[1] - pos_b[1]
    distancia = (dx**2 + dy**2) ** 0.5
    return distancia < raio_a + raio_b
```

**Conceito - Colisao de Circulos**:

Dois circulos colidem quando a distancia entre seus centros e menor que a soma dos raios.

```
Nao colidem (distancia > raio1 + raio2):

    ●────────────●
    r1          r2

    distancia = 10
    r1 + r2 = 6
    10 > 6 → NAO COLIDE


Colidem (distancia < raio1 + raio2):

      ●────●
      r1  r2

    distancia = 4
    r1 + r2 = 6
    4 < 6 → COLIDE!
```

---

### 7.7. distancia_ponto_segmento()

**Proposito**: Calcula a menor distancia entre um ponto e um segmento de reta.

**Usada para**: Verificar se a espada acerta um inimigo.

```python
def distancia_ponto_segmento(ponto, a, b):
    # ... calculo usando projecao
```

**Visualizacao**:

```
Caso 1: Ponto projeta ANTES do segmento

        P ●
          │
          │ distancia
          │
    A●────┴────●B

    Resposta: distancia ate A


Caso 2: Ponto projeta DEPOIS do segmento

                    ● P
                    │
                    │ distancia
                    │
    A●────────●B────┘

    Resposta: distancia ate B


Caso 3: Ponto projeta NO MEIO do segmento

           ● P
           │
           │ distancia (perpendicular)
           │
    A●─────┴─────●B

    Resposta: distancia perpendicular
```

---

### 7.8. espada_acertou()

**Proposito**: Verifica se a espada esta tocando um inimigo.

```python
def espada_acertou(posicao, alvo, tamanho_soldado, inimigo):
    u = direcao(posicao, alvo)
    frente = [posicao[0] + ux * tamanho_soldado, ...]
    ponta = [frente[0] + ux * tamanho_soldado, ...]
    return distancia_ponto_segmento(inimigo, frente, ponta) < tamanho_soldado
```

**Como funciona**:

```
                  Mouse
                    ↑
                    │
    ●───────●═══════●
  Jogador  Frente   Ponta
           (borda)  (fim da espada)

           ←─────────→
           Segmento da espada


    Se o inimigo ● esta a menos de um raio
    de distancia desse segmento → ACERTOU!
```

---

### 7.9. desenhar_flecha()

**Proposito**: Desenha uma flecha com efeito de rastro (trail).

```python
def desenhar_flecha(flecha, tamanho_flecha, trail_positions=None):
    # Desenha o rastro (circulos menores nas posicoes anteriores)
    if trail_positions:
        for i, pos in enumerate(trail_positions):
            # ... circulos cada vez menores

    # Halo brilhante
    pygame.draw.circle(tela, YELLOW_GLOW, [...], tamanho_flecha + 2)

    # Flecha principal
    pygame.draw.circle(tela, YELLOW, [...], tamanho_flecha)
```

**Efeito de trail**:

```
Direcao do movimento →

    ○  ○  ●  ●  ●
    │  │  │  │  │
    1  2  3  4  5 (posicao atual)

    Posicoes antigas ficam menores e mais fracas
```

---

### 7.10. Funcoes de UI (Interface)

**desenhar_pontos()**: Mostra "Pontos: X" no canto superior esquerdo

**desenhar_ui_arma()**: Mostra "Arma: ESPADA" ou "Arma: ARCO"

**desenhar_cooldown_bar()**: Barra que enche enquanto o arco recarrega

```
Cooldown em progresso:
┌──────────────────┐
│████████░░░░░░░░░░│  50% carregado (vermelho)
└──────────────────┘

Cooldown quase pronto:
┌──────────────────┐
│████████████████░░│  90% carregado (amarelo)
└──────────────────┘
```

**desenhar_grid()**: Grade de fundo 50x50 pixels

```
┌───┬───┬───┬───┬───┐
│   │   │   │   │   │
├───┼───┼───┼───┼───┤
│   │   │   │   │   │
├───┼───┼───┼───┼───┤
│   │   │   │   │   │
└───┴───┴───┴───┴───┘
```

---

### 7.11. tela_game_over()

**Proposito**: Exibe a tela final com pontuacao.

```
┌─────────────────────────────────────┐
│                                     │
│                                     │
│            GAME OVER                │
│                                     │
│       Pontuacao Final: 42           │
│                                     │
│  Pressione qualquer tecla para sair │
│                                     │
└─────────────────────────────────────┘
```

---

## 8. Game Loop - Coracao do Jogo

### O que e um Game Loop?

Todo jogo funciona em um ciclo infinito que repete ate o jogo acabar:

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│  ┌─────────┐    ┌─────────┐    ┌─────────┐         │
│  │ CAPTURA │ -> │ATUALIZA │ -> │ DESENHA │         │
│  │ ENTRADA │    │ LOGICA  │    │  TELA   │         │
│  └─────────┘    └─────────┘    └─────────┘         │
│       │                              │              │
│       │         ┌─────────┐          │              │
│       └─────────│ ESPERA  │←─────────┘              │
│                 │  (FPS)  │                         │
│                 └─────────┘                         │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Passos do Game Loop em rodar_jogo():

| Passo | O que faz |
|-------|-----------|
| 1 | Limpa a tela e desenha o grid de fundo |
| 2 | Atualiza o efeito de pulso do jogador |
| 3 | Processa eventos (teclado, mouse, fechar janela) |
| 4 | Move o jogador baseado nas teclas pressionadas |
| 5 | Verifica clique do mouse e atira flechas (se arco) |
| 6 | Spawna novos inimigos periodicamente |
| 7 | Move todos os inimigos em direcao ao jogador |
| 8 | Verifica se algum inimigo encostou no jogador (game over) |
| 9 | Verifica se a espada acertou algum inimigo |
| 10 | Move as flechas e atualiza seus rastros |
| 11 | Verifica se alguma flecha acertou algum inimigo |
| 12 | Desenha tudo na tela (jogador, arma, inimigos, flechas, UI) |
| 13 | Atualiza a tela e espera para manter o FPS constante |

### Variaveis de estado do jogo:

```python
fim_jogo = False          # Quando True, sai do loop
arma = "espada"           # Arma atual
pontos = 0                # Pontuacao

# Dificuldade progressiva
velocidade_base_inimigo = 1
aceleracao_por_ponto = 0.05   # Inimigos ficam mais rapidos

# Sistema de spawn
frames_por_spawn = 90         # ~6 segundos entre ondas
inimigos_por_spawn = 1        # Aumenta a cada onda

# Sistema de flechas
cooldown_atual = 0            # Frames ate poder atirar
flechas = []                  # Lista de flechas ativas
flechas_trails = {}           # Rastros das flechas
```

---

## 9. Conceitos de Computacao Grafica

### 9.1. Frames Por Segundo (FPS)

FPS indica quantas vezes a tela e redesenhada por segundo.

```
15 FPS = 15 imagens por segundo

Tempo: |──────|──────|──────|──────|──────|
       Frame1 Frame2 Frame3 Frame4 Frame5

       Cada frame dura ~67 milissegundos (1000ms / 15)
```

**Por que controlar o FPS?**
- Muito rapido: jogo fica impossivel de jogar
- Muito lento: jogo fica travando
- O `relogio.tick(15)` garante exatamente 15 FPS

---

### 9.2. Sistema de Coordenadas

Diferente da matematica tradicional, em jogos o eixo Y e invertido:

```
Matematica:          Jogos/Computacao:
     Y                    (0,0)────► X
     ▲                      │
     │                      │
     │                      ▼
─────┼────► X               Y
     │
```

Ou seja:
- Mover para CIMA = diminuir Y
- Mover para BAIXO = aumentar Y

---

### 9.3. Teorema de Pitagoras

Usado para calcular distancias entre pontos:

```
         B (x2, y2)
         ●
        /│
       / │
      /  │ dy = y2 - y1
     /   │
    /    │
   ●─────┘
   A     dx = x2 - x1
(x1, y1)

Distancia AB = √(dx² + dy²)
```

No codigo: `math.hypot(dx, dy)` faz exatamente isso.

---

### 9.4. Normalizacao de Vetores

Normalizar um vetor e torna-lo com comprimento 1 (vetor unitario).

```
Vetor original: (3, 4)
Comprimento: √(3² + 4²) = √25 = 5

Vetor normalizado: (3/5, 4/5) = (0.6, 0.8)
Comprimento: √(0.6² + 0.8²) = √1 = 1
```

**Utilidade**: Separar DIRECAO de VELOCIDADE.
- Direcao normalizada * velocidade = movimento final

---

### 9.5. Cooldown

Cooldown e um tempo de espera entre acoes.

```
Frame 0:  Atirou! Cooldown = 50
Frame 1:  Cooldown = 49 (nao pode atirar)
Frame 2:  Cooldown = 48 (nao pode atirar)
...
Frame 49: Cooldown = 1 (nao pode atirar)
Frame 50: Cooldown = 0 (PODE ATIRAR!)
```

A cada ponto, o cooldown diminui (o jogador atira mais rapido):
```
0 pontos:  cooldown = 50 frames
10 pontos: cooldown = 46 frames
50 pontos: cooldown = 30 frames
100 pontos: cooldown = 10 frames (quase no minimo)
```

---

### 9.6. Deteccao de Colisao

**Circulo vs Circulo**: Compara distancia com soma dos raios.

**Segmento vs Circulo** (espada vs inimigo):
1. Encontra o ponto do segmento mais proximo do centro do circulo
2. Calcula a distancia ate esse ponto
3. Se distancia < raio, houve colisao

---

### 9.7. Efeitos Visuais com Camadas

Para criar aparencia 3D com formas 2D, desenhamos varias camadas:

```
1. Camada de fundo (sombra/contorno) - maior e mais escura
2. Camada principal - tamanho normal
3. Camada de highlight - menor e mais clara

Resultado: ilusao de volume e luz
```

---

## Resumo Final

O jogo **The Last Resistance** demonstra conceitos fundamentais de:

- **Programacao**: variaveis, funcoes, loops, condicionais, listas, dicionarios
- **Matematica**: vetores, distancias, Pitagoras, normalizacao
- **Computacao Grafica**: sistema de coordenadas, FPS, colisao, camadas visuais
- **Game Design**: dificuldade progressiva, feedback visual, cooldowns

Tudo isso em aproximadamente 300 linhas de codigo Python usando a biblioteca Pygame.
