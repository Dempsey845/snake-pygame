from objects.snake_body_part import SnakeBodyPart
from objects.snake_part import SnakePart
import math


class SnakeHead(SnakePart):
    def __init__(self, pygame, window, image_source, speed, on_game_over, resource_path):
        super().__init__(pygame, window, image_source)

        self.pygame = pygame
        self.window = window
        self.on_game_over = on_game_over

        # Initialize body parts
        self.body_parts = [
            SnakeBodyPart(pygame, window, resource_path("images/snake_body.png"), self, on_game_over, False),
        ]

        self.move_direction = (0, 0)
        self.speed = speed
        self.gap = 15

        # Position history for smooth body following
        head_pos = self.rect_transform.position
        self.positions = [head_pos]

        self.segment_distances = []
        self.calculate_segments()

    # ---------------- Utility Methods ----------------
    def calculate_segments(self):
        """Calculate distance along the path for each body part."""
        segment_width = self.rect_transform.get_size()[0]
        self.segment_distances = [
            (i + 1) * (segment_width + self.gap)
            for i in range(len(self.body_parts))
        ]

    def add_body_part(self, pygame, window, image_source):
        """Add a new body part, initialised at last part's position."""
        last_pos = self.body_parts[-1].rect_transform.position if self.body_parts else self.rect_transform.position
        new_part = SnakeBodyPart(pygame, window, image_source, self, self.on_game_over)
        new_part.rect_transform.set_position(last_pos)
        self.body_parts.append(new_part)
        self.calculate_segments()

    def update_move_direction(self, move_direction):
        self.move_direction = move_direction

    @staticmethod
    def get_center(rect_transform):
        """Return the center coordinates of a rect_transform."""
        x, y = rect_transform.position
        w, h = rect_transform.get_size()
        return x + w / 2, y + h / 2

    # ---------------- Update Methods ----------------
    def update(self):
        self.draw_lines()
        super().update()
        self.move_head()
        self.update_body_parts()
        self.image.rotate(self.move_direction)

    def move_head(self):
        """Move the head according to the current move direction and check screen boundaries."""
        head_x, head_y = self.rect_transform.position
        dx, dy = self.move_direction
        new_head_pos = (head_x + dx * self.speed, head_y + dy * self.speed)
        self.rect_transform.set_position(new_head_pos)
        self.positions.insert(0, new_head_pos)  # add to history

        # Screen boundary collision check
        w, h = self.rect_transform.get_size()
        if (
                new_head_pos[0] < 0
                or new_head_pos[1] < 0
                or new_head_pos[0] + w > self.window.WIDTH
                or new_head_pos[1] + h > self.window.HEIGHT
        ):
            self.on_game_over()

    def update_body_parts(self):
        """Update each body part smoothly along the positions path."""
        for i, body_part in enumerate(self.body_parts):
            distance_needed = self.segment_distances[i]
            accumulated = 0
            last_pos = self.positions[0]

            for j in range(1, len(self.positions)):
                pos = self.positions[j]
                dx = pos[0] - last_pos[0]
                dy = pos[1] - last_pos[1]
                step = math.hypot(dx, dy)

                if accumulated + step >= distance_needed:
                    remain = distance_needed - accumulated
                    t = remain / step if step != 0 else 0
                    interp_x = last_pos[0] + dx * min(t, 1)
                    interp_y = last_pos[1] + dy * min(t, 1)
                    body_part.rect_transform.set_position((interp_x, interp_y))
                    break

                accumulated += step
                last_pos = pos
            else:
                # If distance_needed exceeds history, use last recorded position
                body_part.rect_transform.set_position(self.positions[-1])

            body_part.update()

    # ---------------- Render Methods ----------------
    def draw_lines(self):
        """Draw lines connecting the centers of the head and body parts."""
        points = [self.get_center(self.rect_transform)] + [
            self.get_center(bp.rect_transform) for bp in self.body_parts
        ]

        for i in range(len(points) - 1):
            self.pygame.draw.line(
                self.pygame.display.get_surface(),
                (126, 217, 87),
                points[i],
                points[i + 1],
                8
            )
