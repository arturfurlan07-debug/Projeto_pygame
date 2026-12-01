
import pygame

from configuracoes import LARGURA_MAPA
from fases import FASES


def criar_mapa(fase=0):

    dados = FASES[fase]

    # Criar o chão com buracos
    chao = []
    inicio = 0

    for esquerda, direita in dados["buracos"]:

        chao.append(
            pygame.Rect(
                inicio, 500,
                esquerda - inicio, 100
            )
        )

        inicio = direita

    chao.append(
        pygame.Rect(
            inicio, 500,
            LARGURA_MAPA - inicio, 100
        )
    )

    # Criar plataformas
    plataformas = [
        pygame.Rect(*plataforma)
        for plataforma in dados["plataformas"]
    ]

    # Milhos sobre as plataformas
    milhos = []

    for plataforma in plataformas:

        milhos.append(
            pygame.Rect(
                plataforma.centerx - 10,
                plataforma.top - 35,
                20, 25
            )
        )

    # Milhos espalhados pelo chão
    for x in range(200, LARGURA_MAPA - 200, 400):

        milho = pygame.Rect(x, 465, 20, 25)

        tem_chao = any(
            parte.left <= milho.left
            and parte.right >= milho.right
            for parte in chao
        )

        if tem_chao and not any(
            milho.colliderect(plataforma)
            for plataforma in plataformas
        ):
            milhos.append(milho)

    # Criar checkpoints em locais seguros
    checkpoints = []

    for posicao in [1500, 2700]:

        for x in range(posicao, posicao + 400, 10):

            area = pygame.Rect(x - 10, 450, 50, 50)

            tem_chao = any(
                parte.left <= area.left
                and parte.right >= area.right
                for parte in chao
            )

            if tem_chao and not any(
                area.colliderect(plataforma)
                for plataforma in plataformas
            ):

                checkpoints.append(
                    pygame.Rect(x, 400, 30, 100)
                )

                break

    # Bandeira de chegada
    chegada = pygame.Rect(
        LARGURA_MAPA - 100,
        350, 40, 150
    )

    return chao, plataformas, milhos, checkpoints, chegada
