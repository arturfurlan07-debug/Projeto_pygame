
import pygame

from fases import FASES
from visual import criar_robo


class Inimigo:

    def __init__(
        self, x, y,
        limite_esquerdo,
        limite_direito
    ):

        self.rect = pygame.Rect(x, y, 40, 40)

        self.velocidade = 2
        self.direcao = 1

        self.limite_esquerdo = limite_esquerdo
        self.limite_direito = limite_direito

        self.sprites = [
            criar_robo(i)
            for i in range(3)
        ]


    def atualizar(self, chao, plataformas):

        proxima_posicao = self.rect.move(
            self.velocidade * self.direcao,
            0
        )

        # Verificar limites da patrulha
        if (
            proxima_posicao.left < self.limite_esquerdo
            or proxima_posicao.right > self.limite_direito
        ):

            self.direcao *= -1
            return

        # Verificar obstáculos
        for obstaculo in plataformas:

            if proxima_posicao.colliderect(obstaculo):

                self.direcao *= -1
                return

        # Verificar se existe chão à frente
        if self.direcao > 0:
            frente = proxima_posicao.right - 1

        else:
            frente = proxima_posicao.left

        sensor = pygame.Rect(
            frente,
            proxima_posicao.bottom,
            2,
            5
        )

        existe_chao = any(
            sensor.colliderect(parte)
            for parte in chao + plataformas
        )

        if not existe_chao:

            self.direcao *= -1
            return

        # Movimentação válida
        self.rect = proxima_posicao


    def desenhar(self, tela, camera_x):

        tempo = pygame.time.get_ticks()

        quadro = (
            tempo // 120
        ) % len(self.sprites)

        sprite = self.sprites[quadro]

        if self.direcao < 0:

            sprite = pygame.transform.flip(
                sprite, True, False
            )

        tela.blit(
            sprite,
            self.rect.move(-int(camera_x), 0)
        )


def criar_inimigos(fase=0):

    inimigos = []

    # Aumento gradual da velocidade
    velocidades = [2, 2, 3, 3, 4, 4]

    for dados in FASES[fase]["inimigos"]:

        inimigo = Inimigo(*dados)

        inimigo.velocidade = velocidades[fase]

        inimigos.append(inimigo)

    return inimigos
