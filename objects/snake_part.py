from components.image import Image
from components.rect_transform import RectTransform
from object import Object


class SnakePart(Object):
    def __init__(self, pygame, window, image_source):
        super().__init__()

        self.rect_transform = self.add_component("rect_transform", RectTransform())
        self.image = self.add_component("image", Image(self.get_component("rect_transform"), pygame, window, image_source, 0))

        w, h = self.image.image.get_size()
        self.image.set_size((w // 10, h // 10))

    def draw(self):
        self.image.draw()

    def update(self):
        super().update()
        self.draw()

