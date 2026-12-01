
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


def criar_inimigos():

    return [
        Inimigo(500, 460, 480, 700),
        Inimigo(950, 460, 900, 1080),
        Inimigo(1250, 460, 1200, 1330),
        Inimigo(1800, 460, 1790, 2000),
        Inimigo(2160, 300, 2120, 2270),
        Inimigo(2380, 220, 2340, 2490),
        Inimigo(2900, 460, 2850, 3080),
        Inimigo(3650, 460, 3550, 3900)
    ]
