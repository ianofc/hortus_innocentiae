HORTUS INNOCENTIAE - Prototype Project
=====================================

This package contains a playable Pygame prototype and a structured Python project skeleton
based on the design you supplied: survival, clan, neuronal tree, guide signal and HUD.

How to run (recommended inside this environment):
1. Install pygame: pip install pygame
2. From project root run: python run_game.py

Files of interest:
- run_game.py            -> Launches the Pygame prototype (menu + HUD + combat reaction)
- src/ui/main_menu.py    -> Menu implementation
- src/ui/hud.py          -> HUD rendering (dopamine, stamina, reaction window)
- src/mechanics/*        -> Game systems: combat, survival, action, communication
- src/core/*             -> Core data classes: clan, evolution, gamestate
- assets/background_hortus.png -> background image (copied if provided)

This prototype is simplified but functional: it demonstrates menu, settings, HUD effects,
a combat reaction minigame, dopamine/panic effects, stamina bar, and a simple evolution stub.

You can unzip and inspect the code. Modify parameters in src/config.py to tune values.
