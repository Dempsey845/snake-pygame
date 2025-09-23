from components.transform import Transform
from object import Object


class Apple(Object):
    def __init__(self, pygame):
        super().__init__()
        self.transform = self.add_component("transform", Transform())
        self.pygame = pygame
        self.RADIUS = 5

    def draw(self):
        self.pygame.draw.circle(self.pygame.display.get_surface(), (255, 0, 0), self.transform.position, self.RADIUS)

    def update(self):
        super().update()
        self.draw()