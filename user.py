from player import Player
from deck import Deck

class User(Player):
    def __init__(self, name):
        super().__init__(name)

    def check_if_correct(self, points, min_points, did_pass):
        addicion = 0
        if not did_pass:
            addicion = 10

        if points == 1:
            if min_points == 0:
                print("You can't pass since you are the first to bid")
                return
            if did_pass:
                print("You can't pass when an enemy ended bidding")
                return
            self._bid_points = points
            return
        else:
            if points:
                if points < 100:
                    print(f'to low number, min: {100 + addicion}')
                    return
                elif points-addicion < min_points:
                    print(f'to low number, min:{min(min_points + addicion, self.max_bid_points())}')
                    return
                elif points > self.max_bid_points():
                    # zmienić na max_user_points tu i niżej
                    print(f'too high number, max:{self.max_bid_points()}')
                    return
                elif points % 10 != 0:
                    print('number must be devidable by 10')
                    return

        self._bid_points = points
        return

    def bidding(self, min_points, did_pass):
        # idk why for now
        self._bid_points = None

        while self.bid_points() is None:
            print(f"current minimum is {max(100, min_points)} points your top limit is {self.max_bid_points()}")
            points = int(input(f'Enter points that you want to bid or 1 to pass:\n'))
            self.check_if_correct(points, min_points, did_pass)

        return self.bid_points()

    def choose_packet(self):
        packet = 0
        while packet != '1' and packet != '2':
            packet = input(f"Choose musik, write 1 or 2:\n")
        return int(packet)

    def discard_card(self):
        amount = self.deck().deck_len()
        index = 0
        print(self.deck())
        while index < 1 or index > amount:
            index = int(input(f"Choose card that you want to discard (write number from 1 to {amount}):\n"))

        card_idx = index
        return card_idx - 1

    # play cards
    def get_first_card(self, trump, discard_pile: Deck):
        # will move printing cards and deck somewhere else later
        print(self.deck())
        availible_trumps = self.trumps()
        cards_amount = self.deck().deck_len()
        while True:
            # maybe ill add ascii check to not trow player out of the game with exception
            card_index = int(input(f"Choose card that you want to play. (write 1 - {cards_amount}):\n"))
            if card_index > 1 or card_index <= cards_amount:
                break
            else:
                print("Write number in range:\n")

        card = self.deck().deck()[card_index-1]
        self.deck().give_cards(1, discard_pile, card_index-1)

        if (card.color() in availible_trumps) and (card.figure() == "Queen" or card.figure() == "King"):
            print(card)
            return card, card.color()
        else:
            print(card)
            return card, None

    def get_second_card(self,
                        color,
                        discard_pile):
        # dodać upewnienie się ze jest w kolorze w drugim sprawdzeniu
        print(self.deck())
        cards_amount = self.deck().deck_len()
        availible_cards = Deck()
        for card in self.deck().deck():
            if card.color() == color:
                availible_cards.take_cards([card])

        if availible_cards.deck_len() != 0:
            print(f"availible cards:\n{availible_cards}")
            temp_deck = availible_cards
        else:
            print(f"availible cards:\n{self.deck()}")
            temp_deck = self.deck()


        cards_amount = temp_deck.deck_len()

        while True:
            card_index = int(input(f"Choose card that you want to play. (write 1 - {cards_amount}):\n"))
            if card_index > 1 or card_index <= cards_amount:
                break
            else:
                print("Write number in range:\n")

        card = temp_deck.deck()[card_index-1]
        card_index = self.deck().deck().index(card)
        self.deck().give_cards(1, discard_pile, card_index)


        # for card_in_deck in self.deck().deck():
        #     # dać enuma na kolor i będzie mozna __eq__ zrobic lepsze
        #     if card_in_deck.color() == color:
        #         is_color = 1
        # if is_color == 1:
        #     if card.color() != color:
        #         while True:
        #             card_index = int(input(f"Choose card that you want to play. (write 1 - {cards_amount}):\n"))
        #             if card_index > 1 or card_index <= cards_amount:
        #                 break
        #             else:
        #                 print("Write number in range:\n")
        #         card = self.deck().deck()[card_index-1]
        # self.deck().give_cards(1, discard_pile, card_index-1)

        return card
