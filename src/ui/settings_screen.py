import pygame
from src.config import WIDTH, HEIGHT
class SettingsScreen:
    def __init__(self, screen):
        self.screen=screen
        self.font=pygame.font.Font(None,24)
    def draw(self):
        self.screen.fill((15,15,15))
        t=self.font.render('CONFIGURAÇÕES (ESC para voltar)', True, (200,200,200))
        self.screen.blit(t, (50,50))
