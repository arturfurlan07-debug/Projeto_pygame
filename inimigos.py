
import pygame
import math

from fases import FASES
from visual import criar_robo


class Inimigo:

    def __init__(
        self, x, y,
        limite_esquerdo,
        limite_direito,
        tipo="normal"
    ):

        self.tipo = tipo
        self.rect = pygame.Rect(x, y, 40, 40)

        self.velocidade = 2
        self.direcao = 1

        self.limite_esquerdo = limite_esquerdo
        self.limite_direito = limite_direito

        if self.tipo == "veloz":

            self.rect.size = (32, 32)
            self.rect.bottom = y + 40

        elif self.tipo == "voador":

            self.rect.y = 370

        self.altura_base = self.rect.y
        self.tempo_voo = 0

        self.sprites = [
            criar_robo(i, self.tipo)
            for i in range(3)
        ]


    def atualizar(self, chao, plataformas):

        deslocamento = self.velocidade * self.direcao

        proxima_posicao = self.rect.move(
            deslocamento, 0
        )

        # Limites da patrulha
        if (
            proxima_posicao.left < self.limite_esquerdo
            or proxima_posicao.right > self.limite_direito
        ):

            self.direcao *= -1
            return

        # Movimento dos robos voadores
        if self.tipo == "voador":

            self.tempo_voo += 1

            proxima_posicao.y = (
                self.altura_base
                + int(math.sin(self.tempo_voo * 0.05) * 12)
            )

            if any(
                proxima_posicao.colliderect(obstaculo)
                for obstaculo in plataformas
            ):

                self.direcao *= -1
                return

            self.rect = proxima_posicao
            return

        # Verificar obstaculos terrestres
        for obstaculo in plataformas:

            if proxima_posicao.colliderect(obstaculo):

                self.direcao *= -1
                return

        # Verificar se existe chao a frente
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

        self.rect = proxima_posicao


    def desenhar(self, tela, camera_x):

        tempo = pygame.time.get_ticks()

        intervalo = 120

        if self.tipo == "veloz":
            intervalo = 70

        elif self.tipo == "voador":
            intervalo = 60

        quadro = (
            tempo // intervalo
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

    velocidades = [2, 2, 3, 3, 4, 4]

    for dados in FASES[fase]["inimigos"]:

        inimigo = Inimigo(*dados)

        inimigo.velocidade = velocidades[fase]

        if inimigo.tipo == "veloz":

            inimigo.velocidade += 2

        elif inimigo.tipo == "voador":

            inimigo.velocidade = 2

        inimigos.append(inimigo)

    return inimigos
