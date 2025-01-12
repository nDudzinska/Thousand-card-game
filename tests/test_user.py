from user import User
from card import Card
from deck import Deck
from io import StringIO
from pytest import MonkeyPatch

def test_bidding_first(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player_input = StringIO('100')
    monkeypatch.setattr('sys.stdin', player_input)
    player1.bidding(0, 0)
    assert player1.bid_points() == 100

def test_bidding_second(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player_input = StringIO('110')
    monkeypatch.setattr('sys.stdin', player_input)
    player1.bidding(100, 0)
    assert player1.bid_points() == 110

def test_bidding_after_pass(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player_input = StringIO('100')
    monkeypatch.setattr('sys.stdin', player_input)
    player1.bidding(100, 1)
    assert player1.bid_points() == 100

def test_bidding_pass(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player_input = StringIO('1')
    monkeypatch.setattr('sys.stdin', player_input)
    player1.bidding(100, 0)
    assert player1.bid_points() == 1

def test_choose_packet_1(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player_input = StringIO('1')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.choose_packet() == 1

def test_choose_packet_2(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player_input = StringIO('2')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.choose_packet() == 2


def test_choose_packet_first_wrong_1(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player_input = StringIO('10\n1')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.choose_packet() == 1


def test_discard_card(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player1.deck().create_full_deck()
    player_input = StringIO('1')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.discard_card() == 0

def test_discard_card_negative_value_first(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player1.deck().create_full_deck()
    player_input = StringIO('-2\n1')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.discard_card() == 0

def test_discard_card_out_of_range_value_first(monkeypatch: MonkeyPatch):
    player1 = User('1')
    player1.deck().create_full_deck()
    player_input = StringIO('25\n5')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.discard_card() == 4

def test_get_first_card(monkeypatch: MonkeyPatch):
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Ace")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    player1 = User('1')
    player1.deck().take_cards(cards)
    player_input = StringIO('5')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.get_first_card(None, discard_pile) == (card5, None)

def test_get_first_card_with_trump_card(monkeypatch: MonkeyPatch):
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Ace")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    player1 = User('1')
    player1.deck().take_cards(cards)
    player_input = StringIO('1')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.get_first_card(None, discard_pile) == (card1, 'Clubs')

def test_get_first_card_with_trump_card_and_given_trump(monkeypatch: MonkeyPatch):
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Ace")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    player1 = User('1')
    player1.deck().take_cards(cards)
    player_input = StringIO('1')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.get_first_card('Hearths', discard_pile) == (card1, 'Clubs')

def test_get_first_card_with_no_trump_card(monkeypatch: MonkeyPatch):
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Ace")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    player1 = User('1')
    player1.deck().take_cards(cards)
    player_input = StringIO('4')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.get_first_card('Hearths', discard_pile) == (card4, 'Hearths')


def test_get_second(monkeypatch: MonkeyPatch):
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Ace")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    player1 = User('1')
    player1.deck().take_cards(cards)
    player_input = StringIO('3')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.get_second_card(None, "Diamonds", "Ace", discard_pile) == card5


def test_get_second_no_color(monkeypatch: MonkeyPatch):
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Ace")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    player1 = User('1')
    player1.deck().take_cards(cards)
    player_input = StringIO('3')
    monkeypatch.setattr('sys.stdin', player_input)
    assert player1.get_second_card(None, "Hearths", "Ace", discard_pile) == card3
