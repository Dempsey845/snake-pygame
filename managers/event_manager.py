class EventManager:
    def __init__(self, pygame, on_quit):
        self.pygame = pygame
        self.on_quit = on_quit

    def poll_for_events(self):
        for event in self.pygame.event.get():
            if event.type == self.pygame.QUIT:
                self.on_quit()