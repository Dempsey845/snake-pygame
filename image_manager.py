import bisect
from image import Image

class ImageManager:
    def __init__(self, pygame, window):
        self.pygame = pygame
        self.window = window
        self.images = []

    def create_image(self, source, start_position, sort_order):
        new_image = Image(self.pygame, self.window, source, start_position, sort_order)
        # Insert in sorted position by sort_order
        bisect.insort(self.images, (new_image.sort_order, new_image))

    def draw_images(self):
        for _, image in self.images:
            image.draw_image()