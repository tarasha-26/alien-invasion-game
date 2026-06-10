import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """a class to manage the bullet fired from ship"""
    def __init__(self, ai_game):
        """create the bullet object"""
        super().__init__()
        self.screen= ai_game.screen
        self.settings = ai_game.settings
        self.color= self.settings.bullet_color

        # create a bullet rect at (0,0) and set current position
        self.rect= pygame.Rect(0,0,self.settings.bullet_width,self.settings.bullet_height)
        self.rect.midtop= ai_game.ship.rect.midtop

        # store bullet position as a float
        self.y=float(self.rect.y)
    def update(self):
        """move the bullet up to screen"""
        # update the exact position.
        self.y -= self.settings.bullet_speed
        # update rect position
        self.rect.y= self.y

    def draw_bullet(self):
        """draw the bullet"""
        pygame.draw.rect(self.screen,self.color,self.rect)
