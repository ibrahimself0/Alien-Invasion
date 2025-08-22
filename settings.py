class Settings:
    # A class to store all settings for AI
    def __init__(self):
        """ Initialize the game's settings """
        # Screen Settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        # Ship Setting
        self.ship_speed = 1
        self.ship_limit = 3
        # Bullet settings
        self.bullet_speed = 1.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.super_bullet_width = 15
        self.super_bullet_height = 300
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3
        # Alien Settings
        self.alien_speed = 0.75
        self.fleet_drop_speed = 5
        # fleet_direction of 1 represents right -1 represents left.
        self.fleet_direction = 1

    def update_speed(self):
        self.alien_speed = self.alien_speed + (self.alien_speed * 0.25)
