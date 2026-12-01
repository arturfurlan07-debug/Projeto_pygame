
import pygame
import math

from array import array


class Sons:

    def __init__(self):

        self.efeitos = {}
        self.ativo = False

        try:

            if not pygame.mixer.get_init():
                pygame.mixer.init(44100, -16, 2)

            frequencia, formato, canais = pygame.mixer.get_init()

            if formato != -16:
                return

            self.ativo = True

            self.efeitos = {
                "pulo": self.criar_som(350, 750, 0.15),
                "milho": self.criar_som(900, 1400, 0.12),
                "inimigo": self.criar_som(300, 100, 0.20),
                "dano": self.criar_som(250, 60, 0.30),
                "checkpoint": self.criar_som(500, 1100, 0.35),
                "vitoria": self.criar_som(400, 1200, 0.75),
                "derrota": self.criar_som(400, 80, 0.75),
                "menu": self.criar_som(500, 700, 0.08)
            }

        except pygame.error:

            self.ativo = False
            print("Audio indisponivel. Jogo sem som.")

    def criar_som(self, inicio, fim, duracao):

        taxa, formato, canais = pygame.mixer.get_init()

        amostras = int(taxa * duracao)

        dados = array("h")

        fase = 0

        for i in range(amostras):

            progresso = i / amostras

            frequencia = inicio + (fim - inicio) * progresso

            fase += 2 * math.pi * frequencia / taxa

            volume = 5000 * (1 - progresso)

            valor = int(math.sin(fase) * volume)

            for _ in range(canais):
                dados.append(valor)

        return pygame.mixer.Sound(
            buffer=dados.tobytes()
        )

    def tocar(self, nome):

        if self.ativo and nome in self.efeitos:

            self.efeitos[nome].play()
