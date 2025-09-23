from objects.snake_part import SnakePart


class SnakeBodyPart(SnakePart):
    def __init__(self, pygame, window, image_source, head, on_game_over, collide=True):
        super().__init__(pygame, window, image_source)
        self.head = head
        self.collide = collide
        self.on_game_over = on_game_over
        self.NEGATIVE_PADDING = -10 # negative inflation of collision box for more forgiving collision

    def handle_collision(self):
        if not self.collide: return
        if self.rect_collider.check_for_collision(self.head.rect_collider, self.NEGATIVE_PADDING):
            self.on_game_over()

    def update(self):
        super().update()
        self.handle_collision()