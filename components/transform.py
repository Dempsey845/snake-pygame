from components.component import Component


class Transform(Component):
    def __init__(self, component_type="transform"):
        super().__init__(component_type)
        self.position = (0, 0)

    def translate(self, dx, dy):
        x, y = self.position
        self.position = (x + dx, y + dy)

    def set_position(self, position):
        self.position = position