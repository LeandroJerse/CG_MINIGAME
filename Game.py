# Configuracoes iniciais
import math
import random

import pygame

pygame.init()

pygame.display.set_caption("The Last Resistance")
largura = 1280
altura = 720
tela = pygame.display.set_mode((largura, altura))

# definir as cores (paleta melhorada)
WHITE = (255, 255, 255)
BLACK = (10, 15, 30)
GRAY = (160, 170, 180)
GRAY_DARK = (80, 90, 100)
GRAY_LIGHT = (200, 210, 220)
RED = (220, 80, 80)
GREEN = (0, 255, 0)
BLUE = (70, 130, 200)
BLUE_DARK = (40, 80, 140)
BLUE_LIGHT = (120, 180, 255)
BROWN = (160, 100, 60)
YELLOW = (255, 220, 80)
YELLOW_GLOW = (255, 240, 150)
GRID_COLOR = (30, 40, 60)

# parametros
tamanho_circulo = 10
tamanho_pixel = 1
velocidade = 15
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 36)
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
    # contorno escuro
    pygame.draw.circle(
        tela,
        (150, 50, 50),
        [int(posicao_inimigo[0]), int(posicao_inimigo[1])],
        tamanho_soldado + 2,
    )
    # corpo principal
    pygame.draw.circle(
        tela,
        RED,
        [int(posicao_inimigo[0]), int(posicao_inimigo[1])],
        tamanho_soldado,
    )
    # highlight
    pygame.draw.circle(
        tela,
        (255, 130, 130),
        [int(posicao_inimigo[0]) - 5, int(posicao_inimigo[1]) - 5],
        tamanho_soldado // 3,
    )


def desenhar_player(posicao_inicial, tamanho_soldado, pulso=0):
    tamanho_com_pulso = tamanho_soldado + int(pulso)
    # contorno escuro
    pygame.draw.circle(
        tela,
        BLUE_DARK,
        [int(posicao_inicial[0]), int(posicao_inicial[1])],
        tamanho_com_pulso + 2,
    )
    # corpo principal
    pygame.draw.circle(
        tela,
        BLUE,
        [int(posicao_inicial[0]), int(posicao_inicial[1])],
        tamanho_com_pulso,
    )
    # highlight
    pygame.draw.circle(
        tela,
        BLUE_LIGHT,
        [int(posicao_inicial[0]) - 5, int(posicao_inicial[1]) - 5],
        tamanho_com_pulso // 3,
    )


def direcao(origem, alvo):
    dx = alvo[0] - origem[0]
    dy = alvo[1] - origem[1]
    distancia = math.hypot(dx, dy)
    if distancia == 0:
        return None
    return dx / distancia, dy / distancia


def desenhar_arma(posicao, arma, tamanho_soldado, alvo):
    u = direcao(posicao, alvo)
    if u is None:
        return

    ux, uy = u
    px, py = -uy, ux

    frente = [posicao[0] + ux * tamanho_soldado, posicao[1] + uy * tamanho_soldado]

    if arma == "espada":
        ponta = [
            frente[0] + ux * tamanho_soldado,
            frente[1] + uy * tamanho_soldado,
        ]
        # efeito metalico: tres linhas sobrepostas
        pygame.draw.line(tela, GRAY_DARK, frente, ponta, 5)
        pygame.draw.line(tela, GRAY, frente, ponta, 3)
        pygame.draw.line(tela, GRAY_LIGHT, frente, ponta, 1)
    else:  # arco
        canto1 = [frente[0] + px * tamanho_soldado, frente[1] + py * tamanho_soldado]
        canto2 = [frente[0] - px * tamanho_soldado, frente[1] - py * tamanho_soldado]
        ponta = [
            frente[0] + ux * tamanho_soldado,
            frente[1] + uy * tamanho_soldado,
        ]
        pygame.draw.polygon(tela, BROWN, [canto1, canto2, ponta], 3)


def houve_colisao(pos_a, pos_b, raio_a, raio_b):
    dx = pos_a[0] - pos_b[0]
    dy = pos_a[1] - pos_b[1]
    distancia = (dx**2 + dy**2) ** 0.5
    return distancia < raio_a + raio_b


def distancia_ponto_segmento(ponto, a, b):
    abx, aby = b[0] - a[0], b[1] - a[1]
    apx, apy = ponto[0] - a[0], ponto[1] - a[1]
    comprimento2 = abx * abx + aby * aby
    if comprimento2 == 0:
        return math.hypot(apx, apy)
    t = max(0, min(1, (apx * abx + apy * aby) / comprimento2))
    proximo_x = a[0] + t * abx
    proximo_y = a[1] + t * aby
    return math.hypot(ponto[0] - proximo_x, ponto[1] - proximo_y)


def espada_acertou(posicao, alvo, tamanho_soldado, inimigo):
    u = direcao(posicao, alvo)
    if u is None:
        return False
    ux, uy = u
    frente = [posicao[0] + ux * tamanho_soldado, posicao[1] + uy * tamanho_soldado]
    ponta = [frente[0] + ux * tamanho_soldado, frente[1] + uy * tamanho_soldado]
    return distancia_ponto_segmento(inimigo, frente, ponta) < tamanho_soldado


def desenhar_flecha(flecha, tamanho_flecha, trail_positions=None):
    # trail (rastro) da flecha
    if trail_positions:
        for i, pos in enumerate(trail_positions):
            alpha = (i + 1) / len(trail_positions)
            tamanho_trail = int(tamanho_flecha * alpha * 0.8)
            if tamanho_trail > 0:
                pygame.draw.circle(tela, YELLOW_GLOW, [int(pos[0]), int(pos[1])], tamanho_trail)
    # brilho/halo
    pygame.draw.circle(tela, YELLOW_GLOW, [int(flecha[0]), int(flecha[1])], tamanho_flecha + 2)
    # flecha principal
    pygame.draw.circle(tela, YELLOW, [int(flecha[0]), int(flecha[1])], tamanho_flecha)


def desenhar_pontos(pontos):
    texto = fonte.render(f"Pontos: {pontos}", True, WHITE)
    tela.blit(texto, [10, 10])


def desenhar_ui_arma(arma):
    nome_arma = "ESPADA" if arma == "espada" else "ARCO"
    texto = fonte.render(f"Arma: {nome_arma}", True, WHITE)
    tela.blit(texto, [10, 50])


def desenhar_cooldown_bar(cooldown_atual, cooldown_max):
    if cooldown_atual > 0:
        pygame.draw.rect(tela, GRAY_DARK, [10, 90, 150, 15])
        progresso = 1 - (cooldown_atual / cooldown_max)
        largura_barra = int(150 * progresso)
        cor_barra = YELLOW if progresso > 0.5 else RED
        pygame.draw.rect(tela, cor_barra, [10, 90, largura_barra, 15])
        pygame.draw.rect(tela, WHITE, [10, 90, 150, 15], 1)


def desenhar_grid():
    tamanho_grid = 50
    for x in range(0, largura, tamanho_grid):
        pygame.draw.line(tela, GRID_COLOR, (x, 0), (x, altura))
    for y in range(0, altura, tamanho_grid):
        pygame.draw.line(tela, GRID_COLOR, (0, y), (largura, y))


def tela_game_over(pontos):
    fonte_grande = pygame.font.SysFont(None, 72)
    fonte_media = pygame.font.SysFont(None, 48)
    fonte_pequena = pygame.font.SysFont(None, 36)

    tela.fill(BLACK)
    desenhar_grid()

    texto_go = fonte_grande.render("GAME OVER", True, RED)
    texto_pontos = fonte_media.render(f"Pontuacao Final: {pontos}", True, WHITE)
    texto_sair = fonte_pequena.render("Pressione qualquer tecla para sair", True, GRAY)

    tela.blit(texto_go, [largura // 2 - texto_go.get_width() // 2, altura // 2 - 80])
    tela.blit(texto_pontos, [largura // 2 - texto_pontos.get_width() // 2, altura // 2])
    tela.blit(texto_sair, [largura // 2 - texto_sair.get_width() // 2, altura // 2 + 60])

    pygame.display.update()

    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                esperando = False
            if event.type == pygame.KEYDOWN:
                esperando = False


def rodar_jogo():
    fim_jogo = False
    arma = "espada"
    pontos = 0

    velocidade_base_inimigo = 1
    aceleracao_por_ponto = 0.05
    velocidade_base_player = 5
    aceleracao_player = 0.03
    frames_por_spawn = 90
    contador_spawn = 0
    inimigos_por_spawn = 1

    velocidade_flecha = 12
    tamanho_flecha = 3
    cooldown_base = 50
    cooldown_minimo = 4
    reducao_cooldown = 0.4
    cooldown_atual = 0
    cooldown_max = cooldown_base
    flechas = []
    flechas_trails = {}

    # efeito de pulso do player
    pulso_contador = 0
    pulso_direcao = 1
    pulso_max = 2

    inimigos = [list(gerar_soldado())]
    flecha_id_counter = 0

    while not fim_jogo:

        tela.fill(BLACK)
        desenhar_grid()

        # atualiza efeito de pulso
        pulso_contador += 0.15 * pulso_direcao
        if pulso_contador >= pulso_max:
            pulso_direcao = -1
        elif pulso_contador <= 0:
            pulso_direcao = 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                fim_jogo = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    velocidade_player[0] = -1
                if event.key == pygame.K_d:
                    velocidade_player[0] = 1
                if event.key == pygame.K_w:
                    velocidade_player[1] = -1
                if event.key == pygame.K_s:
                    velocidade_player[1] = 1
                if event.key == pygame.K_z:
                    arma = "arco" if arma == "espada" else "espada"

            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_a, pygame.K_d):
                    velocidade_player[0] = 0
                if event.key in (pygame.K_w, pygame.K_s):
                    velocidade_player[1] = 0

        velocidade_player_atual = velocidade_base_player + pontos * aceleracao_player
        posicao_atual[0] += velocidade_player[0] * velocidade_player_atual
        posicao_atual[1] += velocidade_player[1] * velocidade_player_atual

        posicao_mouse = pygame.mouse.get_pos()
        mouse_pressionado = pygame.mouse.get_pressed()[0]

        if cooldown_atual > 0:
            cooldown_atual -= 1
        if arma == "arco" and mouse_pressionado and cooldown_atual == 0:
            u = direcao(posicao_atual, posicao_mouse)
            if u is not None:
                fx = posicao_atual[0] + u[0] * tamanho_soldado
                fy = posicao_atual[1] + u[1] * tamanho_soldado
                nova_flecha = [fx, fy, u[0] * velocidade_flecha, u[1] * velocidade_flecha, flecha_id_counter]
                flechas.append(nova_flecha)
                flechas_trails[flecha_id_counter] = []
                flecha_id_counter += 1
                cooldown_max = max(
                    cooldown_minimo, int(cooldown_base - pontos * reducao_cooldown)
                )
                cooldown_atual = cooldown_max

        contador_spawn += 1
        if contador_spawn >= frames_por_spawn:
            for _ in range(inimigos_por_spawn):
                inimigos.append(list(gerar_soldado()))
            inimigos_por_spawn += 1
            contador_spawn = 0

        velocidade_inimigo = velocidade_base_inimigo + pontos * aceleracao_por_ponto

        for inimigo in inimigos:
            u = direcao(inimigo, posicao_atual)
            if u is not None:
                inimigo[0] += u[0] * velocidade_inimigo
                inimigo[1] += u[1] * velocidade_inimigo

        for inimigo in inimigos:
            if houve_colisao(posicao_atual, inimigo, tamanho_soldado, tamanho_soldado):
                fim_jogo = True

        if arma == "espada":
            sobreviventes = []
            for inimigo in inimigos:
                if espada_acertou(
                    posicao_atual, posicao_mouse, tamanho_soldado, inimigo
                ):
                    pontos += 1
                else:
                    sobreviventes.append(inimigo)
            inimigos = sobreviventes

        for flecha in flechas:
            fid = flecha[4]
            if fid in flechas_trails:
                flechas_trails[fid].append([flecha[0], flecha[1]])
                if len(flechas_trails[fid]) > 5:
                    flechas_trails[fid].pop(0)
            flecha[0] += flecha[2]
            flecha[1] += flecha[3]

        flechas_antigas = [f for f in flechas if not (0 <= f[0] <= largura and 0 <= f[1] <= altura)]
        for f in flechas_antigas:
            if f[4] in flechas_trails:
                del flechas_trails[f[4]]
        flechas = [f for f in flechas if 0 <= f[0] <= largura and 0 <= f[1] <= altura]

        flechas_restantes = []
        for flecha in flechas:
            atingido = None
            for inimigo in inimigos:
                if houve_colisao(flecha, inimigo, tamanho_flecha, tamanho_soldado):
                    atingido = inimigo
                    break
            if atingido is not None:
                inimigos.remove(atingido)
                pontos += 1
                if flecha[4] in flechas_trails:
                    del flechas_trails[flecha[4]]
            else:
                flechas_restantes.append(flecha)
        flechas = flechas_restantes

        desenhar_player(posicao_atual, tamanho_soldado, pulso_contador)
        desenhar_arma(posicao_atual, arma, tamanho_soldado, posicao_mouse)
        for inimigo in inimigos:
            desenhar_soldado_inimigo(inimigo, tamanho_soldado)
        for flecha in flechas:
            trail = flechas_trails.get(flecha[4], [])
            desenhar_flecha(flecha, tamanho_flecha, trail)
        desenhar_pontos(pontos)
        desenhar_ui_arma(arma)
        if arma == "arco":
            desenhar_cooldown_bar(cooldown_atual, cooldown_max)

        pygame.display.update()
        relogio.tick(velocidade)

    tela_game_over(pontos)
    pygame.quit()


rodar_jogo()
