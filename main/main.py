import pygame          # importa a biblioteca pygame, responsável por toda a parte gráfica, som e controles do jogo
import sys             # importa o módulo sys, usado para encerrar o programa com sys.exit()
import os              # importa o módulo os, usado para montar caminhos de arquivos de forma compatível com Windows/Linux/Mac
from menu import menu_loop         # importa a função que roda a tela de menu principal (menu.py)
from select import select_loop     # importa a função que roda a tela de seleção de personagens (select.py)
from jogo import game_loop         # importa a função que roda a partida em si (jogo.py)
from options import options_loop   # importa a função que roda a tela de opções (options.py)
from credits import credits_loop   # importa a função que roda a tela de créditos (credits.py)

pygame.init()         # inicializa todos os módulos do pygame (gráficos, eventos, fontes, etc.)
pygame.mixer.init()   # inicializa especificamente o módulo de áudio do pygame para tocar música e sons

# =========================
# CAMINHOS
# =========================

# os.path.abspath(__file__) → caminho absoluto deste arquivo (ex: .../projeto/main/main.py)
# os.path.dirname(...)      → sobe um nível, vai para a pasta "main"
# os.path.dirname(...) de novo → sobe mais um nível, vai para a raiz do projeto (ex: .../projeto/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# monta o caminho completo da pasta "assets" que fica na raiz do projeto
# é aqui que ficam imagens, músicas e outros recursos do jogo
ASSETS = os.path.join(BASE_DIR, "assets")

# =========================
# SISTEMA DE ÁUDIO
# =========================

# variável global que guarda o caminho da música que está tocando no momento
# começa como None porque nenhuma música foi carregada ainda
current_music = None

def play_music(filename):
    # função responsável por tocar uma música de fundo sem repetir se já estiver tocando
    global current_music  # declara que vai usar e modificar a variável global current_music

    path = os.path.join(ASSETS, filename)  # monta o caminho completo do arquivo de música dentro da pasta assets

    if current_music != path:              # só troca a música se for uma música diferente da que já toca
        pygame.mixer.music.load(path)      # carrega o arquivo de música na memória
        pygame.mixer.music.play(-1)        # toca a música em loop infinito (-1 = repetir para sempre)
        pygame.mixer.music.set_volume(0.5) # define o volume em 50% (escala de 0.0 a 1.0)
        current_music = path               # atualiza a variável para registrar qual música está tocando agora

# =========================
# TELA
# =========================

# cria a janela do jogo com resolução 1280x720 pixels (HD)
screen = pygame.display.set_mode((1280, 720))

# cria o objeto de controle de tempo que limita os FPS e mede o tempo entre frames
clock = pygame.time.Clock()

# =========================
# ESTADO INICIAL DO JOGO
# =========================

# variável que controla qual "tela" o jogo está mostrando agora
# começa em "menu" para exibir o menu principal logo que o jogo abre
estado = "menu"

p1 = None  # guarda o personagem escolhido pelo jogador 1 (None até ele escolher na tela de seleção)
p2 = None  # guarda o personagem escolhido pelo jogador 2 (None até ele escolher na tela de seleção)

# =========================
# LOOP PRINCIPAL
# =========================

# loop infinito que mantém o jogo rodando — cada iteração verifica o estado atual
# e chama a função de tela correspondente, que retorna o próximo estado quando termina
while True:

    if estado == "menu":               # se o estado atual é "menu"...
        play_music("musicaTema.mp3")   # toca a música tema do jogo
        estado = menu_loop(screen, clock)
        # chama a tela de menu; quando o jogador escolher uma opção,
        # menu_loop retorna o próximo estado (ex: "select", "options", "quit")

    elif estado == "select":           # se o estado atual é "select" (seleção de personagens)...
        play_music("musicaTema.mp3")   # continua tocando a música tema
        estado, p1, p2 = select_loop(screen, clock)
        # chama a tela de seleção; retorna o próximo estado e os personagens escolhidos
        # p1 e p2 recebem o nome do arquivo do personagem (ex: "zeus.png")

    elif estado == "game":             # se o estado atual é "game" (partida em andamento)...
        play_music("musicaTema.mp3")   # toca a música tema durante a luta
        estado = game_loop(screen, clock, p1, p2)
        # chama a lógica principal do jogo passando os personagens escolhidos
        # retorna o próximo estado quando a partida termina (ex: "menu")

    elif estado == "options":          # se o estado atual é "options" (tela de opções)...
        play_music("musicaTema.mp3")   # toca a música tema
        estado = options_loop(screen, clock)
        # chama a tela de opções; retorna o próximo estado quando o jogador sair

    elif estado == "credits":          # se o estado atual é "credits" (tela de créditos)...
        play_music("musicaTema.mp3")   # toca a música tema
        estado = credits_loop(screen, clock)
        # chama a tela de créditos; retorna o próximo estado quando o jogador sair

    elif estado == "quit":             # se o estado atual é "quit" (pedido para fechar o jogo)...
        pygame.quit()                  # encerra todos os módulos do pygame (fecha a janela, libera memória)
        sys.exit()                     # encerra o processo Python completamente