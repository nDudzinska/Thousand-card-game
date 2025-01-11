from card import Card
from random import shuffle
from constants import FIGURES, COLORS, SYMBOL


class Deck:
    def __init__(self, deck=None):
        if deck:
            self._deck = deck
        else:
            self._deck = []


    def deck(self):
        return self._deck

    def create_full_deck(self):
        """
        fills deck with cards
        """
        self._deck = [Card(color, figure) for color in COLORS for figure in FIGURES]

    def deck_clear(self):
        """
        empties the deck
        """
        self._deck = []

    def deck_len(self):
        """
        returns length of the deck
        """
        return len(self.deck())

    def shuffle_deck(self):
        """
        shuffles cards in the deck
        """
        shuffle(self._deck)

    def sort_deck(self):
        """
        sorts cards in the deck by color and values
        """
        # will change to lambda expression sort later
        sorted_list = []
        for i in COLORS:
            for j in FIGURES:
                for deck_card in self.deck():
                    if deck_card.card()[0] == i and deck_card.card()[1] == j:
                        sorted_list.append(deck_card)
        self._deck = sorted_list

    def take_cards(self, cards):
        """
        takes cards -> list
        add cards to the deck
        """
        for card in cards:
            self._deck.append(card)

    def give_cards(self, amount, destination_deck, card_index=0):
        """
        takes amount -> int
              destination_deck -> Deck
              card_index -> int
        pops card from this deck and gives it to given deck
        """
        # maybe change card_index to list
        if amount > self.deck_len() or amount < 0:
            raise ValueError()

        cards = []
        for i in range(amount):
            cards.append(self._deck.pop(card_index))
        destination_deck.take_cards(cards)

    # def __str__(self):
    #     return ''.join(([f'{self.deck().index(card) + 1}. ' + str(card) for card in self.deck()]))
    def available_cards(self, color):
        """
        takes color -> string
        retruns Deck object with available cards in given color -> Deck
        """
        available_cards = Deck()

        for card in self.deck():
            if card.color() == color:
                available_cards.take_cards([card])
        return available_cards

    def available_figures(self, figure):
        """
        takes figure -> string
        retruns Deck object with available cards with given figure -> Deck
        """
        available_cards = Deck()
        for card in self.deck():
            if card.figure() == figure:
                available_cards.take_cards([card])
        return available_cards

    def get_highest_value(self):
        """
        returns card with highest value -> Card
        """
        sorted_cards = sorted(self.deck(), key=lambda x: x.value(), reverse=True)
        return sorted_cards[0]

    def get_lowest_value(self):
        """
        returns card with lowest value -> Card
        """
        sorted_cards = sorted(self.deck(), key=lambda x: x.value(), reverse=False)
        return sorted_cards[0]

    def __str__(self):
        """
        Display all the cards in the cards list.
        """
        rows = ['\n', '\n', '\n', '\n', '\n', '\n', '\n']  # The text to display on each row.

        for i, card in enumerate(self.deck()):
            rows[0] += f'{i+1}.   '
            rows[1] += ' ___ '  # Print the top line of the card.

            rank, suit = card.card()
            rows[2] += '|{}  |'.format(SYMBOL[rank].ljust(2))
            rows[3] += '| {}|'.format(SYMBOL[suit]) if SYMBOL[suit] == '10' else '| {} |'.format(SYMBOL[suit])
            rows[4] += '|__{}|'.format(SYMBOL[rank].rjust(2, '_'))

        return ''.join(rows)
