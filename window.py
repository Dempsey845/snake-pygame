class Window:
    def __init__(self, pygame):
        self.WIDTH = 1280
        self.HEIGHT = 720

        pygame.init()
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))