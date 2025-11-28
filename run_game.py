# run_game.py
import pygame, sys, time, os
from src.config import WIDTH, HEIGHT, FPS
from src.ui.main_menu import MainMenu
from src.ui.hud import HUD
from src.ui.settings_screen import SettingsScreen
from src.ui.credits_screen import CreditsScreen

from src.core.clan import MembroCla, Cla
from src.core.evolution import ArvoreNeuronal
from src.mechanics.survival import SurvivalSystem
from src.mechanics.combat import CombatSystem
from src.mechanics.action_system import ActionSystem
from src.core.game_state import save_state, load_state

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
menu = MainMenu(screen)
hud = HUD(screen)

# create clan and systems
leader = MembroCla('Adão', 1)
clan = Cla(membros=[leader], energia_neuronal=0, dopamina_cla=40)
arvore = ArvoreNeuronal()
survival = SurvivalSystem(clan, arvore)
combat = CombatSystem(clan, arvore)
action = ActionSystem(clan, arvore)

state = 'menu'   # states: menu, settings, credits, game
reaction_active = False
reaction_max = 0
reaction_start = 0

# For save/load: try to load existing save at startup (optional)
# load_state(clan, arvore)  # uncomment if auto-load desired

while True:
    dt = clock.tick(FPS) / 1000.0
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            save_state(clan, arvore)
            pygame.quit()
            sys.exit()

        # delegate events depending on state
        if state == 'menu':
            res = menu.handle_event(ev)
            # res -> 'up','down','select', or index via click
            if res == 'up':
                menu.up()
            elif res == 'down':
                menu.down()
            elif res == 'select' or isinstance(res, int):
                # if mouse click returned int index
                sel = menu.selected if res == 'select' else res
                option = menu.OPTIONS[sel]
                if option == 'NOVO JOGO':
                    # reset minimal game state (start new)
                    leader = MembroCla('Adão', 1)
                    clan = Cla(membros=[leader], energia_neuronal=0, dopamina_cla=50)
                    arvore = ArvoreNeuronal()
                    survival = SurvivalSystem(clan, arvore)
                    combat = CombatSystem(clan, arvore)
                    action = ActionSystem(clan, arvore)
                    state = 'game'
                elif option == 'CARREGAR':
                    loaded = load_state(clan, arvore)
                    if loaded:
                        state = 'game'
                elif option == 'CONFIGURAÇÕES':
                    state = 'settings'
                elif option == 'CRÉDITOS':
                    state = 'credits'
                elif option == 'SAIR':
                    save_state(clan, arvore)
                    pygame.quit(); sys.exit()

        elif state == 'settings':
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
                state = 'menu'
            # pass other events to settings screen if needed

        elif state == 'credits':
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
                state = 'menu'

        elif state == 'game':
            # in-game events
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    state = 'menu'
                if ev.key == pygame.K_q:
                    # start combat simulation
                    reaction_max = combat.iniciar_encontro('Tigre Dentes-de-Sabre')
                    reaction_start = time.time()
                    reaction_active = True
                if ev.key == pygame.K_SPACE and reaction_active:
                    outcome = combat.verificar_reacao(time.time())
                    print('Reaction outcome', outcome)
                    reaction_active = False
                if ev.key == pygame.K_s:
                    save_state(clan, arvore)
                if ev.key == pygame.K_l:
                    load_state(clan, arvore)

    # Render
    screen.fill((10, 10, 10))
    if state == 'menu':
        menu.draw()
    elif state == 'settings':
        SettingsScreen(screen).draw()
    elif state == 'credits':
        CreditsScreen(screen).draw()
    elif state == 'game':
        # periodic survival tick (every few seconds)
        if pygame.time.get_ticks() % 3000 < 50:
            sres = survival.aplicar_ciclo()
            if sres == 'sinal':
                print('Sinal divino!')
        # draw HUD and game placeholder
        hud.desenhar_estamina(clan.get_lider().fome)
        hud.desenhar_dopamina(clan.dopamina_cla)
        if reaction_active:
            hud.desenhar_reaction_circle(time.time() - reaction_start, reaction_max)
            hud.apply_panic_overlay(clan.dopamina_cla)
    pygame.display.flip()
