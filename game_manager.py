class GameManager:
    def __init__(self, pygame, window):
        self.event_manager = None
        self.FPS_CAP = 60
        self.pygame = pygame
        self.clock = pygame.time.Clock()
        self.running = True
        self.window = window

    def set_event_manager(self, event_manager):
        self.event_manager = event_manager

    def game_loop(self):
        while self.running:
            self.event_manager.poll_for_events()

            self.window.screen.fill("purple")

            # RENDER GAME HERE

            # flip() the display to put work on screen
            self.pygame.display.flip()

            self.clock.tick(self.FPS_CAP)  # limits FPS