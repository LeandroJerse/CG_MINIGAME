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


def direcao(origem, alvo):
    # vetor unitario (comprimento 1) de origem ate alvo; None se for o mesmo ponto
    dx = alvo[0] - origem[0]
    dy = alvo[1] - origem[1]
    distancia = math.hypot(dx, dy)
    if distancia == 0:
        return None
    return dx / distancia, dy / distancia


def desenhar_arma(posicao, arma, tamanho_soldado, alvo):
    u = direcao(posicao, alvo)
    # mouse em cima do soldado: nao da pra definir direcao
    if u is None:
        return

    # vetor unitario apontando para o mouse (frente do soldado)
    ux, uy = u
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


def distancia_ponto_segmento(ponto, a, b):
    # menor distancia entre um ponto e o segmento de reta a->b
    abx, aby = b[0] - a[0], b[1] - a[1]
    apx, apy = ponto[0] - a[0], ponto[1] - a[1]
    comprimento2 = abx * abx + aby * aby
    if comprimento2 == 0:
        return math.hypot(apx, apy)  # a e b sao o mesmo ponto
    # t = onde, ao longo do segmento, fica o ponto mais proximo (preso entre 0 e 1)
    t = max(0, min(1, (apx * abx + apy * aby) / comprimento2))
    proximo_x = a[0] + t * abx
    proximo_y = a[1] + t * aby
    return math.hypot(ponto[0] - proximo_x, ponto[1] - proximo_y)


def espada_acertou(posicao, alvo, tamanho_soldado, inimigo):
    u = direcao(posicao, alvo)
    if u is None:
        return False
    ux, uy = u
    # lamina: vai da borda do soldado (frente) ate a ponta, na direcao do mouse
    frente = [posicao[0] + ux * tamanho_soldado, posicao[1] + uy * tamanho_soldado]
    ponta = [frente[0] + ux * tamanho_soldado, frente[1] + uy * tamanho_soldado]
    # acertou se a lamina passa a menos de um raio do centro do inimigo
    return distancia_ponto_segmento(inimigo, frente, ponta) < tamanho_soldado


def desenhar_flecha(flecha, tamanho_flecha):
    pygame.draw.circle(tela, WHITE, [flecha[0], flecha[1]], tamanho_flecha)


def desenhar_pontos(pontos):
    texto = fonte.render(f"Pontos: {pontos}", True, WHITE)
    tela.blit(texto, [10, 10])


def rodar_jogo():
    fim_jogo = False
    arma = "espada"  # arma inicial do soldado; tecla Z alterna para "arco"
    pontos = 0

    velocidade_base_inimigo = 1  # velocidade inicial de perseguicao (px por frame)
    aceleracao_por_ponto = 0.05  # quanto cada ponto acelera os inimigos
    velocidade_base_player = 5  # velocidade inicial do player (px por frame)
    aceleracao_player = 0.03  # player acelera menos que os inimigos
    frames_por_spawn = 90  # a ~15 fps, nasce um lote a cada ~6 segundos
    contador_spawn = 0
    inimigos_por_spawn = 1  # tamanho do lote; cresce +1 a cada spawn

    velocidade_flecha = 12  # px por frame da flecha
    tamanho_flecha = 3  # raio da flecha (pixel) para desenho e colisao
    cooldown_base = 50  # frames de espera entre tiros (sem pontos)
    cooldown_minimo = 4  # nunca atira mais rapido que isso
    reducao_cooldown = 0.4  # cada ponto reduz o cooldown (em frames)
    cooldown_atual = 0  # frames restantes ate poder atirar de novo
    flechas = []  # cada flecha: [x, y, vx, vy]

    inimigos = [list(gerar_soldado())]  # comeca com 1 inimigo
    while not fim_jogo:

        tela.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                fim_jogo = True

            """ ----------------- Movimentacao do player --------------"""
            # Apertou uma tecla: liga a velocidade naquela direcao
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    velocidade_player[0] = -1
                if event.key == pygame.K_d:
                    velocidade_player[0] = 1
                if event.key == pygame.K_w:
                    velocidade_player[1] = -1
                if event.key == pygame.K_s:
                    velocidade_player[1] = 1
                # Z troca de arma: espada <-> arco
                if event.key == pygame.K_z:
                    arma = "arco" if arma == "espada" else "espada"

            # Soltou a tecla: para o movimento naquele eixo
            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_a, pygame.K_d):
                    velocidade_player[0] = 0
                if event.key in (pygame.K_w, pygame.K_s):
                    velocidade_player[1] = 0

        # Passo 3: posicao += direcao * velocidade (que cresce com os pontos)
        velocidade_player_atual = velocidade_base_player + pontos * aceleracao_player
        posicao_atual[0] += velocidade_player[0] * velocidade_player_atual
        posicao_atual[1] += velocidade_player[1] * velocidade_player_atual
        """ ----------------- Fim da movimentacao do player --------------"""

        posicao_mouse = pygame.mouse.get_pos()  # (x, y) atual do cursor
        mouse_pressionado = pygame.mouse.get_pressed()[0]  # botao esquerdo

        # Tiro com arco: respeita cooldown, que diminui conforme os pontos sobem
        if cooldown_atual > 0:
            cooldown_atual -= 1
        if arma == "arco" and mouse_pressionado and cooldown_atual == 0:
            u = direcao(posicao_atual, posicao_mouse)
            if u is not None:
                # nasce na frente do soldado, voando na direcao do mouse
                fx = posicao_atual[0] + u[0] * tamanho_soldado
                fy = posicao_atual[1] + u[1] * tamanho_soldado
                flechas.append(
                    [fx, fy, u[0] * velocidade_flecha, u[1] * velocidade_flecha]
                )
                # mais pontos -> menos cooldown (com um piso minimo)
                cooldown_atual = max(
                    cooldown_minimo, int(cooldown_base - pontos * reducao_cooldown)
                )

        # Spawn: a cada X frames nasce um lote; o lote cresce +1 a cada vez
        contador_spawn += 1
        if contador_spawn >= frames_por_spawn:
            for _ in range(inimigos_por_spawn):
                inimigos.append(list(gerar_soldado()))
            inimigos_por_spawn += 1
            contador_spawn = 0

        # Inimigos aceleram ligeiramente conforme a pontuacao sobe
        velocidade_inimigo = velocidade_base_inimigo + pontos * aceleracao_por_ponto

        # Cada inimigo anda em direcao ao player
        for inimigo in inimigos:
            u = direcao(inimigo, posicao_atual)
            if u is not None:
                inimigo[0] += u[0] * velocidade_inimigo
                inimigo[1] += u[1] * velocidade_inimigo

        # Player encostou em algum inimigo -> fim de jogo
        for inimigo in inimigos:
            if houve_colisao(posicao_atual, inimigo, tamanho_soldado, tamanho_soldado):
                fim_jogo = True

        # Espada acerta inimigos -> eles "morrem" e cada um vale +1 ponto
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

        # Move as flechas e descarta as que sairam da tela
        for flecha in flechas:
            flecha[0] += flecha[2]
            flecha[1] += flecha[3]
        flechas = [f for f in flechas if 0 <= f[0] <= largura and 0 <= f[1] <= altura]

        # Flecha acerta inimigo -> ambos somem e vale +1 ponto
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
            else:
                flechas_restantes.append(flecha)
        flechas = flechas_restantes

        desenhar_player(posicao_atual, tamanho_soldado)
        desenhar_arma(posicao_atual, arma, tamanho_soldado, posicao_mouse)
        for inimigo in inimigos:
            desenhar_soldado_inimigo(inimigo, tamanho_soldado)
        for flecha in flechas:
            desenhar_flecha(flecha, tamanho_flecha)
        desenhar_pontos(pontos)

        pygame.display.update()
        relogio.tick(velocidade)

    pygame.quit()


# criar loop

# desenhar os objetos do jogo na tela

# criar a logica de terminar o jogo

rodar_jogo()
