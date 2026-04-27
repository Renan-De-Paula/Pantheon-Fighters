import pygame
import math
import os

# Caminho base do projeto (dois níveis acima do arquivo atual)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Pasta de assets (imagens, sons, etc.)
ASSETS = os.path.join(BASE_DIR, "assets")

def recortar_transparencia(imagem):
    """
    Recorta a área transparente ao redor de uma imagem com canal alpha.
    Retorna apenas a parte visível (bounding box) da imagem original.
    Útil para remover espaço vazio ao redor dos sprites dos personagens.
    """
    rect = imagem.get_bounding_rect()
    # Se a imagem estiver completamente transparente, retorna ela sem alteração
    if rect.width == 0 or rect.height == 0:
        return imagem
    return imagem.subsurface(rect).copy()

def escalar_por_altura(imagem, altura_alvo):
    """
    Redimensiona a imagem mantendo a proporção original,
    ajustando pela altura alvo fornecida.
    """
    proporcao = altura_alvo / imagem.get_height()
    nova_largura = int(imagem.get_width() * proporcao)
    return pygame.transform.smoothscale(imagem, (nova_largura, altura_alvo))

def desenhar_botao_transparente(screen, rect, cor, alpha=120):
    """
    Desenha um retângulo semitransparente sobre a área de um botão,
    usado como efeito de hover (destaque ao passar o mouse).
    O tamanho é levemente menor que o rect para encaixar no visual do botão.
    """
    surface = pygame.Surface((rect.width - 35, rect.height - 15), pygame.SRCALPHA)
    # Preenche a surface com a cor fornecida + alpha (transparência)
    pygame.draw.rect(surface, (*cor, alpha), surface.get_rect())
    # Posiciona com pequeno offset para centralizar no botão
    screen.blit(surface, (rect.x + 10, rect.y + 6))


def menu_loop(screen, clock):
    """
    Loop principal do menu inicial.
    Carrega e exibe o fundo, os personagens animados (Zeus e Tesla),
    e os botões clicáveis. Retorna o estado para o qual o jogo deve navegar.
    """
    LARGURA, ALTURA = screen.get_size()

    # Carrega as imagens do menu e dos personagens decorativos
    menu_original  = pygame.image.load(os.path.join(ASSETS, "menu_centro.png")).convert()
    zeus_original  = pygame.image.load(os.path.join(ASSETS, "zeusFundo.png")).convert_alpha()
    tesla_original = pygame.image.load(os.path.join(ASSETS, "teslaFundo.png")).convert_alpha()

    # Remove o espaço transparente ao redor dos sprites
    zeus_original  = recortar_transparencia(zeus_original)
    tesla_original = recortar_transparencia(tesla_original)

    # Redimensiona o fundo para ocupar toda a tela
    menu = pygame.transform.scale(menu_original, (LARGURA, ALTURA))

    # Define a altura dos personagens como 50% da altura da tela
    ALTURA_PERSONAGEM = int(ALTURA * 0.5)

    # Escala os personagens proporcionalmente pela altura definida
    zeus  = escalar_por_altura(zeus_original,  ALTURA_PERSONAGEM)
    tesla = escalar_por_altura(tesla_original, ALTURA_PERSONAGEM)

    # Posição X/Y do Zeus (canto esquerdo, alinhado ao chão)
    ZEUS_X  = -int(zeus.get_width() * 0.03)   # leve recuo à esquerda
    ZEUS_Y  = ALTURA - zeus.get_height()

    # Posição X/Y do Tesla (canto direito, alinhado ao chão)
    TESLA_X = LARGURA - tesla.get_width() + int(tesla.get_width() * 0.05)  # leve recuo à direita
    TESLA_Y = ALTURA - tesla.get_height()

    tempo = 0  # Acumulador de tempo para animação de flutuação
    font  = pygame.font.SysFont("Arial", 40)

    # Define os retângulos clicáveis de cada botão do menu
    btn_play    = pygame.Rect(LARGURA//2 - 205, 305, 425, 60)
    btn_options = pygame.Rect(LARGURA//2 - 206, 377, 425, 62)
    btn_credits = pygame.Rect(LARGURA//2 - 205, 449, 425, 60)
    btn_quit    = pygame.Rect(LARGURA//2 - 205, 520, 425, 60)

    while True:
        # Calcula o delta time (tempo entre frames) em segundos
        dt = clock.tick(60) / 1000
        tempo += dt  # Atualiza o tempo total para a animação senoidal

        # --- Tratamento de eventos ---
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "quit"

            # Atalhos de teclado para navegar pelo menu
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return "select"    # Vai para seleção de personagens
                elif evento.key == pygame.K_1:
                    return "options"   # Vai para opções
                elif evento.key == pygame.K_2:
                    return "credits"   # Vai para créditos
                elif evento.key == pygame.K_ESCAPE:
                    return "quit"      # Encerra o jogo

            # Cliques do mouse nos botões
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1:  # Botão esquerdo do mouse
                    mouse_pos = pygame.mouse.get_pos()
                    if btn_play.collidepoint(mouse_pos):
                        return "select"
                    elif btn_options.collidepoint(mouse_pos):
                        return "options"
                    elif btn_credits.collidepoint(mouse_pos):
                        return "credits"
                    elif btn_quit.collidepoint(mouse_pos):
                        return "quit"

        # --- Desenho ---

        # Desenha o fundo do menu
        screen.blit(menu, (0, 0))

        # Animação de flutuação do Zeus usando função seno
        dy_zeus  = math.sin(tempo * 2) * 5
        screen.blit(zeus, (ZEUS_X, ZEUS_Y + dy_zeus))

        # Animação de flutuação do Tesla (fase diferente para não sincronizar com Zeus)
        dy_tesla = math.sin(tempo * 2 + 1) * 5
        screen.blit(tesla, (TESLA_X, TESLA_Y + dy_tesla))

        mouse_pos = pygame.mouse.get_pos()

        # Destaque visual (hover) ao passar o mouse sobre cada botão
        if btn_play.collidepoint(mouse_pos):
            desenhar_botao_transparente(screen, btn_play,    (240, 148, 64), 120)  # laranja
        if btn_options.collidepoint(mouse_pos):
            desenhar_botao_transparente(screen, btn_options, (0, 247, 255),  120)  # ciano
        if btn_credits.collidepoint(mouse_pos):
            desenhar_botao_transparente(screen, btn_credits, (0, 255, 133),  120)  # verde
        if btn_quit.collidepoint(mouse_pos):
            desenhar_botao_transparente(screen, btn_quit,    (230, 230, 230),120)  # branco

        # Texto de instrução na parte inferior da tela
        texto = font.render(
            "ENTER: Jogar | 1: Opções | 2: Créditos | ESC: Sair",
            True, (255, 0, 100)
        )
        texto_rect = texto.get_rect(center=(LARGURA // 2, ALTURA - 50))
        # Sombra do texto (deslocada 2px para dar profundidade)
        sombra = font.render(
            "ENTER: Jogar | 1: Opções | 2: Créditos | ESC: Sair",
            True, (0, 0, 255)
        )
        screen.blit(sombra, (texto_rect.x + 2, texto_rect.y + 2))
        screen.blit(texto, texto_rect)

        pygame.display.flip()  # Atualiza a tela
