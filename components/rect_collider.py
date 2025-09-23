from components.component import Component
from components.rect_transform import RectTransform


class RectCollider(Component):
    def __init__(self, rect_transform: RectTransform):
        super().__init__("rect_collider")
        self.rect_transform = rect_transform

    def check_for_collision(self, other_rect_collider):
        return self.rect_transform.rect.colliderect(other_rect_collider.rect_transform.rect)

    def debug_draw_collider_bounds(self, pygame, color=(255, 0, 0)):
        pygame.draw.rect(pygame.display.get_surface(), color, self.rect_transform.rect, width=1)
