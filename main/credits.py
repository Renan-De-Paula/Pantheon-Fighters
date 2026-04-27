import pygame
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(BASE_DIR, "assets")

def desenhar_botao_transparente(screen, rect, cor, alpha=120):
    surface = pygame.Surface((rect.width - 165, rect.height - 18), pygame.SRCALPHA)
    pygame.draw.rect(surface, (*cor, alpha), surface.get_rect(), border_radius=5)
    screen.blit(surface, (rect.x + 68, rect.y + 23))

def credits_loop(screen, clock):
    LARGURA, ALTURA = screen.get_size()

    img = pygame.image.load(os.path.join(ASSETS, "creditos.png")).convert()
    img = pygame.transform.scale(img, (LARGURA, ALTURA))

    font = pygame.font.SysFont("Arial", 30)

    btn_voltar = pygame.Rect(LARGURA//2 - 205, ALTURA - 120, 425, 60)

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "quit"

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "menu"

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    if btn_voltar.collidepoint(mouse_pos):
                        return "menu"

        screen.blit(img, (0, 0))

        screen.blit(font.render("Pressione ESC para voltar", True, (255, 255, 255)),
                    (20, ALTURA - 50))

        mouse_pos = pygame.mouse.get_pos()
        if btn_voltar.collidepoint(mouse_pos):
            desenhar_botao_transparente(screen, btn_voltar, (255, 255, 255), 120)

        pygame.display.flip()
        clock.tick(60)
