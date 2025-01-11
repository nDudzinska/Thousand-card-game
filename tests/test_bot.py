from bot import Bot
from deck import Deck
from card import Card


def test_count_color_in_deck():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Diamonds", "Queen")
    card5 = Card("Clubs", "Ace")
    bot = Bot()
    cards = [card1, card2, card3, card4, card5]
    bot.deck().take_cards(cards)
    assert bot.count_color_in_deck("Diamonds") == 3
    assert bot.count_color_in_deck("Clubs") == 2


def test_count_color_in_deck_no_color_in_deck():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Diamonds", "Queen")
    card5 = Card("Clubs", "Ace")
    bot = Bot()
    cards = [card1, card2, card3, card4, card5]
    bot.deck().take_cards(cards)
    assert bot.count_color_in_deck("Hearths") == 0


def test_trump_points_no_trumps():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Diamonds", "Tens")
    card5 = Card("Clubs", "Ace")
    bot = Bot()
    cards = [card1, card2, card3, card4, card5]
    bot.deck().take_cards(cards)
    assert bot.trump_points() == 0


def test_trump_points_clubs_trump():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Diamonds", "Queen")
    card5 = Card("Clubs", "Ace")
    bot = Bot()
    cards = [card1, card2, card3, card4, card5]
    bot.deck().take_cards(cards)
    assert bot.trump_points() == 40


def test_possible_points():
    card1 = Card("Diamonds", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Ace")
    card4 = Card("Diamonds", "Tens")
    card5 = Card("Diamonds", "Queen")
    card6 = Card("Clubs", "Ace")
    bot = Bot()
    cards = [card1, card2, card3, card4, card5, card6]
    bot.deck().take_cards(cards)
    assert bot.possible_points() == 30


def test_bidding_first():
    bot = Bot()
    assert bot.bidding(0, 0) == 100


def test_bidding_second_with_lower_cards_values():
    bot = Bot()
    assert bot.bidding(200, 0) == 1


def test_bidding_second_with_high_cards_values():
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Queen")
    cards = [card1, card2, card3, card4]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.bidding(100, 0) == 140


def test_bidding_after_player_passed_min_eq_bidded():
    bot = Bot()
    bot._bid_points = 100
    assert bot.bidding(100, 1) == 100


def test_bidding_after_player_passed_min_less_than_bidded():
    bot = Bot()
    bot._bid_points = 120
    assert bot.bidding(100, 1) == 100


def test_discard_card():
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Queen")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.discard_card() == 4

def test_get_first_card():
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "King")
    card4 = Card("Diamonds", "Ace")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.get_first_card(None, discard_pile) == (card4, None)


def test_get_first_card_with_trump_card():
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Queen")
    card4 = Card("Diamonds", "Jack")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.get_first_card(None, discard_pile) == (card1, "Clubs")

def test_get_first_card_with_trump_card_and_given_trump():
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Queen")
    card4 = Card("Diamonds", "Jack")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.get_first_card("Hearths", discard_pile) == (card1, "Clubs")

def test_get_second_card_higher_value_with_color():
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Queen")
    card4 = Card("Diamonds", "Jack")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.get_second_card(None, "Clubs", "Nines", discard_pile) == card1


def test_get_second_card_lower_value_with_color():
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Queen")
    card4 = Card("Diamonds", "Jack")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.get_second_card(None, "Diamonds", "Ace", discard_pile) == card5



def test_get_second_card_no_color():
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Queen")
    card4 = Card("Diamonds", "Jack")
    card5 = Card("Diamonds", "Nines")
    cards = [card1, card2, card3, card4, card5]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.get_second_card(None, "Hearths", "Nines", discard_pile) == card5



def test_get_second_card_no_color_and_trump():
    discard_pile = Deck()
    card1 = Card("Clubs", "King")
    card2 = Card("Clubs", "Queen")
    card3 = Card("Diamonds", "Queen")
    card4 = Card("Diamonds", "Jack")
    card5 = Card("Spades", "Ace")
    cards = [card1, card2, card3, card4, card5]
    bot = Bot()
    bot.deck().take_cards(cards)
    assert bot.get_second_card("Diamonds", "Hearths", "Nines", discard_pile) == card4
