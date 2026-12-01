
import pygame

from configuracoes import LARGURA_MAPA


def criar_mapa():

    # Chão dividido em partes, formando buracos
    chao = [
        pygame.Rect(0, 500, 1000, 100),
        pygame.Rect(1100, 500, 750, 100),
        pygame.Rect(1970, 500, 930, 100),
        pygame.Rect(3030, 500, 970, 100)
    ]

    # Plataformas e obstáculos
    plataformas = [
        pygame.Rect(300, 420, 150, 20),
        pygame.Rect(520, 340, 150, 20),
        pygame.Rect(740, 420, 150, 20),

        pygame.Rect(1200, 440, 80, 60),
        pygame.Rect(1450, 410, 100, 90),
        pygame.Rect(1600, 420, 180, 20),

        pygame.Rect(1900, 420, 150, 20),
        pygame.Rect(2120, 340, 150, 20),
        pygame.Rect(2340, 260, 150, 20),
        pygame.Rect(2560, 340, 150, 20),
        pygame.Rect(2780, 420, 120, 20),

        pygame.Rect(3100, 460, 100, 40),
        pygame.Rect(3200, 420, 100, 80),
        pygame.Rect(3300, 380, 100, 120),
        pygame.Rect(3400, 340, 100, 160)
    ]

    # Milhos coletáveis
    posicoes_milhos = [
        (200, 465),
        (350, 385),
        (570, 305),
        (790, 385),
        (1040, 380),
        (1230, 405),
        (1490, 375),
        (1650, 385),
        (1950, 385),
        (2170, 305),
        (2390, 225),
        (2610, 305),
        (2830, 385),
        (3440, 305),
        (3750, 465)
    ]

    milhos = []

    for x, y in posicoes_milhos:
        milhos.append(pygame.Rect(x, y, 20, 25))

    # Pontos de salvamento
    checkpoints = [
        pygame.Rect(1555, 400, 30, 100),
        pygame.Rect(2700, 400, 30, 100)
    ]

    # Bandeira de chegada
    chegada = pygame.Rect(
        LARGURA_MAPA - 100, 350, 40, 150
    )

    return chao, plataformas, milhos, checkpoints, chegada
