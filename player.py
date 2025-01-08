from deck import Deck
from card import Card
from constants import COLORS, TRUMP_POINTS


class Player:
    def __init__(self, name):
        self._name = name
        self._deck = Deck()

        self._points = 0
        self._bid_points = None
        self._max_bid_points = 120

    def name(self):
        return self._name

    def deck(self):
        return self._deck

    def bid_points(self):
        return self.bid_points

    def max_bid_points(self):
        trump_points = 0
        availible_trumps = self.trumps()
        for trump in availible_trumps:
            trump_points += TRUMP_POINTS[trump]
        self._max_bid_points = 120 + trump_points
        return self._max_bid_points

    def trumps(self):
        availible_trumps = []
        for color in COLORS:
            if (color, "Queen") in self.deck().deck() and (color, "King") in self.deck().deck():
                availible_trumps.append(color)
        return availible_trumps

    def count_max_bid_points(self):
        for color in COLORS:
            # override __eq__ func in card class
            if (color, "Queen") in self.deck().deck() and (color, "King") in self.deck().deck():
                self._max_bid_points += TRUMP_POINTS[color]

    def points(self):
        return self._points

    def bid_points(self):
        return self._bid_points

    def available_cards(self, color):
        availible_cards = Deck()

        for card in self.deck().deck():
            if card.color() == color:
                availible_cards.take_cards([card])
        return availible_cards

    # abstract methods
    def bidding(self, min_points, did_pass):
        return self.bid_points()

    def __str__(self):
        return self.name()
