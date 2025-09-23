import os
import sys

import pygame
from window import Window
from managers.game_manager import GameManager
from managers.event_manager import EventManager

def resource_path(relative_path):
    """Get absolute path to resource, works for dev and PyInstaller."""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


window = Window(pygame)
game_manager = GameManager(pygame, window, resource_path)

def stop_game():
    game_manager.running = False

event_manager = EventManager(pygame, stop_game)
game_manager.set_event_manager(event_manager)

game_manager.game_loop()

pygame.quit()