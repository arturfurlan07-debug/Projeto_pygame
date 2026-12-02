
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

    camera = int(camera_x)

    base(
        tela,
        (225, 228, 230),
        (100, 65, 140)
    )

    metal = (85, 90, 100)
    vidro = (155, 195, 210)

    # Rodapé
    pygame.draw.rect(
        tela, (65, 55, 85),
        (0, 485, LARGURA, 15)
    )

    # Grandes janelas
    for x in range(50, 4000, 600):

        x -= camera

        # Moldura
        pygame.draw.rect(
            tela, metal,
            (x, 100, 450, 190)
        )

        # Vidro
        pygame.draw.rect(
            tela, vidro,
            (x + 6, 106, 438, 178)
        )

        # Reflexos
        pygame.draw.polygon(
            tela, (205, 230, 235),
            [
                (x + 15, 115),
                (x + 100, 115),
                (x + 15, 230)
            ]
        )

        # Divisórias
        for i in range(1, 4):

            pygame.draw.rect(
                tela, metal,
                (x + i * 112, 100, 5, 190)
            )

        pygame.draw.rect(
            tela, metal,
            (x, 195, 450, 5)
        )

    # Colunas de sustentação
    for x in range(550, 4000, 600):

        x -= camera

        pygame.draw.rect(
            tela, (170, 175, 180),
            (x, 70, 35, 430)
        )

        pygame.draw.rect(
            tela, (145, 150, 155),
            (x + 27, 70, 8, 430)
        )

    # Corrimão acompanhando os degraus
    pontos = [
        (400, 355),
        (500, 315),
        (600, 275),
        (700, 235),
        (800, 195),
        (1000, 195),
        (1180, 195)
    ]

    pontos = [
        (x - camera, y)
        for x, y in pontos
    ]

    pygame.draw.lines(
        tela, metal,
        False, pontos, 7
    )

    # Suportes do corrimão
    suportes = [
        (400, 460),
        (500, 420),
        (600, 380),
        (700, 340),
        (800, 300),
        (900, 300),
        (1000, 300),
        (1180, 300)
    ]

    for x, y in suportes:

        pygame.draw.rect(
            tela, metal,
            (x - camera, y - 105, 6, 105)
        )

    # Placa indicativa
    placa = pygame.Rect(
        80 - camera, 85, 220, 55
    )

    pygame.draw.rect(
        tela, (65, 65, 75),
        placa,
        border_radius=5
    )

    fonte = pygame.font.Font(None, 28)

    texto = fonte.render(
        "SEGUNDO ANDAR",
        True, (245, 245, 245)
    )

    tela.blit(
        texto,
        texto.get_rect(center=placa.center)
    )

    # Seta de orientação
    pygame.draw.polygon(
        tela, (235, 190, 45),
        [
            (315 - camera, 100),
            (345 - camera, 112),
            (315 - camera, 125)
        ]
    )


# Desenhar plataformas metálicas da escadaria
def desenhar_degrau(tela, plataforma, camera_x):

    rect = plataforma.move(
        -int(camera_x), 0
    )

    # Estrutura metálica
    pygame.draw.rect(
        tela, (85, 90, 100), rect
    )

    # Sombra inferior
    pygame.draw.rect(
        tela, (45, 50, 60),
        (rect.x, rect.bottom - 5, rect.width, 5)
    )

    # Superfície do degrau
    pygame.draw.rect(
        tela, (155, 160, 170),
        (rect.x, rect.y, rect.width, 10)
    )

    # Faixa amarela de segurança
    pygame.draw.rect(
        tela, (240, 195, 40),
        (rect.x, rect.y, rect.width, 4)
    )

    # Textura antiderrapante
    for x in range(rect.x + 8, rect.right - 4, 12):

        pygame.draw.line(
            tela, (105, 110, 120),
            (x, rect.y + 5),
            (x + 4, rect.y + 8),
            2
        )

    # Reforço da estrutura
    if rect.height > 30:

        pygame.draw.line(
            tela, (60, 65, 75),
            (rect.x + 5, rect.y + 12),
            (rect.right - 5, rect.bottom - 5),
            5
        )

        pygame.draw.line(
            tela, (60, 65, 75),
            (rect.right - 5, rect.y + 12),
            (rect.x + 5, rect.bottom - 5),
            5
        )



# Fase 3 - Arquibancada
def arquibancada(tela, camera_x):

    camera = int(camera_x)

    base(tela, (230, 228, 220), (100, 65, 140))

    metal = (75, 80, 90)
    vidro = (155, 195, 210)

    # Janelas grandes
    for x in range(80, 4000, 650):

        x -= camera

        pygame.draw.rect(
            tela, metal,
            (x, 100, 500, 220)
        )

        pygame.draw.rect(
            tela, vidro,
            (x + 6, 106, 488, 208)
        )

        for i in range(1, 5):

            pygame.draw.rect(
                tela, metal,
                (x + i * 100, 100, 5, 220)
            )

        pygame.draw.rect(
            tela, metal,
            (x, 210, 500, 5)
        )

        pygame.draw.polygon(
            tela, (205, 230, 235),
            [
                (x + 15, 115),
                (x + 85, 115),
                (x + 15, 240)
            ]
        )

    # Colunas de sustentação
    for x in range(600, 4000, 650):

        pygame.draw.rect(
            tela, (175, 175, 180),
            (x - camera, 70, 35, 430)
        )

    # Arquibancadas decorativas
    for x in [350, 1500, 2600]:

        x -= camera

        for i in range(4):

            y = 460 - i * 45
            largura = 500 - i * 100

            pygame.draw.rect(
                tela, (155, 110, 75),
                (x + i * 50, y, largura, 40)
            )

            pygame.draw.rect(
                tela, (195, 150, 105),
                (x + i * 50, y, largura, 8)
            )

            for detalhe in range(0, largura, 35):

                pygame.draw.line(
                    tela, (125, 85, 55),
                    (x + i * 50 + detalhe, y + 8),
                    (x + i * 50 + detalhe, y + 38),
                    2
                )

    # Placa
    fonte = pygame.font.Font(None, 30)

    texto = fonte.render(
        "ESPACO DE CONVIVENCIA",
        True, (255, 255, 255)
    )

    placa = pygame.Rect(
        80 - camera, 80, 320, 45
    )

    pygame.draw.rect(
        tela, (65, 55, 85),
        placa, border_radius=5
    )

    tela.blit(
        texto,
        texto.get_rect(center=placa.center)
    )


# Plataformas da arquibancada
def desenhar_arquibancada(tela, plataforma, camera_x):

    rect = plataforma.move(-int(camera_x), 0)

    pygame.draw.rect(
        tela, (120, 80, 50), rect
    )

    pygame.draw.rect(
        tela, (190, 145, 95),
        (rect.x, rect.y, rect.width, 6)
    )

    for x in range(rect.x + 12, rect.right - 5, 28):

        pygame.draw.line(
            tela, (145, 100, 65),
            (x, rect.y + 6),
            (x, rect.bottom - 4),
            2
        )

    pygame.draw.rect(
        tela, (85, 60, 45),
        (rect.x, rect.bottom - 4, rect.width, 4)
    )


# Fase 4 - Auditório
def auditorio(tela, camera_x):

    camera = int(camera_x)

    base(tela, (95, 80, 95), (55, 45, 65))

    # Painéis acústicos
    for x in range(0, 4000, 100):

        x -= camera

        pygame.draw.rect(
            tela, (70, 60, 80),
            (x, 75, 80, 245)
        )

        for y in range(85, 310, 15):

            pygame.draw.line(
                tela, (55, 50, 65),
                (x + 5, y),
                (x + 75, y),
                2
            )

    # Tela de projeção
    pygame.draw.rect(
        tela, (30, 30, 35),
        (450 - camera, 100, 650, 240)
    )

    pygame.draw.rect(
        tela, (230, 230, 225),
        (460 - camera, 110, 630, 220)
    )

    fonte = pygame.font.Font(None, 45)

    texto = fonte.render(
        "FATEC RIO CLARO",
        True, (65, 65, 85)
    )

    tela.blit(
        texto,
        texto.get_rect(
            center=(775 - camera, 180)
        )
    )

    fonte = pygame.font.Font(None, 30)

    texto = fonte.render(
        "Inteligencia Artificial",
        True, (95, 95, 115)
    )

    tela.blit(
        texto,
        texto.get_rect(
            center=(775 - camera, 230)
        )
    )

    # Cortinas do palco
    for inicio in [330, 1100]:

        for i in range(0, 120, 15):

            cor = (120 + i % 30, 35, 55)

            pygame.draw.rect(
                tela, cor,
                (inicio + i - camera, 70, 15, 390)
            )

    # Palco decorativo
    pygame.draw.rect(
        tela, (100, 70, 50),
        (330 - camera, 460, 890, 40)
    )

    pygame.draw.rect(
        tela, (160, 115, 75),
        (330 - camera, 455, 890, 8)
    )

    # Poltronas do auditório
    for x in range(1350, 4000, 95):

        x -= camera

        pygame.draw.rect(
            tela, (90, 30, 45),
            (x, 390, 65, 85),
            border_radius=8
        )

        pygame.draw.rect(
            tela, (155, 55, 75),
            (x + 5, 395, 55, 65),
            border_radius=6
        )

        pygame.draw.rect(
            tela, (175, 65, 85),
            (x - 3, 460, 71, 18),
            border_radius=4
        )

        # Braços
        pygame.draw.rect(
            tela, (45, 40, 45),
            (x - 6, 445, 12, 35)
        )

        pygame.draw.rect(
            tela, (45, 40, 45),
            (x + 59, 445, 12, 35)
        )

        # Pés
        pygame.draw.rect(
            tela, (45, 40, 45),
            (x + 10, 478, 8, 22)
        )

        pygame.draw.rect(
            tela, (45, 40, 45),
            (x + 47, 478, 8, 22)
        )


# Plataformas do auditório
def desenhar_palco(tela, plataforma, camera_x):

    rect = plataforma.move(-int(camera_x), 0)

    pygame.draw.rect(
        tela, (95, 65, 50), rect
    )

    pygame.draw.rect(
        tela, (175, 130, 85),
        (rect.x, rect.y, rect.width, 7)
    )

    # Acabamento frontal
    for x in range(rect.x + 10, rect.right, 35):

        pygame.draw.line(
            tela, (125, 90, 65),
            (x, rect.y + 7),
            (x, rect.bottom - 3),
            2
        )

    pygame.draw.rect(
        tela, (55, 45, 40),
        (rect.x, rect.bottom - 3, rect.width, 3)
    )


# Fase 5 - Salas de aula
def sala_aula(tela, camera_x):

    camera = int(camera_x)

    base(tela, (235, 232, 220), (175, 190, 180))

    metal = (85, 90, 95)
    madeira = (175, 135, 90)

    # Salas distribuídas pelo cenário
    for x in range(50, 4000, 1000):

        x -= camera

        # Quadro branco
        pygame.draw.rect(
            tela, metal,
            (x + 300, 100, 520, 190)
        )

        pygame.draw.rect(
            tela, (245, 245, 235),
            (x + 307, 107, 506, 176)
        )

        fonte = pygame.font.Font(None, 30)

        textos = [
            "Algoritmos e Programacao",
            "def eximio_programador():",
            '    print("Bom dia, alunos!")'
        ]

        for i, frase in enumerate(textos):

            texto = fonte.render(
                frase, True, (40, 80, 65)
            )

            tela.blit(
                texto,
                (x + 325, 125 + i * 40)
            )

        # Suporte para canetas
        pygame.draw.rect(
            tela, (120, 125, 130),
            (x + 305, 285, 510, 8)
        )

        pygame.draw.rect(
            tela, (40, 45, 55),
            (x + 330, 280, 40, 5)
        )

        # Projetor
        pygame.draw.rect(
            tela, metal,
            (x + 550, 70, 5, 25)
        )

        pygame.draw.rect(
            tela, (210, 215, 220),
            (x + 515, 90, 75, 28),
            border_radius=4
        )

        pygame.draw.circle(
            tela, (70, 120, 160),
            (x + 577, 104), 8
        )

        # Porta da sala
        pygame.draw.rect(
            tela, (95, 95, 100),
            (x + 15, 180, 125, 320)
        )

        pygame.draw.rect(
            tela, (185, 175, 155),
            (x + 21, 186, 113, 308)
        )

        pygame.draw.rect(
            tela, (150, 190, 205),
            (x + 40, 205, 75, 110)
        )

        pygame.draw.rect(
            tela, metal,
            (x + 110, 360, 12, 6)
        )

        # Mesas e cadeiras decorativas
        for i in range(160, 900, 140):

            # Cadeira
            pygame.draw.rect(
                tela, (55, 110, 85),
                (x + i + 75, 390, 40, 55),
                border_radius=4
            )

            pygame.draw.rect(
                tela, metal,
                (x + i + 80, 445, 5, 55)
            )

            pygame.draw.rect(
                tela, metal,
                (x + i + 105, 445, 5, 55)
            )

            # Mesa
            pygame.draw.rect(
                tela, madeira,
                (x + i, 415, 100, 10)
            )

            pygame.draw.rect(
                tela, metal,
                (x + i + 8, 425, 7, 75)
            )

            pygame.draw.rect(
                tela, metal,
                (x + i + 85, 425, 7, 75)
            )

        # Relógio da sala
        pygame.draw.circle(
            tela, metal,
            (x + 870, 125), 28
        )

        pygame.draw.circle(
            tela, (245, 245, 240),
            (x + 870, 125), 23
        )

        pygame.draw.line(
            tela, metal,
            (x + 870, 125),
            (x + 870, 108), 3
        )

        pygame.draw.line(
            tela, metal,
            (x + 870, 125),
            (x + 884, 130), 3
        )


# Plataformas da sala de aula
def desenhar_mesa(tela, plataforma, camera_x):

    rect = plataforma.move(-int(camera_x), 0)

    # Corpo da plataforma
    pygame.draw.rect(
        tela, (120, 95, 70), rect
    )

    # Tampo de madeira
    pygame.draw.rect(
        tela, (195, 150, 100),
        (rect.x, rect.y, rect.width, 8)
    )

    # Acabamento inferior
    pygame.draw.rect(
        tela, (85, 65, 50),
        (rect.x, rect.bottom - 4, rect.width, 4)
    )

    # Pés decorativos
    for x in [rect.x + 8, rect.right - 15]:

        altura = max(
            0, min(65, 500 - rect.bottom)
        )

        if altura > 0:

            pygame.draw.rect(
                tela, (85, 90, 100),
                (x, rect.bottom, 7, altura)
            )


# Fase 6 - Laboratório de IA
def laboratorio(tela, camera_x):

    camera = int(camera_x)

    base(tela, (150, 165, 180), (65, 75, 105))

    # Painéis tecnológicos e servidores
    for x in range(0, 4000, 500):

        x -= camera

        # Armário de servidores
        pygame.draw.rect(
            tela, (35, 40, 55),
            (x + 30, 110, 100, 390)
        )

        for y in range(125, 470, 35):

            pygame.draw.rect(
                tela, (65, 75, 90),
                (x + 38, y, 84, 26)
            )

            pygame.draw.circle(
                tela, (65, 220, 145),
                (x + 48, y + 13), 3
            )

            pygame.draw.circle(
                tela, (65, 165, 230),
                (x + 60, y + 13), 3
            )

            pygame.draw.rect(
                tela, (30, 35, 45),
                (x + 75, y + 10, 35, 6)
            )

        # Painel de informações
        pygame.draw.rect(
            tela, (35, 45, 60),
            (x + 175, 110, 280, 150)
        )

        pygame.draw.rect(
            tela, (45, 75, 90),
            (x + 182, 117, 266, 136)
        )

        # Linhas simulando código
        for i in range(6):

            largura = 80 + (i * 37) % 150

            pygame.draw.rect(
                tela, (75, 205, 165),
                (x + 195, 130 + i * 18, largura, 5)
            )

        # Bancada
        pygame.draw.rect(
            tela, (110, 120, 140),
            (x + 155, 420, 320, 15)
        )

        # Pés da bancada
        for pe in [165, 455]:

            pygame.draw.rect(
                tela, (60, 70, 85),
                (x + pe, 435, 10, 65)
            )

        # Computadores
        for i in [175, 320]:

            pygame.draw.rect(
                tela, (25, 30, 40),
                (x + i, 330, 120, 70)
            )

            pygame.draw.rect(
                tela, (35, 100, 115),
                (x + i + 6, 336, 108, 58)
            )

            for linha in range(4):

                pygame.draw.rect(
                    tela, (75, 220, 165),
                    (
                        x + i + 15,
                        345 + linha * 12,
                        80 - linha * 8,
                        4
                    )
                )

            # Suporte
            pygame.draw.rect(
                tela, (45, 50, 60),
                (x + i + 55, 400, 10, 20)
            )

            # Teclado
            pygame.draw.rect(
                tela, (35, 40, 50),
                (x + i + 15, 415, 90, 5)
            )

    # Placa do laboratório
    fonte = pygame.font.Font(None, 32)

    texto = fonte.render(
        "LABORATORIO DE IA",
        True, (210, 245, 255)
    )

    placa = pygame.Rect(
        150 - camera, 75, 320, 40
    )

    pygame.draw.rect(
        tela, (35, 45, 65),
        placa, border_radius=4
    )

    tela.blit(
        texto,
        texto.get_rect(center=placa.center)
    )


# Plataformas do laboratório
def desenhar_bancada(tela, plataforma, camera_x):

    rect = plataforma.move(-int(camera_x), 0)

    pygame.draw.rect(
        tela, (55, 65, 85), rect
    )

    pygame.draw.rect(
        tela, (140, 155, 175),
        (rect.x, rect.y, rect.width, 8)
    )

    # Indicadores luminosos
    for x in range(rect.x + 10, rect.right - 10, 25):

        pygame.draw.rect(
            tela, (65, 210, 170),
            (x, rect.y + 10, 12, 4)
        )

    pygame.draw.rect(
        tela, (30, 40, 55),
        (rect.x, rect.bottom - 4, rect.width, 4)
    )


# Selecionar a aparência da plataforma
def desenhar_plataforma_tematica(
    tela, plataforma, camera_x, fase
):

    from visual import desenhar_plataforma

    estilos = [
        desenhar_plataforma,
        desenhar_degrau,
        desenhar_arquibancada,
        desenhar_palco,
        desenhar_mesa,
        desenhar_bancada
    ]

    estilos[fase](
        tela, plataforma, camera_x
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
