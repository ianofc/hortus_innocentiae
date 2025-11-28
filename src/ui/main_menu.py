import pygame
import sys

pygame.init()

# -----------------------------
# CONFIGURAÇÕES DA TELA
# -----------------------------
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hortus Innocentiae")

clock = pygame.time.Clock()

# -----------------------------
# ASSETS
# -----------------------------
background = pygame.image.load("assets/background_menu.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

font_title = pygame.font.SysFont("arial", 72, bold=True)
font_menu = pygame.font.SysFont("arial", 40, bold=True)

# -----------------------------
# ESTADOS
# -----------------------------
current_state = "menu"

# -----------------------------
# OPÇÕES DO MENU
# -----------------------------
menu_items = ["NOVO JOGO", "CARREGAR", "CONFIGURAÇÕES", "SAIR"]
menu_actions = ["new_game", "load", "options", "quit"]

selected_index = 0


def draw_menu():
    """Renderiza o menu principal"""
    screen.blit(background, (0, 0))

    title = font_title.render("HORTUS INNOCENTIAE", True, (255, 255, 255))
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 120))

    global selected_index

    for i, item in enumerate(menu_items):
        color = (255, 255, 255)
        if i == selected_index:
            color = (240, 200, 80)

        text = font_menu.render(item, True, color)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 300 + i * 70))


def handle_menu_input():
    """Gerencia teclado e mouse no menu"""
    global selected_index
    global current_state

    mouse_pos = pygame.mouse.get_pos()
    mouse_click = pygame.mouse.get_pressed()[0]

    # --- DETECÇÃO DO MOUSE SOBRE ITENS ---
    for i, item in enumerate(menu_items):
        text = font_menu.render(item, True, (255, 255, 255))
        rect = text.get_rect(center=(WIDTH // 2, 300 + i * 70))

        if rect.collidepoint(mouse_pos):
            selected_index = i  # highlight
            if mouse_click:
                execute_menu_action(i)

    # --- TECLADO ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        selected_index = (selected_index - 1) % len(menu_items)
        pygame.time.delay(150)

    if keys[pygame.K_DOWN]:
        selected_index = (selected_index + 1) % len(menu_items)
        pygame.time.delay(150)

    if keys[pygame.K_RETURN]:
        execute_menu_action(selected_index)
        pygame.time.delay(150)


def execute_menu_action(index):
    """Executa ação de cada botão"""
    global current_state

    action = menu_actions[index]

    if action == "new_game":
        current_state = "game"

    elif action == "load":
        current_state = "load_screen"

    elif action == "options":
        current_state = "options"

    elif action == "quit":
        pygame.quit()
        sys.exit()


# -----------------------------
# LOOP PRINCIPAL
# -----------------------------
def game_loop():
    """Jogo em si (placeholder funcional)"""
    screen.fill((20, 20, 20))

    txt = font_menu.render("JOGO INICIADO - Protótipo", True, (200, 255, 200))
    screen.blit(txt, (WIDTH // 2 - txt.get_width() // 2, HEIGHT // 2))

def load_screen():
    screen.fill((30, 30, 80))
    txt = font_menu.render("TELA DE CARREGAR (placeholder)", True, (255, 255, 255))
    screen.blit(txt, (WIDTH // 2 - txt.get_width() // 2, HEIGHT // 2))

def options_screen():
    screen.fill((80, 30, 30))
    txt = font_menu.render("CONFIGURAÇÕES (placeholder)", True, (255, 255, 255))
    screen.blit(txt, (WIDTH // 2 - txt.get_width() // 2, HEIGHT // 2))


# -----------------------------
# LOOP PRINCIPAL
# -----------------------------
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if current_state == "menu":
        handle_menu_input()
        draw_menu()

    elif current_state == "game":
        game_loop()

    elif current_state == "load_screen":
        load_screen()

    elif current_state == "options":
        options_screen()

    pygame.display.update()
    clock.tick(60)
