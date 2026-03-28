import pygame
from pygame.sprite import Sprite


class Trash(Sprite):
    """A class to represent a piece of trash."""

    def __init__(self, ss_game):
        """Initialise the trash and set its starting postion."""
        super().__init__()
        self.screen = ss_game.screen
        self.settings = ss_game.settings

        # Load the trash image and set its rect attribute.
        self.image = pygame.image.load('images/trash.png')
        self.rect = self.image.get_rect()

        # Start each new trash near the top right of the screen.
        self.rect.x = self.settings.screen_width - 2 * self.rect.width
        self.rect.y = self.rect.height

        # Store the trash's exact horizontal position.
        self.x = float(self.rect.x)

    def update(self):
        """Move the trash to the left."""
        self.x -= self.settings.trash_speed
        self.rect.x = self.x

