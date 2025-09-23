import bisect
from image import Image
import itertools

import bisect
from image import Image
import itertools  # for unique IDs

class ImageManager:
    _id_counter = itertools.count()  # class-level counter for unique IDs

    def __init__(self, pygame, window):
        self.pygame = pygame
        self.window = window
        self.images = []  # list of tuples: (sort_order, image)
        self.id_map = {}  # maps id -> image

    def create_image(self, source, start_position, sort_order):
        new_image = Image(self.pygame, self.window, source, start_position, sort_order)
        new_id = next(self._id_counter)
        new_image.id = new_id
        self.id_map[new_id] = new_image
        bisect.insort(self.images, (sort_order, new_image))
        return new_id  # return the ID to the caller

    def draw_images(self):
        for _, image in self.images:
            image.draw_image()

    def set_image_position_by_id(self, image_id, new_position):
        """
        Change the position of an image using its unique ID.
        """
        img = self.id_map.get(image_id)
        if img:
            img.rect.topleft = new_position
