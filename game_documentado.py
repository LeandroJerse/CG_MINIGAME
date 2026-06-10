# =============================================================================
# THE LAST RESISTANCE - Jogo de Sobrevivência
# =============================================================================
# Objetivo: Sobreviver o máximo possível eliminando inimigos que te perseguem.
# Controles:
#   - W/A/S/D: Movimentação do jogador
#   - Mouse: Mira a arma na direção do cursor
#   - Clique esquerdo: Atira flechas (quando usando arco)
#   - Z: Alterna entre espada e arco
# =============================================================================

# =============================================================================
# SEÇÃO 1: IMPORTAÇÕES
# =============================================================================
# Bibliotecas são "caixas de ferramentas" prontas que usamos no código.
# Em vez de criar tudo do zero, usamos código que outros programadores já fizeram.

import math  # Biblioteca matemática: funções como raiz quadrada, seno, cosseno
import random  # Biblioteca de aleatoriedade: gerar números aleatórios

import pygame  # Biblioteca de jogos: criar janelas, desenhar, detectar teclas

# =============================================================================
# SEÇÃO 2: INICIALIZAÇÃO DO PYGAME
# =============================================================================
# Antes de usar o pygame, precisamos "ligar" ele. É como ligar um videogame
# antes de jogar.

pygame.init()  # Liga todos os módulos do pygame (som, gráficos, etc.)

# Cria a janela do jogo com título e tamanho específico
pygame.display.set_caption("The Last Resistance")  # Nome que aparece na barra
largura = 1280  # Largura da janela em pixels (pontos na tela)
altura = 720  # Altura da janela em pixels
tela = pygame.display.set_mode((largura, altura))  # Cria a janela propriamente

# =============================================================================
# SEÇÃO 3: DEFINIÇÃO DE CORES
# =============================================================================
# Cores no computador são definidas por 3 números: (Vermelho, Verde, Azul)
# Cada número vai de 0 (nada dessa cor) até 255 (máximo dessa cor)
# Exemplo: (255, 0, 0) = vermelho puro, (0, 255, 0) = verde puro
# Misturando: (255, 255, 0) = amarelo (vermelho + verde)

WHITE = (255, 255, 255)  # Branco: todas as cores no máximo
BLACK = (10, 15, 30)  # Azul muito escuro (fundo do jogo)
GRAY = (160, 170, 180)  # Cinza médio (lâmina da espada)
GRAY_DARK = (80, 90, 100)  # Cinza escuro (sombras e contornos)
GRAY_LIGHT = (200, 210, 220)  # Cinza claro (brilhos e reflexos)
RED = (220, 80, 80)  # Vermelho suave (inimigos)
GREEN = (0, 255, 0)  # Verde puro (não usado atualmente)
BLUE = (70, 130, 200)  # Azul suave (jogador)
BLUE_DARK = (40, 80, 140)  # Azul escuro (contorno do jogador)
BLUE_LIGHT = (120, 180, 255)  # Azul claro (brilho do jogador)
BROWN = (160, 100, 60)  # Marrom (arco)
YELLOW = (255, 220, 80)  # Amarelo (flechas)
YELLOW_GLOW = (255, 240, 150)  # Amarelo claro (brilho das flechas)
GRID_COLOR = (30, 40, 60)  # Azul escuro (linhas do grid de fundo)

# =============================================================================
# SEÇÃO 4: PARÂMETROS GLOBAIS DO JOGO
# =============================================================================
# Variáveis que controlam comportamentos gerais do jogo.
# São "globais" porque podem ser acessadas de qualquer lugar do código.

tamanho_circulo = 10  # Não usado atualmente (sobra de versão antiga)
tamanho_pixel = 1  # Não usado atualmente (sobra de versão antiga)
velocidade = 15  # FPS (Frames Por Segundo) - quantas vezes a tela atualiza por segundo
# 15 FPS = a tela redesenha 15 vezes por segundo
relogio = pygame.time.Clock()  # "Cronômetro" que controla a velocidade do jogo
fonte = pygame.font.SysFont(None, 36)  # Fonte de texto para mostrar pontuação
# None = fonte padrão, 36 = tamanho
tamanho_soldado = 20  # Raio do círculo do jogador e inimigos (em pixels)

# Posição do jogador na tela
# [x, y] onde x = horizontal (0 = esquerda) e y = vertical (0 = topo)
posicao_inicial = [largura / 2, altura / 2]  # Começa no centro da tela
posicao_atual = list(posicao_inicial)  # Cópia que será atualizada durante o jogo
velocidade_player = [0, 0]  # [velocidade_x, velocidade_y]
# 0 = parado, -1 = esquerda/cima, 1 = direita/baixo


# =============================================================================
# SEÇÃO 5: FUNÇÃO PARA GERAR POSIÇÃO ALEATÓRIA DE INIMIGO
# =============================================================================
def gerar_soldado():
    """
    Gera uma posição aleatória para um novo inimigo aparecer.

    Como funciona:
    1. Sorteia um X aleatório entre 0 e a largura da tela
    2. Sorteia um Y aleatório entre 0 e a altura da tela
    3. Se por acaso for exatamente onde o jogador está, tenta de novo
    4. Retorna as coordenadas (x, y)

    Retorna:
        Tupla (x, y) com a posição onde o inimigo vai nascer
    """
    # random.randint(a, b) sorteia um número inteiro entre a e b (inclusive)
    posicao_x = random.randint(0, largura - tamanho_soldado)
    posicao_y = random.randint(0, altura - tamanho_soldado)

    # Verifica se não está exatamente na posição do jogador
    if posicao_atual[0] == posicao_x and posicao_atual[1] == posicao_y:
        return gerar_soldado()  # Recursão: chama a si mesma para tentar de novo

    return posicao_x, posicao_y


# =============================================================================
# SEÇÃO 6: FUNÇÃO PARA DESENHAR INIMIGO
# =============================================================================
def desenhar_soldado_inimigo(posicao_inimigo, tamanho_soldado):
    """
    Desenha um inimigo na tela com efeito visual de profundidade.

    O inimigo é composto por 3 círculos sobrepostos:
    1. Círculo maior escuro (contorno/sombra) - dá sensação de borda
    2. Círculo médio vermelho (corpo principal)
    3. Círculo pequeno claro (reflexo de luz) - dá sensação de volume 3D

    Parâmetros:
        posicao_inimigo: Lista [x, y] com a posição central do inimigo
        tamanho_soldado: Raio do círculo em pixels
    """
    # Camada 1: Contorno escuro (círculo maior, desenhado primeiro, fica "atrás")
    pygame.draw.circle(
        tela,  # Onde desenhar
        (150, 50, 50),  # Cor vermelho escuro
        [int(posicao_inimigo[0]), int(posicao_inimigo[1])],  # Posição central
        tamanho_soldado + 2,  # Raio (2px maior que o corpo)
    )

    # Camada 2: Corpo principal (círculo médio, desenhado por cima do contorno)
    pygame.draw.circle(
        tela,
        RED,  # Cor vermelha definida antes
        [int(posicao_inimigo[0]), int(posicao_inimigo[1])],
        tamanho_soldado,
    )

    # Camada 3: Reflexo de luz (círculo pequeno no canto superior esquerdo)
    # O "-5" desloca para cima e para esquerda, simulando luz vindo dessa direção
    pygame.draw.circle(
        tela,
        (255, 130, 130),  # Rosa claro (luz refletida)
        [int(posicao_inimigo[0]) - 5, int(posicao_inimigo[1]) - 5],
        tamanho_soldado // 3,  # 1/3 do tamanho (// = divisão inteira)
    )


# =============================================================================
# SEÇÃO 7: FUNÇÃO PARA DESENHAR O JOGADOR
# =============================================================================
def desenhar_player(posicao_inicial, tamanho_soldado, pulso=0):
    """
    Desenha o jogador na tela com efeito de "respiração" (pulso).

    Similar ao inimigo, mas em azul e com efeito de pulso que faz
    o jogador parecer "vivo", aumentando e diminuindo levemente de tamanho.

    Parâmetros:
        posicao_inicial: Lista [x, y] com a posição central do jogador
        tamanho_soldado: Raio base do círculo em pixels
        pulso: Valor adicional ao tamanho (varia de 0 a 2 criando animação)
    """
    # Tamanho atual = tamanho base + efeito de pulso
    tamanho_com_pulso = tamanho_soldado + int(pulso)

    # Camada 1: Contorno escuro azul
    pygame.draw.circle(
        tela,
        BLUE_DARK,
        [int(posicao_inicial[0]), int(posicao_inicial[1])],
        tamanho_com_pulso + 2,
    )

    # Camada 2: Corpo principal azul
    pygame.draw.circle(
        tela,
        BLUE,
        [int(posicao_inicial[0]), int(posicao_inicial[1])],
        tamanho_com_pulso,
    )

    # Camada 3: Reflexo de luz azul claro
    pygame.draw.circle(
        tela,
        BLUE_LIGHT,
        [int(posicao_inicial[0]) - 5, int(posicao_inicial[1]) - 5],
        tamanho_com_pulso // 3,
    )


# =============================================================================
# SEÇÃO 8: FUNÇÃO PARA CALCULAR DIREÇÃO ENTRE DOIS PONTOS
# =============================================================================
def direcao(origem, alvo):
    """
    Calcula o vetor unitário (direção normalizada) de um ponto para outro.

    CONCEITO - Vetor Unitário:
    Um vetor é como uma seta que aponta de um lugar para outro.
    Um vetor UNITÁRIO é uma seta com comprimento exatamente 1.
    Ele indica apenas a DIREÇÃO, não a distância.

    Por exemplo: se a origem é (0,0) e o alvo é (10,0), a direção é (1,0).
    Isso significa "vai para a direita". O comprimento 1 permite multiplicar
    pela velocidade desejada depois.

    Parâmetros:
        origem: Ponto de partida [x, y]
        alvo: Ponto de destino [x, y]

    Retorna:
        Tupla (dx, dy) com o vetor unitário, ou None se origem == alvo
    """
    # Calcula a diferença em cada eixo
    dx = alvo[0] - origem[0]  # Diferença horizontal
    dy = alvo[1] - origem[1]  # Diferença vertical

    # Calcula a distância usando Pitágoras: distância = √(dx² + dy²)
    # math.hypot faz exatamente isso
    distancia = math.hypot(dx, dy)

    # Se os pontos são iguais, não há direção definida
    if distancia == 0:
        return None

    # Divide pela distância para normalizar (tornar comprimento = 1)
    return dx / distancia, dy / distancia


# =============================================================================
# SEÇÃO 9: FUNÇÃO PARA DESENHAR A ARMA DO JOGADOR
# =============================================================================
def desenhar_arma(posicao, arma, tamanho_soldado, alvo):
    """
    Desenha a arma atual do jogador apontando para o mouse.

    A arma sempre aponta na direção do cursor do mouse, permitindo
    que o jogador mire nos inimigos.

    ESPADA: Uma linha reta saindo do jogador (efeito metálico com 3 camadas)
    ARCO: Um triângulo marrom apontando para o mouse

    Parâmetros:
        posicao: Posição central do jogador [x, y]
        arma: String "espada" ou "arco"
        tamanho_soldado: Raio do jogador (para calcular onde a arma começa)
        alvo: Posição do mouse [x, y]
    """
    # Calcula a direção do jogador até o mouse
    u = direcao(posicao, alvo)

    # Se o mouse está exatamente sobre o jogador, não dá para definir direção
    if u is None:
        return

    # Desempacota o vetor unitário em componentes x e y
    ux, uy = u

    # Vetor perpendicular (rotacionado 90 graus)
    # Útil para dar largura ao arco
    px, py = -uy, ux

    # Ponto onde a arma começa (na borda do círculo do jogador)
    frente = [posicao[0] + ux * tamanho_soldado, posicao[1] + uy * tamanho_soldado]

    if arma == "espada":
        # A ponta da espada fica a um "tamanho_soldado" de distância da borda
        ponta = [
            frente[0] + ux * tamanho_soldado,
            frente[1] + uy * tamanho_soldado,
        ]

        # Efeito metálico: 3 linhas sobrepostas criando profundidade
        # 1. Sombra (mais grossa, mais escura, desenhada primeiro)
        pygame.draw.line(tela, GRAY_DARK, frente, ponta, 5)
        # 2. Lâmina principal (média)
        pygame.draw.line(tela, GRAY, frente, ponta, 3)
        # 3. Brilho (mais fina, mais clara, desenhada por último)
        pygame.draw.line(tela, GRAY_LIGHT, frente, ponta, 1)

    else:  # arco
        # O arco é um triângulo: base perpendicular + ponta na direção do mouse
        # Usa o vetor perpendicular (px, py) para criar os cantos da base
        canto1 = [frente[0] + px * tamanho_soldado, frente[1] + py * tamanho_soldado]
        canto2 = [frente[0] - px * tamanho_soldado, frente[1] - py * tamanho_soldado]
        ponta = [
            frente[0] + ux * tamanho_soldado,
            frente[1] + uy * tamanho_soldado,
        ]
        # Desenha apenas o contorno do triângulo (último parâmetro = espessura)
        pygame.draw.polygon(tela, BROWN, [canto1, canto2, ponta], 3)


# =============================================================================
# SEÇÃO 10: FUNÇÃO PARA DETECTAR COLISÃO ENTRE CÍRCULOS
# =============================================================================
def houve_colisao(pos_a, pos_b, raio_a, raio_b):
    """
    Verifica se dois círculos estão se tocando (colisão).

    CONCEITO - Colisão de Círculos:
    Dois círculos colidem quando a distância entre seus centros
    é menor que a soma de seus raios.

    Imagine dois balões: eles se tocam quando chegam perto o suficiente
    para que suas bordas encostem.

    Exemplo visual:
        O    O     <- Não colidem (distância > raio1 + raio2)

        OO         <- Colidem (distância < raio1 + raio2)

    Parâmetros:
        pos_a: Centro do primeiro círculo [x, y]
        pos_b: Centro do segundo círculo [x, y]
        raio_a: Raio do primeiro círculo
        raio_b: Raio do segundo círculo

    Retorna:
        True se estão colidindo, False caso contrário
    """
    # Diferença de posição em cada eixo
    dx = pos_a[0] - pos_b[0]
    dy = pos_a[1] - pos_b[1]

    # Distância usando Pitágoras: √(dx² + dy²)
    distancia = (dx**2 + dy**2) ** 0.5  # **0.5 é o mesmo que raiz quadrada

    # Colidem se a distância for menor que a soma dos raios
    return distancia < raio_a + raio_b


# =============================================================================
# SEÇÃO 11: FUNÇÃO PARA CALCULAR DISTÂNCIA PONTO-SEGMENTO
# =============================================================================
def distancia_ponto_segmento(ponto, a, b):
    """
    Calcula a menor distância entre um ponto e um segmento de reta.

    CONCEITO:
    Um segmento de reta é uma linha que vai do ponto A ao ponto B.
    Esta função encontra o ponto mais próximo do segmento e calcula
    a distância até ele.

    Usada para verificar se a espada (que é um segmento) acerta um inimigo.

    Casos:
    1. O ponto mais próximo está ANTES de A: distância até A
    2. O ponto mais próximo está DEPOIS de B: distância até B
    3. O ponto mais próximo está ENTRE A e B: distância perpendicular

    Parâmetros:
        ponto: O ponto a ser testado [x, y]
        a: Início do segmento [x, y]
        b: Fim do segmento [x, y]

    Retorna:
        A menor distância do ponto até o segmento (número float)
    """
    # Vetor do segmento (de A até B)
    abx, aby = b[0] - a[0], b[1] - a[1]

    # Vetor de A até o ponto
    apx, apy = ponto[0] - a[0], ponto[1] - a[1]

    # Comprimento ao quadrado do segmento (evita calcular raiz desnecessária)
    comprimento2 = abx * abx + aby * aby

    # Se A e B são o mesmo ponto, retorna distância até A
    if comprimento2 == 0:
        return math.hypot(apx, apy)

    # "t" representa onde, ao longo do segmento, fica o ponto mais próximo
    # t = 0 significa "em A", t = 1 significa "em B", t = 0.5 significa "no meio"
    # O cálculo usa produto escalar (dot product) para projetar o ponto no segmento
    t = max(0, min(1, (apx * abx + apy * aby) / comprimento2))

    # Calcula as coordenadas do ponto mais próximo no segmento
    proximo_x = a[0] + t * abx
    proximo_y = a[1] + t * aby

    # Retorna a distância até esse ponto
    return math.hypot(ponto[0] - proximo_x, ponto[1] - proximo_y)


# =============================================================================
# SEÇÃO 12: FUNÇÃO PARA VERIFICAR SE ESPADA ACERTOU INIMIGO
# =============================================================================
def espada_acertou(posicao, alvo, tamanho_soldado, inimigo):
    """
    Verifica se a espada do jogador está tocando um inimigo.

    A espada é um segmento de reta que vai da borda do jogador
    até a ponta (na direção do mouse). Se esse segmento passa
    perto o suficiente do centro de um inimigo, considera-se
    que acertou.

    Parâmetros:
        posicao: Posição do jogador [x, y]
        alvo: Posição do mouse [x, y]
        tamanho_soldado: Raio do jogador e dos inimigos
        inimigo: Posição do inimigo [x, y]

    Retorna:
        True se a espada está acertando o inimigo, False caso contrário
    """
    # Calcula direção do jogador para o mouse
    u = direcao(posicao, alvo)
    if u is None:
        return False

    ux, uy = u

    # Início da lâmina (borda do jogador)
    frente = [posicao[0] + ux * tamanho_soldado, posicao[1] + uy * tamanho_soldado]

    # Fim da lâmina (ponta da espada)
    ponta = [frente[0] + ux * tamanho_soldado, frente[1] + uy * tamanho_soldado]

    # Acertou se a lâmina passa a menos de um raio de distância do inimigo
    return distancia_ponto_segmento(inimigo, frente, ponta) < tamanho_soldado


# =============================================================================
# SEÇÃO 13: FUNÇÃO PARA DESENHAR FLECHA
# =============================================================================
def desenhar_flecha(flecha, tamanho_flecha, trail_positions=None):
    """
    Desenha uma flecha na tela com efeito de rastro (trail).

    O trail são círculos menores desenhados nas posições anteriores
    da flecha, criando um efeito visual de movimento.

    Parâmetros:
        flecha: Lista com dados da flecha [x, y, vx, vy, id]
        tamanho_flecha: Raio da flecha em pixels
        trail_positions: Lista de posições anteriores para o rastro
    """
    # Desenha o rastro (se houver)
    if trail_positions:
        for i, pos in enumerate(trail_positions):
            # Alpha vai de 0 a 1, representando a "idade" do rastro
            # Posições mais recentes (maior i) são mais visíveis
            alpha = (i + 1) / len(trail_positions)
            tamanho_trail = int(tamanho_flecha * alpha * 0.8)
            if tamanho_trail > 0:
                pygame.draw.circle(
                    tela, YELLOW_GLOW, [int(pos[0]), int(pos[1])], tamanho_trail
                )

    # Halo brilhante (círculo maior e mais claro por baixo)
    pygame.draw.circle(
        tela, YELLOW_GLOW, [int(flecha[0]), int(flecha[1])], tamanho_flecha + 2
    )

    # Flecha principal (círculo amarelo sólido)
    pygame.draw.circle(tela, YELLOW, [int(flecha[0]), int(flecha[1])], tamanho_flecha)


# =============================================================================
# SEÇÃO 14: FUNÇÕES DE INTERFACE DO USUÁRIO (UI)
# =============================================================================
def desenhar_pontos(pontos):
    """
    Mostra a pontuação atual no canto superior esquerdo da tela.

    Parâmetros:
        pontos: Número inteiro com a pontuação atual
    """
    # render() cria uma imagem (surface) do texto
    texto = fonte.render(f"Pontos: {pontos}", True, WHITE)
    # blit() "cola" a imagem na tela na posição especificada
    tela.blit(texto, [10, 10])


def desenhar_ui_arma(arma):
    """
    Mostra qual arma está equipada no momento.

    Parâmetros:
        arma: String "espada" ou "arco"
    """
    nome_arma = "ESPADA" if arma == "espada" else "ARCO"
    texto = fonte.render(f"Arma: {nome_arma}", True, WHITE)
    tela.blit(texto, [10, 50])


def desenhar_cooldown_bar(cooldown_atual, cooldown_max):
    """
    Mostra uma barra indicando quando o arco pode atirar novamente.

    CONCEITO - Cooldown:
    Cooldown é um tempo de espera entre ações. Após atirar uma flecha,
    o jogador precisa esperar o cooldown acabar para atirar novamente.
    A barra enche conforme o tempo passa, e quando está cheia pode atirar.

    Parâmetros:
        cooldown_atual: Frames restantes até poder atirar
        cooldown_max: Total de frames do cooldown
    """
    if cooldown_atual > 0:
        # Fundo da barra (retângulo cinza escuro)
        pygame.draw.rect(tela, GRAY_DARK, [10, 90, 150, 15])

        # Calcula o progresso (0 = acabou de atirar, 1 = pronto para atirar)
        progresso = 1 - (cooldown_atual / cooldown_max)
        largura_barra = int(150 * progresso)

        # Cor muda conforme o progresso: vermelho se pouco, amarelo se muito
        cor_barra = YELLOW if progresso > 0.5 else RED

        # Barra de progresso (retângulo colorido)
        pygame.draw.rect(tela, cor_barra, [10, 90, largura_barra, 15])

        # Borda da barra (retângulo branco sem preenchimento)
        pygame.draw.rect(tela, WHITE, [10, 90, 150, 15], 1)


# =============================================================================
# SEÇÃO 15: FUNÇÃO PARA DESENHAR O GRID DE FUNDO
# =============================================================================
def desenhar_grid():
    """
    Desenha uma grade no fundo que dá sensação de profundidade e movimento.

    A grade é formada por linhas verticais e horizontais espaçadas
    igualmente (50 pixels entre cada linha).
    """
    tamanho_grid = 50  # Distância entre as linhas em pixels

    # Linhas verticais (de cima para baixo)
    for x in range(0, largura, tamanho_grid):
        pygame.draw.line(tela, GRID_COLOR, (x, 0), (x, altura))

    # Linhas horizontais (da esquerda para direita)
    for y in range(0, altura, tamanho_grid):
        pygame.draw.line(tela, GRID_COLOR, (0, y), (largura, y))


# =============================================================================
# SEÇÃO 16: TELA DE GAME OVER
# =============================================================================
def tela_game_over(pontos):
    """
    Exibe a tela de fim de jogo com a pontuação final.

    Mostra "GAME OVER", a pontuação e aguarda o jogador
    pressionar qualquer tecla para sair.

    Parâmetros:
        pontos: Pontuação final do jogador
    """
    # Cria fontes de diferentes tamanhos
    fonte_grande = pygame.font.SysFont(None, 72)  # Para "GAME OVER"
    fonte_media = pygame.font.SysFont(None, 48)  # Para pontuação
    fonte_pequena = pygame.font.SysFont(None, 36)  # Para instrução

    # Limpa a tela e desenha o grid
    tela.fill(BLACK)
    desenhar_grid()

    # Cria os textos
    texto_go = fonte_grande.render("GAME OVER", True, RED)
    texto_pontos = fonte_media.render(f"Pontuação Final: {pontos}", True, WHITE)
    texto_sair = fonte_pequena.render("Pressione qualquer tecla para sair", True, GRAY)

    # Centraliza os textos na tela
    # get_width() retorna a largura do texto em pixels
    tela.blit(texto_go, [largura // 2 - texto_go.get_width() // 2, altura // 2 - 80])
    tela.blit(texto_pontos, [largura // 2 - texto_pontos.get_width() // 2, altura // 2])
    tela.blit(
        texto_sair, [largura // 2 - texto_sair.get_width() // 2, altura // 2 + 60]
    )

    # Atualiza a tela para mostrar os textos
    pygame.display.update()

    # Loop de espera: fica parado até o jogador pressionar algo
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # Clicou no X da janela
                esperando = False
            if event.type == pygame.KEYDOWN:  # Pressionou qualquer tecla
                esperando = False


# =============================================================================
# SEÇÃO 17: FUNÇÃO PRINCIPAL DO JOGO (GAME LOOP)
# =============================================================================
def rodar_jogo():
    """
    Função principal que executa o jogo.

    CONCEITO - Game Loop:
    Todo jogo funciona em um ciclo infinito (loop) que:
    1. Captura entradas do jogador (teclado, mouse)
    2. Atualiza a lógica do jogo (movimento, colisões, pontos)
    3. Desenha tudo na tela
    4. Espera um pouquinho para manter a velocidade constante
    5. Repete até o jogo acabar
    """

    # =========================================================================
    # VARIÁVEIS DE ESTADO DO JOGO
    # =========================================================================
    fim_jogo = False  # Quando True, o jogo termina
    arma = "espada"  # Arma atual: "espada" ou "arco"
    pontos = 0  # Pontuação do jogador

    # =========================================================================
    # CONFIGURAÇÕES DE DIFICULDADE (balanceamento do jogo)
    # =========================================================================
    velocidade_base_inimigo = 1  # Velocidade inicial dos inimigos (px/frame)
    aceleracao_por_ponto = 0.05  # Quanto cada ponto acelera os inimigos
    velocidade_base_player = 5  # Velocidade inicial do jogador (px/frame)
    aceleracao_player = 0.03  # Quanto cada ponto acelera o jogador
    frames_por_spawn = 90  # Intervalo entre ondas de inimigos (90 frames ≈ 6 segundos)
    contador_spawn = 0  # Conta frames desde o último spawn
    inimigos_por_spawn = 1  # Quantos inimigos nascem por onda (aumenta com o tempo)

    # =========================================================================
    # CONFIGURAÇÕES DAS FLECHAS
    # =========================================================================
    velocidade_flecha = 12  # Velocidade das flechas (px/frame)
    tamanho_flecha = 3  # Raio das flechas (pixels)
    cooldown_base = 50  # Frames de espera entre tiros (inicial)
    cooldown_minimo = 4  # Cooldown mínimo (não pode atirar mais rápido que isso)
    reducao_cooldown = 0.4  # Redução do cooldown por ponto
    cooldown_atual = 0  # Frames restantes até poder atirar
    cooldown_max = cooldown_base  # Cooldown máximo atual (para a barra)
    flechas = []  # Lista de flechas ativas [x, y, vx, vy, id]
    flechas_trails = {}  # Dicionário: id da flecha -> lista de posições do rastro

    # =========================================================================
    # EFEITO DE PULSO DO JOGADOR
    # =========================================================================
    pulso_contador = 0  # Valor atual do pulso (0 a 2)
    pulso_direcao = 1  # Direção: 1 = crescendo, -1 = diminuindo
    pulso_max = 2  # Variação máxima em pixels

    # =========================================================================
    # INIMIGOS
    # =========================================================================
    inimigos = [list(gerar_soldado())]  # Lista de inimigos; começa com 1
    flecha_id_counter = 0  # Contador para dar IDs únicos às flechas

    # =========================================================================
    # GAME LOOP PRINCIPAL
    # =========================================================================
    while not fim_jogo:

        # ---------------------------------------------------------------------
        # PASSO 1: LIMPAR A TELA E DESENHAR O FUNDO
        # ---------------------------------------------------------------------
        tela.fill(BLACK)  # Preenche tudo com a cor de fundo
        desenhar_grid()  # Desenha a grade por cima

        # ---------------------------------------------------------------------
        # PASSO 2: ATUALIZAR EFEITO DE PULSO
        # ---------------------------------------------------------------------
        # O pulso oscila entre 0 e pulso_max, criando efeito de "respiração"
        pulso_contador += 0.15 * pulso_direcao
        if pulso_contador >= pulso_max:
            pulso_direcao = -1  # Começa a diminuir
        elif pulso_contador <= 0:
            pulso_direcao = 1  # Começa a aumentar

        # ---------------------------------------------------------------------
        # PASSO 3: PROCESSAR EVENTOS (teclado, mouse, fechar janela)
        # ---------------------------------------------------------------------
        for event in pygame.event.get():
            # Evento: clicou no X para fechar
            if event.type == pygame.QUIT:
                fim_jogo = True

            # Evento: pressionou uma tecla
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:  # Tecla A: move para esquerda
                    velocidade_player[0] = -1
                if event.key == pygame.K_d:  # Tecla D: move para direita
                    velocidade_player[0] = 1
                if event.key == pygame.K_w:  # Tecla W: move para cima
                    velocidade_player[1] = -1
                if event.key == pygame.K_s:  # Tecla S: move para baixo
                    velocidade_player[1] = 1
                if event.key == pygame.K_z:  # Tecla Z: troca de arma
                    arma = "arco" if arma == "espada" else "espada"

            # Evento: soltou uma tecla
            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_a, pygame.K_d):  # Soltou A ou D
                    velocidade_player[0] = 0  # Para movimento horizontal
                if event.key in (pygame.K_w, pygame.K_s):  # Soltou W ou S
                    velocidade_player[1] = 0  # Para movimento vertical

        # ---------------------------------------------------------------------
        # PASSO 4: MOVER O JOGADOR
        # ---------------------------------------------------------------------
        # Velocidade aumenta levemente conforme ganha pontos
        velocidade_player_atual = velocidade_base_player + pontos * aceleracao_player
        posicao_atual[0] += velocidade_player[0] * velocidade_player_atual
        posicao_atual[1] += velocidade_player[1] * velocidade_player_atual

        # ---------------------------------------------------------------------
        # PASSO 5: VERIFICAR MOUSE E ATIRAR FLECHAS
        # ---------------------------------------------------------------------
        posicao_mouse = pygame.mouse.get_pos()  # Posição atual do cursor
        mouse_pressionado = pygame.mouse.get_pressed()[0]  # Botão esquerdo pressionado?

        # Reduz o cooldown a cada frame
        if cooldown_atual > 0:
            cooldown_atual -= 1

        # Se está com arco, clicando e cooldown zerou: atira!
        if arma == "arco" and mouse_pressionado and cooldown_atual == 0:
            u = direcao(posicao_atual, posicao_mouse)
            if u is not None:
                # Flecha nasce na borda do jogador, na direção do mouse
                fx = posicao_atual[0] + u[0] * tamanho_soldado
                fy = posicao_atual[1] + u[1] * tamanho_soldado

                # Cria a flecha: [x, y, velocidade_x, velocidade_y, id_único]
                nova_flecha = [
                    fx,
                    fy,
                    u[0] * velocidade_flecha,
                    u[1] * velocidade_flecha,
                    flecha_id_counter,
                ]
                flechas.append(nova_flecha)
                flechas_trails[flecha_id_counter] = []  # Inicializa o trail vazio
                flecha_id_counter += 1

                # Calcula novo cooldown (diminui com pontos, mas tem mínimo)
                cooldown_max = max(
                    cooldown_minimo, int(cooldown_base - pontos * reducao_cooldown)
                )
                cooldown_atual = cooldown_max

        # ---------------------------------------------------------------------
        # PASSO 6: SPAWN DE NOVOS INIMIGOS
        # ---------------------------------------------------------------------
        contador_spawn += 1
        if contador_spawn >= frames_por_spawn:
            # Hora de spawnar uma onda de inimigos
            for _ in range(inimigos_por_spawn):
                inimigos.append(list(gerar_soldado()))
            inimigos_por_spawn += 1  # Próxima onda terá mais inimigos
            contador_spawn = 0

        # ---------------------------------------------------------------------
        # PASSO 7: MOVER INIMIGOS (perseguem o jogador)
        # ---------------------------------------------------------------------
        # Velocidade dos inimigos aumenta com a pontuação
        velocidade_inimigo = velocidade_base_inimigo + pontos * aceleracao_por_ponto

        for inimigo in inimigos:
            u = direcao(inimigo, posicao_atual)  # Direção até o jogador
            if u is not None:
                inimigo[0] += u[0] * velocidade_inimigo
                inimigo[1] += u[1] * velocidade_inimigo

        # ---------------------------------------------------------------------
        # PASSO 8: VERIFICAR COLISÃO JOGADOR-INIMIGO (game over)
        # ---------------------------------------------------------------------
        for inimigo in inimigos:
            if houve_colisao(posicao_atual, inimigo, tamanho_soldado, tamanho_soldado):
                fim_jogo = True

        # ---------------------------------------------------------------------
        # PASSO 9: VERIFICAR SE ESPADA ACERTOU INIMIGOS
        # ---------------------------------------------------------------------
        if arma == "espada":
            sobreviventes = []
            for inimigo in inimigos:
                if espada_acertou(
                    posicao_atual, posicao_mouse, tamanho_soldado, inimigo
                ):
                    pontos += 1  # Inimigo morto = +1 ponto
                else:
                    sobreviventes.append(inimigo)
            inimigos = sobreviventes  # Atualiza lista removendo os mortos

        # ---------------------------------------------------------------------
        # PASSO 10: MOVER FLECHAS E ATUALIZAR TRAILS
        # ---------------------------------------------------------------------
        for flecha in flechas:
            # Salva posição atual no trail antes de mover
            fid = flecha[4]  # ID da flecha
            if fid in flechas_trails:
                flechas_trails[fid].append([flecha[0], flecha[1]])
                # Mantém apenas as últimas 5 posições
                if len(flechas_trails[fid]) > 5:
                    flechas_trails[fid].pop(0)

            # Move a flecha
            flecha[0] += flecha[2]  # x += velocidade_x
            flecha[1] += flecha[3]  # y += velocidade_y

        # Remove flechas que saíram da tela
        flechas_antigas = [
            f for f in flechas if not (0 <= f[0] <= largura and 0 <= f[1] <= altura)
        ]
        for f in flechas_antigas:
            if f[4] in flechas_trails:
                del flechas_trails[f[4]]  # Limpa o trail também
        flechas = [f for f in flechas if 0 <= f[0] <= largura and 0 <= f[1] <= altura]

        # ---------------------------------------------------------------------
        # PASSO 11: VERIFICAR SE FLECHAS ACERTARAM INIMIGOS
        # ---------------------------------------------------------------------
        flechas_restantes = []
        for flecha in flechas:
            atingido = None
            for inimigo in inimigos:
                if houve_colisao(flecha, inimigo, tamanho_flecha, tamanho_soldado):
                    atingido = inimigo
                    break

            if atingido is not None:
                inimigos.remove(atingido)  # Remove o inimigo
                pontos += 1  # +1 ponto
                # Limpa o trail da flecha que acertou
                if flecha[4] in flechas_trails:
                    del flechas_trails[flecha[4]]
            else:
                flechas_restantes.append(flecha)  # Flecha continua existindo

        flechas = flechas_restantes

        # ---------------------------------------------------------------------
        # PASSO 12: DESENHAR TUDO NA TELA
        # ---------------------------------------------------------------------
        # Ordem importa: o que é desenhado por último fica "na frente"

        desenhar_player(posicao_atual, tamanho_soldado, pulso_contador)
        desenhar_arma(posicao_atual, arma, tamanho_soldado, posicao_mouse)

        for inimigo in inimigos:
            desenhar_soldado_inimigo(inimigo, tamanho_soldado)

        for flecha in flechas:
            trail = flechas_trails.get(flecha[4], [])
            desenhar_flecha(flecha, tamanho_flecha, trail)

        desenhar_pontos(pontos)
        desenhar_ui_arma(arma)

        # Só mostra barra de cooldown se estiver com o arco
        if arma == "arco":
            desenhar_cooldown_bar(cooldown_atual, cooldown_max)

        # ---------------------------------------------------------------------
        # PASSO 13: ATUALIZAR A TELA E CONTROLAR VELOCIDADE
        # ---------------------------------------------------------------------
        pygame.display.update()  # Mostra tudo que foi desenhado
        relogio.tick(velocidade)  # Espera para manter o FPS constante

    # =========================================================================
    # FIM DO JOGO
    # =========================================================================
    tela_game_over(pontos)  # Mostra tela de game over
    pygame.quit()  # Fecha o pygame corretamente


# =============================================================================
# SEÇÃO 18: PONTO DE ENTRADA DO PROGRAMA
# =============================================================================
# Quando o Python executa este arquivo, ele começa aqui embaixo.
# Tudo acima são definições (funções, variáveis) que ficam prontas para uso.
# A linha abaixo é o que realmente "inicia" o jogo.

rodar_jogo()
