from game import Game
from player import Player
from card import Card


def test_change_current_player():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    assert game.current_player() == player1
    game.change_current_player()
    assert game.current_player() == player2


def test_trump_points_1_first():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Nines")
    game._played_card2 = Card("Hearths", "Ace")
    game._trump = "Diamonds"
    assert game.trump_points_1() == player2


def test_trump_points_1_second():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Nines")
    game._played_card2 = Card("Hearths", "Ace")
    game._trump = "Hearths"
    assert game.trump_points_1() == player1


def test_color_points_1():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Nines")
    game._played_card2 = Card("Hearth", "Ace")
    game._trump = "Diamonds"
    assert game.color_points_1() == player2


def test_trump_points_2_first_greater():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Ace")
    game._played_card2 = Card("Diamonds", "Tens")
    game._trump = "Diamonds"
    assert game.color_points_2() == player2


def test_trump_points_2_second_greater():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Nines")
    game._played_card2 = Card("Diamonds", "Tens")
    game._trump = "Diamonds"
    assert game.color_points_2() == player1

