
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

    # TELAO PRINCIPAL DA APRESENTACAO
    pygame.draw.rect(
        tela, (235, 235, 235),
        (1810 - camera_x, 110, 480, 220),
        border_radius=8
    )

    pygame.draw.rect(
        tela, (40, 40, 50),
        (1800 - camera_x, 100, 500, 240),
        width=6,
        border_radius=8
    )

    fonte_titulo = pygame.font.Font(None, 42)
    fonte_sub = pygame.font.Font(None, 28)
    fonte_texto = pygame.font.Font(None, 24)

    titulo = fonte_titulo.render(
        "GALO DA FATEC", True, (70, 40, 130)
    )
    subtitulo = fonte_sub.render(
        "Fatec Rio Claro", True, (30, 30, 30)
    )
    projeto = fonte_sub.render(
        "Projeto em Pygame", True, (20, 90, 140)
    )
    autor = fonte_texto.render(
        "Apresentacao: Artur Nagasima", True, (40, 40, 40)
    )

    tela.blit(
        titulo,
        titulo.get_rect(center=(2050 - camera_x, 145))
    )
    tela.blit(
        subtitulo,
        subtitulo.get_rect(center=(2050 - camera_x, 180))
    )
    tela.blit(
        projeto,
        projeto.get_rect(center=(2050 - camera_x, 212))
    )
    tela.blit(
        autor,
        autor.get_rect(center=(2050 - camera_x, 240))
    )


    # Legenda pequena no palco
    legenda = fonte_texto.render(
        "Apresentacao do projeto", True, (245, 245, 245)
    )
    tela.blit(
        legenda,
        legenda.get_rect(center=(2050 - camera_x, 360))
    )
    # Cortinas do palco
    for inicio in [1680, 2300]:

        for i in range(0, 120, 15):

            cor = (120 + i % 30, 35, 55)

            pygame.draw.rect(
                tela, cor,
                (inicio + i - camera, 70, 15, 390)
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



# Fase 5 - Sala do Orlando
def sala_aula(tela, camera_x):

    camera = int(camera_x)

    base(tela, (235, 232, 220), (175, 190, 180))

    metal = (85, 90, 95)
    madeira = (160, 120, 85)
    azul = (35, 75, 160)
    preto = (40, 45, 50)
    verde = (35, 115, 75)

    fonte_titulo = pygame.font.Font(None, 32)
    fonte_subtitulo = pygame.font.Font(None, 25)
    fonte_codigo = pygame.font.SysFont("consolas", 19)

    # Rodape da sala
    pygame.draw.rect(
        tela, metal,
        (0, 490, LARGURA, 10)
    )

    # Porta de entrada e saida
    for posicao, legenda in [
        (65, "SALA DO ORLANDO"),
        (3800, "SAIDA")
    ]:

        x = posicao - camera

        pygame.draw.rect(
            tela, metal,
            (x, 180, 125, 320)
        )

        pygame.draw.rect(
            tela, madeira,
            (x + 6, 186, 113, 308)
        )

        pygame.draw.rect(
            tela, (185, 145, 105),
            (x + 13, 193, 99, 294), 3
        )

        # Janela da porta
        pygame.draw.rect(
            tela, metal,
            (x + 25, 210, 75, 110)
        )

        pygame.draw.rect(
            tela, (150, 195, 210),
            (x + 30, 215, 65, 100)
        )

        pygame.draw.polygon(
            tela, (210, 230, 235),
            [
                (x + 34, 220),
                (x + 58, 220),
                (x + 34, 290)
            ]
        )

        # Macaneta
        pygame.draw.rect(
            tela, (215, 215, 220),
            (x + 92, 355, 18, 8),
            border_radius=3
        )

        # Placa da porta
        placa = pygame.Rect(x - 25, 135, 175, 32)

        pygame.draw.rect(
            tela, (85, 55, 130),
            placa, border_radius=4
        )

        texto = pygame.font.Font(None, 20).render(
            legenda, True, (255, 255, 255)
        )

        tela.blit(
            texto,
            texto.get_rect(center=placa.center)
        )

    # Lousa principal
    x = 370 - camera

    pygame.draw.rect(
        tela, metal,
        (x, 105, 720, 240),
        border_radius=4
    )

    pygame.draw.rect(
        tela, (248, 248, 240),
        (x + 7, 112, 706, 226)
    )

    titulo = fonte_titulo.render(
        "ESTRUTURAS DE DADOS",
        True, azul
    )

    tela.blit(
        titulo,
        titulo.get_rect(center=(x + 360, 135))
    )

    pygame.draw.line(
        tela, (160, 165, 170),
        (x + 20, 155),
        (x + 700, 155), 2
    )

    # Conteudo da lousa
    conteudos = [
        (
            25,
            "PILHA - LIFO",
            [
                "pilha = []",
                "pilha.append(10)",
                "pilha.append(20)",
                "pilha.pop()"
            ],
            "Ultimo a entrar, primeiro a sair."
        ),
        (
            390,
            "FILA - FIFO",
            [
                "fila = deque()",
                "fila.append(10)",
                "fila.append(20)",
                "fila.popleft()"
            ],
            "Primeiro a entrar, primeiro a sair."
        )
    ]

    for deslocamento, titulo, linhas, legenda in conteudos:

        texto = fonte_subtitulo.render(
            titulo, True, azul
        )

        tela.blit(
            texto,
            (x + deslocamento, 170)
        )

        for i, linha in enumerate(linhas):

            texto = fonte_codigo.render(
                linha, True, preto
            )

            tela.blit(
                texto,
                (x + deslocamento, 200 + i * 25)
            )

        texto = pygame.font.Font(None, 20).render(
            legenda, True, verde
        )

        tela.blit(
            texto,
            (x + deslocamento, 310)
        )

    # Divisoria da lousa
    pygame.draw.line(
        tela, (190, 195, 200),
        (x + 365, 165),
        (x + 365, 330)
    )

    # Suporte para canetas
    pygame.draw.rect(
        tela, metal,
        (x + 10, 345, 700, 8)
    )

    for i, cor in enumerate([
        azul, preto, (175, 45, 45)
    ]):

        pygame.draw.rect(
            tela, cor,
            (x + 30 + i * 55, 340, 40, 5),
            border_radius=2
        )

    # Projetor
    pygame.draw.rect(
        tela, metal,
        (725 - camera, 70, 5, 20)
    )

    pygame.draw.rect(
        tela, (210, 215, 220),
        (690 - camera, 90, 75, 25),
        border_radius=4
    )

    pygame.draw.circle(
        tela, (70, 120, 160),
        (752 - camera, 102), 7
    )

    # Relogio
    pygame.draw.circle(
        tela, metal,
        (290 - camera, 125), 30
    )

    pygame.draw.circle(
        tela, (248, 248, 240),
        (290 - camera, 125), 25
    )

    pygame.draw.line(
        tela, preto,
        (290 - camera, 125),
        (290 - camera, 108), 3
    )

    pygame.draw.line(
        tela, preto,
        (290 - camera, 125),
        (305 - camera, 130), 3
    )

    # Janelas ao longo da sala
    for posicao in [1300, 1900, 2500, 3100]:

        x = posicao - camera

        pygame.draw.rect(
            tela, metal,
            (x, 125, 450, 210)
        )

        pygame.draw.rect(
            tela, (150, 195, 210),
            (x + 6, 131, 438, 198)
        )

        # Divisorias das janelas
        for i in range(1, 3):

            pygame.draw.rect(
                tela, metal,
                (x + i * 150, 125, 5, 210)
            )

        pygame.draw.rect(
            tela, metal,
            (x, 230, 450, 5)
        )

        # Reflexo do vidro
        pygame.draw.polygon(
            tela, (205, 230, 235),
            [
                (x + 15, 140),
                (x + 95, 140),
                (x + 15, 260)
            ]
        )

        # Peitoril
        pygame.draw.rect(
            tela, (120, 125, 130),
            (x - 5, 335, 460, 10)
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

# Banco azul da recepção
def desenhar_banco(tela, plataforma, camera_x):

    rect = plataforma.move(-int(camera_x), 0)

    # Estrutura inferior do banco
    pygame.draw.rect(
        tela, (45, 65, 95), rect
    )

    # Assento
    pygame.draw.rect(
        tela, (40, 85, 155),
        (rect.x, rect.y, rect.width, 18),
        border_radius=4
    )

    # Brilho superior
    pygame.draw.rect(
        tela, (85, 135, 205),
        (rect.x + 3, rect.y, rect.width - 6, 5),
        border_radius=3
    )

    # Pés metálicos
    for x in [rect.x + 10, rect.right - 18]:

        pygame.draw.rect(
            tela, (65, 70, 80),
            (x, rect.y + 18, 8, rect.height - 18)
        )


# Corrimão alinhado ao degrau
def desenhar_escada_com_corrimao(
    tela, plataforma, camera_x
):

    rect = plataforma.move(-int(camera_x), 0)

    metal = (85, 90, 100)

    # Corrimão
    pygame.draw.line(
        tela, metal,
        (rect.left, rect.top - 100),
        (rect.right, rect.top - 100),
        6
    )

    # Suportes
    for x in range(rect.left + 5, rect.right, 65):

        pygame.draw.rect(
            tela, metal,
            (x, rect.top - 100, 5, 100)
        )

    # Degrau físico
    desenhar_degrau(tela, plataforma, camera_x)


# Poltronas e palco
def desenhar_obstaculo_auditorio(
    tela, plataforma, camera_x
):

    rect = plataforma.move(-int(camera_x), 0)

    # Plataformas largas representam o palco
    if rect.width >= 250:

        desenhar_palco(tela, plataforma, camera_x)
        return

    # Estrutura da poltrona
    pygame.draw.rect(
        tela, (85, 35, 45), rect
    )

    # Encosto da poltrona
    pygame.draw.rect(
        tela, (100, 30, 50),
        (rect.x + 8, rect.y, rect.width - 16, 50),
        border_radius=8
    )

    pygame.draw.rect(
        tela, (175, 55, 80),
        (rect.x + 13, rect.y + 4, rect.width - 26, 42),
        border_radius=6
    )

    # Assento
    pygame.draw.rect(
        tela, (150, 45, 65),
        (rect.x, rect.y + 45, rect.width, 18),
        border_radius=4
    )

    # Apoios
    for x in [rect.x + 6, rect.right - 14]:

        pygame.draw.rect(
            tela, (45, 45, 55),
            (x, rect.y + 63, 8, rect.height - 63)
        )


def desenhar_mesa_real(tela, plataforma, camera_x):

    rect = plataforma.move(-int(camera_x), 0)

    x, y, w, h = rect

    # Estrutura metalica
    pygame.draw.rect(
        tela, (65, 70, 80), rect,
        border_radius=3
    )

    # Painel frontal de madeira
    pygame.draw.rect(
        tela, (156, 112, 73),
        (x + 8, y + 12, w - 16, h - 18)
    )

    # Acabamento do painel
    pygame.draw.rect(
        tela, (185, 140, 95),
        (x + 13, y + 17, w - 26, h - 28),
        width=2
    )

    # Tampo da mesa
    pygame.draw.rect(
        tela, (195, 150, 100),
        (x, y, w, 14),
        border_radius=3
    )

    # Reflexo superior
    pygame.draw.rect(
        tela, (230, 190, 140),
        (x + 3, y, w - 6, 4)
    )

    # Sombra abaixo do tampo
    pygame.draw.rect(
        tela, (100, 70, 45),
        (x + 4, y + 14, w - 8, 4)
    )

    # Pes metalicos
    for px in [x + 3, rect.right - 11]:

        pygame.draw.rect(
            tela, (90, 95, 105),
            (px, y + 14, 8, h - 14)
        )

        pygame.draw.rect(
            tela, (35, 40, 50),
            (px - 2, rect.bottom - 5, 12, 5)
        )




def desenhar_bancada_real(tela, plataforma, camera_x):

    rect = plataforma.move(-int(camera_x), 0)

    x, y, w, h = rect

    # Estrutura principal
    pygame.draw.rect(
        tela, (40, 50, 65), rect
    )

    # Tampo metalico
    pygame.draw.rect(
        tela, (150, 165, 185),
        (x, y, w, 15),
        border_radius=3
    )

    pygame.draw.rect(
        tela, (205, 220, 230),
        (x + 3, y, w - 6, 4)
    )

    # Faixa de iluminacao
    pygame.draw.rect(
        tela, (65, 185, 210),
        (x + 5, y + 16, w - 10, 3)
    )

    # Compartimentos inferiores
    for px in range(x + 10, rect.right - 40, 48):

        pygame.draw.rect(
            tela, (65, 80, 100),
            (px, y + 25, 40, h - 34),
            border_radius=3
        )

        pygame.draw.rect(
            tela, (100, 115, 135),
            (px + 4, y + 29, 32, h - 42),
            width=1
        )

        # Macaneta
        pygame.draw.rect(
            tela, (175, 190, 205),
            (px + 12, y + 32, 16, 4)
        )

        # Indicadores de funcionamento
        pygame.draw.circle(
            tela, (70, 225, 155),
            (px + 10, rect.bottom - 16), 3
        )

        pygame.draw.circle(
            tela, (70, 160, 230),
            (px + 21, rect.bottom - 16), 3
        )

    # Base inferior
    pygame.draw.rect(
        tela, (25, 30, 40),
        (x, rect.bottom - 5, w, 5)
    )



# Selecionar o estilo do obstáculo
def desenhar_plataforma_tematica(
    tela, plataforma, camera_x, fase
):

    estilos = [
        desenhar_banco,
        desenhar_escada_com_corrimao,
        desenhar_arquibancada,
        desenhar_obstaculo_auditorio,
        desenhar_mesa_real,
        desenhar_bancada_real
    ]

    estilos[fase](
        tela, plataforma, camera_x
    )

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
