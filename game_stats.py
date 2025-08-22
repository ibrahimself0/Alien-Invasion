class GameStats:
    """Track statistics for Alien Invasion"""

    def __init__(self, ai_game):
        self.settings = ai_game.settings
        # Start Alien Invasion in an active state.
        self.game_active = True
        self.reset_stats()
        # Start game in an inactive state



    def reset_stats(self):
       self.ship_left = self.settings.ship_limit
