# Configurações iniciais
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

# parametros
tamanho_circulo = 10
tamanho_pixel = 1
velocidade = 15
relogio = pygame.time.Clock()
tamanho_soldado = 20
posicao_inicial = [largura / 2, altura / 2]
posicao_atual = posicao_inicial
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


def rodar_jogo():
    fim_jogo = False

    posicao_inimigo = gerar_soldado()
    while not fim_jogo:

        tela.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                fim_jogo = True
        desenhar_soldado_inimigo(posicao_inimigo, tamanho_soldado)
        pygame.display.update()
        relogio.tick(velocidade)

    pygame.quit()


# criar loop

# desenhar os objetos do jogo na tela

# criar a logica de terminar o jogo

rodar_jogo()
