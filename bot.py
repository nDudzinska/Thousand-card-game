from player import Player
from deck import Deck
from constants import TRUMP_POINTS, POINTS, COLORS
from random import randint, choice


class Bot(Player):
    def __init__(self, name='Bot'):
        super().__init__(name)

    def count_color_in_deck(self, color):
        """
        takes color -> string
        counts cards in given color in deck
        returns number -> int
        """
        i = 0
        for card in self.deck().deck():
            if card.color() == color:
                i += 1
        return i

    def trump_points(self):
        """
        counts points that can be obtained from trumps
        returns numer of points -> int
        """
        points = 0
        available_trumps = self.trumps()
        for trump in available_trumps:
            points += TRUMP_POINTS[trump]
        return points

    def possible_points(self):
        """
        counts points that can be obtained from high value cards
        return number of points -> int
        """
        points = 0
        deck = self.deck().deck()
        for color in COLORS:
            amount = self.count_color_in_deck(color)
            if amount == 6:
                points += 30
            elif amount == 5 and (color, 'Ace') in deck:
                points += 30
            elif amount == 4 and ((color, 'Ace') in deck) or ((color, 'Tens') in deck):
                points += 30
            elif amount == 3 and ((color, 'Ace') in deck) and ((color, 'Tens') in deck) and (color, 'King') in deck:
                points += 30
            elif amount == 2 and (color, 'Ace') in deck and (color, 'Tens') in deck:
                points += 20
            elif amount == 1 and (color, 'Ace') in deck:
                points += 10
        return points

    def bidding(self, min_points, did_pass):
        """
        takes min_points -> int
              did_pass -> int (bool)
        estimates posible points
        based on that chooses to pass or bid
        returns number of points -> int
        """
        self.max_bid_points()
        points = self.trump_points() + self.possible_points()
        if points < 100:
            if min_points == 0 or did_pass:
                self._bid_points = 100
            else:
                self._bid_points = 1
        else:
            if min_points >= points and not did_pass:
                self._bid_points = 1
            elif min_points >= points and did_pass:
                self._bid_points = min_points
            elif min_points == points:
                self._bid_points = points
            else:
                self._bid_points = points
        return self._bid_points

    def choose_packet(self):
        """
        chooses random packet
        returns number -> int
        """
        return choice([1, 2])

    def discard_card(self):
        """
        discards card of lowest value in bot's deck
        returns index of given card -> int
        """
        card = self.deck().get_lowest_value()
        return self.deck().deck().index(card)

    def get_first_card(self, trump, discard_pile: Deck):
        """
        takes trump -> string
              discard_pile -> Deck
        chooses best posible card to play
        checks if its a trump card if it is changes trump accordingly
        returns card -> Card
                trump -> string
        """
        availible_trumps = self.trumps()
        card = self.deck().get_highest_value()
        card_index = self.deck().deck().index(card)
        self.deck().give_cards(1, discard_pile, card_index)

        if (card.color() in availible_trumps) and (card.figure() == "Queen" or card.figure() == "King"):
            print(card)
            self._points += TRUMP_POINTS[card.color()]
            return card, card.color()
        else:
            return card, trump

    def get_second_card(self,
                        trump,
                        color,
                        figure,
                        discard_pile: Deck):
        """
        takes color -> color
              figure -> string
              discard_pile -> Deck
        chooses best posible card to play
        returns card -> Card
        """
        # add choosing trumps if it matches
        available_cards = self.deck().available_cards(color)
        trump_cards = Deck()
        i = 0

        if available_cards.deck_len() != 0:
            temp_deck = available_cards
        else:
            temp_deck = self.deck()
            i = 1
            if trump:
                trump_cards = self.deck().available_cards(trump)
            if trump_cards.deck() != []:
                temp_deck = trump_cards

        if i == 1:
            card = temp_deck.get_lowest_value()
        else:
            card = temp_deck.get_highest_value()
            if POINTS[card.figure()] < POINTS[figure]:
                card = temp_deck.get_lowest_value()

        card_index = self.deck().deck().index(card)
        self.deck().give_cards(1, discard_pile, card_index)
        return card

    # def evalueate_hand(self):
    #     trumps = self.trumps()
    #     trumps_points = sum(TRUMP_POINTS[color] for color in trumps)
    #     high_cards_points = sum(POINTS[card.color()] for card in self.deck().deck() if card.color() in ["Ace", "Tens"])
    #     return trumps_points + high_cards_points
