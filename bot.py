from player import Player

class Bot(Player):
    def __init__(self, name='Bot'):
        super().__init__(name)

    def bidding(self, min_points, did_pass):
        return self.max_bid_points()
