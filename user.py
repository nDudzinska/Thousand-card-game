from player import Player
from deck import Deck
from constants import TRUMP_POINTS


class User(Player):
    def __init__(self, name):
        super().__init__(name)

    def check_if_correct(self, points, min_points, did_pass):
        """
        checks if players input is correct if not informs player about mistake
        """
        addition = 0
        if not did_pass:
            addition = 10

        if points == 1:
            if min_points == 0:
                print("\033[31mYou can't pass since you are the first to bid\033[00m")
                return
            if did_pass:
                print("\033[31mYou can't pass when an enemy ended bidding\033[00m")
                return
            self._bid_points = points
            return
        else:
            if points:
                if points < 100:
                    print(f'\033[31mto low number, min: {100 + addition}\033[00m')
                    return
                elif points-addition < min_points:
                    print(f'\033[31mto low number, min:{min(min_points + addition, self.max_bid_points())}\033[00m')
                    return
                elif points > self.max_bid_points():
                    # zmienić na max_user_points tu i niżej
                    print(f'\033[31mtoo high number, max:{self.max_bid_points()}\033[00m')
                    return
                elif points % 10 != 0:
                    print('\033[31mnumber must be devidable by 10\033[00m')
                    return

        self._bid_points = points
        return

    def bidding(self, min_points, did_pass):
        """
        gets from player points that they want to bid
        checks if input is correct
        returns bidded points -> int
        """
        self._bid_points = None
        if min_points >= 100 and not did_pass:
            user_min_points = min_points + 10
        else:
            user_min_points = min_points

        while self.bid_points() is None:
            print(f"current minimum is \033[33m{max(100, user_min_points)}\033[00m points your top limit is \033[33m{self.max_bid_points()}\033[00m")
            points = input(f'Enter \033[36mpoints\033[00m that you want to bid \033[36m{"or 1 to pass" if not did_pass else ""}\033[00m:\n')
            if points.isnumeric():
            # points = int(input(f'Enter points that you want to bid {"or 1 to pass" if not did_pass else ""}:\n'))
                self.check_if_correct(int(points), min_points, did_pass)
            else:
                print("\033[31mValue must be number\033[00m")

        return self.bid_points()

    def choose_packet(self):
        """
        gets from player which packet they chooses
        returns packet number -> int
        """
        packet = 0
        while packet != '1' and packet != '2':
            packet = input(f"Choose \033[36mpacket\033[00m, write \033[36m1\033[00m or \033[36m2\033[00m:\n")
        return int(packet)

    def discard_card(self):
        """
        gets from player card that they want to discard
        returns card index -> int
        """
        amount = self.deck().deck_len()
        index = 0
        print(self.deck())
        while (index < 1 or index > amount):
            new_index = (input(f"Choose \033[36mcard\033[00m that you want to \033[36mdiscard\033[00m (write number from \033[36m1\033[00m to \033[36m{amount}\033[00m):\n"))
            if new_index.isnumeric():
                index = int(new_index)
            else:
                print("\033[31mValue must be number\033[00m")

        card_idx = index
        return card_idx - 1

    # play cards
    def get_first_card(self, trump, discard_pile: Deck):
        """
        gets from player card that they want to play with
        checks if correct
        checks if given card is a trump card
        returns card -> Card
                trump color -> string
        """
        # will move printing cards and deck somewhere else later
        print(self.deck())
        available_trumps = self.trumps()
        cards_amount = self.deck().deck_len()
        while True:
            card_index = input(f"Choose \033[36mcard\033[00m that you want to \033[36mplay\033[00m. (write \033[36m1\033[00m - \033[36m{cards_amount}\033[00m):\n")

            if not card_index.isnumeric():
                print("\033[31mValue must be number\033[00m")
                continue
            card_index = int(card_index)
            if card_index >= 1 and card_index <= cards_amount:
                break
            else:
                print("\033[31mWrite number in range!\033[00m")

        card = self.deck().deck()[card_index-1]
        self.deck().give_cards(1, discard_pile, card_index-1)

        if (card.color() in available_trumps) and (card.figure() == "Queen" or card.figure() == "King"):
            self._points += TRUMP_POINTS[card.color()]
            return card, card.color()
        else:
            return card, trump

    def get_second_card(self,
                        trump,
                        color,
                        figure,
                        discard_pile):
        """
        gets from player card that they want to play with
        checks if correct
        returns card -> Card
        """
        available_cards = self.deck().available_cards(color)

        if available_cards.deck_len() != 0:
            print(f"all cards:\n{self.deck()}")
            print(f"availible cards:\n{available_cards}")
            temp_deck = available_cards
        else:
            print(f"availible cards:\n{self.deck()}")
            temp_deck = self.deck()

        cards_amount = temp_deck.deck_len()

        while True:
            card_index = input(f"Choose \033[36mcard\033[00m that you want to \033[36mplay\033[00m. (write \033[36m1\033[00m - \033[36m{cards_amount}\033[00m):\n")

            if not card_index.isnumeric():
                print("\033[31mValue must be number\033[00m")
                continue
            card_index = int(card_index)
            if card_index >= 1 and card_index <= cards_amount:
                break
            else:
                print("\033[31mWrite number in range:\033[00m\n")

        card = temp_deck.deck()[card_index-1]
        card_index = self.deck().deck().index(card)
        self.deck().give_cards(1, discard_pile, card_index)
        return card

# move part of play 1 and 2 to other method
