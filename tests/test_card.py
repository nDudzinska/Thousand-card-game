from card import Card


def test_value():
    card = Card("Diamonds", "King")
    assert card.value() == 4


def test_trump_value():
    card = Card("Diamonds", "King")
    assert card.trump_value() == 40


def test_non_existing_card_value():
    card = Card("Circle", "A")
    assert card.value() == 0


def test_non_existing_card_trump_value():
    card = Card("Circle", "A")
    assert card.trump_value() == 0
