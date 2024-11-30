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

SYMBOL = {
    'Ace': 'A',
    'Tens': '10',
    'King': 'K',
    'Queen': 'Q',
    'Jack': 'J',
    'Nines': '9',
    'Diamonds': '\u2666',
    'Hearts': '\u2665',
    'Spades': '\u2660',
    'Clubs': '\u2663'
}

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

    def take_cards(self, cards):
        for card in cards:
            self._deck.append(card)

    def give_cards(self, amount, destination_deck, card_index=0):
        cards = []
        for i in range(amount):
            cards.append(self._deck.pop(card_index))
        destination_deck.take_cards(cards)

    # def __str__(self):
    #     return ''.join(([f'{self.deck().index(card) + 1}. ' + str(card) for card in self.deck()]))

    def __str__(self):

        """Display all the cards in the cards list."""

        rows = ['\n', '\n', '\n', '\n', '\n', '\n']  # The text to display on each row.

        for card in self.deck():
            rows[0] += ' ___ '  # Print the top line of the card.

            rank, suit = card.card()
            rows[1] += '|{} |'.format(SYMBOL[rank].ljust(2))
            rows[2] += '| {}|'.format(SYMBOL[suit]) if SYMBOL[suit] == '10' else '| {} |'.format(SYMBOL[suit])
            rows[3] += '|_{}|'.format(SYMBOL[rank].rjust(2, '_'))

        return ''.join(rows)
