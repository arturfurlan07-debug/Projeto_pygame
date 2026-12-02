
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

    camera = int(camera_x)

    # Cores do ambiente
    parede = (230, 228, 220)
    roxo = (100, 65, 140)
    metal = (75, 80, 90)
    vidro = (155, 195, 210)
    azul_banco = (45, 85, 155)

    base(tela, parede, roxo)

    # Área externa da entrada
    pygame.draw.rect(
        tela, (195, 200, 195),
        (-camera, 70, 150, 430)
    )

    # Banco azul da entrada
    pygame.draw.rect(
        tela, azul_banco,
        (10 - camera, 410, 125, 30),
        border_radius=4
    )

    pygame.draw.rect(
        tela, (65, 115, 190),
        (5 - camera, 440, 135, 14)
    )

    # Pés do banco
    for x in [15, 120]:

        pygame.draw.rect(
            tela, metal,
            (x - camera, 454, 8, 46)
        )

    # Coluna da entrada
    pygame.draw.rect(
        tela, (175, 178, 180),
        (140 - camera, 70, 15, 430)
    )

    # Porta de vidro principal
    pygame.draw.rect(
        tela, metal,
        (155 - camera, 145, 65, 355)
    )

    pygame.draw.rect(
        tela, vidro,
        (160 - camera, 150, 55, 345)
    )

    # Reflexos no vidro
    pygame.draw.polygon(
        tela, (205, 230, 235),
        [
            (165 - camera, 160),
            (190 - camera, 160),
            (165 - camera, 280)
        ]
    )

    # Maçaneta
    pygame.draw.rect(
        tela, (220, 225, 230),
        (205 - camera, 310, 5, 35)
    )

    # Secretaria
    pygame.draw.rect(
        tela, (180, 185, 190),
        (225 - camera, 125, 300, 375)
    )

    # Parede interna da secretaria
    pygame.draw.rect(
        tela, (225, 220, 205),
        (235 - camera, 135, 280, 355)
    )

    # Faixa de identificação
    pygame.draw.rect(
        tela, (90, 60, 125),
        (225 - camera, 125, 300, 45)
    )

    fonte = pygame.font.Font(None, 30)

    texto = fonte.render(
        "SECRETARIA", True, (255, 255, 255)
    )

    tela.blit(texto, (310 - camera, 136))

    # Armários internos
    pygame.draw.rect(
        tela, (165, 160, 150),
        (410 - camera, 210, 85, 225)
    )

    for y in [215, 270, 325, 380]:

        pygame.draw.rect(
            tela, (195, 190, 180),
            (415 - camera, y, 75, 48)
        )

        pygame.draw.rect(
            tela, metal,
            (440 - camera, y + 20, 25, 5)
        )

    # Computador da secretaria
    pygame.draw.rect(
        tela, (35, 40, 45),
        (310 - camera, 385, 70, 45)
    )

    pygame.draw.rect(
        tela, (85, 155, 175),
        (315 - camera, 390, 60, 35)
    )

    # Suporte do monitor
    pygame.draw.rect(
        tela, metal,
        (340 - camera, 430, 10, 20)
    )

    # Mesa interna
    pygame.draw.rect(
        tela, (120, 95, 75),
        (295 - camera, 450, 110, 10)
    )

    for x in [300, 390]:

        pygame.draw.rect(
            tela, metal,
            (x - camera, 460, 8, 40)
        )

    # Corredor da Fatec
    pygame.draw.rect(
        tela, (185, 180, 175),
        (540 - camera, 310, 3460, 8)
    )

    # Janelas ao longo do corredor
    for x in range(650, 4000, 500):

        pygame.draw.rect(
            tela, metal,
            (x - camera, 140, 280, 170)
        )

        pygame.draw.rect(
            tela, vidro,
            (x + 6 - camera, 146, 268, 158)
        )

        # Divisórias metálicas
        pygame.draw.line(
            tela, metal,
            (x + 140 - camera, 140),
            (x + 140 - camera, 310),
            5
        )

        pygame.draw.line(
            tela, metal,
            (x - camera, 225),
            (x + 280 - camera, 225),
            5
        )

        # Reflexos das janelas
        pygame.draw.polygon(
            tela, (200, 225, 230),
            [
                (x + 15 - camera, 155),
                (x + 65 - camera, 155),
                (x + 15 - camera, 220)
            ]
        )

    # Bancos azuis do corredor
    for x in [750, 1800, 2900]:

        pygame.draw.rect(
            tela, azul_banco,
            (x - camera, 405, 180, 35),
            border_radius=4
        )

        pygame.draw.rect(
            tela, (65, 115, 190),
            (x - 5 - camera, 440, 190, 15)
        )

        for pe in [10, 165]:

            pygame.draw.rect(
                tela, metal,
                (x + pe - camera, 455, 8, 45)
            )

    # Placa de identificação
    fonte = pygame.font.Font(None, 40)

    texto = fonte.render(
        "FATEC RIO CLARO",
        True, (65, 65, 75)
    )

    tela.blit(texto, (580 - camera, 85))

    # Rodapé da parede
    pygame.draw.rect(
        tela, (70, 60, 85),
        (0, 490, LARGURA, 10)
    )


# Vidro e balcão na frente da Daniela
def desenhar_vidro_secretaria(tela, camera_x):

    camera = int(camera_x)

    # Superfície transparente
    vidro = pygame.Surface(
        (300, 290), pygame.SRCALPHA
    )

    vidro.fill((145, 195, 210, 25))

    # Reflexos transparentes
    pygame.draw.polygon(
        vidro, (235, 250, 255, 65),
        [
            (20, 10),
            (45, 10),
            (20, 160)
        ]
    )

    tela.blit(vidro, (225 - camera, 170))

    # Moldura do vidro
    pygame.draw.rect(
        tela, (80, 85, 95),
        (225 - camera, 170, 300, 290),
        5
    )

    # Divisória central
    pygame.draw.rect(
        tela, (80, 85, 95),
        (375 - camera, 170, 5, 290)
    )

    # Balcão inferior
    pygame.draw.rect(
        tela, (170, 165, 155),
        (225 - camera, 475, 300, 25)
    )

    pygame.draw.rect(
        tela, (100, 95, 90),
        (220 - camera, 470, 310, 7)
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
