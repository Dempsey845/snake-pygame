class Image:
    def __init__(self, pygame, window, source, start_position, sort_order=0):
        self.window = window
        self.image = pygame.image.load(source).convert_alpha()  # load with transparency
        self.image_rect = self.image.get_rect()  # get position + size
        self.image_rect.topleft = start_position
        self.sort_order = sort_order

    def draw_image(self):
        self.window.screen.blit(self.image, self.image_rect)