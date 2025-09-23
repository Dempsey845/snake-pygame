from components.transform import Transform


class RectTransform(Transform):
    def __init__(self, rect=None):
        super().__init__("rect_transform")
        self.rect = rect or None

    def set_rect(self, rect):
        self.rect = rect

    def translate(self, dx, dy):
        super().translate(dx, dy)
        if self.rect:
            self.rect.move_ip(dx, dy)  # in-place move

    def set_position(self, position):
        super().set_position(position)
        if self.rect:
            self.rect.topleft = position

    # --- size handling ---
    def get_size(self):
        return self.rect.size if self.rect else (0, 0)

    def set_size(self, size):
        if self.rect:
            self.rect.size = size

    def set_width(self, width):
        if self.rect:
            self.rect.width = width

    def set_height(self, height):
        if self.rect:
            self.rect.height = height
