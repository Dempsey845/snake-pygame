from objects.snake_part import SnakePart


class SnakeBodyPart(SnakePart):
    def __init__(self, pygame, window, image_source, head, collide=True):
        super().__init__(pygame, window, image_source)
        self.head = head
        self.collide = collide

    def handle_collision(self):
        if not self.collide: return
        if self.rect_collider.check_for_collision(self.head.rect_collider):
            print("Collision detected")

    def update(self):
        super().update()
        self.handle_collision()