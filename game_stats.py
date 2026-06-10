class GameStats:
    """Track stats for Aliens Invasion"""
    def __init__(self, ai_game):
        """INITIALIZE"""
        self.settings = ai_game.settings
        self.reset_stats()
    #     high score should never be reset
        try:
            with open("high_score.txt.") as f:
                content= f.read().strip()
                if content== "":
                    self.high_score = 0
                else:
                    self.high_score = int(content)
        except FileNotFoundError:
            self.high_score = 0
    def reset_stats(self):
        """that can change during game"""
        self.ships_left= self.settings.ship_limit
        self.score=0
        self.level=1