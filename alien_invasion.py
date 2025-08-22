import sys
import pygame
from time import sleep
from settings import Settings
from game_stats import GameStats
from ship import Ship
from bullet import Bullet
from alien import Alien

__name__ = "main"


class AlienInvasion:
    def __init__(self):
        """ Overall class to manage game assets and behavior """
        pygame.init()
        self.settings = Settings()
        # a surface that represent the entire game window
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")
        # Create an instance to store game statistics
        self.stats = GameStats(self)
        # The self argument here refers to the current instance of AlienInvasion
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

   

    def _fire_bullets(self):
        """Create and new bullet and add it bullet group"""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _create_fleet(self):
        """Create a fleet of aliens"""
        # this alien is to access the att it will not make it to the fleet
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        available_space_x = self.settings.screen_width - (2 * alien_width)
        number_of_aliens_x = available_space_x // (2 * alien_width)
        # Determine the number of rows of aliens that fit on the screen
        available_space_y = self.settings.screen_height - (3 * alien_height) - self.ship.rect.height
        number_of_rows = available_space_y // (2 * alien_height)
        # Create the first row of aliens
        for row in range(number_of_rows):
            for alien_number in range(number_of_aliens_x):
                self._create_alien(alien_number, row)

    def _create_alien(self, alien_number, row_number):

        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        alien.x = alien_width + 2 * alien_width * alien_number
        alien.rect.x = alien.x
        alien.y = alien.rect.height + 2 * alien.rect.height * row_number
        alien.rect.y = alien.y
        self.aliens.add(alien)

    def _check_keydown_events(self, event):
        """ Respond to Key presses """
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        if event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        # pressing Q to quit
        if event.key == pygame.K_q:
            sys.exit()
        if event.key == pygame.K_SPACE:
            self._fire_bullets()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        if event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _check_events(self):
        """ Watch for keyboard and mouse events """
        for event in pygame.event.get():
            if event == pygame.QUIT:
                sys.exit()
            # Moving the ship
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _update_screen(self):
        # Redraw the screen during each pass through the loop
        self.screen.fill(self.settings.bg_color)
        # Drawing the ship
        self.ship.blitme()
        # Drawing the bullets can't use (bullets.draw()) cuz it doesn't has an image
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        # the draw method from sprite
        self.aliens.draw(self.screen)
        #  Make the most recently drawn screen visible the code above should create
        #  a new screen so flip erase the old screen and outs the new one .
        pygame.display.flip()

    def _update_bullets(self):
        self.bullets.update()
        # Get rid of bullets that have disappeared.
        # Because we can't remove items from a list or group within a for loop,
        # we have to loop over a copy of the group
        # when then bottom value of a bullet's rect has a value of 0, which indicates the bullet has
        # passed off the top of the screen
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        # Check for any bullets that have hit aliens.
        # If so, get rid of the bullet and the alien.
        self._check_bullet_collisions()


    def _check_bullet_collisions(self):
        """Respond to bullet-alien collided"""
        pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        # to check if the fleet is dead
        if not self.aliens:
            self.bullets.empty()
            self.settings.update_speed()
            self._create_fleet()

    def _update_aliens(self):
        """Update the positions of all aliens in the fleet."""
        """
         Check if the fleet is at an edge,
         then update the positions of all aliens in the fleet.
         """
        self._check_fleet_edges()
        self.aliens.update()
        # Look for alien-ship collisions
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        # Look for alien hit the bottom
        self._check_alien_hit_bottom()

    def _ship_hit(self):
        """Respond to ship hit by alien """
        if self.stats.ship_left > 0:
            self.stats.ship_left -= 1
            self.aliens.empty()
            self.bullets.empty()
            self.settings.update_speed()
            self._create_fleet()
            self.ship.center_ship()
            sleep(2.0)
        else:
            self.stats.game_active = False

    def _check_alien_hit_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.screen.get_rect().bottom:
                # Treat this the same as if the ship got hit.
                self.settings.update_speed()
                self._ship_hit()
                break

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drop the entire fleet and change the fleet's direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def run_game(self):
        while True:
            self._check_events()
            if self.stats.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()


if __name__ == "main":
    ai = AlienInvasion()
    sleep(0.5)
    ai.run_game()
