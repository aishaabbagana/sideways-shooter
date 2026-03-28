class Settings:
    """A class to store all settings for Sideways Shooter."""
    
    def __init__(self):
        """Initialise the game's settings."""
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 600
        self.bg_colour = (200, 30, 122)

        # Ship settings
        self.ship_limit = 3

        # Bullet settings
        self.bullet_width = 15
        self.bullet_height = 3
        self.bullet_colour = (158, 62, 14)
        self.bullets_allowed = 5

        # How quickly the game speeds up
        self.speedup_scale = 1.1
        # How quickly the alien point values increase
        self.score_scale = 1.5

        self.initialise_dynamic_settings()


    def initialise_dynamic_settings(self):
        """Initialise settings that change throughout the game."""
        self.ship_speed = 2
        self.bullet_speed = 4
        self.trash_speed = 0.2

        # Scoring settings
        self.trash_points = 50

    def increase_speed(self):
        """Increase speed settings and trash point values."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.trash_speed *= self.speedup_scale

        self.trash_points = int(self.trash_points * self.score_scale)
        
