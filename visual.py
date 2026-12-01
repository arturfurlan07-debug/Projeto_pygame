
import pygame
import math

from configuracoes import LARGURA, ALTURA


# Criar sprite do galo em pixel art
def criar_galo(quadro=0, estado="parado"):

    sprite = pygame.Surface((32, 32), pygame.SRCALPHA)

        # Movimento da cauda
    oscilacao = 0

    if estado == "parado":
        oscilacao = quadro % 3 - 1

    pygame.draw.polygon(sprite, (20, 25, 30), [
        (12, 19),
        (2, 6 + oscilacao),
        (2, 17),
        (6, 23),
        (13, 25)
    ])

    pygame.draw.polygon(sprite, (40, 65, 65), [
        (10, 20),
        (5, 4 + oscilacao),
        (9, 7),
        (15, 21)
    ])
    # Corpo
    pygame.draw.ellipse(
        sprite, (28, 30, 35), (8, 13, 20, 14)
    )

    # Asa
    pygame.draw.ellipse(
        sprite, (65, 65, 65), (10, 16, 12, 8)
    )

    # Pescoço
    pygame.draw.polygon(sprite, (200, 110, 25), [
        (18, 8), (27, 8), (27, 19),
        (18, 22), (15, 17)
    ])

    pygame.draw.polygon(sprite, (245, 175, 45), [
        (19, 9), (24, 9), (22, 17),
        (18, 19)
    ])

    # Cabeça
    pygame.draw.rect(
        sprite, (205, 125, 35), (20, 5, 9, 8)
    )

    # Crista
    pygame.draw.rect(sprite, (210, 30, 35), (20, 2, 9, 4))
    pygame.draw.rect(sprite, (230, 40, 40), (21, 0, 2, 5))
    pygame.draw.rect(sprite, (230, 40, 40), (25, 0, 2, 5))

    # Bico
    pygame.draw.polygon(sprite, (240, 190, 45), [
        (29, 7), (32, 10), (29, 12)
    ])

    # Barbela
    pygame.draw.rect(sprite, (200, 30, 30), (27, 12, 3, 5))

    # Olho
    pygame.draw.rect(sprite, (255, 255, 255), (25, 6, 3, 3))
    pygame.draw.rect(sprite, (0, 0, 0), (26, 7, 2, 2))

       # Animação das patas
    cor_patas = (210, 155, 45)

    if estado == "andando":

        deslocamentos = [-3, 0, 3, 0]
        passo = deslocamentos[quadro % 4]

        pygame.draw.line(
            sprite, cor_patas,
            (14, 25), (14 + passo, 30), 2
        )

        pygame.draw.line(
            sprite, cor_patas,
            (23, 25), (23 - passo, 30), 2
        )

        pygame.draw.rect(
            sprite, cor_patas,
            (13 + passo, 30, 5, 2)
        )

        pygame.draw.rect(
            sprite, cor_patas,
            (22 - passo, 30, 5, 2)
        )

    elif estado == "pulando":

        pygame.draw.line(
            sprite, cor_patas,
            (14, 25), (17, 28), 2
        )

        pygame.draw.line(
            sprite, cor_patas,
            (23, 25), (26, 28), 2
        )

    else:

        pygame.draw.rect(
            sprite, cor_patas, (13, 25, 2, 6)
        )

        pygame.draw.rect(
            sprite, cor_patas, (22, 25, 2, 6)
        )

        pygame.draw.rect(
            sprite, cor_patas, (13, 30, 5, 2)
        )

        pygame.draw.rect(
            sprite, cor_patas, (22, 30, 5, 2)
        )
    return pygame.transform.scale(sprite, (64, 64))


# Criar sprite do robô
def criar_robo(quadro=0):

    sprite = pygame.Surface((24, 24), pygame.SRCALPHA)

    # Cabeça metálica
    pygame.draw.rect(sprite, (45, 50, 65), (3, 3, 18, 16))
    pygame.draw.rect(sprite, (130, 145, 155), (5, 5, 14, 12))

    # Visor
    pygame.draw.rect(sprite, (20, 25, 35), (6, 7, 12, 6))

    # Olhos piscando
    cor_olhos = (255, 40, 40)

    if quadro == 2:
        cor_olhos = (150, 20, 20)

    pygame.draw.rect(sprite, cor_olhos, (7, 8, 3, 3))
    pygame.draw.rect(sprite, cor_olhos, (14, 8, 3, 3))

    # Antena
    pygame.draw.rect(sprite, (70, 75, 85), (11, 0, 2, 4))
    pygame.draw.rect(sprite, (255, 60, 60), (10, 0, 4, 2))

    # Rodas animadas
    pygame.draw.rect(sprite, (25, 25, 30), (4, 19, 6, 5))
    pygame.draw.rect(sprite, (25, 25, 30), (14, 19, 6, 5))

    deslocamento = quadro % 3

    pygame.draw.rect(
        sprite, (130, 130, 140),
        (5 + deslocamento, 20, 2, 3)
    )

    pygame.draw.rect(
        sprite, (130, 130, 140),
        (15 + deslocamento, 20, 2, 3)
    )

    return pygame.transform.scale(sprite, (40, 40))


# Criar sprite do milho
def criar_milho():

    sprite = pygame.Surface((16, 20), pygame.SRCALPHA)

    pygame.draw.ellipse(sprite, (180, 110, 15), (4, 0, 9, 18))
    pygame.draw.ellipse(sprite, (255, 210, 40), (5, 1, 7, 15))

    # Grãos
    for y in range(3, 15, 3):

        for x in range(6, 12, 3):

            pygame.draw.rect(
                sprite, (255, 235, 100),
                (x, y, 2, 2)
            )

    # Folhas
    pygame.draw.polygon(sprite, (40, 140, 60), [
        (1, 7), (5, 18), (9, 19), (7, 11)
    ])

    pygame.draw.polygon(sprite, (65, 180, 70), [
        (15, 7), (12, 18), (8, 19), (10, 11)
    ])

    return pygame.transform.scale(sprite, (20, 25))


# Desenhar fundo inspirado nos corredores da Fatec
def desenhar_fundo(tela, camera_x):

    tela.fill((220, 220, 225))

    # Paredes
    pygame.draw.rect(
        tela, (235, 230, 220),
        (0, 80, LARGURA, 420)
    )

    # Faixa roxa
    pygame.draw.rect(
        tela, (95, 55, 140),
        (0, 320, LARGURA, 180)
    )

    # Teto
    pygame.draw.rect(
        tela, (180, 185, 195),
        (0, 0, LARGURA, 80)
    )

    # Movimento do fundo mais lento que a câmera
    deslocamento = int(camera_x * 0.5) % 320

    for x in range(-320, LARGURA + 320, 320):

        posicao_x = x - deslocamento

        # Moldura das portas de vidro
        pygame.draw.rect(
            tela, (75, 80, 90),
            (posicao_x + 40, 140, 190, 320)
        )

        # Vidro
        pygame.draw.rect(
            tela, (140, 190, 205),
            (posicao_x + 48, 148, 174, 304)
        )

        # Divisão da porta
        pygame.draw.rect(
            tela, (80, 85, 95),
            (posicao_x + 130, 148, 8, 304)
        )

        # Reflexo no vidro
        pygame.draw.polygon(tela, (185, 220, 230), [
            (posicao_x + 55, 160),
            (posicao_x + 90, 160),
            (posicao_x + 55, 300)
        ])

        # Iluminação do teto
        pygame.draw.rect(
            tela, (250, 250, 230),
            (posicao_x + 70, 30, 150, 12)
        )

        # Banco azul
        pygame.draw.rect(
            tela, (40, 95, 170),
            (posicao_x + 240, 410, 70, 15)
        )

        pygame.draw.rect(
            tela, (75, 75, 80),
            (posicao_x + 248, 425, 6, 30)
        )

        pygame.draw.rect(
            tela, (75, 75, 80),
            (posicao_x + 295, 425, 6, 30)
        )

    # Fundo dos buracos
    pygame.draw.rect(
        tela, (25, 25, 35),
        (0, 500, LARGURA, ALTURA - 500)
    )


# Desenhar chão com textura
def desenhar_chao(tela, rect, camera_x):

    desenho = rect.move(-camera_x, 0)

    pygame.draw.rect(tela, (105, 110, 120), desenho)

    pygame.draw.rect(tela, (185, 185, 190), (
        desenho.x, desenho.y,
        desenho.width, 10
    ))

    for x in range(desenho.left, desenho.right, 50):

        pygame.draw.line(
            tela, (75, 80, 90),
            (x, desenho.y + 10),
            (x, desenho.bottom)
        )

    pygame.draw.line(
        tela, (75, 80, 90),
        (desenho.left, desenho.y + 55),
        (desenho.right, desenho.y + 55)
    )


# Desenhar plataformas com textura
def desenhar_plataforma(tela, rect, camera_x):

    desenho = rect.move(-camera_x, 0)

    pygame.draw.rect(tela, (75, 80, 95), desenho)

    pygame.draw.rect(tela, (160, 165, 180), (
        desenho.x, desenho.y,
        desenho.width, 6
    ))

    pygame.draw.rect(tela, (45, 50, 65), desenho, 2)

    for x in range(desenho.left + 40, desenho.right, 40):

        pygame.draw.line(
            tela, (45, 50, 65),
            (x, desenho.top + 6),
            (x, desenho.bottom)
        )

# Animação dos milhos
def desenhar_milho(tela, sprite, milho, camera_x, tempo):

    oscilacao = math.sin(tempo / 200 + milho.x) * 4

    tela.blit(
        sprite,
        (
            milho.x - camera_x,
            milho.y + round(oscilacao)
        )
    )