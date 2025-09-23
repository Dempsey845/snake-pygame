from objects.snake_head import SnakeHead


class Snake:
    def __init__(self, pygame, window):
        super().__init__()
        self.pygame = pygame

        self.speed = 2
        self.move_direction = (0, 0)

        self.snake_head = SnakeHead(pygame, window, "snake_head.png", self.speed)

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

        self.snake_head.update_move_direction(self.move_direction)

    def update(self):
        self.handle_input()
        self.snake_head.update()
