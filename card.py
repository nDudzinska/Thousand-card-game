# will consider storing colors and figures in enum
POINTS = {'Ace': 11,
          'Tens': 10,
          'King': 4,
          'Queen': 3,
          'Jack': 2,
          'Nines': 0
          }

MELDS_POINTS = {'Diamonds': 40,
                'Hearts': 60,
                'Spades': 80,
                'Clubs': 100
                }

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

class Card:
    def __init__(self, color, figure):
        self._color = color
        self._figure = figure
        self._card = (color, figure)

    def card(self):
        return self._card

    def color(self):
        return self._color

    def figure(self):
        return self._figure

    def value(self):
        return MELDS_POINTS[self.color()]

    def __eq__(self, value: object) -> bool:
        if value.card() == self.card():
            return True
        else:
            return False

    def __eq__(self, value: tuple) -> bool:
        if value == self.card():
            return True
        else:
            return False

    def __str__(self):
        # return 1* f'┌───────────┐  ' + f'\n│{SYMBOL[self.figure()]}          │' + 2*'\n│           │' + f'\n│     \u2660     │' + 2*'\n│           │' + f'\n│          {SYMBOL[self.figure()]}│\n' + 1* f'└───────────┘  '
        return f'[{SYMBOL[self.color()]} {SYMBOL[self.figure()]}]\n'
