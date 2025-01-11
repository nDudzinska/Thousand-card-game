from deck import Deck
from card import Card
import pytest


def test_create_full_deck():
    deck = Deck()
    assert deck.deck() == []
    deck.create_full_deck()
    assert deck.deck() != []


def test_deck_clear():
    deck = Deck()
    assert deck.deck() == []
    deck.create_full_deck()
    assert deck.deck() != []
    deck.deck_clear()
    assert deck.deck() == []


def test_len_deck():
    deck = Deck()
    assert deck.deck_len() == 0
    deck.create_full_deck()
    assert deck.deck_len() == 24
    deck.deck().pop()
    assert deck.deck_len() == 23
    deck.deck_clear()
    assert deck.deck_len() == 0

def test_sort_deck():
    sorted_deck = Deck()
    sorted_deck.create_full_deck()
    deck = Deck()
    deck.create_full_deck()
    assert deck.deck() == sorted_deck.deck()
    deck.shuffle_deck()
    assert deck.deck() != sorted_deck.deck()
    deck.sort_deck()
    assert deck.deck() == sorted_deck.deck()


def test_take_cards():
    deck = Deck()
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    cards = [card1, card2, card3]
    assert deck.deck() == []
    deck.take_cards(cards)
    deck.deck() == cards
    card4 = Card("A", "B")
    deck.take_cards([card4])
    assert deck.deck() == [card1, card2, card3, card4]


def test_give_one_cardd():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    assert deck.deck() == [card1, card2, card3, card4]
    new_deck = Deck()
    assert new_deck.deck() == []
    deck.give_cards(1, new_deck, 1)
    assert deck.deck() == [card1, card3, card4]
    assert new_deck.deck() == [card2]


def test_give_one_card():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    assert deck.deck() == [card1, card2, card3, card4]
    new_deck = Deck()
    assert new_deck.deck() == []
    deck.give_cards(1, new_deck, 1)
    assert deck.deck() == [card1, card3, card4]
    assert new_deck.deck() == [card2]


def test_give_one_card():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    assert deck.deck() == [card1, card2, card3, card4]
    new_deck = Deck()
    assert new_deck.deck() == []
    deck.give_cards(1, new_deck, 1)
    assert deck.deck() == [card1, card3, card4]
    assert new_deck.deck() == [card2]

def test_give_all_cards():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    assert deck.deck() == [card1, card2, card3, card4]
    new_deck = Deck()
    assert new_deck.deck() == []
    deck.give_cards(4, new_deck)
    assert deck.deck() == []
    assert new_deck.deck() == [card1, card2, card3, card4]

def test_give_cards_amount_out_of_range():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    assert deck.deck() == [card1, card2, card3, card4]
    new_deck = Deck()
    assert new_deck.deck() == []
    with pytest.raises(ValueError):
        deck.give_cards(5, new_deck)

def test_give_zero_cards():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    assert deck.deck() == [card1, card2, card3, card4]
    new_deck = Deck()
    assert new_deck.deck() == []
    deck.give_cards(0, new_deck)
    assert deck.deck() == [card1, card2, card3, card4]
    assert new_deck.deck() == []

def test_give_cards_amount_less_than_zero():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    assert deck.deck() == [card1, card2, card3, card4]
    new_deck = Deck()
    assert new_deck.deck() == []
    with pytest.raises(ValueError):
        deck.give_cards(-5, new_deck)


def test_available_cards():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    available_cards = deck.available_cards('Diamonds')
    assert available_cards.deck() == [card1, card3]

def test_no_available_cards():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    available_cards = deck.available_cards('Hearths')
    assert available_cards.deck() == []


def test_available_figures():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    available_cards = deck.available_figures('Ace')
    assert available_cards.deck() == [card3, card4]


def test_no_available_figures():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    available_cards = deck.available_figures('Tens')
    assert available_cards.deck() == []


def test_get_highest_value():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Clubs", "Ace")
    deck = Deck([card1, card2, card3, card4])
    card = deck.get_highest_value()
    assert card.figure() == 'Ace'

def test_get_highest_value_no_Ace():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Queen")
    card4 = Card("Clubs", "Tens")
    deck = Deck([card1, card2, card3, card4])
    card = deck.get_highest_value()
    assert card.figure() == 'Tens'

def test_get_lowest_value():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Queen")
    card4 = Card("Clubs", "Tens")
    deck = Deck([card1, card2, card3, card4])
    card = deck.get_lowest_value()
    assert card.figure() == 'Queen'
