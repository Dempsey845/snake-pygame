class Window:
    def __init__(self, pygame):
        # WIDTH and HEIGHT must be the same
        self.WIDTH = 400
        self.HEIGHT = 400

        pygame.init()
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Dempsey's Snake")