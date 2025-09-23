from components.component import Component
from components.rect_transform import RectTransform


class Image(Component):
    def __init__(self, rect_transform: RectTransform, pygame, window, source, sort_order=0):
        super().__init__("image")

        self.pygame = pygame
        self.window = window
        self.image = pygame.image.load(source).convert_alpha()  # load with transparency
        self.sort_order = sort_order

        self.rect_transform = rect_transform
        self.rect_transform.set_rect(self.image.get_rect())

    def set_size(self, size):
        """Resize the image surface and update the rect transform."""
        self.image = self.pygame.transform.scale(self.image, size)
        self.rect_transform.set_size(size)

    def draw(self):
        self.window.screen.blit(self.image, self.rect_transform.rect)
