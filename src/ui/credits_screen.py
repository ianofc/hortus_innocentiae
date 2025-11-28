# src/ui/credits_screen.py
import pygame
from src.config import WIDTH, HEIGHT

class CreditsScreen:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 28)

    def draw(self):
        self.screen.fill((6,6,6))
        title = self.font.render("CRÉDITOS", True, (220,220,220))
        self.screen.blit(title, (50, 50))
        lines = [
            "HORTUS INNOCENTIAE - Protótipo",
            "Design: Ian (you)",
            "Implementação: protótipo",
            "",
            "Pressione ESC para voltar."
        ]
        for i,l in enumerate(lines):
            txt = self.font.render(l, True, (180,180,180))
            self.screen.blit(txt, (50, 120 + i*28))
