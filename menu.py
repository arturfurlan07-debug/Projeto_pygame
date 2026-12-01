from fases import FASES
import pygame

from configuracoes import LARGURA, ALTURA
from visual import criar_galo, desenhar_fundo


class Menu:

    def __init__(self):

        self.fase_selecionada = 0
        self.opcoes = ["Jogar", "Controles", "Sair"]
        self.selecionado = 0

        self.fonte_titulo = pygame.font.Font(None, 90)
        self.fonte_opcoes = pygame.font.Font(None, 42)
        self.fonte_texto = pygame.font.Font(None, 30)

        self.galo = pygame.transform.scale(
            criar_galo(), (128, 128)
        )

    def navegar(self, tecla):

        if tecla == pygame.K_UP or tecla == pygame.K_w:

            self.selecionado -= 1

        elif tecla == pygame.K_DOWN or tecla == pygame.K_s:

            self.selecionado += 1

        self.selecionado %= len(self.opcoes)

        if tecla == pygame.K_RETURN:

            return self.opcoes[self.selecionado]

        return None

    def texto(self, tela, mensagem, fonte, cor, y):

        imagem = fonte.render(mensagem, True, cor)

        rect = imagem.get_rect(
            center=(LARGURA // 2, y)
        )

        tela.blit(imagem, rect)

    def fundo(self, tela):

        desenhar_fundo(tela, 0)

        camada = pygame.Surface(
            (LARGURA, ALTURA), pygame.SRCALPHA
        )

        camada.fill((10, 15, 25, 210))

        tela.blit(camada, (0, 0))

    def desenhar(self, tela):

        self.fundo(tela)

        self.texto(
            tela, "GALO DA FATEC",
            self.fonte_titulo,
            (255, 215, 0), 90
        )

        self.texto(
            tela, "Uma aventura pelo campus",
            self.fonte_texto,
            (255, 255, 255), 150
        )

        tela.blit(
            self.galo,
            (LARGURA // 2 - 64, 180)
        )

        for indice, opcao in enumerate(self.opcoes):

            cor = (255, 255, 255)

            if indice == self.selecionado:
                cor = (255, 215, 0)
                opcao = "> " + opcao + " <"

            self.texto(
                tela, opcao,
                self.fonte_opcoes,
                cor, 350 + indice * 55
            )

        self.texto(
            tela, "Setas para navegar | ENTER para selecionar",
            self.fonte_texto,
            (200, 200, 200), 535
        )

        self.texto(
            tela, "Fatec Rio Claro - Inteligencia Artificial",
            self.fonte_texto,
            (200, 200, 200), 570
        )

    def desenhar_controles(self, tela):

        self.fundo(tela)

        self.texto(
            tela, "CONTROLES",
            self.fonte_titulo,
            (255, 215, 0), 90
        )

        controles = [
            "A / Seta esquerda - Andar para esquerda",
            "D / Seta direita - Andar para direita",
            "ESPACO - Pular",
            "P ou ESC - Pausar",
            "R - Reiniciar apos vencer ou perder",
            "Pule sobre os robos para derrota-los"
        ]

        for indice, controle in enumerate(controles):

            self.texto(
                tela, controle,
                self.fonte_texto,
                (255, 255, 255),
                190 + indice * 48
            )

        self.texto(
            tela, "Pressione ESC para voltar",
            self.fonte_opcoes,
            (255, 215, 0), 540
        )

    def desenhar_pausa(self, tela):

        self.fundo(tela)

        self.texto(
            tela, "JOGO PAUSADO",
            self.fonte_titulo,
            (255, 215, 0), 180
        )

        self.texto(
            tela, "P ou ESC - Continuar",
            self.fonte_opcoes,
            (255, 255, 255), 300
        )

        self.texto(
            tela, "R - Reiniciar partida",
            self.fonte_opcoes,
            (255, 255, 255), 360
        )

        self.texto(
            tela, "M - Menu principal",
            self.fonte_opcoes,
            (255, 255, 255), 420
        )

    def navegar_fases(self, tecla):

        if tecla in (pygame.K_LEFT, pygame.K_a):

            self.fase_selecionada -= 1

        elif tecla in (pygame.K_RIGHT, pygame.K_d):

            self.fase_selecionada += 1

        elif tecla in (pygame.K_UP, pygame.K_w):

            self.fase_selecionada -= 3

        elif tecla in (pygame.K_DOWN, pygame.K_s):

            self.fase_selecionada += 3

        self.fase_selecionada %= len(FASES)

        if tecla == pygame.K_RETURN:

            return self.fase_selecionada

        return None


    def desenhar_fases(self, tela):

        self.fundo(tela)

        self.texto(
            tela,
            "SELECIONE A FASE",
            self.fonte_titulo,
            (255, 215, 0),
            75
        )

        for indice, fase in enumerate(FASES):

            coluna = indice % 3
            linha = indice // 3

            x = 65 + coluna * 300
            y = 150 + linha * 150

            card = pygame.Rect(x, y, 270, 125)

            selecionado = (
                indice == self.fase_selecionada
            )

            cor = (65, 65, 85)

            if selecionado:
                cor = (115, 75, 150)

            pygame.draw.rect(
                tela, cor, card,
                border_radius=12
            )

            cor_borda = (110, 110, 130)

            if selecionado:
                cor_borda = (255, 215, 0)

            pygame.draw.rect(
                tela, cor_borda, card,
                width=3,
                border_radius=12
            )

            numero = self.fonte_opcoes.render(
                f"FASE {indice + 1}",
                True,
                (255, 215, 0)
            )

            nome = self.fonte_texto.render(
                fase["nome"],
                True,
                (255, 255, 255)
            )

            tela.blit(
                numero,
                numero.get_rect(
                    center=(card.centerx, y + 35)
                )
            )

            tela.blit(
                nome,
                nome.get_rect(
                    center=(card.centerx, y + 85)
                )
            )

        descricao = FASES[
            self.fase_selecionada
        ]["descricao"]

        self.texto(
            tela, descricao,
            self.fonte_texto,
            (255, 255, 255),
            465
        )

        self.texto(
            tela,
            "Setas: navegar | ENTER: jogar",
            self.fonte_texto,
            (200, 200, 200),
            525
        )

        self.texto(
            tela,
            "ESC: voltar ao menu",
            self.fonte_texto,
            (200, 200, 200),
            565
        )
