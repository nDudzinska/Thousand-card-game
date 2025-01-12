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
    game._color = "Diamonds"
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
    game._color = "Diamonds"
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
    game._color = "Diamonds"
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
    game._color = "Diamonds"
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
    game._color = "Diamonds"
    game._trump = "Diamonds"
    assert game.color_points_2() == player1


def test_points_trump_1_first():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Nines")
    game._played_card2 = Card("Hearths", "Ace")
    game._color = "Diamonds"
    game._trump = "Diamonds"
    assert game.points() == player2


def test_points_trump_1_second():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Nines")
    game._played_card2 = Card("Hearths", "Ace")
    game._color = "Diamonds"
    game._trump = "Hearths"
    assert game.points() == player1


def test_points_color_1():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Nines")
    game._played_card2 = Card("Hearth", "Ace")
    game._color = "Diamonds"
    assert game.points() == player2


def test_points_trump_2_first_greater():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Ace")
    game._played_card2 = Card("Diamonds", "Tens")
    game._color = "Diamonds"
    assert game.points() == player2


def test_points_trump_2_second_greater():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._current_player = player1
    # player 1 played card2
    game._played_card1 = Card("Diamonds", "Nines")
    game._played_card2 = Card("Diamonds", "Tens")
    game._color = "Diamonds"
    game._trump = "Diamonds"
    assert game.points() == player1

def test_end_of_game_points_first_more_and_more_than_bidding():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._won_bidding = player1
    player1._points = 130
    player1._bid_points = 120
    player2._points = 30
    assert game.end_of_game_points() == player1
    assert player1.points() == 120

def test_end_of_game_points_first_less_and_more_than_bidding():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._won_bidding = player1
    player1._points = 130
    player1._bid_points = 120
    player2._points = 140
    assert game.end_of_game_points() == player2
    assert player2.points() == 140
    assert player1.points() == 120

def test_end_of_game_points_first_more_and_more_than_bidding_second_more_than_bidding():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._won_bidding = player1
    player1._points = 150
    player1._bid_points = 120
    player2._points = 140
    assert game.end_of_game_points() == player2
    assert player2.points() == 140
    assert player1.points() == 120

def test_end_of_game_points_first_more_and_less_than_bidding():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._won_bidding = player1
    player1._points = 100
    player1._bid_points = 140
    player2._points = 70
    assert game.end_of_game_points() == player2
    assert player2.points() == 70
    assert player1.points() == 0

def test_end_of_game_points_first_less_and_less_than_bidding():
    player1 = Player("1")
    player2 = Player("2")
    game = Game(player1, player2)
    game._won_bidding = player1
    player1._points = 100
    player1._bid_points = 110
    player2._points = 140
    assert game.end_of_game_points() == player2
    assert player2.points() == 140
    assert player1.points() == 0
