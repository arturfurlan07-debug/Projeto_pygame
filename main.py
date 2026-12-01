
import pygame

from configuracoes import *
from mapa import criar_mapa
from inimigos import criar_inimigos

pygame.init()

# Janela
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Galo da Fatec - V0.5")

relogio = pygame.time.Clock()

fonte = pygame.font.Font(None, 32)
fonte_grande = pygame.font.Font(None, 70)

# Criar cenário
chao, plataformas, milhos = criar_mapa()
inimigos = criar_inimigos()

# Jogador
jogador = pygame.Rect(100, 450, 50, 50)

velocidade_y = 0
no_chao = True

# Informações do jogo
vidas = VIDAS_INICIAIS
pontuacao = 0
milhos_coletados = 0

ultimo_dano = -TEMPO_INVULNERAVEL

camera_x = 0
game_over = False
executando = True

# Loop principal
while executando:

    tempo_atual = pygame.time.get_ticks()

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            executando = False

        if evento.type == pygame.KEYDOWN:

            # Sair com ESC
            if evento.key == pygame.K_ESCAPE:
                executando = False

            # Pular
            if not game_over:

                if evento.key == pygame.K_SPACE and no_chao:
                    velocidade_y = FORCA_PULO
                    no_chao = False

            # Reiniciar o jogo
            if evento.key == pygame.K_r and game_over:

                jogador = pygame.Rect(100, 450, 50, 50)

                chao, plataformas, milhos = criar_mapa()
                inimigos = criar_inimigos()

                vidas = VIDAS_INICIAIS
                pontuacao = 0
                milhos_coletados = 0

                velocidade_y = 0
                no_chao = True

                ultimo_dano = -TEMPO_INVULNERAVEL
                camera_x = 0
                game_over = False

    if not game_over:

        # Movimentação horizontal
        teclas = pygame.key.get_pressed()
        movimento_x = 0

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            movimento_x -= VELOCIDADE

        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            movimento_x += VELOCIDADE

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
        velocidade_y += GRAVIDADE
        jogador.y += round(velocidade_y)

        no_chao = False

        # Colisões verticais
        for plataforma in plataformas + [chao]:

            if jogador.colliderect(plataforma):

                if velocidade_y > 0 and posicao_anterior.bottom <= plataforma.top:

                    jogador.bottom = plataforma.top
                    velocidade_y = 0
                    no_chao = True

                elif velocidade_y < 0 and posicao_anterior.top >= plataforma.bottom:

                    jogador.top = plataforma.bottom
                    velocidade_y = 0

        # Limites do mapa
        if jogador.left < 0:
            jogador.left = 0

        if jogador.right > LARGURA_MAPA:
            jogador.right = LARGURA_MAPA

        # Atualizar inimigos
        for inimigo in inimigos:
            inimigo.atualizar()

        # Combate contra inimigos
        for inimigo in inimigos[:]:

            if jogador.colliderect(inimigo.rect):

                # Derrotar inimigo pulando sobre ele
                if velocidade_y > 0 and posicao_anterior.bottom <= inimigo.rect.top:

                    jogador.bottom = inimigo.rect.top
                    velocidade_y = -10
                    no_chao = False

                    inimigos.remove(inimigo)

                    pontuacao += 100

                # Receber dano
                elif tempo_atual - ultimo_dano >= TEMPO_INVULNERAVEL:

                    vidas -= 1
                    ultimo_dano = tempo_atual

                    if vidas <= 0:
                        game_over = True

                    else:
                        # Retornar ao início do mapa
                        jogador.topleft = (100, 450)

                        velocidade_y = 0
                        no_chao = True

                    break

        # Coletar milhos
        for milho in milhos[:]:

            if jogador.colliderect(milho):

                milhos.remove(milho)

                milhos_coletados += 1
                pontuacao += 10

        # Câmera lateral
        camera_x = jogador.centerx - LARGURA // 2

        camera_x = max(0, camera_x)
        camera_x = min(camera_x, LARGURA_MAPA - LARGURA)

    # Desenhar fundo
    tela.fill(AZUL)

    # Desenhar chão
    pygame.draw.rect(
        tela,
        VERDE,
        chao.move(-camera_x, 0)
    )

    # Desenhar plataformas
    for plataforma in plataformas:

        pygame.draw.rect(
            tela,
            MARROM,
            plataforma.move(-camera_x, 0)
        )

    # Desenhar milhos
    for milho in milhos:

        pygame.draw.ellipse(
            tela,
            AMARELO,
            milho.move(-camera_x, 0)
        )

    # Desenhar inimigos
    for inimigo in inimigos:
        inimigo.desenhar(tela, camera_x)

    # Verificar invulnerabilidade
    invulneravel = (
        tempo_atual - ultimo_dano < TEMPO_INVULNERAVEL
    )

    # Jogador pisca após receber dano
    if not invulneravel or tempo_atual // 100 % 2 == 0:

        pygame.draw.rect(
            tela,
            VERMELHO,
            jogador.move(-camera_x, 0)
        )

    # Interface do jogo
    texto_vidas = fonte.render(
        f"Vidas: {vidas}", True, PRETO
    )

    texto_pontos = fonte.render(
        f"Pontos: {pontuacao}", True, PRETO
    )

    texto_milhos = fonte.render(
        f"Milhos: {milhos_coletados}/15", True, PRETO
    )

    tela.blit(texto_vidas, (20, 20))
    tela.blit(texto_pontos, (200, 20))
    tela.blit(texto_milhos, (430, 20))

    # Tela de derrota
    if game_over:

        escurecimento = pygame.Surface(
            (LARGURA, ALTURA),
            pygame.SRCALPHA
        )

        escurecimento.fill((0, 0, 0, 180))
        tela.blit(escurecimento, (0, 0))

        texto_derrota = fonte_grande.render(
            "GAME OVER", True, VERMELHO
        )

        texto_reiniciar = fonte.render(
            "Pressione R para reiniciar",
            True,
            BRANCO
        )

        tela.blit(
            texto_derrota,
            texto_derrota.get_rect(
                center=(LARGURA // 2, 250)
            )
        )

        tela.blit(
            texto_reiniciar,
            texto_reiniciar.get_rect(
                center=(LARGURA // 2, 320)
            )
        )

    # Atualizar tela
    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
