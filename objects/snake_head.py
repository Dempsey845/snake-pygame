from objects.snake_body_part import SnakeBodyPart
from objects.snake_part import SnakePart
import math


class SnakeHead(SnakePart):
    def __init__(self, pygame, window, image_source, speed):
        super().__init__(pygame, window, image_source)

        # Initialize body parts
        self.body_parts = [
            SnakeBodyPart(pygame, window, "snake_body.png", self, False),
        ]

        self.move_direction = (0, 0)
        self.speed = speed
        self.gap = 15

        # Position history for smooth body following
        head_pos = self.rect_transform.position
        self.positions = [head_pos]

        self.segment_distances = []
        self.calculate_segments()


    def calculate_segments(self):
        # Each segment keeps track of its target distance along the positions path
        segment_width = self.rect_transform.get_size()[0]
        self.segment_distances = [
            (i + 1) * (segment_width + self.gap)
            for i in range(len(self.body_parts))
        ]

    def add_body_part(self, pygame, window, image_source):
        self.body_parts.append(
            SnakeBodyPart(pygame, window, image_source, self)
        )
        self.calculate_segments()

    def update_move_direction(self, move_direction):
        self.move_direction = move_direction

    def update(self):
        super().update()
        # --- Move head ---
        head_x, head_y = self.rect_transform.position
        dx, dy = self.move_direction
        new_head_pos = (
            head_x + dx * self.speed,
            head_y + dy * self.speed
        )
        self.rect_transform.set_position(new_head_pos)

        # Add new head position to history
        self.positions.insert(0, new_head_pos)

        # --- Update body parts smoothly using interpolation ---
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
                    # interpolate between last_pos and pos
                    remain = distance_needed - accumulated
                    if step != 0:
                        t = remain / step
                    else:
                        t = 0
                    interp_x = last_pos[0] + dx * min(t, 1)
                    interp_y = last_pos[1] + dy * min(t, 1)
                    body_part.rect_transform.set_position((interp_x, interp_y))
                    break

                accumulated += step
                last_pos = pos
            else:
                # If the distance_needed exceeds history, just use the last recorded position
                body_part.rect_transform.set_position(self.positions[-1])

            body_part.update()
            self.image.rotate(self.move_direction)


