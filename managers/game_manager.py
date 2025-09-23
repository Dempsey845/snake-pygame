from objects.apple import Apple
from managers.image_manager import ImageManager
from graphics.background_grid import BackgroundGrid
from objects.snake import Snake
from graphics.game_over_menu import GameOverMenu


class GameManager:
    def __init__(self, pygame, window, resource_path):
        self.event_manager = None
        self.FPS_CAP = 60
        self.pygame = pygame
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.window = window

        self.resource_path = resource_path

        self.image_manager = ImageManager(self.pygame, self.window)

        self.snake = Snake(self.pygame, self.window, self.handle_game_over, resource_path)

        self.background_grid = BackgroundGrid(self.pygame, window.WIDTH, window.HEIGHT)

        self.apple = Apple(self.pygame)
        self.randomize_apple_position()

        self.game_over_menu = None


    def handle_game_over(self):
        self.game_over = True
        print("Game Over")

    def quit_game(self):
        self.running = False
        self.game_over = False

    def randomize_apple_position(self):
        random_apple_position = self.background_grid.get_random_cell_position()
        self.apple.rect_transform.set_position(random_apple_position)

    def handle_apple_collision(self):
        self.snake.snake_head.add_body_part(self.pygame, self.window, self.resource_path("images/snake_body.png"))
        self.randomize_apple_position()

    def set_event_manager(self, event_manager):
        self.event_manager = event_manager
        self.game_over_menu = GameOverMenu(
            pygame=self.pygame,
            window=self.window,
            clock=self.clock,
            event_manager=event_manager,
            restart_callback=self.restart_game,
            quit_callback=self.quit_game
        )

    def restart_game(self):
        """Reset game state."""
        self.snake.reset()
        self.randomize_apple_position()
        self.game_over = False

    def game_loop(self):
        snapshot = None
        while self.running:
            self.event_manager.poll_for_events()

            if self.game_over:
                if snapshot is None:
                    snapshot = self.window.screen.copy()
                self.game_over_menu.draw(snapshot)
                self.pygame.display.flip()
                self.clock.tick(30)
                continue

            snapshot = None  # reset snapshot after restarting

            # draw background
            self.window.screen.fill("purple")

            # draw grid
            self.background_grid.draw_grid()

            # draw images
            self.image_manager.draw_images()

            # update apple and handle collisions
            self.apple.update()
            self.apple.handle_collision(self.snake.snake_head.rect_collider, self.handle_apple_collision)

            # update snake
            self.snake.update()

            # flip() the display to put work on screen
            self.pygame.display.flip()
            self.clock.tick(self.FPS_CAP)
