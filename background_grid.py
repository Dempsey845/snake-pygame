import random


class BackgroundGrid:
    def __init__(self, pygame, screen_width, screen_height):
        self.pygame = pygame

        self.CELL_SIZE = 25
        self.GRID_COLUMN_SIZE = int(screen_width / self.CELL_SIZE)
        self.GRID_ROW_SIZE = int(screen_height / self.CELL_SIZE)

        self.COLOR_A = (43, 194, 43)
        self.COLOR_B = (34, 212, 34)

    def draw_cell(self, color, rect):
        self.pygame.draw.rect(self.pygame.display.get_surface(), color, self.pygame.Rect(rect))

    def get_random_cell_position(self):
        cell_x = random.randrange(self.GRID_COLUMN_SIZE) * self.CELL_SIZE
        cell_y = random.randrange(self.GRID_ROW_SIZE) * self.CELL_SIZE
        return cell_x, cell_y

    def get_random_cell_center_position(self):
        cell_x = random.randrange(self.GRID_COLUMN_SIZE)
        cell_y = random.randrange(self.GRID_ROW_SIZE)

        center_x = cell_x * self.CELL_SIZE + self.CELL_SIZE // 2
        center_y = cell_y * self.CELL_SIZE + self.CELL_SIZE // 2

        return center_x, center_y

    def draw_grid(self):
        for x in range(self.GRID_COLUMN_SIZE):
            for y in range(self.GRID_ROW_SIZE):
                new_rect = (x * self.CELL_SIZE, y * self.CELL_SIZE, self.CELL_SIZE, self.CELL_SIZE)

                # Dynamic checkered pattern: alternate colors based on both x and y coordinates
                if (x + y) % 2 == 0:
                    color = self.COLOR_A
                else:
                    color = self.COLOR_B

                self.draw_cell(color, new_rect)
