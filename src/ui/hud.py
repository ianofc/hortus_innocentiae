import pygame, time
from src.config import WIDTH, HEIGHT

class HUD:
    def __init__(self, screen):
        self.screen=screen
        self.font = pygame.font.Font(None, 20)
        self.font_big = pygame.font.Font(None, 36)

    def desenhar_estamina(self, estamina):
        bar_w=300; bar_h=8
        x=(WIDTH-bar_w)//2; y=HEIGHT-60
        fill = int((estamina/100.0)*bar_w)
        pygame.draw.rect(self.screen, (50,50,50), (x,y,bar_w,bar_h))
        pygame.draw.rect(self.screen, (120,180,70), (x,y,fill,bar_h))

    def desenhar_dopamina(self, dop):
        x=WIDTH-80; y=HEIGHT-80
        radius=20
        if dop<=50:
            cor=(max(0, int(dop*5)), 0, 0)
            if (pygame.time.get_ticks()%1000)<500:
                radius+=3
        else:
            cor=(255,200,0)
        pygame.draw.circle(self.screen, cor, (x,y), radius)
        txt=self.font.render(f"D:{int(dop)}", True, (220,220,220))
        self.screen.blit(txt, (x-20,y-8))

    def desenhar_reaction_circle(self, tempo_restante, max_time):
        cx,cy = WIDTH//2, HEIGHT//2
        progresso = max(0.0, min(1.0, tempo_restante/max_time))
        max_r=150
        r=int(max_r*progresso)
        if progresso>0.3 and progresso<0.7:
            cor=(150,255,150)
            text="REAJUSTAR!"
        else:
            cor=(255,100,100)
            text="PÂNICO!"
        pygame.draw.circle(self.screen, cor, (cx,cy), r, 4)
        txt_surf=self.font_big.render(text, True, cor)
        self.screen.blit(txt_surf, (cx-txt_surf.get_width()//2, cy-txt_surf.get_height()//2))

    def apply_panic_overlay(self, dop):
        if dop<30:
            alpha = int(180*(1 - dop/30))
            surf = pygame.Surface((WIDTH,HEIGHT), pygame.SRCALPHA)
            surf.fill((10,10,10,alpha))
            pygame.draw.circle(surf, (0,0,0,0), (WIDTH//2, HEIGHT//2), 200)
            self.screen.blit(surf, (0,0))
