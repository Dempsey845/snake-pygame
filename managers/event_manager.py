class EventManager:
    def __init__(self, pygame, on_quit):
        self.pygame = pygame
        self.on_quit = on_quit
        self.on_restart = None

    def set_on_restart(self, on_restart):
        self.on_restart = on_restart

    def poll_for_events(self):
        for event in self.pygame.event.get():
            if event.type == self.pygame.QUIT:
                self.on_quit()
            elif event.type == self.pygame.KEYDOWN:
                if event.key == self.pygame.K_r and self.on_restart:
                    self.on_restart()
                    return
                elif event.key == self.pygame.K_q:
                    self.on_quit()
