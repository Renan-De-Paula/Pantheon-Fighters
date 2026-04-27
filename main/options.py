import pygame
import os

# Caminho base do projeto (dois níveis acima do arquivo atual)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Pasta de assets (imagens, sons, etc.)
ASSETS = os.path.join(BASE_DIR, "assets")

def desenhar_botao_transparente(screen, rect, cor, alpha=120):
    """
    Desenha um retângulo semitransparente sobre a área de um botão,
    usado como efeito de hover (destaque ao passar o mouse).
    Tamanho ajustado para encaixar visualmente no botão de voltar.
    """
    surface = pygame.Surface((rect.width - 165, rect.height - 18), pygame.SRCALPHA)
    # Preenche com a cor e alpha fornecidos, com bordas arredondadas
    pygame.draw.rect(surface, (*cor, alpha), surface.get_rect(), border_radius=5)
    # Posiciona com offset para centralizar dentro do botão
    screen.blit(surface, (rect.x + 68, rect.y + 23))


def options_loop(screen, clock):
    """
    Loop da tela de opções.
    Permite ao jogador ajustar o volume da música com as setas do teclado.
    Retorna o estado de navegação ao sair.
    """
    LARGURA, ALTURA = screen.get_size()

    # Carrega e redimensiona a imagem de fundo da tela de configurações
    img = pygame.image.load(os.path.join(ASSETS, "configuracao.png")).convert()
    img = pygame.transform.scale(img, (LARGURA, ALTURA))

    font = pygame.font.SysFont("Arial", 30)

    # Botão de voltar ao menu
    btn_voltar = pygame.Rect(LARGURA//2 - 268, ALTURA - 210, 565, 85)

    # Lê o volume atual da música (pygame retorna entre 0.0 e 1.0, converte para 0-100)
    volume = int(pygame.mixer.music.get_volume() * 100)

    while True:
        mouse_pos = pygame.mouse.get_pos()

        # --- Tratamento de eventos ---
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "quit"

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "menu"  # Volta ao menu principal

                # Tecla esquerda: diminui o volume em 5%
                if evento.key == pygame.K_LEFT:
                    volume = max(0, volume - 5)

                # Tecla direita: aumenta o volume em 5%
                if evento.key == pygame.K_RIGHT:
                    volume = min(100, volume + 5)

                # Aplica o novo volume à música em reprodução
                pygame.mixer.music.set_volume(volume / 100)

            # Clique no botão voltar
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1:
                    if btn_voltar.collidepoint(mouse_pos):
                        return "menu"

        # --- Desenho ---

        # Fundo da tela de opções
        screen.blit(img, (0, 0))

        # Posição e dimensões da barra de volume
        bar_x      = LARGURA // 2.03 - 150
        bar_y      = ALTURA  // 2.1  - 15
        bar_width  = 310
        bar_height = 20

        # Fundo escuro da barra (trilha vazia)
        pygame.draw.rect(screen, (50, 50, 50),   (bar_x, bar_y, bar_width, bar_height))

        # Preenchimento da barra proporcional ao volume atual
        current_width = int((volume / 100) * bar_width)
        pygame.draw.rect(screen, (0, 200, 255),  (bar_x, bar_y, current_width, bar_height))

        # Borda branca ao redor da barra
        pygame.draw.rect(screen, (255, 255, 255),(bar_x, bar_y, bar_width, bar_height), 2)

        # Exibe o valor percentual do volume acima da barra
        screen.blit(font.render(f"{volume}%", True, (255, 0, 100)), (bar_x + 120, bar_y - 60))

        # Instrução de uso na parte inferior da tela
        screen.blit(font.render("← → Ajustar volume | ESC voltar", True, (255, 255, 255)),
                    (LARGURA//2 - 200, ALTURA - 50))

        # Efeito hover no botão de voltar
        if btn_voltar.collidepoint(mouse_pos):
            desenhar_botao_transparente(screen, btn_voltar, (255, 255, 255), 120)

        pygame.display.flip()  # Atualiza a tela
        clock.tick(60)         # Limita a 60 frames por segundo
