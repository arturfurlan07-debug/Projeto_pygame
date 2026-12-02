
import pygame
from pathlib import Path
from configuracoes import LARGURA, ALTURA
PASTA_NPCS = Path(__file__).resolve().parent / "assets" / "npcs"


# Informações dos personagens de cada fase
PERSONAGENS = [
    {
        "nome": "Daniela",
        "roupa": (185, 136, 91),
        "pele": (178, 126, 88),
        "cabelo": (35, 29, 30),
        "oculos": True,
        "sprite": "daniela_sprite.png",
        "retrato": "daniela_retrato.png",
        "falas": [
            "Bom dia, galo! Passeando pela Fatec de novo?",
            "Alguns robôs estão a solta!",
             "Você pode nos ajudar a resolver essa confusão?",
           "Tome cuidado e boa sorte, nosso pequeno herói!",
        ]
    },
    {
        "nome": "Aluno",
        "roupa": (55, 105, 175),
        "pele": (215, 170, 130),
        "cabelo": (65, 40, 25),
        "oculos": False,
        "acessorio": "mochila",
        "falas": [
            "E ai, galo! Indo para o segundo andar?",
            "Cuidado com os degraus!",
            "Daqui a pouco comeca a aula do Orlando."
]
    },
    {
        "nome": "Estudante",
        "roupa": (75, 145, 100),
        "pele": (155, 105, 75),
        "cabelo": (45, 30, 25),
        "acessorio": "livro",
        "oculos": False,
        "falas": [
            "E ai, galo! Tambem veio descansar entre as aulas?",
            "tem um problema...",
            "esses robos nao deixam ninguem em paz!"
        ]
    },
    {
        "nome": "Funcionario",
        "roupa": (130, 75, 130),
        "pele": (220, 175, 135),
        "cabelo": (75, 65, 60),
        "oculos": False,
        "acessorio": "cracha",
        "falas": [
            "Silencio! Estamos no auditorio!",
            "Hoje teremos uma apresentacao sobre Pygame.",
            "Mas Parece que os robos tomaram conta do palco."
        ]
    },
    {
        "nome": "Orlando",
        "roupa": (45, 45, 55),
        "pele": (215, 175, 145),
        "cabelo": (35, 30, 30),
        "oculos": True,
        "sprite": "orlando_sprite.png",
        "retrato": "orlando_retrato.png",
        "falas": [
            "Bom Dia Exímios Programadores!",
             "Hoje vamos estudar pilhas e filas em Estruturas de Dados.",
            "Mas parece que os robos invadiram a sala e atrapalharam a aula!",
            "Galo, preciso da sua ajuda para acabar com essa bagunca."
        ]
    },
    {
        "nome": "Professor",
        "roupa": (220, 225, 230),
        "pele": (185, 140, 100),
        "cabelo": (85, 80, 75),
        "acessorio": "jaleco",
        "oculos": True,
        "falas": [
            "Finalmente voce chegou, galo!",
            "Os robos perderam o controle.",
            "Conto com voce para salvar a Fatec!"
        ]
    }
]


# Retrato em pixel art
def criar_retrato(dados):

    imagem = pygame.Surface((48, 48), pygame.SRCALPHA)

    pele = dados["pele"]
    cabelo = dados["cabelo"]
    roupa = dados["roupa"]

    sombra = tuple(max(0, c - 30) for c in pele)
    luz = tuple(min(255, c + 22) for c in pele)

    # Cabelo
    pygame.draw.rect(imagem, cabelo, (8, 7, 32, 30))
    pygame.draw.rect(imagem, cabelo, (13, 3, 22, 8))

    # Mechas laterais
    pygame.draw.rect(imagem, cabelo, (5, 17, 8, 18))
    pygame.draw.rect(imagem, cabelo, (35, 15, 8, 20))
    pygame.draw.rect(imagem, cabelo, (9, 32, 8, 7))
    pygame.draw.rect(imagem, cabelo, (32, 32, 8, 7))

    # Ombros e blusa
    pygame.draw.polygon(imagem, roupa, [
        (4, 48), (7, 40), (19, 36),
        (29, 36), (41, 40), (44, 48)
    ])

    # Pescoço
    pygame.draw.rect(imagem, sombra, (19, 30, 10, 10))

    # Rosto
    pygame.draw.rect(imagem, sombra, (13, 12, 23, 19))
    pygame.draw.rect(imagem, pele, (14, 9, 21, 22))
    pygame.draw.rect(imagem, pele, (17, 30, 15, 4))

    # Orelhas
    pygame.draw.rect(imagem, pele, (11, 19, 4, 7))
    pygame.draw.rect(imagem, pele, (34, 19, 4, 7))

    # Franja
    pygame.draw.rect(imagem, cabelo, (11, 7, 10, 7))
    pygame.draw.rect(imagem, cabelo, (10, 12, 6, 6))

    # Sobrancelhas
    pygame.draw.rect(imagem, cabelo, (16, 15, 6, 2))
    pygame.draw.rect(imagem, cabelo, (27, 15, 6, 2))

    # Olhos
    pygame.draw.rect(imagem, (245, 240, 225), (16, 19, 6, 4))
    pygame.draw.rect(imagem, (245, 240, 225), (27, 19, 6, 4))

    pygame.draw.rect(imagem, (40, 35, 30), (19, 19, 2, 4))
    pygame.draw.rect(imagem, (40, 35, 30), (29, 19, 2, 4))

    # Óculos
    if dados["oculos"]:

        pygame.draw.rect(
            imagem, (27, 30, 35),
            (14, 17, 10, 8), 1
        )

        pygame.draw.rect(
            imagem, (27, 30, 35),
            (26, 17, 10, 8), 1
        )

        pygame.draw.line(
            imagem, (27, 30, 35),
            (24, 20), (26, 20)
        )

    # Nariz
    pygame.draw.rect(imagem, luz, (24, 23, 2, 3))

    # Sorriso
    pygame.draw.rect(imagem, (110, 55, 45), (19, 28, 11, 3))
    pygame.draw.rect(imagem, (255, 245, 225), (20, 28, 9, 1))

    return pygame.transform.scale(imagem, (144, 144))


# Sprite pequeno para o cenário
def criar_sprite_npc(dados):

    imagem = pygame.Surface((24, 32), pygame.SRCALPHA)

    cabelo = dados["cabelo"]
    pele = dados["pele"]
    roupa = dados["roupa"]

    # Cabelo e cabeça
    pygame.draw.rect(imagem, cabelo, (5, 1, 14, 15))
    pygame.draw.rect(imagem, pele, (7, 4, 10, 11))

    # Olhos
    pygame.draw.rect(imagem, (30, 30, 30), (9, 8, 2, 2))
    pygame.draw.rect(imagem, (30, 30, 30), (14, 8, 2, 2))

    # Óculos
    if dados["oculos"]:

        pygame.draw.rect(imagem, (25, 25, 25), (7, 6, 5, 5), 1)
        pygame.draw.rect(imagem, (25, 25, 25), (13, 6, 5, 5), 1)
        pygame.draw.line(imagem, (25, 25, 25), (12, 8), (13, 8))

    # Corpo
    pygame.draw.rect(imagem, roupa, (5, 15, 14, 10))

    # Braços
    pygame.draw.rect(imagem, pele, (3, 17, 3, 8))
    pygame.draw.rect(imagem, pele, (19, 17, 3, 8))

    # Pernas
    pygame.draw.rect(imagem, (45, 50, 65), (7, 25, 4, 5))
    pygame.draw.rect(imagem, (45, 50, 65), (13, 25, 4, 5))

    # Sapatos
    pygame.draw.rect(imagem, (25, 25, 30), (6, 30, 6, 2))
    pygame.draw.rect(imagem, (25, 25, 30), (13, 30, 6, 2))

    # Acessórios dos personagens
    acessorio = dados.get("acessorio")

    # Mochila do aluno
    if acessorio == "mochila":

        pygame.draw.rect(
            imagem, (45, 45, 60),
            (2, 15, 5, 11)
        )

        pygame.draw.line(
            imagem, (45, 45, 60),
            (7, 15), (7, 24), 2
        )

        pygame.draw.line(
            imagem, (45, 45, 60),
            (17, 15), (17, 24), 2
        )

    # Livro do estudante
    elif acessorio == "livro":

        pygame.draw.rect(
            imagem, (95, 45, 40),
            (14, 19, 8, 9)
        )

        pygame.draw.rect(
            imagem, (230, 220, 190),
            (15, 20, 6, 2)
        )

    # Crachá do funcionário
    elif acessorio == "cracha":

        pygame.draw.lines(
            imagem, (35, 35, 45),
            False,
            [(9, 15), (12, 20), (15, 15)],
            1
        )

        pygame.draw.rect(
            imagem, (240, 240, 235),
            (10, 20, 4, 5)
        )

    # Jaleco do professor
    elif acessorio == "jaleco":

        pygame.draw.rect(
            imagem, (230, 230, 225),
            (5, 15, 5, 10)
        )

        pygame.draw.rect(
            imagem, (230, 230, 225),
            (14, 15, 5, 10)
        )

        pygame.draw.rect(
            imagem, (55, 65, 80),
            (10, 15, 4, 10)
        )

        pygame.draw.rect(
            imagem, (175, 180, 190),
            (15, 19, 3, 3)
        )

    return pygame.transform.scale(imagem, (96, 128))



# Carregar imagens dos personagens
def carregar_imagem(nome_arquivo, tamanho):

    caminho = PASTA_NPCS / nome_arquivo

    imagem = pygame.image.load(str(caminho)).convert_alpha()

    return pygame.transform.scale(imagem, tamanho)
class NPC:

    def __init__(self, dados):

        self.nome = dados["nome"]
        self.falas = dados["falas"]

        # Carregar sprite personalizado
        if "sprite" in dados:

            self.sprite = carregar_imagem(
                dados["sprite"], (96, 128)
            )

        else:

            self.sprite = criar_sprite_npc(dados)

        # Carregar retrato personalizado
        if "retrato" in dados:

            self.retrato = carregar_imagem(
                dados["retrato"], (144, 144)
            )

        else:

            self.retrato = criar_retrato(dados)
        # Próximo ao início de cada fase
        self.rect = self.sprite.get_rect(
            midbottom=(254, 500)
)

        self.fonte = pygame.font.Font(None, 24)

    def perto(self, jogador):

        return self.rect.inflate(140, 50).colliderect(jogador)

    def desenhar(self, tela, camera_x, jogador):

        tela.blit(
            self.sprite,
            self.rect.move(-camera_x, 0)
        )

        if self.perto(jogador):

            texto = self.fonte.render(
                "[E] Conversar", True, (255, 255, 255)
            )

            caixa = texto.get_rect(
                center=(
                    self.rect.centerx - camera_x,
                    self.rect.top - 18
                )
            )

            pygame.draw.rect(
                tela, (35, 30, 45),
                caixa.inflate(16, 10),
                border_radius=5
            )

            tela.blit(texto, caixa)


def criar_npc(fase):

    return NPC(PERSONAGENS[fase])


# Dividir textos longos em várias linhas
def quebrar_texto(texto, fonte, largura):

    linhas = []
    linha = ""

    for palavra in texto.split():

        tentativa = (linha + " " + palavra).strip()

        if fonte.size(tentativa)[0] > largura and linha:

            linhas.append(linha)
            linha = palavra

        else:

            linha = tentativa

    if linha:
        linhas.append(linha)

    return linhas


# Caixa de diálogo
def desenhar_dialogo(
    tela, npc, indice, tempo_decorrido=99999
):

    fonte_nome = pygame.font.SysFont("segoeui", 27, bold=True)
    fonte_fala = pygame.font.SysFont("segoeui", 22)
    fonte_dica = pygame.font.SysFont("segoeui", 16)

    caixa = pygame.Rect(
        35, ALTURA - 200,
        LARGURA - 70, 175
    )

    # Moldura de madeira
    pygame.draw.rect(
        tela, (91, 53, 29),
        caixa,
        border_radius=10
    )

    interior = caixa.inflate(-12, -12)

    pygame.draw.rect(
        tela, (247, 224, 177),
        interior,
        border_radius=7
    )

    pygame.draw.rect(
        tela, (183, 124, 61),
        interior,
        width=3,
        border_radius=7
    )

    # Fundo do retrato
    pygame.draw.rect(
        tela, (213, 178, 124),
        (50, caixa.y + 15, 144, 144),
        border_radius=5
    )

    tela.blit(
        npc.retrato,
        (50, caixa.y + 15)
    )

    # Nome do personagem
    nome = fonte_nome.render(
        npc.nome, True, (110, 55, 25)
    )

    tela.blit(nome, (215, caixa.y + 18))

    # Texto da conversa
    fala = npc.falas[indice]

    # Uma letra a cada 25 milissegundos
    quantidade = int(tempo_decorrido / 25)

    texto_visivel = fala[:quantidade]

    linhas = quebrar_texto(
        texto_visivel,
        fonte_fala,
        caixa.right - 235
    )

    for i, linha in enumerate(linhas):

        texto = fonte_fala.render(
            linha, True, (65, 40, 25)
        )

        tela.blit(
            texto,
            (215, caixa.y + 60 + i * 29)
        )

    dica = fonte_dica.render(
        "ENTER / E - Continuar | ESC - Fechar",
        True, (120, 80, 45)
    )

    tela.blit(
        dica,
        (215, caixa.bottom - 33)
    )
