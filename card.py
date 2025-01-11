# will consider storing colors and figures in enum
from constants import POINTS, TRUMP_POINTS, SYMBOL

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
        """
        returns value of card -> int
        """
        if self.figure() not in POINTS:
            return 0
        return POINTS[self.figure()]

    def trump_value(self):
        """
        returns value of trump card with cards color -> int
        """
        if self.color() not in TRUMP_POINTS:
            return 0
        return TRUMP_POINTS[self.color()]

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
        # return f'[{SYMBOL[self.color()]} {SYMBOL[self.figure()]}]\n'

        rows = ['\n', '\n', '\n', '\n', '\n', '\n']  # The text to display on each row.

        rows[0] += ' ___ '  # the top line of the card.

        rows[1] += '|{}  |'.format(SYMBOL[self.color()].ljust(2))
        rows[2] += '| {}|'.format(SYMBOL[self.figure()]) if SYMBOL[self.figure()] == '10' else '| {} |'.format(SYMBOL[self.figure()])
        rows[3] += '|__{}|'.format(SYMBOL[self.color()].rjust(2, '_'))

        return ''.join(rows)
