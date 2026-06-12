class Settings:
    """A class to create all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's setiings."""
        #Screen settings
        # Why 0 
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color =(230 , 230, 230)

        # Ship settings
        self.ship_speed = 1.5
        self.ship_limit = 3

        # Bullet settings
        self.bullet_speed = 1.0
        self.bullet_width = 30
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)

        self.bullets_allowed = 3 

        # Alien Settings
        self.alien_width = 0.2
        self.alien_height = 0.5
        self.alien_speed = 0.2
        self.fleet_drop_speed = 30
        # fleet direction of 1 represents right, -1 represents left 
        self.fleet_direction = 1