class GameOverMenu:
    def __init__(self, pygame, window, clock, event_manager, restart_callback, quit_callback):
        self.pygame = pygame
        self.window = window
        self.clock = clock
        self.restart_callback = restart_callback
        self.quit_callback = quit_callback

        self.title_font = self.pygame.font.SysFont(None, 50)
        self.text_font = self.pygame.font.SysFont(None, 25)

        self.title_text = self.title_font.render("GAME OVER", True, (255, 0, 0))
        self.restart_text = self.text_font.render("Press R to Restart or Q to Quit", True, (255, 255, 255))

        self.title_rect = self.title_text.get_rect(center=(self.window.WIDTH // 2, self.window.HEIGHT // 2 - 50))
        self.restart_rect = self.restart_text.get_rect(center=(self.window.WIDTH // 2, self.window.HEIGHT // 2))

        self.event_manager = event_manager
        self.event_manager.set_on_restart(self.handle_restart)

    def handle_restart(self):
        self.restart_callback()

    def handle_quit(self):
        self.quit_callback()

    def draw(self, snapshot):
        """Draw the menu overlay on top of the snapshot."""
        # Draw the snapshot of the game first
        self.window.screen.blit(snapshot, (0, 0))

        # Semi-transparent overlay
        overlay = self.pygame.Surface((self.window.WIDTH, self.window.HEIGHT), self.pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        self.window.screen.blit(overlay, (0, 0))

        # Draw menu text
        self.window.screen.blit(self.title_text, self.title_rect)
        self.window.screen.blit(self.restart_text, self.restart_rect)
