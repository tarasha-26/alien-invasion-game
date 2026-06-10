import pygame
from pygame.sprite import Sprite
class Alien(Sprite):
    """single alien"""
    def __init__(self, ai_game):
        """initailize the alien and set its starting position"""
        super().__init__()
        self.screen= ai_game.screen
        self.settings = ai_game.settings
        self.image = pygame.image.load('images/ufo.bmp')
        self.image = pygame.transform.scale(self.image, (80, 80))
        self.rect = self.image.get_rect()
        # start each new alien near top left of screen
        self.rect.topleft = (0, 0)
        # store alien's exact horizontal position
        self.x = float(self.rect.x)
    def check_edges(self):
        """return true if the alien is on the edges of the screen"""
        screen_rect = self.screen.get_rect()
        return (self.rect.right>=screen_rect.right) or (self.rect.left<=0)
    def update(self):
        """move the alien to the right"""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x