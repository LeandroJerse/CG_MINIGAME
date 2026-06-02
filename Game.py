# Configurações iniciais
import math
import random

import pygame

pygame.init()

pygame.display.set_caption("The Last Resistance")
largura = 1280
altura = 720
tela = pygame.display.set_mode((largura, altura))

# definir as cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
BROWN = (139, 69, 19)

# parametros
tamanho_circulo = 10
tamanho_pixel = 1
velocidade = 15
relogio = pygame.time.Clock()
tamanho_soldado = 20
posicao_inicial = [largura / 2, altura / 2]
posicao_atual = list(posicao_inicial)
velocidade_player = [0, 0]


def gerar_soldado():
    posicao_x = random.randint(0, largura - tamanho_soldado)
    posicao_y = random.randint(0, altura - tamanho_soldado)
    if posicao_atual[0] == posicao_x and posicao_atual[1] == posicao_y:
        return gerar_soldado()
    return posicao_x, posicao_y


def desenhar_soldado_inimigo(posicao_inimigo, tamanho_soldado):
    pygame.draw.circle(
        tela,
        RED,
        [posicao_inimigo[0], posicao_inimigo[1]],
        tamanho_soldado,
    )


def desenhar_player(posicao_inicial, tamanho_soldado):
    pygame.draw.circle(
        tela,
        BLUE,
        [posicao_inicial[0], posicao_inicial[1]],
        tamanho_soldado,
    )


def desenhar_arma(posicao, arma, tamanho_soldado, alvo):
    # vetor do soldado ate o alvo (o mouse)
    dx = alvo[0] - posicao[0]
    dy = alvo[1] - posicao[1]
    distancia = math.hypot(dx, dy)
    # mouse em cima do soldado: nao da pra definir direcao
    if distancia == 0:
        return

    # vetor unitario apontando para o mouse (frente do soldado)
    ux, uy = dx / distancia, dy / distancia
    # vetor perpendicular, para dar largura a arma
    px, py = -uy, ux

    # ponto na borda do soldado, na direcao do mouse
    frente = [posicao[0] + ux * tamanho_soldado, posicao[1] + uy * tamanho_soldado]

    if arma == "espada":
        # lamina: linha da borda do soldado apontando para o mouse
        ponta = [
            frente[0] + ux * tamanho_soldado,
            frente[1] + uy * tamanho_soldado,
        ]
        pygame.draw.line(tela, GRAY, frente, ponta, 3)
    else:  # arco
        # triangulo marrom: base perpendicular e ponta apontando para o mouse
        canto1 = [frente[0] + px * tamanho_soldado, frente[1] + py * tamanho_soldado]
        canto2 = [frente[0] - px * tamanho_soldado, frente[1] - py * tamanho_soldado]
        ponta = [
            frente[0] + ux * tamanho_soldado,
            frente[1] + uy * tamanho_soldado,
        ]
        pygame.draw.polygon(tela, BROWN, [canto1, canto2, ponta], 3)


def houve_colisao(pos_a, pos_b, raio_a, raio_b):
    # distancia entre os centros dos dois circulos
    dx = pos_a[0] - pos_b[0]
    dy = pos_a[1] - pos_b[1]
    distancia = (dx**2 + dy**2) ** 0.5
    # encostou se a distancia for menor que a soma dos raios
    return distancia < raio_a + raio_b


def rodar_jogo():
    fim_jogo = False
    arma = "espada"  # arma inicial do soldado; tecla Z alterna para "arco"

    posicao_inimigo = gerar_soldado()
    while not fim_jogo:

        tela.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                fim_jogo = True

            """ ----------------- Movimentacao do player --------------"""
            # Apertou uma tecla: liga a velocidade naquela direcao
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    velocidade_player[0] = -5
                if event.key == pygame.K_RIGHT:
                    velocidade_player[0] = 5
                if event.key == pygame.K_UP:
                    velocidade_player[1] = -5
                if event.key == pygame.K_DOWN:
                    velocidade_player[1] = 5
                # Z troca de arma: espada <-> arco
                if event.key == pygame.K_z:
                    arma = "arco" if arma == "espada" else "espada"

            # Soltou a tecla: para o movimento naquele eixo
            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    velocidade_player[0] = 0
                if event.key in (pygame.K_UP, pygame.K_DOWN):
                    velocidade_player[1] = 0

        # Passo 3: posicao += velocidade (move o player)
        posicao_atual[0] += velocidade_player[0]
        posicao_atual[1] += velocidade_player[1]
        """ ----------------- Fim da movimentacao do player --------------"""

        # Player encostou no inimigo -> fim de jogo
        if houve_colisao(
            posicao_atual, posicao_inimigo, tamanho_soldado, tamanho_soldado
        ):
            fim_jogo = True

        posicao_mouse = pygame.mouse.get_pos()  # (x, y) atual do cursor

        desenhar_player(posicao_atual, tamanho_soldado)
        desenhar_arma(posicao_atual, arma, tamanho_soldado, posicao_mouse)
        desenhar_soldado_inimigo(posicao_inimigo, tamanho_soldado)

        pygame.display.update()
        relogio.tick(velocidade)

    pygame.quit()


# criar loop

# desenhar os objetos do jogo na tela

# criar a logica de terminar o jogo

rodar_jogo()
