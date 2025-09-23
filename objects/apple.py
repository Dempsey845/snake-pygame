from components.rect_collider import RectCollider
from components.rect_transform import RectTransform
from objects.object import Object


class Apple(Object):
    def __init__(self, pygame):
        super().__init__()
        self.rect_transform = self.add_component("rect_transform", RectTransform(pygame.Rect(0, 0, 20, 20)))
        self.rect_collider = self.add_component("rect_collider", RectCollider(self.rect_transform))
        self.pygame = pygame
        self.RADIUS = 5

    def draw(self):
        center = self.rect_transform.rect.center
        self.pygame.draw.circle(
            self.pygame.display.get_surface(),
            (255, 0, 0),
            center,
            self.RADIUS
        )
        #self.rect_collider.debug_draw_collider_bounds(self.pygame)

    def update(self):
        super().update()
        self.draw()

    def handle_collision(self, other_rect_collider, on_collision):
        if self.rect_collider.check_for_collision(other_rect_collider):
            on_collision()