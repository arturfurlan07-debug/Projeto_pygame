
import pygame

pygame.init()

# Configurações do jogo
LARGURA = 1000
ALTURA = 600
FPS = 60
LARGURA_MAPA = 4000

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Galo da Fatec - V0.4")

relogio = pygame.time.Clock()

# Cores
AZUL = (135, 206, 235)
VERDE = (70, 150, 70)
VERMELHO = (220, 50, 50)
MARROM = (139, 90, 43)
PRETO = (0, 0, 0)

# Jogador e chão
jogador = pygame.Rect(100, 450, 50, 50)
chao = pygame.Rect(0, 500, LARGURA_MAPA, 100)

# Plataformas e obstáculos do mapa
plataformas = [
    # Primeira área
    pygame.Rect(300, 420, 150, 20),
    pygame.Rect(520, 340, 150, 20),
    pygame.Rect(740, 420, 150, 20),

    # Área de obstáculos
    pygame.Rect(1100, 440, 80, 60),
    pygame.Rect(1350, 410, 100, 90),
    pygame.Rect(1600, 420, 180, 20),

    # Área de plataformas
    pygame.Rect(1900, 420, 150, 20),
    pygame.Rect(2120, 340, 150, 20),
    pygame.Rect(2340, 260, 150, 20),
    pygame.Rect(2560, 340, 150, 20),
    pygame.Rect(2780, 420, 150, 20),

    # Escadaria
    pygame.Rect(3100, 460, 100, 40),
    pygame.Rect(3200, 420, 100, 80),
    pygame.Rect(3300, 380, 100, 120),
    pygame.Rect(3400, 340, 100, 160)
]

# Movimentação e física
velocidade = 5
gravidade = 0.8
velocidade_y = 0
forca_pulo = -15
no_chao = True

# Configuração da câmera
camera_x = 0

# Fonte para informações de teste
fonte = pygame.font.Font(None, 28)

executando = True

# Loop principal
while executando:

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            executando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_SPACE and no_chao:
                velocidade_y = forca_pulo
                no_chao = False

    # Movimentação horizontal
    teclas = pygame.key.get_pressed()
    movimento_x = 0

    if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
        movimento_x -= velocidade

    if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
        movimento_x += velocidade

    jogador.x += movimento_x

    # Colisões horizontais
    for plataforma in plataformas:

        if jogador.colliderect(plataforma):

            if movimento_x > 0:
                jogador.right = plataforma.left

            elif movimento_x < 0:
                jogador.left = plataforma.right

    # Guardar posição anterior
    posicao_anterior = jogador.copy()

    # Gravidade
    velocidade_y += gravidade
    jogador.y += round(velocidade_y)

    no_chao = False

    # Colisões verticais
    for plataforma in plataformas + [chao]:

        if jogador.colliderect(plataforma):

            # Colisão ao cair
            if velocidade_y > 0 and posicao_anterior.bottom <= plataforma.top:
                jogador.bottom = plataforma.top
                velocidade_y = 0
                no_chao = True

            # Colisão ao bater a cabeça
            elif velocidade_y < 0 and posicao_anterior.top >= plataforma.bottom:
                jogador.top = plataforma.bottom
                velocidade_y = 0

    # Limites do mapa
    if jogador.left < 0:
        jogador.left = 0

    if jogador.right > LARGURA_MAPA:
        jogador.right = LARGURA_MAPA

    # Câmera acompanha o jogador
    camera_x = jogador.centerx - LARGURA // 2

    # Limites da câmera
    camera_x = max(0, camera_x)
    camera_x = min(camera_x, LARGURA_MAPA - LARGURA)

    # Desenhar cenário
    tela.fill(AZUL)

    # Desenhar chão
    pygame.draw.rect(
        tela, VERDE, chao.move(-camera_x, 0)
    )

    # Desenhar plataformas
    for plataforma in plataformas:

        pygame.draw.rect(
            tela, MARROM, plataforma.move(-camera_x, 0)
        )

    # Desenhar jogador
    pygame.draw.rect(
        tela, VERMELHO, jogador.move(-camera_x, 0)
    )

    # Informações para testes
    texto_posicao = fonte.render(
        f"Posicao: {jogador.x} / {LARGURA_MAPA}",
        True,
        PRETO
    )

    tela.blit(texto_posicao, (20, 20))

    # Atualizar tela
    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
