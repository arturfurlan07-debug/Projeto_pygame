from fases import FASES
import pygame

from visual import criar_robo


class Inimigo:

    def __init__(self, x, y, limite_esquerdo, limite_direito):

        self.rect = pygame.Rect(x, y, 40, 40)

        self.velocidade = 2
        self.direcao = 1

        self.limite_esquerdo = limite_esquerdo
        self.limite_direito = limite_direito

        # Quadros de animação
        self.sprites = [
            criar_robo(i) for i in range(3)
        ]

    def atualizar(self):

        self.rect.x += self.velocidade * self.direcao

        if self.rect.left <= self.limite_esquerdo:

            self.rect.left = self.limite_esquerdo
            self.direcao = 1

        elif self.rect.right >= self.limite_direito:

            self.rect.right = self.limite_direito
            self.direcao = -1

    def desenhar(self, tela, camera_x):

        tempo = pygame.time.get_ticks()

        quadro = (tempo // 120) % len(self.sprites)

        sprite = self.sprites[quadro]

        if self.direcao < 0:

            sprite = pygame.transform.flip(
                sprite, True, False
            )

        tela.blit(
            sprite,
            self.rect.move(-camera_x, 0)
        )


def criar_inimigos(fase=0):

    return [
        Inimigo(*dados)
        for dados in FASES[fase]["inimigos"]
    ]