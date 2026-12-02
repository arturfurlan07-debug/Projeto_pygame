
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
    
    # Trilha sonora original do jogo
    def criar_musica(self):

        taxa, formato, canais = pygame.mixer.get_init()

        notas = {
            "C": 261.63,
            "D": 293.66,
            "E": 329.63,
            "F": 349.23,
            "G": 392.00,
            "A": 440.00,
            "B": 493.88,
            "C5": 523.25,
            "D5": 587.33,
            "E5": 659.25,
            "-": 0
        }

        melodia = [
            # Primeira parte
            "C", "E", "G", "E",
            "C5", "G", "E", "-",

            "D", "F", "A", "F",
            "D5", "A", "F", "-",

            "E", "G", "B", "G",
            "E5", "B", "G", "-",

            "F", "A", "C5", "A",
            "G", "E", "D", "-",

            # Segunda parte
            "G", "C5", "E5", "C5",
            "G", "E", "G", "-",

            "A", "D5", "F", "A",
            "D5", "C5", "A", "-",

            "E", "G", "C5", "G",
            "E", "D", "E", "G",

            "F", "D", "G", "B",
            "C5", "G", "C", "-"
        ]

        baixos = [
            "C", "D", "E", "F",
            "C", "D", "C", "G"
        ]

        duracao = 0.24
        amostras = int(taxa * duracao)

        dados = array("h")

        for indice, nota in enumerate(melodia):

            frequencia = notas[nota]

            baixo = notas[baixos[indice // 8]] / 2

            for i in range(amostras):

                t = i / taxa
                progresso = i / amostras

                # Suavizar inicio e final da nota
                envelope = min(
                    1,
                    progresso * 20,
                    (1 - progresso) * 5
                )

                # Melodia principal
                principal = 0

                if frequencia > 0:

                    principal = (
                        math.sin(
                            2 * math.pi * frequencia * t
                        ) * 3500
                    )

                    principal += (
                        math.sin(
                            4 * math.pi * frequencia * t
                        ) * 700
                    )

                # Acompanhamento grave
                acompanhamento = (
                    math.sin(
                        2 * math.pi * baixo * t
                    ) * 1500
                )

                # Batida ritmica
                batida = 0

                if indice % 2 == 0:

                    batida = (
                        math.sin(2 * math.pi * 90 * t)
                        * 1800
                        * math.exp(-t * 35)
                    )

                valor = int(
                    (principal + acompanhamento)
                    * envelope
                    + batida
                )

                for _ in range(canais):

                    dados.append(valor)

        musica = pygame.mixer.Sound(
            buffer=dados.tobytes()
        )

        musica.set_volume(0.12)

        return musica


    # Iniciar musica em repeticao
    def iniciar_musica(self):

        if not self.ativo:
            return

        self.volume_musica = 0.12
        self.musica_mutada = False

        self.musica = self.criar_musica()

        self.musica.set_volume(self.volume_musica)

        self.canal_musica = self.musica.play(
            loops=-1
        )


    # Ativar ou desativar musica
    def alternar_musica(self):

        if not self.ativo:
            return

        self.musica_mutada = not self.musica_mutada

        if self.musica_mutada:

            self.musica.set_volume(0)

        else:

            self.musica.set_volume(self.volume_musica)


    # Ajustar volume da musica
    def ajustar_volume(self, quantidade):

        if not self.ativo:
            return

        self.volume_musica = round(
            max(
                0.0,
                min(1.0, self.volume_musica + quantidade)
            ),
            2
        )

        self.musica_mutada = False

        self.musica.set_volume(self.volume_musica)

        print(
            f"Volume da musica: "
            f"{int(self.volume_musica * 100)}%"
        )
    def obter_volume(self):

        if not self.ativo or self.musica_mutada:
            return 0

        return round(self.volume_musica * 100)