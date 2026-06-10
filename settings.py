class Settings():
    """class to manage game settings"""
    def __init__(self):
        # Screen setting
        self.screen_width = 1100
        self.screen_height = 700
        self.bg_color = (5, 0, 20)
        # ship setting
        self.ship_speed= 4.0
        self.ship_limit= 3

        # bullet settings
        self.bullet_speed= 3.0
        self.bullet_width=3
        self.bullet_height=15
        self.bullet_color= (0, 255, 255)
        self.bullets_allowed= 3

        # Alien settings
        self.alien_speed= 1.0
        self.fleet_drop_speed= 10
        # fleet direction of 1 represent right; -1 represents left
        self.fleet_direction= 1
        # how quickly game speeds up
        self.speedup_scale= 1.15
        # how quickly alien point values increase
        self.score_scale= 1.5
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.ship_speed= 3.0
        self.bullet_speed= 4.0
        self.alien_speed= 1.0

        #fleet direction of 1 represents right; -1 represent left
        self.fleet_direction= 1
        # scoring setting
        self.alien_points=50
    def increase_speed(self):
        """increase the speed and alien points"""
        self.ship_speed *= 1.1
        self.bullet_speed *= 1.1
        self.fleet_drop_speed+=2
        self.alien_speed *= 1.4
        self.alien_points = int(self.alien_points * self.score_scale)

