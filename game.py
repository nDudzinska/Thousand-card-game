from deck import Deck
from player import Player
from random import choice


class Game:
    def __init__(self, player1: Player, player2: Player):
        self._player1 = player1
        self._player2 = player2

        self._deck = Deck()

        self._packet1 = Deck()
        self._packet2 = Deck()

        self._discard_pile = Deck()

        self._cur_player = None
        self._won_bidding = None

        self._played_card1 = None
        self._played_card2 = None

        # flags
        self._color = None
        self._trump = None
        self._won = None
        self._pass = None

    # getters
    def player1(self):
        return self._player1

    def player2(self):
        return self._player2

    def deck(self):
        return self._deck

    def packet1(self):
        return self._packet1

    def packet2(self):
        return self._packet2

    def discard_pile(self):
        return self._discard_pile

    def cur_player(self):
        return self._cur_player

    def won_bidding(self):
        return self._won_bidding

    def played_card1(self):
        return self._played_card1

    def played_card2(self):
        return self._played_card2

    def color(self):
        return self._color

    def trump(self):
        return self._trump

    def won(self):
        return self._won

    def did_pass(self):
        return self._pass

    # game metods
    def choose_who_starts(self):
        self._cur_player = choice([self.player1(), self.player2()])

    def change_current_player(self):
        self._cur_player = self.player1() if self.cur_player() == self.player2() else self._cur_player = self.player2()

    def sort_players_cards(self):
        self.player1().deck().sort_deck()
        self.player2().deck().sort_deck()

    def prepare_game(self):
        self.choose_who_starts()
        self.deck().create_full_deck()
        self.deck().shuffle_deck()

        self.deck().give_cards(10, self.player1().deck())
        self.deck().give_cards(10, self.player2().deck())

        self.deck().give_cards(2, self.packet1())
        self.deck().give_cards(2, self.packet2())

        self.sort_players_cards()
