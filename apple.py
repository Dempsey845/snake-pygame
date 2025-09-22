class Apple:
    def __init__(self, pygame, ):
        self.pygame = pygame
        self.RADIUS = 5

    def draw(self, position):
        self.pygame.draw.circle(self.pygame.display.get_surface(), (255, 0, 0), position, self.RADIUS)