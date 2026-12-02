
import pygame

from fases import FASES
from configuracoes import LARGURA, ALTURA
from visual import criar_galo, desenhar_chao
from cenarios import (
    desenhar_cenario,
    desenhar_plataforma_tematica
)
from mapa import criar_mapa


class Menu:

    def __init__(self):

        self.fase_selecionada = 0
        self.opcoes = [
            "Jogar",
            "Controles",
            "Configuracoes",
            "Sair"
        ]
        self.selecionado = 0

        self.fonte_titulo = pygame.font.Font(None, 85)
        self.fonte_opcoes = pygame.font.Font(None, 40)
        self.fonte_texto = pygame.font.Font(None, 28)
        self.fonte_pequena = pygame.font.Font(None, 23)

        self.dourado = (245, 205, 75)
        self.branco = (245, 245, 245)
        self.cinza = (185, 190, 205)

        # Animações do galo no menu
        self.galos = [
            pygame.transform.scale(
                criar_galo(i, "parado"),
                (240, 240)
            )
            for i in range(3)
        ]

        # Gerar miniaturas uma única vez
        self.miniaturas = [
            self.criar_miniatura(i)
            for i in range(len(FASES))
        ]

        # Fundo do menu
        self.fundo_menu = pygame.Surface(
            (LARGURA, ALTURA)
        )

        desenhar_cenario(
            self.fundo_menu, 0, 0
        )

        pygame.draw.rect(
            self.fundo_menu,
            (110, 115, 125),
            (0, 500, LARGURA, 100)
        )

        # Camada escura
        self.camada = pygame.Surface(
            (LARGURA, ALTURA),
            pygame.SRCALPHA
        )

        self.camada.fill((15, 18, 30, 205))


    def criar_miniatura(self, fase):

        imagem = pygame.Surface(
            (LARGURA, ALTURA)
        )

        desenhar_cenario(imagem, 0, fase)

        chao, plataformas, _, _, _ = criar_mapa(fase)

        for parte in chao:

            desenhar_chao(
                imagem, parte, 0
            )

        for plataforma in plataformas:

            desenhar_plataforma_tematica(
                imagem, plataforma, 0, fase
            )

        return pygame.transform.scale(
            imagem, (250, 100)
        )


    def navegar(self, tecla):

        if tecla in (pygame.K_UP, pygame.K_w):

            self.selecionado -= 1

        elif tecla in (pygame.K_DOWN, pygame.K_s):

            self.selecionado += 1

        self.selecionado %= len(self.opcoes)

        if tecla == pygame.K_RETURN:

            return self.opcoes[self.selecionado]

        return None


    def texto(self, tela, mensagem, fonte, cor, y):

        imagem = fonte.render(
            mensagem, True, cor
        )

        rect = imagem.get_rect(
            center=(LARGURA // 2, y)
        )

        tela.blit(imagem, rect)


    def fundo(self, tela):

        tela.blit(self.fundo_menu, (0, 0))
        tela.blit(self.camada, (0, 0))


    def desenhar_botao(
        self, tela, rect, texto, selecionado
    ):

        cor = (
            (110, 75, 150)
            if selecionado
            else (40, 45, 65)
        )

        borda = (
            self.dourado
            if selecionado
            else (100, 105, 130)
        )

        # Sombra
        pygame.draw.rect(
            tela,
            (15, 15, 25),
            rect.move(0, 5),
            border_radius=10
        )

        # Botão
        pygame.draw.rect(
            tela, cor, rect,
            border_radius=10
        )

        pygame.draw.rect(
            tela, borda, rect,
            width=3,
            border_radius=10
        )

        imagem = self.fonte_opcoes.render(
            texto, True,
            self.dourado
            if selecionado
            else self.branco
        )

        tela.blit(
            imagem,
            imagem.get_rect(center=rect.center)
        )

        if selecionado:

            pygame.draw.polygon(
                tela,
                self.dourado,
                [
                    (rect.x + 15, rect.centery - 8),
                    (rect.x + 27, rect.centery),
                    (rect.x + 15, rect.centery + 8)
                ]
            )


    def desenhar(self, tela):

        self.fundo(tela)

        self.texto(
            tela,
            "GALO DA FATEC",
            self.fonte_titulo,
            self.dourado,
            85
        )

        self.texto(
            tela,
            "Uma aventura pelo campus",
            self.fonte_texto,
            self.branco,
            145
        )

        # Painel do galo
        painel = pygame.Rect(
            100, 190, 360, 305
        )

        pygame.draw.rect(
            tela, (30, 35, 50),
            painel,
            border_radius=16
        )

        pygame.draw.rect(
            tela, (100, 105, 130),
            painel, 2,
            border_radius=16
        )

        # Sombra abaixo do galo
        pygame.draw.ellipse(
            tela, (18, 20, 30),
            (175, 425, 210, 28)
        )

        quadro = (
            pygame.time.get_ticks() // 250
        ) % len(self.galos)

        galo = self.galos[quadro]

        tela.blit(
            galo, (160, 190)
        )

        texto = self.fonte_texto.render(
            "O protagonista da Fatec",
            True, self.cinza
        )

        tela.blit(
            texto,
            texto.get_rect(
                center=(280, 470)
            )
        )

        # Botões principais
        for i, opcao in enumerate(self.opcoes):

            rect = pygame.Rect(
                540,
                205 + i * 85,
                340,
                65
            )

            self.desenhar_botao(
                tela,
                rect,
                opcao,
                i == self.selecionado
            )

        self.texto(
            tela,
            "Setas para navegar | ENTER para selecionar",
            self.fonte_pequena,
            self.cinza,
            545
        )

        self.texto(
            tela,
            "Fatec Rio Claro - Inteligencia Artificial",
            self.fonte_pequena,
            self.cinza,
            575
        )

        versao = self.fonte_pequena.render(
            "V2.0", True, self.dourado
        )

        tela.blit(
            versao,
            (LARGURA - 65, ALTURA - 25)
        )


    def desenhar_controles(self, tela):

        self.fundo(tela)

        self.texto(
            tela,
            "CONTROLES",
            self.fonte_titulo,
            self.dourado,
            60
        )

        controles = [
            ("A / D ou SETAS", "Movimentar o galo"),
            ("ESPACO", "Pular"),
            ("SEGURAR ESPACO", "Planar durante a queda"),
            ("E", "Conversar com NPCs"),
            ("ENTER / E", "Avancar dialogo"),
            ("P / ESC", "Pausar ou continuar"),
            ("R", "Reiniciar na pausa ou resultado"),
            ("M", "Voltar ao menu na pausa ou resultado"),
            ("F2", "Ativar ou desativar musica"),
            ("F4 / F5", "Diminuir / aumentar volume"),
            ("F3", "Exibir colisoes"),
            ("F11", "Alternar tela cheia")
        ]

        for i, (tecla, descricao) in enumerate(controles):

            y = 115 + i * 35

            pygame.draw.rect(
                tela, (40, 45, 65),
                (90, y, 820, 34),
                border_radius=6
            )

            imagem_tecla = self.fonte_texto.render(
                tecla, True, self.dourado
            )

            imagem_descricao = self.fonte_texto.render(
                descricao, True, self.branco
            )

            tela.blit(
                imagem_tecla, (115, y + 7)
            )

            tela.blit(
                imagem_descricao, (385, y + 7)
            )

        self.texto(
            tela,
            "ESC - Voltar ao menu",
            self.fonte_texto,
            self.cinza,
            560
        )



    def desenhar_configuracoes(self, tela, sons):

        self.fundo(tela)

        self.texto(
            tela,
            "CONFIGURACOES",
            self.fonte_titulo,
            self.dourado,
            80
        )

        painel = pygame.Rect(150, 150, 700, 350)

        pygame.draw.rect(
            tela, (30, 35, 50),
            painel, border_radius=15
        )

        pygame.draw.rect(
            tela, self.dourado,
            painel, 2, border_radius=15
        )

        volume = sons.obter_volume()

        self.texto(
            tela,
            f"Volume da musica: {volume}%",
            self.fonte_opcoes,
            self.branco,
            200
        )

        barra = pygame.Rect(250, 240, 500, 22)

        pygame.draw.rect(
            tela, (65, 70, 85),
            barra, border_radius=6
        )

        if volume > 0:

            pygame.draw.rect(
                tela, self.dourado,
                (250, 240, int(500 * volume / 100), 22),
                border_radius=6
            )

        self.texto(
            tela,
            "SETAS ESQUERDA / DIREITA - Ajustar volume",
            self.fonte_texto,
            self.cinza,
            295
        )

        self.texto(
            tela,
            "F2 - Mutar ou desmutar musica",
            self.fonte_texto,
            self.cinza,
            330
        )

        tela_cheia = bool(
            tela.get_flags() & pygame.FULLSCREEN
        )

        modo = "Ativada" if tela_cheia else "Desativada"

        self.texto(
            tela,
            f"Tela cheia: {modo}",
            self.fonte_opcoes,
            self.branco,
            390
        )

        self.texto(
            tela,
            "ENTER / F11 - Alternar tela cheia",
            self.fonte_texto,
            self.cinza,
            435
        )

        self.texto(
            tela,
            "ESC - Voltar ao menu",
            self.fonte_texto,
            self.dourado,
            550
        )



    def desenhar_pausa(self, tela):

        self.fundo(tela)

        self.texto(
            tela,
            "JOGO PAUSADO",
            self.fonte_titulo,
            self.dourado,
            140
        )

        opcoes = [
            "P / ESC - Continuar",
            "R - Reiniciar partida",
            "M - Menu principal"
        ]

        for i, opcao in enumerate(opcoes):

            rect = pygame.Rect(
                LARGURA // 2 - 240,
                230 + i * 80,
                480,
                60
            )

            self.desenhar_botao(
                tela,
                rect,
                opcao,
                i == 0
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
            self.dourado,
            65
        )

        for i, fase in enumerate(FASES):

            coluna = i % 3
            linha = i // 3

            x = 65 + coluna * 300
            y = 120 + linha * 180

            card = pygame.Rect(
                x, y, 270, 160
            )

            selecionado = (
                i == self.fase_selecionada
            )

            cor = (
                (105, 70, 145)
                if selecionado
                else (40, 45, 65)
            )

            borda = (
                self.dourado
                if selecionado
                else (100, 105, 130)
            )

            pygame.draw.rect(
                tela, cor, card,
                border_radius=10
            )

            # Miniatura do cenário
            tela.blit(
                self.miniaturas[i],
                (x + 10, y + 10)
            )

            # Número da fase
            pygame.draw.rect(
                tela,
                (25, 30, 45),
                (x + 15, y + 15, 85, 24),
                border_radius=4
            )

            numero = self.fonte_pequena.render(
                f"FASE {i + 1}",
                True,
                self.dourado
            )

            tela.blit(
                numero, (x + 24, y + 19)
            )

            # Nome da fase
            nome = self.fonte_texto.render(
                fase["nome"],
                True,
                self.branco
            )

            tela.blit(
                nome,
                nome.get_rect(
                    center=(card.centerx, y + 135)
                )
            )

            pygame.draw.rect(
                tela,
                borda,
                card,
                width=3,
                border_radius=10
            )

        descricao = FASES[
            self.fase_selecionada
        ]["descricao"]

        self.texto(
            tela,
            descricao,
            self.fonte_texto,
            self.branco,
            495
        )

        self.texto(
            tela,
            "Setas - Navegar | ENTER - Jogar",
            self.fonte_pequena,
            self.cinza,
            540
        )

        self.texto(
            tela,
            "ESC - Voltar ao menu",
            self.fonte_pequena,
            self.cinza,
            570
        )
