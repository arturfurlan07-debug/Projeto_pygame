
import pygame

from configuracoes import *
from mapa import criar_mapa
from inimigos import criar_inimigos

from visual import (
    criar_galo,
    criar_milho,
    desenhar_fundo,
    desenhar_chao,
    desenhar_plataforma
)

pygame.init()

# Configurações da janela
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Galo da Fatec - V0.7")

relogio = pygame.time.Clock()

fonte = pygame.font.Font(None, 32)
fonte_grande = pygame.font.Font(None, 70)

CINZA = (120, 120, 120)
VERDE_CHECKPOINT = (30, 200, 80)

# Criar cenário
chao, plataformas, milhos, checkpoints, chegada = criar_mapa()

inimigos = criar_inimigos()

# Ajustar inimigos para o novo mapa
inimigos[1].limite_direito = 1000

inimigos[2].rect.x = 1290
inimigos[2].limite_esquerdo = 1290
inimigos[2].limite_direito = 1440

inimigos[3].rect.x = 1750
inimigos[3].limite_esquerdo = 1700
inimigos[3].limite_direito = 1850

inimigos[6].rect.x = 2800
inimigos[6].limite_esquerdo = 2750
inimigos[6].limite_direito = 2900

# Jogador
jogador = pygame.Rect(100, 450, 50, 50)
sprite_galo = criar_galo()
sprite_milho = criar_milho()

direcao_jogador = 1

velocidade_y = 0
no_chao = True

# Informações do jogo
vidas = VIDAS_INICIAIS
pontuacao = 0
milhos_coletados = 0
total_milhos = len(milhos)

ultimo_dano = -TEMPO_INVULNERAVEL

# Sistema de checkpoint
posicao_checkpoint = (100, 450)
checkpoint_ativo = -1

# Estados do jogo
camera_x = 0
game_over = False
vitoria = False
executando = True


# Função para receber dano
def receber_dano():

    global vidas, game_over
    global velocidade_y, no_chao, ultimo_dano

    vidas -= 1
    ultimo_dano = pygame.time.get_ticks()

    if vidas <= 0:
        game_over = True

    else:
        jogador.topleft = posicao_checkpoint

        velocidade_y = 0
        no_chao = True


# Função para reiniciar o jogo
def reiniciar_jogo():

    global chao, plataformas, milhos, checkpoints, chegada
    global inimigos, vidas, pontuacao, milhos_coletados
    global velocidade_y, no_chao, ultimo_dano
    global camera_x, game_over, vitoria
    global posicao_checkpoint, checkpoint_ativo

    chao, plataformas, milhos, checkpoints, chegada = criar_mapa()

    inimigos = criar_inimigos()

    # Ajustar patrulhamento ao novo mapa
    inimigos[1].limite_direito = 1000

    inimigos[2].rect.x = 1290
    inimigos[2].limite_esquerdo = 1290
    inimigos[2].limite_direito = 1440

    inimigos[3].rect.x = 1750
    inimigos[3].limite_esquerdo = 1700
    inimigos[3].limite_direito = 1850

    inimigos[6].rect.x = 2800
    inimigos[6].limite_esquerdo = 2750
    inimigos[6].limite_direito = 2900

    jogador.topleft = (100, 450)

    vidas = VIDAS_INICIAIS
    pontuacao = 0
    milhos_coletados = 0

    velocidade_y = 0
    no_chao = True

    ultimo_dano = -TEMPO_INVULNERAVEL

    posicao_checkpoint = (100, 450)
    checkpoint_ativo = -1

    camera_x = 0
    game_over = False
    vitoria = False


# Função para centralizar textos
def desenhar_texto(texto, fonte_texto, cor, y):

    superficie = fonte_texto.render(texto, True, cor)

    retangulo = superficie.get_rect(
        center=(LARGURA // 2, y)
    )

    tela.blit(superficie, retangulo)


# Loop principal
while executando:

    tempo_atual = pygame.time.get_ticks()

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            executando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:
                executando = False

            # Pulo
            if not game_over and not vitoria:

                if evento.key == pygame.K_SPACE and no_chao:
                    velocidade_y = FORCA_PULO
                    no_chao = False

            # Reiniciar após vitória ou derrota
            if evento.key == pygame.K_r:

                if game_over or vitoria:
                    reiniciar_jogo()

    # Atualizar jogo
    if not game_over and not vitoria:

        teclas = pygame.key.get_pressed()

        movimento_x = 0

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            movimento_x -= VELOCIDADE
            direcao_jogador = -1

        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            movimento_x += VELOCIDADE
            direcao_jogador = 1

        jogador.x += movimento_x

        # Colisões horizontais
        for obstaculo in plataformas + chao:

            if jogador.colliderect(obstaculo):

                if movimento_x > 0:
                    jogador.right = obstaculo.left

                elif movimento_x < 0:
                    jogador.left = obstaculo.right

        # Guardar posição anterior
        posicao_anterior = jogador.copy()

        # Gravidade
        velocidade_y += GRAVIDADE

        jogador.y += round(velocidade_y)

        no_chao = False

        # Colisões verticais
        for obstaculo in plataformas + chao:

            if jogador.colliderect(obstaculo):

                if velocidade_y > 0 and posicao_anterior.bottom <= obstaculo.top:

                    jogador.bottom = obstaculo.top
                    velocidade_y = 0
                    no_chao = True

                elif velocidade_y < 0 and posicao_anterior.top >= obstaculo.bottom:

                    jogador.top = obstaculo.bottom
                    velocidade_y = 0

        # Limites do mapa
        if jogador.left < 0:
            jogador.left = 0

        if jogador.right > LARGURA_MAPA:
            jogador.right = LARGURA_MAPA

        # Cair em um buraco
        caiu = jogador.top > ALTURA

        if caiu:
            receber_dano()

        if not caiu:

            # Atualizar inimigos
            for inimigo in inimigos:
                inimigo.atualizar()

            # Combate
            for inimigo in inimigos[:]:

                if jogador.colliderect(inimigo.rect):

                    # Ataque por cima
                    if velocidade_y > 0 and posicao_anterior.bottom <= inimigo.rect.top:

                        jogador.bottom = inimigo.rect.top
                        velocidade_y = -10
                        no_chao = False

                        inimigos.remove(inimigo)
                        pontuacao += 100

                    # Receber dano
                    elif tempo_atual - ultimo_dano >= TEMPO_INVULNERAVEL:

                        receber_dano()
                        break

            if not game_over:

                # Coletar milhos
                for milho in milhos[:]:

                    if jogador.colliderect(milho):

                        milhos.remove(milho)

                        milhos_coletados += 1
                        pontuacao += 10

                # Ativar checkpoints
                for indice, checkpoint in enumerate(checkpoints):

                    if jogador.colliderect(checkpoint):

                        if indice > checkpoint_ativo:

                            checkpoint_ativo = indice

                            posicao_checkpoint = (
                                checkpoint.centerx - 25,
                                450
                            )

                # Verificar vitória
                if jogador.colliderect(chegada):

                    vitoria = True

                    # Pontos extras por concluir a fase
                    pontuacao += 500

        # Atualizar câmera
        camera_x = jogador.centerx - LARGURA // 2

        camera_x = max(0, camera_x)

        camera_x = min(
            camera_x,
            LARGURA_MAPA - LARGURA
        )


        # Desenhar fundo
    desenhar_fundo(tela, camera_x)

    # Desenhar chão
    for parte in chao:
        desenhar_chao(tela, parte, camera_x)

    # Desenhar plataformas
    for plataforma in plataformas:
        desenhar_plataforma(tela, plataforma, camera_x)

    # Desenhar milhos
    for milho in milhos:
        tela.blit(
            sprite_milho,
            milho.move(-camera_x, 0)
        )
    # Desenhar checkpoints
    for indice, checkpoint in enumerate(checkpoints):

        cor = CINZA

        if indice <= checkpoint_ativo:
            cor = VERDE_CHECKPOINT

        x = checkpoint.x - camera_x

        # Poste
        pygame.draw.rect(
            tela,
            PRETO,
            (x, checkpoint.y, 6, 100)
        )

        # Bandeira
        pygame.draw.rect(
            tela,
            cor,
            (x + 6, checkpoint.y, 35, 25)
        )

    # Desenhar bandeira de chegada
    x_chegada = chegada.x - camera_x

    pygame.draw.rect(
        tela,
        PRETO,
        (x_chegada, chegada.y, 6, 150)
    )

    pygame.draw.rect(
        tela,
        AMARELO,
        (x_chegada + 6, chegada.y, 40, 35)
    )

    # Desenhar inimigos
    for inimigo in inimigos:
        inimigo.desenhar(tela, camera_x)

    # Invulnerabilidade temporária
    invulneravel = (
        tempo_atual - ultimo_dano < TEMPO_INVULNERAVEL
    )

    # Desenhar jogador
    if not invulneravel or tempo_atual // 100 % 2 == 0:

        imagem_galo = sprite_galo

        if direcao_jogador == -1:

            imagem_galo = pygame.transform.flip(
                sprite_galo, True, False
            )

        tela.blit(
            imagem_galo,
            (
                jogador.centerx - 32 - camera_x,
                jogador.bottom - 64
            )
        )
    # Interface
    texto_vidas = fonte.render(
        f"Vidas: {vidas}", True, PRETO
    )

    texto_pontos = fonte.render(
        f"Pontos: {pontuacao}", True, PRETO
    )

    texto_milhos = fonte.render(
        f"Milhos: {milhos_coletados}/{total_milhos}",
        True,
        PRETO
    )

    texto_checkpoint = fonte.render(
        f"Checkpoint: {checkpoint_ativo + 1}/2",
        True,
        PRETO
    )

    tela.blit(texto_vidas, (20, 20))
    tela.blit(texto_pontos, (200, 20))
    tela.blit(texto_milhos, (430, 20))
    tela.blit(texto_checkpoint, (680, 20))

    # Tela de vitória ou derrota
    if game_over or vitoria:

        escurecimento = pygame.Surface(
            (LARGURA, ALTURA),
            pygame.SRCALPHA
        )

        escurecimento.fill((0, 0, 0, 180))

        tela.blit(escurecimento, (0, 0))

        if game_over:

            desenhar_texto(
                "GAME OVER",
                fonte_grande,
                VERMELHO,
                180
            )

        else:

            desenhar_texto(
                "FASE CONCLUIDA!",
                fonte_grande,
                AMARELO,
                180
            )

        desenhar_texto(
            f"Pontuacao final: {pontuacao}",
            fonte,
            BRANCO,
            260
        )

        desenhar_texto(
            f"Milhos coletados: {milhos_coletados}/{total_milhos}",
            fonte,
            BRANCO,
            300
        )

        desenhar_texto(
            "Pressione R para jogar novamente",
            fonte,
            BRANCO,
            380
        )

        desenhar_texto(
            "Pressione ESC para sair",
            fonte,
            BRANCO,
            420
        )

    # Atualizar tela
    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
