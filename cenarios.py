
import pygame

from configuracoes import LARGURA, ALTURA


# Cores
CINZA = (105, 110, 120)
PRETO = (35, 35, 45)
ROXO = (95, 55, 140)
AMARELO = (225, 185, 50)
MADEIRA = (145, 100, 65)
VIDRO = (140, 190, 205)
BRANCO = (240, 240, 230)


# Estrutura básica dos ambientes
def base(tela, parede, faixa):

    tela.fill(parede)

    pygame.draw.rect(
        tela, faixa,
        (0, 320, LARGURA, 180)
    )

    pygame.draw.rect(
        tela, (170, 175, 185),
        (0, 0, LARGURA, 70)
    )

    # Iluminação
    for x in range(60, LARGURA, 250):

        pygame.draw.rect(
            tela, BRANCO,
            (x, 25, 150, 12)
        )


# Porta de vidro
def porta(tela, x, y=140):

    pygame.draw.rect(
        tela, PRETO,
        (x, y, 155, 320)
    )

    pygame.draw.rect(
        tela, VIDRO,
        (x + 6, y + 6, 143, 308)
    )

    pygame.draw.rect(
        tela, CINZA,
        (x + 75, y, 6, 320)
    )

    pygame.draw.polygon(tela, (195, 225, 230), [
        (x + 15, y + 15),
        (x + 50, y + 15),
        (x + 15, y + 150)
    ])


# Fase 1 - Recepção
def recepcao(tela, camera_x):

    base(tela, (235, 225, 200), ROXO)

    deslocamento = int(camera_x * 0.5)

    # Parede amarela e identificação
    x = 20 - deslocamento

    pygame.draw.rect(
        tela, AMARELO,
        (x, 70, 190, 430)
    )

    fonte = pygame.font.Font(None, 42)

    texto = fonte.render(
        "FATEC", True, PRETO
    )

    tela.blit(texto, (x + 40, 120))

    fonte = pygame.font.Font(None, 24)

    texto = fonte.render(
        "RIO CLARO", True, PRETO
    )

    tela.blit(texto, (x + 44, 160))

    # Portas e balcões
    for i in range(-1, 7):

        x = i * 500 - deslocamento

        porta(tela, x + 250)

        # Balcão
        pygame.draw.rect(
            tela, (205, 195, 175),
            (x + 430, 410, 140, 90)
        )

        pygame.draw.rect(
            tela, MADEIRA,
            (x + 425, 402, 150, 12)
        )

        # Monitor
        pygame.draw.rect(
            tela, PRETO,
            (x + 470, 363, 50, 32)
        )

        pygame.draw.rect(
            tela, VIDRO,
            (x + 474, 367, 42, 24)
        )


# Fase 2 - Escadaria
def escadaria(tela, camera_x):

    base(tela, (205, 210, 215), ROXO)

    deslocamento = int(camera_x * 0.4) % 600

    for x in range(-600, LARGURA + 600, 600):

        x -= deslocamento

        # Janelas superiores
        pygame.draw.rect(
            tela, VIDRO,
            (x + 30, 90, 500, 110)
        )

        # Estrutura da escadaria
        for i in range(10):

            degrau_x = x + i * 50
            degrau_y = 460 - i * 30

            pygame.draw.rect(
                tela, (65, 70, 80),
                (degrau_x, degrau_y, 50, 12)
            )

            pygame.draw.rect(
                tela, AMARELO,
                (degrau_x, degrau_y, 50, 3)
            )

            # Corrimão
            pygame.draw.line(
                tela, CINZA,
                (degrau_x, degrau_y),
                (degrau_x, degrau_y - 85),
                4
            )

        pygame.draw.line(
            tela, CINZA,
            (x, 375),
            (x + 500, 75),
            7
        )


# Fase 3 - Arquibancada
def arquibancada(tela, camera_x):

    base(tela, (220, 225, 220), (155, 165, 165))

    deslocamento = int(camera_x * 0.35) % 700

    for x in range(-700, LARGURA + 700, 700):

        x -= deslocamento

        # Grandes janelas
        pygame.draw.rect(
            tela, VIDRO,
            (x + 30, 100, 620, 200)
        )

        # Estruturas metálicas
        for i in range(0, 650, 100):

            pygame.draw.line(
                tela, CINZA,
                (x + i, 70),
                (x + i, 300),
                5
            )

        # Bancos em degraus
        for i in range(4):

            y = 460 - i * 48

            pygame.draw.rect(
                tela, (165, 150, 130),
                (x + i * 65, y, 520 - i * 100, 45)
            )

            pygame.draw.rect(
                tela, MADEIRA,
                (x + i * 65, y, 520 - i * 100, 10)
            )


# Fase 4 - Auditório
def auditorio(tela, camera_x):

    base(tela, (80, 65, 85), (55, 45, 65))

    deslocamento = int(camera_x * 0.5) % 700

    for x in range(-700, LARGURA + 700, 700):

        x -= deslocamento

        # Tela de projeção
        pygame.draw.rect(
            tela, PRETO,
            (x + 100, 90, 440, 185)
        )

        pygame.draw.rect(
            tela, (220, 220, 215),
            (x + 108, 98, 424, 169)
        )

        # Cortinas
        for i in range(0, 80, 12):

            pygame.draw.rect(
                tela, (115 + i % 24, 35, 55),
                (x + i, 70, 12, 410)
            )

            pygame.draw.rect(
                tela, (115 + i % 24, 35, 55),
                (x + 600 + i, 70, 12, 410)
            )

        # Poltronas
        for i in range(100, 600, 60):

            pygame.draw.rect(
                tela, (125, 45, 65),
                (x + i, 405, 42, 65),
                border_radius=5
            )

            pygame.draw.rect(
                tela, (165, 65, 85),
                (x + i, 457, 48, 15),
                border_radius=3
            )


# Fase 5 - Salas de aula
def sala_aula(tela, camera_x):

    base(tela, (235, 230, 215), (170, 190, 180))

    deslocamento = int(camera_x * 0.5) % 650

    for x in range(-650, LARGURA + 650, 650):

        x -= deslocamento

        # Quadro branco
        pygame.draw.rect(
            tela, CINZA,
            (x + 50, 110, 480, 160)
        )

        pygame.draw.rect(
            tela, BRANCO,
            (x + 57, 117, 466, 146)
        )

        fonte = pygame.font.Font(None, 28)

        texto = fonte.render(
            "print('Ola, Fatec!')",
            True, (35, 85, 70)
        )

        tela.blit(texto, (x + 85, 150))

        # Mesas e cadeiras
        for i in range(30, 600, 120):

            pygame.draw.rect(
                tela, MADEIRA,
                (x + i, 405, 85, 10)
            )

            pygame.draw.rect(
                tela, CINZA,
                (x + i + 5, 415, 6, 85)
            )

            pygame.draw.rect(
                tela, CINZA,
                (x + i + 72, 415, 6, 85)
            )

            pygame.draw.rect(
                tela, (70, 135, 85),
                (x + i + 90, 390, 22, 65)
            )


# Fase 6 - Laboratório de IA
def laboratorio(tela, camera_x):

    base(tela, (125, 145, 160), (65, 75, 110))

    deslocamento = int(camera_x * 0.5) % 250

    for x in range(-250, LARGURA + 250, 250):

        x -= deslocamento

        # Painéis tecnológicos
        pygame.draw.rect(
            tela, (45, 55, 75),
            (x + 30, 100, 190, 180)
        )

        for i in range(5):

            pygame.draw.rect(
                tela, (70, 190, 150),
                (x + 45, 120 + i * 25, 100, 5)
            )

        # Mesa
        pygame.draw.rect(
            tela, (160, 165, 175),
            (x + 25, 400, 190, 14)
        )

        # Monitores
        for i in [40, 130]:

            pygame.draw.rect(
                tela, PRETO,
                (x + i, 325, 75, 55)
            )

            pygame.draw.rect(
                tela, (55, 155, 130),
                (x + i + 5, 330, 65, 45)
            )

            pygame.draw.rect(
                tela, PRETO,
                (x + i + 34, 380, 7, 20)
            )


# Selecionar o cenário da fase atual
def desenhar_cenario(tela, camera_x, fase):

    cenarios = [
        recepcao,
        escadaria,
        arquibancada,
        auditorio,
        sala_aula,
        laboratorio
    ]

    cenarios[fase](tela, camera_x)

    # Fundo escuro dos buracos
    pygame.draw.rect(
        tela, (20, 20, 30),
        (0, 500, LARGURA, ALTURA - 500)
    )
