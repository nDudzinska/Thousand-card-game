from card import Card
from random import shuffle

FIGURES = ['Ace',
          'Tens',
          'King',
          'Queen',
          'Jack',
          'Nines']


COLORS = ['Diamonds',
            'Hearts',
            'Spades',
            'Clubs']

class Deck:
    def __init__(self):
        self._deck = []

    def deck(self):
        return self._deck

    def create_full_deck(self):
        self._deck = [Card(color, figure) for color in COLORS for figure in FIGURES]

    def shuffle_deck(self):
        shuffle(self._deck)

    def sort_deck(self):
        # will change to lambda expression sort later
        sorted_list = []
        for i in COLORS:
            for j in FIGURES:
                for deck_card in self.deck():
                    if deck_card.card()[0] == i and deck_card.card()[1] == j:
                        sorted_list.append(deck_card)
        self._deck = sorted_list

    def __str__(self):
        return str([str(card) for card in self.deck()])
