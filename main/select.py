import pygame
import os

# Caminho base do projeto (dois níveis acima do arquivo atual)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Pasta de assets (imagens, sons, etc.)
ASSETS = os.path.join(BASE_DIR, "assets")

def select_loop(screen, clock):
    """
    Loop da tela de seleção de personagens.
    Cada jogador navega pelos personagens disponíveis e confirma sua escolha.
    Quando ambos confirmam, retorna os arquivos dos personagens escolhidos para o jogo.
    """
    LARGURA, ALTURA = screen.get_size()

    # Carrega e redimensiona o fundo da tela de seleção
    background = pygame.image.load(os.path.join(ASSETS, "selecaoPersonagem.png")).convert()
    background = pygame.transform.scale(background, (LARGURA, ALTURA))

    font       = pygame.font.SysFont("Arial", 50)
    small_font = pygame.font.SysFont("Arial", 30)

    # =========================
    # PERSONAGENS (CONFIG)
    # =========================
    # Cada personagem tem:
    #   "name"       → nome exibido na tela
    #   "file"       → arquivo do sprite usado no jogo (referenciado no CHAR_KEY_MAP do jogo.py)
    #   "select_img" → ícone exibido no slot de seleção
    #   "base_img"   → imagem grande exibida ao lado (preview do personagem)
    #   "facing_left"→ True se o sprite nasce virado para a esquerda (ex: Zeus)
    #                  P1 (esquerda) precisa de flip; P2 (direita) não precisa.
    #                  False se nasce virado para a direita.
    #                  P1 não precisa de flip; P2 precisa de flip para olhar à esquerda.
    #   "img"        → surface carregada do select_img (preenchida abaixo)
    #   "base"       → surface carregada do base_img (preenchida abaixo)
    characters = [
        {"name": "Tesla",    "file": "tesla.png",    "select_img": "teslaPerfil.png",    "base_img": "teslaBase.png",    "facing_left": False, "img": None, "base": None},
        {"name": "Einstein", "file": "einstein.png", "select_img": "einsteinPerfil.png", "base_img": "einsteinBase.png", "facing_left": False, "img": None, "base": None},
        {"name": "Leo",      "file": "professor_leonardo.png", "select_img": "leoPerfil.png", "base_img": "leoBase.png", "facing_left": False, "img": None, "base": None},
        {"name": "Hades",    "file": "hades.png",    "select_img": "hadesPerfil.png",    "base_img": "hadesBase.png",    "facing_left": False, "img": None, "base": None},
        {"name": "Zeus",     "file": "zeus.png",     "select_img": "zeusPerfil.png",     "base_img": "zeusBase.png",     "facing_left": True,  "img": None, "base": None},
    ]

    # =========================
    # CARREGAR IMAGENS
    # =========================
    for char in characters:
        # Ícone do slot: redimensionado para 92x76 pixels
        image = pygame.image.load(os.path.join(ASSETS, char["select_img"])).convert_alpha()
        image = pygame.transform.scale(image, (92, 76))
        char["img"] = image

        # Preview grande: 20% da largura e 55% da altura da tela
        base = pygame.image.load(os.path.join(ASSETS, char["base_img"])).convert_alpha()
        base = pygame.transform.scale(base, (int(LARGURA * 0.20), int(ALTURA * 0.55)))
        char["base"] = base

    # =========================
    # POSIÇÕES DOS SLOTS
    # =========================
    # Coordenadas (x, y) de cada slot de personagem na tela de seleção
    positions = [
        (282, 141),   # Slot 1 - Tesla
        (389, 141),   # Slot 2 - Einstein
        (499, 141),   # Slot 3 - Leo
        (793, 141),   # Slot 4 - Hades
        (901, 141),   # Slot 5 - Zeus
    ]

    offset_x   = -9    # Ajuste horizontal do ícone dentro do slot
    offset_y   = -10   # Ajuste vertical do ícone dentro do slot
    largura_box = 116  # Largura da caixa de seleção (borda)
    altura_box  = 98   # Altura da caixa de seleção (borda)

    # =========================
    # ESTADO DOS PLAYERS
    # =========================
    p1_index = 0      # Índice do personagem selecionado pelo P1
    p2_index = 1      # Índice do personagem selecionado pelo P2
    p1_ready = False  # P1 confirmou a escolha?
    p2_ready = False  # P2 confirmou a escolha?

    # =========================
    # LOOP PRINCIPAL
    # =========================
    while True:
        clock.tick(60)  # Limita a 60 fps

        # --- Tratamento de eventos ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit", None, None

            if event.type == pygame.KEYDOWN:

                # --- PLAYER 1: A/D mover | F confirmar | G cancelar ---
                if not p1_ready:
                    if event.key == pygame.K_a:
                        p1_index = (p1_index - 1) % len(characters)  # Move para a esquerda (circular)
                    if event.key == pygame.K_d:
                        p1_index = (p1_index + 1) % len(characters)  # Move para a direita (circular)
                    if event.key == pygame.K_f:
                        p1_ready = True  # Confirma a escolha do P1
                else:
                    if event.key == pygame.K_g:
                        p1_ready = False  # Cancela a escolha do P1

                # --- PLAYER 2: LEFT/RIGHT mover | ENTER confirmar | RSHIFT cancelar ---
                if not p2_ready:
                    if event.key == pygame.K_LEFT:
                        p2_index = (p2_index - 1) % len(characters)  # Move para a esquerda (circular)
                    if event.key == pygame.K_RIGHT:
                        p2_index = (p2_index + 1) % len(characters)  # Move para a direita (circular)
                    if event.key == pygame.K_RETURN:
                        p2_ready = True  # Confirma a escolha do P2
                else:
                    if event.key == pygame.K_RSHIFT:
                        p2_ready = False  # Cancela a escolha do P2

                if event.key == pygame.K_ESCAPE:
                    return "menu", None, None  # Volta ao menu principal

        # Verifica fora do event loop — só inicia quando AMBOS confirmaram
        if p1_ready and p2_ready:
            # Retorna o estado "game" e os arquivos dos personagens escolhidos
            return "game", characters[p1_index]["file"], characters[p2_index]["file"]

        # =========================
        # DRAW
        # =========================

        # Fundo da tela de seleção
        screen.blit(background, (0, 0))

        p1_char = characters[p1_index]
        p2_char = characters[p2_index]

        # Lógica de flip para o preview (base) dos personagens:
        # P1 fica no lado esquerdo → deve olhar para a direita
        # P2 fica no lado direito  → deve olhar para a esquerda
        # Se facing_left=True (sprite nasce virado à esquerda):
        #   P1 precisa de flip  |  P2 não precisa
        # Se facing_left=False (sprite nasce virado à direita):
        #   P1 não precisa      |  P2 precisa de flip
        p1_base = pygame.transform.flip(p1_char["base"], True, False) if p1_char["facing_left"] else p1_char["base"]
        p2_base = p2_char["base"] if p2_char["facing_left"] else pygame.transform.flip(p2_char["base"], True, False)

        # Desenha o preview do P1 no canto esquerdo
        screen.blit(p1_base, (5, 200))
        # Desenha o preview do P2 no canto direito
        screen.blit(p2_base, (LARGURA - p2_base.get_width() - 5, 200))

        # Desenha os ícones de todos os personagens nos seus slots
        slot_w = 120
        slot_h = 100
        for i, char in enumerate(characters):
            x, y     = positions[i]
            char_img = char["img"]
            # Centraliza o ícone dentro do slot
            img_x    = x + offset_x + (slot_w - char_img.get_width())  // 2
            img_y    = y + offset_y + (slot_h - char_img.get_height()) // 2
            screen.blit(char_img, (img_x, img_y))

        # Desenha a borda de seleção do P1 (vermelha)
        x, y = positions[p1_index]
        pygame.draw.rect(screen, (255, 0, 0),    (x, y, largura_box - 17, altura_box - 17), 3)

        # Desenha a borda de seleção do P2 (azul)
        x, y = positions[p2_index]
        pygame.draw.rect(screen, (0, 100, 255),  (x, y, largura_box - 17, altura_box - 17), 3)

        # Exibe os nomes dos personagens selecionados
        screen.blit(font.render(characters[p1_index]["name"], True, (255, 0,   0)),   (200,          500))  # P1 em vermelho
        screen.blit(font.render(characters[p2_index]["name"], True, (0,   0, 255)),   (LARGURA - 370, 500)) # P2 em azul

        # Exibe status READY ou instruções para cada player
        if p1_ready:
            # P1 confirmou — exibe READY e instrução de cancelamento
            screen.blit(small_font.render("READY",             True, (255, 100,   0)), (110, 320))
            screen.blit(small_font.render("(G para cancelar)", True, (200, 100,   0)), ( 60, 350))
        else:
            # P1 ainda não confirmou — exibe controles
            screen.blit(small_font.render("A/D: mover  |  F: confirmar", True, (255, 80, 80)), (30, 650))

        if p2_ready:
            # P2 confirmou — exibe READY e instrução de cancelamento
            screen.blit(small_font.render("READY",              True, (  0, 100, 255)), (LARGURA - 250, 320))
            screen.blit(small_font.render("(RSHIFT cancelar)",  True, (  0,  80, 200)), (LARGURA - 280, 350))
        else:
            # P2 ainda não confirmou — exibe controles
            screen.blit(small_font.render("◄ ►: mover  |  ENTER: confirmar", True, (80, 80, 255)), (LARGURA - 430, 650))

        # Mensagem central informando a condição para iniciar a luta
        screen.blit(small_font.render("Ambos prontos iniciam a luta", True, (255, 200, 0)),
                    (LARGURA // 2 - 220, ALTURA - 50))

        pygame.display.flip()  # Atualiza a tela
