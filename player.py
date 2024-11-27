from deck import Deck

class Player:
    def __init__(self, name):
        self._name = name
        self._deck = Deck()

        self._points = 0
        self._bid_points = None
        # self._max_bid_points = self.max_bid_points()

    def name(self):
        return self._name

    def deck(self):
        return self._deck

    def bid_points(self):
        return self.bid_points

    # def max_bid_points():
    #     initial_points = 120

    def points(self):
        return self._points

    def bid_points(self):
        return self._bid_points

    def __str__(self):
        return self.name()
