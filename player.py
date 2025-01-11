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
        """
        counts max bid points based on number of trumps on hand
        returns number of points -> int
        """
        trump_points = 0
        availible_trumps = self.trumps()
        for trump in availible_trumps:
            trump_points += TRUMP_POINTS[trump]
        self._max_bid_points = 120 + trump_points
        return self._max_bid_points

    def trumps(self):
        """
        returns list of available colors of trumps -> list
        """
        available_trumps = []
        for color in COLORS:
            if (color, "Queen") in self.deck().deck() and (color, "King") in self.deck().deck():
                available_trumps.append(color)
        return available_trumps

    def points(self):
        return self._points

    def bid_points(self):
        return self._bid_points

    # def available_cards(self, color):
    #     """
    #     takes color -> string
    #     retruns Deck object with available cards in given color -> Deck
    #     """
    #     available_cards = Deck()

    #     for card in self.deck().deck():
    #         if card.color() == color:
    #             available_cards.take_cards([card])
    #     return available_cards

    # abstract methods
    def bidding(self, min_points, did_pass):
        return self.bid_points()

    def choose_packet(self):
        pass

    def discard_card(self):
        pass

    def get_first_card(self):
        pass

    def get_second_card(self):
        pass

    def __str__(self):
        return self.name()
