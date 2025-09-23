from objects.apple import Apple
from managers.image_manager import ImageManager
from background_grid import BackgroundGrid
from objects.snake import Snake


class GameManager:
    def __init__(self, pygame, window):
        self.event_manager = None
        self.FPS_CAP = 60
        self.pygame = pygame
        self.clock = pygame.time.Clock()
        self.running = True
        self.window = window

        self.image_manager = ImageManager(self.pygame, self.window)

        self.snake = Snake(self.pygame, self.window)

        self.background_grid = BackgroundGrid(self.pygame, window.WIDTH, window.HEIGHT)

        self.apple = Apple(self.pygame)
        self.randomize_apple_position()


    def randomize_apple_position(self):
        random_apple_position = self.background_grid.get_random_cell_position()
        self.apple.rect_transform.set_position(random_apple_position)

    def handle_apple_collision(self):
        self.snake.snake_head.add_body_part(self.pygame, self.window, "snake_body.png")
        self.randomize_apple_position()

    def set_event_manager(self, event_manager):
        self.event_manager = event_manager

    def game_loop(self):
        while self.running:
            self.event_manager.poll_for_events()

            # draw background
            self.window.screen.fill("purple")

            # draw grid
            self.background_grid.draw_grid()

            # draw images
            self.image_manager.draw_images()

            self.apple.update()
            self.apple.handle_collision(self.snake.snake_head.rect_collider, self.handle_apple_collision)

            self.snake.update()

            # flip() the display to put work on screen
            self.pygame.display.flip()

            self.clock.tick(self.FPS_CAP)  # limits FPS
