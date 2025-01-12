from deck import Deck
from player import Player
from random import choice
import time

from constants import FIGURES


class Game:
    def __init__(self, player1: Player, player2: Player):
        self._player1 = player1
        self._player2 = player2

        self._deck = Deck()

        self._packet1 = Deck()
        self._packet2 = Deck()

        self._discard_pile = Deck()

        self._current_player = None
        self._won_bidding = None

        self._played_card1 = None
        self._played_card2 = None

        # flags
        self._color = None
        self._figure = None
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

    def current_player(self)-> Player:
        return self._current_player

    def won_bidding(self):
        return self._won_bidding

    def played_card1(self):
        return self._played_card1

    def played_card2(self):
        return self._played_card2

    def color(self):
        return self._color

    def figure(self):
        return self._figure

    def trump(self):
        return self._trump

    def won(self):
        return self._won

    def did_pass(self):
        return self._pass

    # game metods
    def choose_who_starts(self):
        """
        chooses randomly which player starts
        """
        self._current_player = choice([self.player1(), self.player2()])

    def change_current_player(self):
        """
        changes current player
        """
        self._current_player = self.player1() if self.current_player() == self.player2() else self.player2()

    def sort_players_cards(self):
        """
        sorts players cards by color and values
        """
        self.player1().deck().sort_deck()
        self.player2().deck().sort_deck()

    def prepare_game(self):
        """
        sets up game
        1. chooses who starts
        2. creates and shuffles deck
        3. gives cards to players and to packets
        4. sorts cards
        """
        self.choose_who_starts()
        self.deck().create_full_deck()
        self.deck().shuffle_deck()

        self.deck().give_cards(10, self.player1().deck())
        self.deck().give_cards(10, self.player2().deck())

        self.deck().give_cards(2, self.packet1())
        self.deck().give_cards(2, self.packet2())

        self.sort_players_cards()

    # will change this later to maybe json file or something
    def bidding_txt(self, code):
        """
        prompts for bigging
        """
        player = self.current_player()
        players_points = self.current_player().bid_points()
        if code == 0:
            print(f'\n\033[35m{player}\033[00m has bidded \033[35m{players_points}\033[00m points')
        elif code == 1:
            print(f'\n\033[35m{player} passed\033[00m')
        elif code == 2:
            print(f'\n\033[35m{player}\033[00m won bidding\n')

    # task: implement bidding in players classes
    def bidding(self):
        """
        get points from players until one of them passes
        sets won_bidding flag to player who won
        """
        current_points = 0
        while True:
            # did_pass flag informs if next player can pass or has to bid
            self.current_player().bidding(current_points, self.did_pass())
            if self.current_player().bid_points() == 1:
                self._pass = 1
                break
            else:
                current_points = self.current_player().bid_points()
                self.bidding_txt(0)
            self.change_current_player()

        self.bidding_txt(1)

        self.change_current_player()
        # last bidding from player who won
        self.current_player().bidding(current_points, self.did_pass())
        self._won_bidding = self.current_player()

        self.bidding_txt(0)
        self.bidding_txt(2)

    def get_packet(self):
        """
        get packet number from player who won bidding
        adds cards from packet to player's deck
        adds dissmissed cards to discard_pile
        """
        packet = self.current_player().choose_packet()
        chosen_packet = self.packet1() if packet == 1 else self.packet2()
        dismissed_packet = self.packet2() if packet == 1 else self.packet1()

        chosen_packet.give_cards(2, self.current_player().deck())
        dismissed_packet.give_cards(2, self.discard_pile())

    def discard_cards(self):
        """
        get's indexes of cards to discard
        adds them to discard_pile
        pops them from players deck
        """
        for _ in range(2):
            card_idx = self.current_player().discard_card()
            self.current_player().deck().give_cards(1, self.discard_pile(), card_idx)

    def play_first_card(self):
        """
        gets first card and set's up flags
        changes current player
        """
        self._played_card1 = None
        self._played_card2 = None

        self._played_card1, self._trump = self.current_player().get_first_card(self.trump(),
                                                                               self.discard_pile())

        self._color = self.played_card1().color()
        self._figure = self.played_card1().figure()

        self.change_current_player()

    def play_second_card(self):
        """
        gets second card
        """
        self._played_card2 = self.current_player().get_second_card(self.trump(),
                                                                   self.color(),
                                                                   self.figure(),
                                                                   self.discard_pile())



    def trump_points_1(self):
        """
        counts points for each player
        when there is one trump card in played cards
        """
        points1 = self.played_card1().value()
        points2 = self.played_card2().value()

        if self.trump() == self.played_card2().color():
            self.current_player()._points += points1 + points2
        else:
            self.change_current_player()
            self.current_player()._points += points1 + points2
        self._won = self.current_player()
        return self.won()


    def color_points_1(self):
        """
        counts points for each player
        when theres only one card of given color in played cards
        """
        points1 = self.played_card1().value()
        points2 = self.played_card2().value()

        if self.color() in self.played_card2().card():
            self.current_player()._points += points1 + points2
        else:
            self.change_current_player()
            self.current_player()._points += points1 + points2
        self._won = self.current_player()
        return self.won()

    def color_points_2(self):
        """
        counts points for each player
        when there are two cards of the same color in played cards
        """
        points1 = self.played_card1().value()
        points2 = self.played_card2().value()

        if points2 > points1:
            self.current_player()._points += points1 + points2
        else:
            self.change_current_player()
            self.current_player()._points += points1 + points2
        self._won = self.current_player()
        return self.won()

    def points(self):
        """
        counts points for each player based on cards they played
        returns player who won
        """
        cards = (self.played_card1(), self.played_card2())
        trump_amount = 0
        color_amount = 0

        for card in cards:
            if self.color() == card.color():
                color_amount += 1
            if self.trump() == card.color():
                trump_amount += 1

        if color_amount == 2:
            self.color_points_2()
            return self.won()
        else:
            if trump_amount >= 0:
                self.trump_points_1()
                return self.won()

            self.color_points_1()
            return self.won()

    def end_of_game_points(self):
        won_bidding = self.won_bidding()

        if won_bidding.bid_points() <= won_bidding.points():
            won_bidding._points = won_bidding.bid_points()
        else:
            won_bidding._points = 0

        if self.player1().points() >= self.player2().points():
            won_game = self.player1()
        else:
            won_game = self.player2()

        return won_game