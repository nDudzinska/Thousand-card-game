from player import Player
from random import choice
from deck import Deck
from constants import TRUMP_POINTS, POINTS, COLORS, FIGURES

from random import randint, choice

class Bot(Player):
    def __init__(self, name='Bot'):
        super().__init__(name)
        self.deck_tracker = Deck()
        self.deck_tracker.create_full_deck()
        self.trash_can = Deck()

    def trump_points(self):
        points = 0
        available_trumps = self.trumps()
        for trump in available_trumps:
            points += TRUMP_POINTS[trump]
        return points

    def possible_points(self):
        points = 0
        deck = self.deck().deck()
        for color in COLORS:
            amount = deck.count(color)
            if amount == 6:
                points += 30
            elif amount == 5 and (color, 'Ace') in deck:
                points += 30
            elif amount == 4 and (color, 'Ace') in deck and (color, 'Tens') in deck:
                points += 30
            elif amount == 3 and (color, 'Ace') in deck and (color, 'Tens') in deck and (color, 'King') in deck:
                points += 30
            elif amount == 2 and (color, 'Ace') in deck:
                points += 10
        return points


    def check(self):
        for card in self.deck().deck():
            if card not in self.trash_can.deck():
                self.deck_tracker.give_cards(1, self.trash_can, self.deck_tracker.deck().index(card))

    def bidding(self, min_points, did_pass):
        self.check()
        self.count_max_bid_points()
        points = self.trump_points() + self.possible_points()
        if points < 100:
            if min_points == 0:
                self._bid_points = 100
            else:
                self._bid_points = 1
        else:
            if min_points >= points:
                self._bid_points = 1
            else:
                self._bid_points = points
        return self._bid_points

    def choose_packet(self):
        return choice([1, 2])

    def discard_card(self):
        self.check()
        return randint(0, len(self.deck().deck()))
        # tych co ma najmniej i najgorsze najpewniej nwm jsdhf

    def get_first_card(self, trump, discard_pile: Deck):
        card = choice(self.deck().deck())
        card_index = self.deck().deck().index(card)
        self.deck().give_cards(1, discard_pile, card_index)

        # if (card.color() in availible_trumps) and (card.figure() == "Queen" or card.figure() == "King"):
        #     print(card)
        #     return card, card.color()
        # else:
        print(card)
        return card, trump

    def get_second_card(self,
                        color,
                        discard_pile: Deck):
        available_cards = self.available_cards(color)

        if available_cards.deck_len() != 0:
            temp_deck = available_cards
        else:
            temp_deck = self.deck()


        card = choice(temp_deck.deck())
        card_index = self.deck().deck().index(card)
        self.deck().give_cards(1, discard_pile, card_index)
        return card

    def evalueate_hand(self):
        trumps = self.trumps()
        trumps_points = sum(TRUMP_POINTS[color] for color in trumps)
        high_cards_points = sum(POINTS[card.color()] for card in self.deck().deck() if card.color() in ["Ace", "Tens"])
        return trumps_points + high_cards_points