from apple import Apple
from image_manager import ImageManager
from background_grid import BackgroundGrid

class GameManager:
    def __init__(self, pygame, window):
        self.event_manager = None
        self.FPS_CAP = 60
        self.pygame = pygame
        self.clock = pygame.time.Clock()
        self.running = True
        self.window = window

        self.image_manager = ImageManager(self.pygame, self.window)
        #self.image_manager.create_image("player.png", (100, 100), 0)

        self.background_grid = BackgroundGrid(self.pygame, window.WIDTH, window.HEIGHT)
        self.apple = Apple(self.pygame)
        self.random_apple_position = self.background_grid.get_random_cell_center_position()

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

            # draw apple
            self.apple.draw(self.random_apple_position)

            # flip() the display to put work on screen
            self.pygame.display.flip()

            self.clock.tick(self.FPS_CAP)  # limits FPS
