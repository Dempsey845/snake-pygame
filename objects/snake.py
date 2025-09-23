from components.image import Image
from components.rect_transform import RectTransform
from object import Object


class Snake(Object):
    def __init__(self, pygame, window):
        super().__init__()
        self.pygame = pygame
        self.rect_transform = self.add_component("rect_transform", RectTransform())
        self.image = self.add_component("image", Image(self.get_component("rect_transform"), pygame, window, "player.png", 0))

        w, h = self.image.image.get_size()
        self.image.set_size((w // 10, h // 10))

        self.speed = 5
        self.move_direction = (0, 0)

    def handle_input(self):
        keys = self.pygame.key.get_pressed()

        if keys[self.pygame.K_UP] and self.move_direction != (0, 1):
            self.move_direction = (0, -1)
        if keys[self.pygame.K_DOWN] and self.move_direction != (0, -1):
            self.move_direction = (0, 1)
        if keys[self.pygame.K_LEFT] and self.move_direction != (1, 0):
            self.move_direction = (-1, 0)
        if keys[self.pygame.K_RIGHT] and self.move_direction != (-1, 0):
            self.move_direction = (1, 0)

    def draw(self):
        self.image.draw()

    def update(self):
        super().update()
        self.handle_input()
        x, y = self.move_direction
        self.rect_transform.translate(x * self.speed, y * self.speed)
        self.draw()
