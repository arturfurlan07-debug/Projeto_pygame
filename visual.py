
import pygame
import math

from configuracoes import LARGURA, ALTURA


# Criar sprite do galo em pixel art

def criar_galo(quadro=0, estado="parado"):

    imagem = pygame.Surface(
        (48, 48), pygame.SRCALPHA
    )

    # Paleta do galo
    contorno = (19, 22, 27)
    preto = (32, 37, 43)
    penas = (48, 58, 62)
    verde = (42, 78, 67)

    dourado = (220, 145, 40)
    laranja = (175, 85, 25)
    luz = (245, 185, 65)

    vermelho = (205, 35, 40)
    vermelho_escuro = (145, 25, 35)

    amarelo = (235, 180, 45)

    # Movimento durante a animação
    movimento = 0

    if estado == "andando":
        movimento = [0, -1, 0, 1][quadro % 4]

    elif estado == "parado":
        movimento = [0, 0, -1][quadro % 3]

    # Cauda
    pygame.draw.polygon(imagem, contorno, [
        (17, 32),
        (7, 24),
        (3, 8),
        (10, 12),
        (14, 21),
        (13, 7),
        (20, 15),
        (22, 28)
    ])

    pygame.draw.polygon(imagem, verde, [
        (16, 29),
        (7, 19),
        (5, 10),
        (10, 15),
        (17, 24)
    ])

    pygame.draw.polygon(imagem, penas, [
        (18, 27),
        (15, 11),
        (19, 16),
        (22, 28)
    ])

    # Corpo
    pygame.draw.ellipse(
        imagem, contorno,
        (10, 22 + movimento, 28, 19)
    )

    pygame.draw.ellipse(
        imagem, preto,
        (12, 23 + movimento, 24, 16)
    )


    # Asa
    if estado == "planando":

        ponta_x, ponta_y = [
            (7, 7),
            (4, 18),
            (5, 35),
            (4, 18)
        ][quadro % 4]

        pontos_asa = [
            (26, 25),
            (ponta_x, ponta_y),
            (ponta_x - 2, ponta_y + 5),
            (ponta_x + 3, ponta_y + 9),
            (19, 35),
            (28, 31)
        ]

        pygame.draw.polygon(
            imagem, contorno, pontos_asa
        )

        pygame.draw.polygon(imagem, penas, [
            (25, 26),
            (ponta_x + 2, ponta_y + 3),
            (ponta_x + 4, ponta_y + 7),
            (20, 33)
        ])

        # Detalhes das penas
        for i in range(3):

            pygame.draw.line(
                imagem, verde,
                (23, 27 + i * 2),
                (
                    ponta_x + 4 + i * 3,
                    ponta_y + 5 + i * 2
                ),
                2
            )

    else:

        pygame.draw.ellipse(
            imagem, penas,
            (15, 25 + movimento, 17, 12)
        )

        for i in range(3):
            pygame.draw.line(
                imagem, verde,
                (18 + i * 3, 29 + movimento),
                (23 + i * 2, 34 + movimento),
                2
            )


    # Pescoço
    pygame.draw.polygon(imagem, contorno, [
        (25, 13 + movimento),
        (37, 12 + movimento),
        (38, 27 + movimento),
        (29, 35 + movimento),
        (23, 26 + movimento)
    ])

    pygame.draw.polygon(imagem, dourado, [
        (27, 13 + movimento),
        (35, 13 + movimento),
        (36, 26 + movimento),
        (29, 32 + movimento),
        (25, 25 + movimento)
    ])

    # Textura das penas do pescoço
    for i in range(4):

        pygame.draw.line(
            imagem, laranja,
            (27 + i * 2, 17 + movimento),
            (27 + i, 27 + movimento),
            2
        )

    pygame.draw.line(
        imagem, luz,
        (35, 16 + movimento),
        (33, 25 + movimento),
        2
    )

    # Cabeça
    pygame.draw.ellipse(
        imagem, contorno,
        (26, 7 + movimento, 15, 15)
    )

    pygame.draw.ellipse(
        imagem, dourado,
        (28, 8 + movimento, 12, 12)
    )

    # Crista
    pygame.draw.polygon(imagem, vermelho, [
        (27, 9 + movimento),
        (27, 4 + movimento),
        (30, 6 + movimento),
        (32, 1 + movimento),
        (35, 5 + movimento),
        (37, 2 + movimento),
        (40, 6 + movimento),
        (39, 10 + movimento)
    ])

    # Barbelas
    pygame.draw.ellipse(
        imagem, vermelho_escuro,
        (35, 17 + movimento, 6, 9)
    )

    # Bico
    pygame.draw.polygon(imagem, amarelo, [
        (39, 12 + movimento),
        (46, 15 + movimento),
        (39, 18 + movimento)
    ])

    # Olho
    pygame.draw.rect(
        imagem, (250, 240, 210),
        (34, 10 + movimento, 5, 5)
    )

    pygame.draw.rect(
        imagem, contorno,
        (36, 11 + movimento, 3, 4)
    )

    pygame.draw.rect(
        imagem, (255, 255, 255),
        (36, 11 + movimento, 1, 1)
    )

    # Animação das pernas
    perna_esquerda = 0
    perna_direita = 0

    if estado == "andando":

        passos = [-3, 0, 3, 0]

        perna_esquerda = passos[quadro % 4]
        perna_direita = -perna_esquerda

    if estado in ("pulando", "planando"):

        pygame.draw.lines(
            imagem, amarelo, False,
            [(20, 38), (23, 41), (28, 41)],
            3
        )

        pygame.draw.lines(
            imagem, amarelo, False,
            [(29, 38), (32, 42), (36, 42)],
            3
        )

    else:

        for x, passo in [
            (20, perna_esquerda),
            (29, perna_direita)
        ]:

            pygame.draw.line(
                imagem, amarelo,
                (x, 37 + movimento),
                (x + passo, 44),
                3
            )

            pygame.draw.line(
                imagem, amarelo,
                (x + passo, 44),
                (x + passo + 5, 44),
                2
            )

    return pygame.transform.scale(
        imagem, (64, 64)
    )

#Criar sprite do robo em pixel art
def criar_robo(quadro=0, tipo="normal"):

    imagem = pygame.Surface(
        (32, 32), pygame.SRCALPHA
    )

    escuro = (35, 40, 50)
    metal = (120, 135, 150)
    luz = (190, 205, 215)

    if tipo == "veloz":

        metal = (220, 115, 35)
        luz = (255, 190, 95)

    elif tipo == "voador":

        metal = (45, 130, 205)
        luz = (130, 215, 255)

    # Antena
    pygame.draw.rect(
        imagem, metal,
        (15, 2, 2, 5)
    )

    pygame.draw.rect(
        imagem, (240, 65, 65),
        (13, 0, 6, 3)
    )

    # Cabeça
    pygame.draw.rect(
        imagem, escuro,
        (3, 6, 26, 15),
        border_radius=3
    )

    pygame.draw.rect(
        imagem, metal,
        (5, 7, 22, 12)
    )

    pygame.draw.rect(
        imagem, luz,
        (5, 7, 22, 2)
    )

    # Visor
    pygame.draw.rect(
        imagem, (20, 25, 35),
        (7, 10, 18, 7)
    )

    # Olhos luminosos
    cor = (
        (255, 65, 65)
        if quadro % 2 == 0
        else (210, 30, 40)
    )

    for x in [9, 19]:

        pygame.draw.rect(
            imagem, cor,
            (x, 11, 4, 5)
        )

    # Corpo
    pygame.draw.rect(
        imagem, escuro,
        (8, 21, 16, 6)
    )

    pygame.draw.rect(
        imagem, metal,
        (10, 21, 12, 4)
    )

    # Indicador de energia
    pygame.draw.rect(
        imagem, (60, 205, 170),
        (14, 22, 4, 2)
    )

    # Pernas animadas
    passo = quadro % 2

    pygame.draw.rect(
        imagem, escuro,
        (7 + passo, 27, 7, 5)
    )

    pygame.draw.rect(
        imagem, escuro,
        (19 - passo, 27, 7, 5)
    )

    if tipo == "voador":

        # Helice superior
        pygame.draw.rect(
            imagem, escuro,
            (14, 0, 4, 6)
        )

        largura_helice = [28, 16, 8][quadro % 3]

        pygame.draw.rect(
            imagem, luz,
            (
                16 - largura_helice // 2,
                0,
                largura_helice,
                3
            )
        )

        # Propulsores inferiores
        pygame.draw.rect(
            imagem, (40, 180, 255),
            (8, 28, 5, 4)
        )

        pygame.draw.rect(
            imagem, (40, 180, 255),
            (19, 28, 5, 4)
        )

    tamanho = (32, 32) if tipo == "veloz" else (40, 40)

    return pygame.transform.scale(imagem, tamanho)


def criar_milho():

    imagem = pygame.Surface(
        (24, 30), pygame.SRCALPHA
    )

    # Contorno da espiga
    pygame.draw.ellipse(
        imagem, (145, 90, 20),
        (5, 1, 14, 26)
    )

    # Base amarela
    pygame.draw.ellipse(
        imagem, (235, 180, 35),
        (6, 2, 12, 24)
    )

    # Grãos
    for linha in range(5):

        for coluna in range(3):

            x = 7 + coluna * 4
            y = 4 + linha * 4

            pygame.draw.rect(
                imagem, (255, 220, 80),
                (x, y, 3, 3)
            )

            pygame.draw.rect(
                imagem, (255, 240, 145),
                (x, y, 2, 1)
            )

    # Folhas
    pygame.draw.polygon(imagem, (40, 100, 50), [
        (3, 15),
        (12, 23),
        (12, 29),
        (5, 25)
    ])

    pygame.draw.polygon(imagem, (65, 145, 70), [
        (21, 13),
        (12, 23),
        (12, 29),
        (19, 24)
    ])

    return pygame.transform.scale(
        imagem, (20, 25)
    )

 # Desenhar fundo inspirado nos corredores da Fatec
def desenhar_fundo(tela, camera_x):

    tela.fill((220, 220, 225))

    # Paredes
    pygame.draw.rect(
        tela, (235, 230, 220),
        (0, 80, LARGURA, 420)
    )

    # Faixa roxa
    pygame.draw.rect(
        tela, (95, 55, 140),
        (0, 320, LARGURA, 180)
    )

    # Teto
    pygame.draw.rect(
        tela, (180, 185, 195),
        (0, 0, LARGURA, 80)
    )

    # Movimento do fundo mais lento que a câmera
    deslocamento = int(camera_x * 0.5) % 320

    for x in range(-320, LARGURA + 320, 320):

        posicao_x = x - deslocamento

        # Moldura das portas de vidro
        pygame.draw.rect(
            tela, (75, 80, 90),
            (posicao_x + 40, 140, 190, 320)
        )

        # Vidro
        pygame.draw.rect(
            tela, (140, 190, 205),
            (posicao_x + 48, 148, 174, 304)
        )

        # Divisão da porta
        pygame.draw.rect(
            tela, (80, 85, 95),
            (posicao_x + 130, 148, 8, 304)
        )

        # Reflexo no vidro
        pygame.draw.polygon(tela, (185, 220, 230), [
            (posicao_x + 55, 160),
            (posicao_x + 90, 160),
            (posicao_x + 55, 300)
        ])

        # Iluminação do teto
        pygame.draw.rect(
            tela, (250, 250, 230),
            (posicao_x + 70, 30, 150, 12)
        )

        # Banco azul
        pygame.draw.rect(
            tela, (40, 95, 170),
            (posicao_x + 240, 410, 70, 15)
        )

        pygame.draw.rect(
            tela, (75, 75, 80),
            (posicao_x + 248, 425, 6, 30)
        )

        pygame.draw.rect(
            tela, (75, 75, 80),
            (posicao_x + 295, 425, 6, 30)
        )

    # Fundo dos buracos
    pygame.draw.rect(
        tela, (25, 25, 35),
        (0, 500, LARGURA, ALTURA - 500)
    )


# Desenhar chão com textura
def desenhar_chao(tela, rect, camera_x):

    desenho = rect.move(-camera_x, 0)

    pygame.draw.rect(tela, (105, 110, 120), desenho)

    pygame.draw.rect(tela, (185, 185, 190), (
        desenho.x, desenho.y,
        desenho.width, 10
    ))

    for x in range(desenho.left, desenho.right, 50):

        pygame.draw.line(
            tela, (75, 80, 90),
            (x, desenho.y + 10),
            (x, desenho.bottom)
        )

    pygame.draw.line(
        tela, (75, 80, 90),
        (desenho.left, desenho.y + 55),
        (desenho.right, desenho.y + 55)
    )


# Desenhar plataformas com textura
def desenhar_plataforma(tela, rect, camera_x):

    desenho = rect.move(-camera_x, 0)

    pygame.draw.rect(tela, (75, 80, 95), desenho)

    pygame.draw.rect(tela, (160, 165, 180), (
        desenho.x, desenho.y,
        desenho.width, 6
    ))

    pygame.draw.rect(tela, (45, 50, 65), desenho, 2)

    for x in range(desenho.left + 40, desenho.right, 40):

        pygame.draw.line(
            tela, (45, 50, 65),
            (x, desenho.top + 6),
            (x, desenho.bottom)
        )

# Animação dos milhos
def desenhar_milho(tela, sprite, milho, camera_x, tempo):

    oscilacao = math.sin(tempo / 200 + milho.x) * 4

    tela.blit(
        sprite,
        (
            milho.x - camera_x,
            milho.y + round(oscilacao)
        )
    )

# Criar coração em pixel art
def criar_coracao(cheio=True):

    imagem = pygame.Surface(
        (16, 16), pygame.SRCALPHA
    )

    cor = (
        (225, 55, 65)
        if cheio
        else (85, 85, 95)
    )

    pygame.draw.polygon(imagem, (30, 30, 40), [
        (1, 3), (3, 1), (6, 1),
        (8, 3), (10, 1), (13, 1),
        (15, 3), (15, 8),
        (8, 15), (1, 8)
    ])

    pygame.draw.polygon(imagem, cor, [
        (2, 4), (4, 2), (6, 2),
        (8, 4), (10, 2), (12, 2),
        (14, 4), (14, 8),
        (8, 13), (2, 8)
    ])

    if cheio:

        pygame.draw.rect(
            imagem, (255, 155, 155),
            (3, 4, 2, 3)
        )

    return pygame.transform.scale(
        imagem, (32, 32)
    )


# Interface do jogador
def desenhar_hud(
    tela, vidas, pontuacao,
    milhos_coletados, total_milhos,
    nome_fase, checkpoint_ativo,
    total_checkpoints,
    robos_derrotados, minimo_robos
):
    largura = tela.get_width()

    painel = pygame.Surface(
        (largura - 24, 78),
        pygame.SRCALPHA
    )

    pygame.draw.rect(
        painel, (25, 25, 35, 225),
        painel.get_rect(),
        border_radius=10
    )

    pygame.draw.rect(
        painel, (125, 125, 145, 220),
        painel.get_rect(),
        width=2,
        border_radius=10
    )

    tela.blit(painel, (12, 10))

    fonte = pygame.font.Font(None, 26)
    fonte_pequena = pygame.font.Font(None, 22)

    # Corações
    for i in range(3):

        coracao = criar_coracao(i < vidas)

        tela.blit(
            coracao, (25 + i * 37, 22)
        )

    # Pontuação
    texto = fonte.render(
        f"Pontos: {pontuacao}",
        True, (255, 255, 255)
    )

    tela.blit(texto, (175, 27))

    # Milhos
    milho = criar_milho()

    tela.blit(milho, (355, 23))

    texto = fonte.render(
        f"{milhos_coletados}/{total_milhos}",
        True, (255, 225, 100)
    )

    tela.blit(texto, (385, 27))

    # Nome da fase
    texto = fonte.render(
        nome_fase,
        True, (240, 220, 150)
    )

    tela.blit(
        texto,
        texto.get_rect(
            topright=(largura - 28, 27)
        )
    )

    # Checkpoint
    texto = fonte_pequena.render(
        f"Checkpoints: {checkpoint_ativo + 1}/{total_checkpoints}",
        True, (140, 220, 165)
    )

    tela.blit(texto, (25, 62))
    # Objetivo de robôs derrotados
    objetivo_concluido = robos_derrotados >= minimo_robos

    cor = (
        (140, 220, 165)
        if objetivo_concluido
        else (255, 225, 100)
    )

    texto = fonte_pequena.render(
        f"Objetivo: {robos_derrotados}/{minimo_robos} robôs",
        True, cor
    )

    tela.blit(texto, (300, 62))