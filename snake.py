class Snake:
    def __init__(self, pygame, image_manager):
        self.pygame = pygame
        self.image_manager = image_manager
        self.image_id = image_manager.create_image("player.png", (100, 100), 0)
        self.speed = 5

    # Test movement
    def handle_input(self):
        keys = self.pygame.key.get_pressed()

        # Get current position
        image = self.image_manager.id_map[self.image_id]
        x, y = image.rect.topleft

        # Update position based on input
        if keys[self.pygame.K_UP]:
            y -= self.speed
        if keys[self.pygame.K_DOWN]:
            y += self.speed
        if keys[self.pygame.K_LEFT]:
            x -= self.speed
        if keys[self.pygame.K_RIGHT]:
            x += self.speed

        # Set the new position using ImageManager
        self.image_manager.set_image_position_by_id(self.image_id, (x, y))
