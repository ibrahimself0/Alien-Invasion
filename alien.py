import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.settings = ai_game.settings
        # Loading the alien image and set its starting rect
        self.image = pygame.image.load(".venv/Images/alien.bmp")
        self.rect = self.image.get_rect()
        # Start every new alien in top of the screen, add a space to the left of it that's equal to the alien's width
        # and a space above it equal to its height
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        # Store the alien's exact horizontal position.
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self):
        """Move the alien """
        self.x += (self.settings.alien_speed * self.settings.fleet_direction)
        self.rect.x = self.x

    def check_edges(self):
        """Return true if an alien in the edge of the screen"""
        if self.rect.right >= self.screen_rect.right or self.rect.left <= 0:
            return True
        else:
            return False


