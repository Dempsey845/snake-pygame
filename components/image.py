from components.component import Component
from components.rect_transform import RectTransform
import math


class Image(Component):
    def __init__(self, rect_transform: RectTransform, pygame, window, source, sort_order=0):
        super().__init__("image")

        self.pygame = pygame
        self.window = window
        self.original_image = pygame.image.load(source).convert_alpha()  # keep original
        self.image = self.original_image
        self.sort_order = sort_order

        self.rect_transform = rect_transform
        self.rect_transform.set_rect(self.image.get_rect())

    def set_size(self, size):
        """Resize the image surface and update the rect transform."""
        # resize both the original and current image so rotations stay clean
        self.original_image = self.pygame.transform.scale(self.original_image, size)
        self.image = self.original_image
        self.rect_transform.set_size(size)

    def rotate(self, move_direction):
        """Rotate the image based on move_direction (dx, dy)."""
        dx, dy = move_direction
        if (dx, dy) == (0, 0):
            return  # don’t rotate if not moving

        # Convert vector to angle (pygame Y-axis goes down)
        angle = math.degrees(math.atan2(-dy, dx))

        # Rotate around the centre
        self.image = self.pygame.transform.rotate(self.original_image, angle)
        self.rect_transform.set_rect(self.image.get_rect(center=self.rect_transform.rect.center))

    def draw(self):
        self.window.screen.blit(self.image, self.rect_transform.rect)
