import sys
from time import sleep
import pygame
import random

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:

    """overall class to manage game assets and behavior"""
    def __init__(self):
        """initialise the game"""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen= pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")

        """create an instance to store game stats"""
        self.stats = GameStats(self)
        self.sb= Scoreboard(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
    #     Start Alien Invasion in an active state
        self.game_active= False
        self.game_over= False
    #     make the play button
        self.play_button = Button(self, "Play")
        self.stars = []

        for _ in range(100):
            x = random.randint(0, self.settings.screen_width)
            y = random.randint(0, self.settings.screen_height)
            speed= random.uniform(0.2,1.0)
            self.stars.append({
                "x": x,
                "y": y,
                "speed": speed,
            })
    def run_game(self):
        """start the main game loop"""
        while True:
            """Start the main game loop"""
            self.check_events()
            # star
            self._update_stars()
            if self.game_active:
                self.ship.update()
                self.bullets.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)
    def _update_stars(self):
        for star in self.stars:
            star["y"]+=star["speed"]

    #         reset star when it goes off screen
            if star["y"]> self.settings.screen_height:
                star["y"]=0
                star["x"]= random.randint(0, self.settings.screen_width)
    def _start_game(self):
        """Initialize everything when game starts"""
        self.settings.initialize_dynamic_settings()

        self.stats.reset_stats()
        self.sb.prep_score()
        self.sb.prep_level()
        self.sb.prep_ships()

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()
        self.ship.center_ship()

        self.game_active = True
        pygame.mouse.set_visible(False)
    def check_events(self):
        """respond to keyboard and mouse events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type== pygame.MOUSEBUTTONDOWN:
                mouse_pos= pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
    def _check_play_button(self, mouse_pos):
        """start new game when player presses play button"""
        button_clicked= self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            #reset game settings
            self.game_over=False
            self._start_game()
    def _check_keydown_events(self, event):
        """response to key presses"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
    def _check_keyup_events(self, event):
        """response to key releases"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
    def _fire_bullet(self):
        """create and add a bullet to the bullets group"""
        if len(self.bullets)<self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
    def _update_bullets(self):
        """update position of bullets and get rid of old bullets"""
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(self.aliens, self.bullets, True, True)
        if collisions:
            for aliens in collisions.values():
               self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()
    #         increase level
            self.stats.level+=1
            self.sb.prep_level()
    def check_aliens_bottom(self):
        """check if aliens bottom"""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break
    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
    #     look for aliens hit the bottom of screen
        self.check_aliens_bottom()
    def _create_fleet(self):
        """create and fleet of aliens"""
        """creating aliens until no room left"""
        # spacing bw aliens is one alien width and height
        alien = Alien(self)
        alien_width,alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y<(self.settings.screen_height-3 * alien_width):
            while current_x<(self.settings.screen_width-2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x+=2*alien_width
    #             finished a row ;reset x value and increment y value
            current_x= alien_width
            current_y+= 2*alien_height
    def _create_alien(self, x_position, y_position):
        """Create alien and place it in the fleet"""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)
    def _check_fleet_edges(self):
        """respond appropriately to alien edges"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break
    def _change_fleet_direction(self):
        """change the direction of the fleet"""
        for alien in self.aliens.sprites():
            alien.rect.y+= self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1
    def _ship_hit(self):
        """respond to the ship being hit by an alien"""
        #     decrement ships left and update scoreboard
        self.stats.ships_left -= 1
        self.sb.prep_ships()
        if self.stats.ships_left > 0:
        #     get rid of any remaining bullets and aliens
            self.bullets.empty()
            self.aliens.empty()

        #     create a new fleet and center the ship
            self._create_fleet()
            self.ship.center_ship()
        #     pause
            sleep(0.5)
        else:
            self.game_active= False
            self.game_over= True
            pygame.mouse.set_visible(True)
    def _update_screen(self):
        """update images on the screen and flip new screen"""
        self.screen.fill(self.settings.bg_color)
        for star in self.stars:
            pygame.draw.circle(
                self.screen,
                (255, 255, 255),
                (int(star["x"]), int(star["y"])),
                 1
            )
        # only show game objects when active
        if self.game_active:
            for bullet in self.bullets.sprites():
                bullet.draw_bullet()
            self.ship.blitme()
            self.aliens.draw(self.screen)
            #draw the score information
            self.sb.show_score()
            # draw play button  if game is inactive
        elif not self.game_active and not self.game_over:
                # menu screen
            self.play_button.draw_button()
            font=pygame.font.SysFont('Bahnschrift',64, bold=True)
            text= font.render("ALIEN INVASION", True,(255,255,255))
            rect= text.get_rect(center=(self.settings.screen_width/2,150))
            self.screen.blit(text,rect)
            # Game over screen
        elif self.game_over:
            font=pygame.font.SysFont('Arial',64)
            text= font.render("GAME OVER", True,(255,0,0))
            rect= text.get_rect(center=(self.settings.screen_width/2,200))
            self.screen.blit(text,rect)
            # make the most recently drawn screen visible
        pygame.display.flip()

if __name__ == "__main__":
    """make the game instance and run the game"""
    ai = AlienInvasion()
    ai.run_game()