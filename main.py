
import pygame

pygame.init()

# Configurações do jogo
LARGURA = 1000
ALTURA = 600
FPS = 60

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Galo da Fatec - V0.1")

relogio = pygame.time.Clock()

# Cores
AZUL = (135, 206, 235)
VERDE = (70, 150, 70)
VERMELHO = (220, 50, 50)

# Jogador e chão
jogador = pygame.Rect(100, 450, 50, 50)
chao = pygame.Rect(0, 500, LARGURA, 100)

velocidade = 5
executando = True

# Loop principal
while executando:

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Movimentação
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
        jogador.x -= velocidade

    if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
        jogador.x += velocidade

    # Limites da tela
    if jogador.left < 0:
        jogador.left = 0

    if jogador.right > LARGURA:
        jogador.right = LARGURA

    # Desenhar cenário e jogador
    tela.fill(AZUL)
    pygame.draw.rect(tela, VERDE, chao)
    pygame.draw.rect(tela, VERMELHO, jogador)

    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
