mostrar_colisoes = False
import random
import pygame

from npcs import criar_npc, desenhar_dialogo
from cenarios import (
    desenhar_cenario,
    desenhar_vidro_secretaria,
    desenhar_plataforma_tematica
)
from menu import Menu
from sons import Sons
from configuracoes import *
from mapa import criar_mapa
from inimigos import criar_inimigos
from fases import FASES
from visual import (
    criar_galo,
    criar_milho,
    desenhar_chao,
    desenhar_milho,
    desenhar_hud
)
pygame.init()

# Configurações da janela
tela = pygame.display.set_mode(
    (LARGURA, ALTURA),
    pygame.SCALED
)

pygame.display.set_icon(criar_galo())
pygame.display.set_caption("Galo da Fatec - V2.2")

relogio = pygame.time.Clock()

fonte = pygame.font.Font(None, 32)
fonte_grande = pygame.font.Font(None, 70)
menu = Menu()
sons = Sons()
sons.iniciar_musica()
volume_ate = 0

estado = "menu"
inicio_pausa = 0

CINZA = (120, 120, 120)
VERDE_CHECKPOINT = (30, 200, 80)

# Fase atual
fase_atual = 0

# Criar cenário
chao, plataformas, milhos, checkpoints, chegada = criar_mapa(fase_atual)

inimigos = criar_inimigos(fase_atual)
# Personagem da fase
npc = criar_npc(fase_atual)

# Sistema de diálogo
dialogo_aberto = False
indice_dialogo = 0
inicio_dialogo = 0
inicio_fala = 0
# Jogador
jogador = pygame.Rect(100, 450, 50, 50)

# Animações do jogador
sprites_parado = [
    criar_galo(i, "parado") for i in range(3)
]

sprites_andando = [
    criar_galo(i, "andando") for i in range(4)
]

sprite_pulando = criar_galo(0, "pulando")
sprites_planando = [
    criar_galo(i, "planando")
    for i in range(4)
]

sprite_milho = criar_milho()

direcao_jogador = 1
movimento_x = 0

particulas = []
pontos_flutuantes = []

velocidade_y = 0
no_chao = True
planando = False
tempo_planar_restante = TEMPO_PLANAR

ultimo_contato_chao = -1000
pedido_pulo = -1000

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
    global ultimo_contato_chao, pedido_pulo
    global planando, tempo_planar_restante

    planando = False
    tempo_planar_restante = TEMPO_PLANAR

    vidas -= 1
    ultimo_contato_chao = -1000
    pedido_pulo = -1000
    sons.tocar("dano")
    ultimo_dano = pygame.time.get_ticks()

    if vidas <= 0:
        game_over = True
        sons.tocar("derrota")
    else:
        if checkpoint_ativo >= 0:

            jogador.topleft = encontrar_posicao_segura(
                checkpoints[checkpoint_ativo]
            )

        else:

            jogador.topleft = posicao_checkpoint

        velocidade_y = 0
        no_chao = True


# Função para reiniciar o jogo
def reiniciar_jogo():

    global npc, dialogo_aberto, indice_dialogo, inicio_dialogo
    global total_milhos
    global chao, plataformas, milhos, checkpoints, chegada
    global inimigos, vidas, pontuacao, milhos_coletados
    global velocidade_y, no_chao, ultimo_dano
    global camera_x, game_over, vitoria
    global posicao_checkpoint, checkpoint_ativo
    global direcao_jogador, movimento_x
    global ultimo_contato_chao, pedido_pulo
    global inicio_fala
    global planando, tempo_planar_restante

    planando = False
    tempo_planar_restante = TEMPO_PLANAR
    particulas.clear()
    pontos_flutuantes.clear()

    direcao_jogador = 1
    movimento_x = 0

    chao, plataformas, milhos, checkpoints, chegada = criar_mapa(fase_atual)

    inimigos = criar_inimigos(fase_atual)
    npc = criar_npc(fase_atual)

    dialogo_aberto = False
    indice_dialogo = 0
    inicio_dialogo = 0

    total_milhos = len(milhos)


    jogador.topleft = (100, 450)

    vidas = VIDAS_INICIAIS
    pontuacao = 0
    milhos_coletados = 0

    velocidade_y = 0
    no_chao = True

    ultimo_contato_chao = -1000
    pedido_pulo = -1000
    inicio_fala = 0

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


# Criar partículas
def criar_particulas(x, y, cor):

    for _ in range(12):

        particulas.append({
            "x": float(x),
            "y": float(y),
            "vx": random.uniform(-3, 3),
            "vy": random.uniform(-5, -1),
            "tempo": 25,
            "cor": cor
        })


# Atualizar e desenhar partículas
def atualizar_particulas():

    for particula in particulas[:]:

        particula["x"] += particula["vx"]
        particula["y"] += particula["vy"]

        particula["vy"] += 0.25
        particula["tempo"] -= 1

        if particula["tempo"] <= 0:

            particulas.remove(particula)

        else:

            pygame.draw.circle(
                tela,
                particula["cor"],
                (
                    int(particula["x"] - camera_x),
                    int(particula["y"])
                ),
                3
            )

# Criar texto de pontuação flutuante
def criar_pontos_flutuantes(x, y, valor, cor):

    pontos_flutuantes.append({
        "x": x,
        "y": float(y),
        "valor": valor,
        "cor": cor,
        "tempo": 60
    })


# Atualizar e desenhar pontos flutuantes
def desenhar_pontos_flutuantes():

    for ponto in pontos_flutuantes[:]:

        if not dialogo_aberto:

            ponto["y"] -= 0.8
            ponto["tempo"] -= 1

        if ponto["tempo"] <= 0:

            pontos_flutuantes.remove(ponto)
            continue

        texto = fonte.render(
            f"+{ponto['valor']}",
            True,
            ponto["cor"]
        )

        sombra = fonte.render(
            f"+{ponto['valor']}",
            True,
            (20, 20, 25)
        )

        rect = texto.get_rect(
            center=(
                int(ponto["x"] - camera_x),
                int(ponto["y"])
            )
        )

        # Desaparecer gradualmente
        alpha = min(255, ponto["tempo"] * 8)

        texto.set_alpha(alpha)
        sombra.set_alpha(alpha)

        tela.blit(sombra, rect.move(2, 2))
        tela.blit(texto, rect)
# Encontrar posição segura para reaparecer
def encontrar_posicao_segura(checkpoint):

    centro = checkpoint.centerx

    for distancia in range(0, 401, 10):

        for direcao in [1, -1]:

            x = centro - 25 + distancia * direcao

            candidato = pygame.Rect(
                x, 450, 50, 50
            )

            if (
                candidato.left < 0
                or candidato.right > LARGURA_MAPA
            ):
                continue

            # Verificar se existe chão
            tem_chao = any(
                parte.left <= candidato.left
                and parte.right >= candidato.right
                and parte.top == candidato.bottom
                for parte in chao
            )

            # Verificar obstáculos
            livre = not any(
                candidato.colliderect(plataforma)
                for plataforma in plataformas
            )

            # Evitar nascer junto a um inimigo
            seguro = not any(
                candidato.inflate(60, 20).colliderect(
                    inimigo.rect
                )
                for inimigo in inimigos
            )

            if tem_chao and livre and seguro:
                return candidato.topleft

    return (100, 450)

# Indicador temporario de volume
def desenhar_volume():

    if pygame.time.get_ticks() >= volume_ate:
        return

    volume = sons.obter_volume()

    painel = pygame.Rect(
        LARGURA - 270, 90, 250, 85
    )

    pygame.draw.rect(
        tela, (25, 30, 45),
        painel, border_radius=10
    )

    pygame.draw.rect(
        tela, AMARELO,
        painel, 2, border_radius=10
    )

    mensagem = fonte.render(
        f"Volume: {volume}%",
        True, BRANCO
    )

    tela.blit(
        mensagem,
        (painel.x + 15, painel.y + 10)
    )

    pygame.draw.rect(
        tela, (75, 80, 95),
        (painel.x + 15, painel.y + 50, 220, 15),
        border_radius=5
    )

    if volume > 0:

        pygame.draw.rect(
            tela, AMARELO,
            (
                painel.x + 15,
                painel.y + 50,
                int(220 * volume / 100),
                15
            ),
            border_radius=5
        )



# Loop principal
while executando:

    tempo_atual = pygame.time.get_ticks()

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            executando = False

        if evento.type == pygame.KEYDOWN:
            # Alternar tela cheia
            if evento.key == pygame.K_F11:

                pygame.display.toggle_fullscreen()
                continue            
             # Ativar ou desativar música
            # Mutar ou desmutar musica
            if evento.key == pygame.K_F2:

                sons.alternar_musica()
                volume_ate = tempo_atual + 2000
                continue

            # Diminuir volume
            if evento.key == pygame.K_F4:

                sons.ajustar_volume(-0.10)
                volume_ate = tempo_atual + 2000
                continue

            # Aumentar volume
            if evento.key == pygame.K_F5:

                sons.ajustar_volume(0.10)
                volume_ate = tempo_atual + 2000
                continue

            # Exibir ou ocultar colisoes
            if evento.key == pygame.K_F3:

                mostrar_colisoes = not mostrar_colisoes
                continue
             # Controlar diálogo aberto
            if dialogo_aberto:

                if evento.key == pygame.K_ESCAPE:

                    dialogo_aberto = False

                    ultimo_dano += tempo_atual - inicio_dialogo

                elif evento.key in (
                    pygame.K_e,
                    pygame.K_RETURN
                ):

                    duracao_fala = len(
                        npc.falas[indice_dialogo]
                    ) * 25

                    if tempo_atual - inicio_fala < duracao_fala:

                        inicio_fala = tempo_atual - duracao_fala

                        continue

                    indice_dialogo += 1
                    inicio_fala = tempo_atual

                    if indice_dialogo >= len(npc.falas):

                        dialogo_aberto = False
                        indice_dialogo = 0

                        ultimo_dano += tempo_atual - inicio_dialogo

                continue

            # Iniciar conversa com NPC
            if (
                estado == "jogo"
                and not game_over
                and not vitoria
                and evento.key == pygame.K_e
                and npc.perto(jogador)
            ):

                dialogo_aberto = True
                indice_dialogo = 0
                inicio_dialogo = tempo_atual
                inicio_fala = tempo_atual

                movimento_x = 0

                sons.tocar("menu")

                continue

            # Menu principal
            if estado == "menu":

                opcao = menu.navegar(evento.key)

                if evento.key in (
                    pygame.K_UP,
                    pygame.K_DOWN,
                    pygame.K_w,
                    pygame.K_s,
                    pygame.K_RETURN
                ):
                    sons.tocar("menu")

                if opcao == "Jogar":

                    estado = "fases"

                elif opcao == "Controles":

                    estado = "controles"

                elif opcao == "Configuracoes":

                    estado = "configuracoes"

                elif opcao == "Sair":

                    executando = False
            # Selecao de fases
            elif estado == "fases":

                if evento.key == pygame.K_ESCAPE:

                    estado = "menu"

                else:

                    escolha = menu.navegar_fases(
                        evento.key
                    )

                    if evento.key in (
                        pygame.K_UP,
                        pygame.K_DOWN,
                        pygame.K_LEFT,
                        pygame.K_RIGHT,
                        pygame.K_w,
                        pygame.K_a,
                        pygame.K_s,
                        pygame.K_d,
                        pygame.K_RETURN
                    ):

                        sons.tocar("menu")

                    if escolha is not None:

                        fase_atual = escolha

                        reiniciar_jogo()

                        estado = "jogo"

            # Tela de controles
            elif estado == "controles":

                if evento.key == pygame.K_ESCAPE:

                    estado = "menu"
            # Configuracoes
            elif estado == "configuracoes":

                if evento.key == pygame.K_ESCAPE:

                    estado = "menu"

                elif evento.key == pygame.K_LEFT:

                    sons.ajustar_volume(-0.10)

                elif evento.key == pygame.K_RIGHT:

                    sons.ajustar_volume(0.10)

                elif evento.key == pygame.K_RETURN:

                    pygame.display.toggle_fullscreen()
            # Jogo pausado
            elif estado == "pausa":

                if evento.key in (
                    pygame.K_p, pygame.K_ESCAPE
                ):

                    ultimo_dano += tempo_atual - inicio_pausa

                    estado = "jogo"

                elif evento.key == pygame.K_r:

                    reiniciar_jogo()
                    estado = "jogo"

                elif evento.key == pygame.K_m:

                    estado = "menu"

            # Partida
            elif estado == "jogo":

                if game_over or vitoria:

                    if evento.key == pygame.K_r:

                        reiniciar_jogo()

                    elif evento.key == pygame.K_RETURN and vitoria:

                        if fase_atual < len(FASES) - 1:

                            fase_atual += 1

                            reiniciar_jogo()

                        else:

                            estado = "fases"

                    elif evento.key == pygame.K_m:

                        estado = "fases"

                    elif evento.key == pygame.K_ESCAPE:

                        estado = "menu"

                else:

                    if evento.key in (
                        pygame.K_p, pygame.K_ESCAPE
                    ):

                        inicio_pausa = tempo_atual
                        estado = "pausa"

                    elif evento.key == pygame.K_SPACE:

                        pedido_pulo = tempo_atual

    if not executando:
        break

    # Exibir menu principal
    if estado == "menu":

        menu.desenhar(tela)
        desenhar_volume()
        pygame.display.flip()
        relogio.tick(FPS)

        continue
    # Exibir selecao de fases
    if estado == "fases":

        menu.desenhar_fases(tela)
        desenhar_volume() 
        pygame.display.flip()
        relogio.tick(FPS)

        continue
    # Exibir controles
    if estado == "controles":

        menu.desenhar_controles(tela)
        desenhar_volume()
        pygame.display.flip()
        relogio.tick(FPS)

        continue
    # Exibir configuracoes
    if estado == "configuracoes":

        menu.desenhar_configuracoes(tela, sons)
        desenhar_volume()
        pygame.display.flip()
        relogio.tick(FPS)

        continue
    # Exibir pausa
    if estado == "pausa":

        menu.desenhar_pausa(tela)
        desenhar_volume()
        pygame.display.flip()
        relogio.tick(FPS)

        continue

    # Atualizar jogo
    if not game_over and not vitoria and not dialogo_aberto:

        # Registrar o último contato com o chão
        if no_chao:
            ultimo_contato_chao = tempo_atual
            tempo_planar_restante = TEMPO_PLANAR
            planando = False

        # Verificar se existe um pedido de pulo válido
        if (
            tempo_atual - pedido_pulo <= BUFFER_PULO
            and tempo_atual - ultimo_contato_chao <= TOLERANCIA_PULO
        ):

            velocidade_y = FORCA_PULO
            no_chao = False

            pedido_pulo = -1000
            ultimo_contato_chao = -1000

            sons.tocar("pulo")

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


        # Verificar se o galo pode planar
        planando = (
            not no_chao
            and velocidade_y > 0
            and teclas[pygame.K_SPACE]
            and tempo_planar_restante > 0
        )

        if planando:

            # Reduzir a velocidade da queda
            velocidade_y = min(
                velocidade_y + GRAVIDADE_PLANAR,
                VELOCIDADE_QUEDA_PLANAR
            )

            # Consumir o tempo disponivel
            tempo_planar_restante = max(
                0,
                tempo_planar_restante - (1000 / FPS)
            )

        else:

            # Gravidade normal
            velocidade_y += GRAVIDADE


        velocidade_antes_colisao = velocidade_y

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
                inimigo.atualizar(chao, plataformas)

            # Combate
            for inimigo in inimigos[:]:

                if jogador.colliderect(inimigo.rect):

                    # Ataque por cima
                    if (
                        velocidade_antes_colisao > 0
                        and posicao_anterior.bottom <= inimigo.rect.top + 6
                        and jogador.centery < inimigo.rect.centery
                    ):

                        jogador.bottom = inimigo.rect.top
                        velocidade_y = -10
                        no_chao = False

                        criar_particulas(
                            inimigo.rect.centerx,
                            inimigo.rect.centery,
                            (150, 160, 170)
                        )

                        inimigos.remove(inimigo)
                        pontuacao += 100

                        criar_pontos_flutuantes(
                            inimigo.rect.centerx,
                            inimigo.rect.top - 15,
                            100,
                            (80, 230, 120)
                        )

                        sons.tocar("inimigo")

                    # Receber dano
                    elif tempo_atual - ultimo_dano >= TEMPO_INVULNERAVEL:

                        receber_dano()
                        break

            if not game_over:

                # Coletar milhos
                for milho in milhos[:]:

                    if jogador.colliderect(milho):

                        criar_particulas(
                            milho.centerx,
                            milho.centery,
                            AMARELO
                        )

                        milhos.remove(milho)

                        milhos_coletados += 1
                        pontuacao += 10

                        criar_pontos_flutuantes(
                            milho.centerx,
                            milho.top - 15,
                            10,
                            (255, 220, 50)
                        )

                        sons.tocar("milho")
                # Ativar checkpoints
                for indice, checkpoint in enumerate(checkpoints):

                    if jogador.colliderect(checkpoint):

                        if indice > checkpoint_ativo:

                            checkpoint_ativo = indice
                            sons.tocar("checkpoint")

                            posicao_checkpoint = (
                                encontrar_posicao_segura(checkpoint)
                            )

                # Verificar objetivo da fase
                total_robos = len(FASES[fase_atual]["inimigos"])

                robos_derrotados = total_robos - len(inimigos)

                minimo_robos = FASES[fase_atual]["minimo_robos"]

                # Verificar vitória
                if jogador.colliderect(chegada):

                    if robos_derrotados >= minimo_robos:

                        vitoria = True
                        sons.tocar("vitoria")

                        # Pontos extras por concluir a fase
                        pontuacao += 500

        # Atualizar câmera
        camera_x = jogador.centerx - LARGURA // 2

        camera_x = max(0, camera_x)

        camera_x = min(
            camera_x,
            LARGURA_MAPA - LARGURA
        )


    # Desenhar cenário da fase atual
    desenhar_cenario(tela, camera_x, fase_atual)

    # Desenhar chão
    for parte in chao:
        desenhar_chao(tela, parte, camera_x)

    # Desenhar plataformas temáticas
    for plataforma in plataformas:

        desenhar_plataforma_tematica(
            tela,
            plataforma,
            camera_x,
            fase_atual
        )
    # Desenhar milhos animados
    for milho in milhos:

        desenhar_milho(
            tela,
            sprite_milho,
            milho,
            camera_x,
            tempo_atual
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
    # Desenhar NPC
    npc.desenhar(tela, camera_x, jogador)

    # Vidro na frente da Daniela
    if fase_atual == 0:
        desenhar_vidro_secretaria(tela, camera_x)
    # Invulnerabilidade temporária
    invulneravel = (
        tempo_atual - ultimo_dano < TEMPO_INVULNERAVEL
    )

    # Desenhar jogador animado
    if not invulneravel or tempo_atual // 100 % 2 == 0:

        if planando and not no_chao and velocidade_y > 0:

            quadro = (tempo_atual // 80) % len(sprites_planando)

            imagem_galo = sprites_planando[quadro]

        elif not no_chao:

            imagem_galo = sprite_pulando

        elif movimento_x != 0 and not game_over and not vitoria:

            quadro = (tempo_atual // 100) % len(sprites_andando)

            imagem_galo = sprites_andando[quadro]

        else:

            quadro = (tempo_atual // 250) % len(sprites_parado)

            imagem_galo = sprites_parado[quadro]

        if direcao_jogador == -1:

            imagem_galo = pygame.transform.flip(
                imagem_galo, True, False
            )

        limites_sprite = imagem_galo.get_bounding_rect()

        tela.blit(
            imagem_galo,
            (
                jogador.centerx - 32 - camera_x,
                jogador.bottom - limites_sprite.bottom
            )
        )
    # Efeitos visuais
    if not dialogo_aberto:
        atualizar_particulas()

    desenhar_pontos_flutuantes()

    # Visualização das colisões
    if mostrar_colisoes:

        for obstaculo in chao + plataformas:

            pygame.draw.rect(
                tela,
                (0, 255, 100),
                obstaculo.move(-int(camera_x), 0),
                2
            )

        pygame.draw.rect(
            tela,
            (255, 220, 0),
            jogador.move(-int(camera_x), 0),
            2
        )

        for inimigo in inimigos:

            pygame.draw.rect(
                tela,
                (255, 60, 60),
                inimigo.rect.move(-int(camera_x), 0),
                2
            )
    # Objetivo de combate
    total_robos = len(FASES[fase_atual]["inimigos"])

    robos_derrotados = total_robos - len(inimigos)

    minimo_robos = FASES[fase_atual]["minimo_robos"]

    robos_faltantes = max(
        0, minimo_robos - robos_derrotados
    )

    # Avisar caso o objetivo não tenha sido cumprido
    if (
        jogador.colliderect(chegada)
        and robos_faltantes > 0
        and not game_over
    ):

        painel = pygame.Rect(200, 110, 600, 85)

        pygame.draw.rect(
            tela, (30, 35, 45),
            painel, border_radius=10
        )

        pygame.draw.rect(
            tela, AMARELO,
            painel, 2, border_radius=10
        )

        desenhar_texto(
            "Objetivo incompleto!",
            fonte, AMARELO, 135
        )

        desenhar_texto(
            f"Derrote mais {robos_faltantes} robô(s).",
            fonte, BRANCO, 170
        )
    # Interface do jogador
    desenhar_hud(
        tela,
        vidas,
        pontuacao,
        milhos_coletados,
        total_milhos,
        FASES[fase_atual]["nome"],
        checkpoint_ativo,
        len(checkpoints),
        robos_derrotados,
        minimo_robos
    )


    # Tela de vitoria ou derrota
    if game_over or vitoria:

        escurecimento = pygame.Surface(
            (LARGURA, ALTURA),
            pygame.SRCALPHA
        )

        escurecimento.fill((0, 0, 0, 190))

        tela.blit(escurecimento, (0, 0))

        painel = pygame.Rect(160, 65, 680, 470)

        pygame.draw.rect(
            tela, (25, 30, 45),
            painel, border_radius=15
        )

        cor = VERMELHO if game_over else AMARELO

        pygame.draw.rect(
            tela, cor,
            painel, 3, border_radius=15
        )

        ultima_fase = fase_atual == len(FASES) - 1

        if game_over:

            titulo = "GAME OVER"

        elif ultima_fase:

            titulo = "FATEC SALVA!"

        else:

            titulo = "FASE CONCLUIDA!"

        desenhar_texto(
            titulo, fonte_grande, cor, 125
        )

        desenhar_texto(
            FASES[fase_atual]["nome"],
            fonte, BRANCO, 180
        )

        total_inimigos = len(
            FASES[fase_atual]["inimigos"]
        )

        derrotados = total_inimigos - len(inimigos)

        resultados = [
            f"Pontuacao: {pontuacao}",
            f"Milhos coletados: {milhos_coletados}/{total_milhos}",
            f"Robos derrotados: {derrotados}/{total_inimigos}",
            f"Vidas restantes: {vidas}/{VIDAS_INICIAIS}"
        ]

        for i, resultado in enumerate(resultados):

            desenhar_texto(
                resultado,
                fonte,
                BRANCO,
                230 + i * 38
            )

        pygame.draw.line(
            tela,
            (85, 90, 110),
            (200, 370),
            (800, 370),
            2
        )

        if vitoria:

            if ultima_fase:

                mensagem = "Obrigado por jogar Galo da Fatec!"

            else:

                mensagem = "ENTER - Proxima fase"

        else:

            mensagem = "Nao desista! Tente novamente."

        desenhar_texto(
            mensagem,
            fonte,
            cor,
            400
        )

        desenhar_texto(
            "R - Reiniciar | M - Selecao de fases",
            fonte,
            BRANCO,
            445
        )

        desenhar_texto(
            "ESC - Menu principal",
            fonte,
            BRANCO,
            480
        )

        if vitoria and ultima_fase:

            desenhar_texto(
                "ENTER - Selecao de fases",
                fonte,
                AMARELO,
                510
            )


    # Exibir caixa de diálogo
    if dialogo_aberto:

        desenhar_dialogo(
            tela,
            npc,
            indice_dialogo,
            tempo_atual - inicio_fala
        )

    # Atualizar tela
    desenhar_volume()
    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
#rodar o projeto , py -3.12 main.py