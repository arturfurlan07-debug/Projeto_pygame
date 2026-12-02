# 🐓 Galo da Fatec

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pygame](https://img.shields.io/badge/Pygame-2.6.1-green)
![Versão](https://img.shields.io/badge/Versão-2.1-gold)

Galo da Fatec é um jogo de plataforma 2D desenvolvido em Python com a biblioteca Pygame, inspirado nos ambientes e personagens da Fatec Rio Claro.

## 🎯 Objetivo do projeto

O projeto possui finalidade educacional, buscando apresentar a biblioteca Pygame aos alunos do primeiro semestre por meio do desenvolvimento progressivo de um jogo de plataforma.

A proposta é demonstrar, de maneira prática, como diferentes conceitos de programação podem ser utilizados na criação de jogos.

## 📖 História

Um experimento no laboratório de Inteligência Artificial deu errado, fazendo com que os robôs perdessem o controle e se espalhassem por toda a Fatec.

Agora, cabe ao galo percorrer os ambientes da instituição, superar obstáculos e enfrentar os robôs para salvar o campus!

## 🎮 Funcionalidades

- Movimentação horizontal, pulos e gravidade.
- Mecânica de planar com animação das asas.
- Sistema de colisões.
- Câmera lateral.
- Seis fases inspiradas na Fatec Rio Claro.
- NPCs com diálogos interativos.
- Três tipos de inimigos.
- Sistema de vidas, pontuação e checkpoints.
- Coleta de milhos.
- Animações e partículas.
- Música original e efeitos sonoros.
- Controle de volume com indicador visual.
- Menu de configurações.
- Modo tela cheia.
- Telas de vitória e derrota com estatísticas.
- Modo de visualização das colisões.

## 🏫 Fases

| Fase | Ambiente |
|---|---|
| 1 | Recepção |
| 2 | Escadaria |
| 3 | Arquibancada |
| 4 | Auditório |
| 5 | Salas de aula |
| 6 | Laboratório de Inteligência Artificial |

Todas as fases estão disponíveis diretamente no menu de seleção, permitindo explorar livremente os diferentes ambientes.

## 🤖 Inimigos

| Tipo | Características |
|---|---|
| Patrulheiro | Robô terrestre com movimentação constante. |
| Veloz | Robô menor e com maior velocidade. |
| Voador | Robô com movimentação aérea e oscilação vertical. |

Os inimigos podem ser derrotados pulando sobre eles.

## 🛠️ Tecnologias utilizadas

- Python 3.12
- Pygame 2.6.1
- Git
- GitHub

## 🚀 Instalação e execução

### 1. Clone o repositório

    git clone https://github.com/arturfurlan07-debug/Projeto_pygame.git

### 2. Acesse a pasta do projeto

    cd Projeto_pygame

### 3. Instale as dependências

    py -3.12 -m pip install -r requirements.txt

### 4. Inicie o jogo

    .\galo

Também é possível abrir o arquivo `galo.bat` com dois cliques no Windows.

Caso prefira utilizar diretamente o Python:

    py -3.12 main.py

## ⌨️ Controles

| Tecla | Ação |
|---|---|
| A / ← | Movimentar para a esquerda |
| D / → | Movimentar para a direita |
| Espaço | Pular |
| Segurar Espaço durante a queda | Planar |
| E | Conversar com NPCs |
| Enter / E | Avançar diálogos |
| P / ESC | Pausar ou continuar |
| R | Reiniciar na pausa ou resultado |
| M | Menu principal na pausa ou seleção de fases no resultado |
| Enter | Confirmar opções ou avançar de fase |
| F2 | Mutar ou desmutar a música |
| F3 | Exibir áreas de colisão |
| F4 | Diminuir o volume |
| F5 | Aumentar o volume |
| F11 | Alternar tela cheia |

## 📁 Estrutura do projeto

| Arquivo | Responsabilidade |
|---|---|
| main.py | Loop principal e gerenciamento do jogo |
| configuracoes.py | Constantes e configurações |
| fases.py | Definição das fases |
| mapa.py | Geração dos mapas e checkpoints |
| cenarios.py | Desenho dos ambientes |
| visual.py | Sprites, animações e HUD |
| inimigos.py | Comportamento dos robôs |
| npcs.py | Personagens e diálogos |
| menu.py | Menus e configurações |
| sons.py | Música e efeitos sonoros |
| assets/ | Recursos gráficos |
| requirements.txt | Dependências |
| galo.bat | Inicialização simplificada no Windows |

## 📚 Conceitos de Pygame abordados

- Criação e gerenciamento de janelas.
- Loop principal e controle de FPS.
- Eventos e entradas do teclado.
- Superfícies e formas geométricas.
- Retângulos e detecção de colisões.
- Física de movimentação.
- Sprites e animações.
- Carregamento e transformação de imagens.
- Câmera lateral.
- Transparência e partículas.
- Renderização de textos.
- Reprodução e geração de áudio.
- Gerenciamento de estados.
- Configurações de vídeo.

## 📈 Histórico de desenvolvimento

| Versão | Implementação |
|---|---|
| V0.1 | Janela e movimentação |
| V0.2 | Gravidade e pulos |
| V0.3 | Plataformas e colisões |
| V0.4 | Mapa e câmera lateral |
| V0.5 | Inimigos, coletáveis e vidas |
| V0.6 | Checkpoints, vitória e derrota |
| V0.7 | Identidade visual |
| V0.8 | Animações e partículas |
| V0.9 | Menus e efeitos sonoros |
| V1.0 | Revisão do jogo base |
| V1.1 | Múltiplas fases |
| V1.2 | NPCs e diálogos |
| V1.3 | Cenários personalizados |
| V1.4 | Aprimoramento gráfico |
| V1.5 | Refinamento da jogabilidade |
| V1.6 | Revisão dos cenários e colisões |
| V2.0 | Revisão geral e tela cheia |
| V2.1 | Planar, novos inimigos, áudio, configurações e melhorias de interface |

## 🎓 Finalidade acadêmica

O desenvolvimento progressivo do projeto permite acompanhar a evolução de um jogo desde seus fundamentos até a integração de diferentes sistemas utilizando Python e Pygame.

As versões anteriores podem ser consultadas por meio das tags do repositório.

---

**Fatec Rio Claro — Inteligência Artificial**

Projeto desenvolvido para incentivar o aprendizado de programação por meio da criação de jogos.
