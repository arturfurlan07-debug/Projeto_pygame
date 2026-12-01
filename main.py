
import pygame

pygame.init()

# Configurações do jogo
LARGURA = 1000
ALTURA = 600
FPS = 60

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Galo da Fatec - V0.3")

relogio = pygame.time.Clock()

# Cores
AZUL = (135, 206, 235)
VERDE = (70, 150, 70)
VERMELHO = (220, 50, 50)
MARROM = (139, 90, 43)

# Jogador e chão
jogador = pygame.Rect(100, 450, 50, 50)
chao = pygame.Rect(0, 500, LARGURA, 100)
# Plataformas do cenário
plataformas = [
    pygame.Rect(250, 420, 150, 20),
    pygame.Rect(450, 340, 150, 20),
    pygame.Rect(650, 260, 150, 20),
    pygame.Rect(850, 180, 150, 20)
]

velocidade = 5

# Física do jogador
gravidade = 0.8
velocidade_y = 0
forca_pulo = -15
no_chao = True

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
    # Movimentação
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

    # Guardar a posição anterior do jogador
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
    # Limites da tela
    if jogador.left < 0:
        jogador.left = 0

    if jogador.right > LARGURA:
        jogador.right = LARGURA

    # Desenhar cenário e jogador
    tela.fill(AZUL)
    pygame.draw.rect(tela, VERDE, chao)

    # Desenhar plataformas
    for plataforma in plataformas:
        pygame.draw.rect(tela, MARROM, plataforma)

    pygame.draw.rect(tela, VERMELHO, jogador)

    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
