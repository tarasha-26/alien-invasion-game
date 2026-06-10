import pygame
from pygame.sprite import Sprite
class Ship(Sprite):
    def __init__(self, ai_game):
        """initialize the ship """
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()
        # load image and gets rect
        self.image = pygame.image.load("images/Ship.bmp")
        self.rect = self.image.get_rect()

        # start each new ship at the bottom center of screen
        self.rect.midbottom = self.screen_rect.midbottom
    #     store a float for the ships exact horizontal position
        self.x = float(self.rect.x)
    #     movement flag; start with a ship that's not moving
        self.moving_right = False
        self.moving_left = False
    def update(self):
        """update the ship's position based on the movement flag."""
        # update ship's x value not rect
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
    #     update rect objects from self.x
        self.rect.x = self.x
    def blitme(self):
        """draw the ship on the screen"""
        self.screen.blit(self.image, self.rect)
    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)