import pygame.font
class Button():
    def __init__(self, ai_game,msg):
        """initialize the button"""
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # set dimension and properties of button
        self.width, self.height= 150,50
        self.button_color = (0,255,255)
        self.text_color = (0,0,0)
        self.font= pygame.font.SysFont("Bahnschrift",48, bold=True)

        # build button rect object and center it
        self.rect= pygame.Rect(0,0,self.width,self.height)
        self.rect.center= self.screen_rect.center
    #     button msg needs to be prepped only once
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """turned msg into a rendered image and center text on button"""
        self.msg_image= self.font.render(msg,True,self.text_color,self.button_color)
        self.msg_image_rect= self.msg_image.get_rect()
        self.msg_image_rect.center= self.screen_rect.center
    def draw_button(self):
        """draw the blank button and draw msg on the screen"""
        self.screen.fill(self.button_color,self.rect)
        self.screen.blit(self.msg_image,self.msg_image_rect)