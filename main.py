import pygame
from window import Window
from managers.game_manager import GameManager
from managers.event_manager import EventManager

window = Window(pygame)
game_manager = GameManager(pygame, window)

def stop_game():
    game_manager.running = False

event_manager = EventManager(pygame, stop_game)
game_manager.set_event_manager(event_manager)

game_manager.game_loop()

pygame.quit()