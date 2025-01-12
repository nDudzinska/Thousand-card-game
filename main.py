from user import User
from game import Game
from bot import Bot
import constants
import os
import time

from card import Card
from deck import Deck

def main(player1, player2):
    os.system('clear')
    game = Game(player1, player2)
    game.prepare_game()
    game.sort_players_cards()
    print("\033[33m-------------\n1000 GAME\n-------------\033[00m\n")
    print("YOUR HAND:")
    print(game.player1().deck())
    print("\033[35m-------------\nBIDDING\n-------------\033[00m")
    game.bidding()

    time.sleep(1)
    os.system("clear")

    print("\033[35m-------------\nWINNING PLAYER CHOOSES PACKET\n-------------\033[00m")
    game.get_packet()
    game.sort_players_cards()
    game.discard_cards()

    time.sleep(1)
    os.system("clear")

    for i in range(10):
        print(f"\033[36m-------------\nROUND {i+1}\n-------------\033[00m")

        time.sleep(1)

        print(f"\n\033[35m{game.current_player()}\033[00m's turn")
        print(f"\033[36mcurrent trump:\033[00m {game.trump()} {constants.SYMBOL[game.trump()]}")
        game.play_first_card()
        print(f"\033[33m-------------\n\n    TABLE\033[00m")
        print(game.played_card1())
        print(f"\033[33m-------------\033[00m\n")
        print(f"\033[35m{game.current_player()}\033[00m's turn")

        time.sleep(1)

        game.play_second_card()
        print(f"\033[33m-------------\n\n    TABLE\033[00m")
        print(Deck([game.played_card1(), game.played_card2()]))
        print(f"\033[33m-------------\033[00m\n")

        # time.sleep(1)
        # os.system('clear')
        time.sleep(1)

        print(f"won player: \033[35m{game.points()}\033[00m")
        print(f"points of: \033[35m{game.player1()}\033[00m")
        print(f"\033[33m{game.player1().points()}\033[00m")
        print(f"points of: \033[35m{game.player2()}\033[00m")
        print(f"\033[33m{game.player2().points()}\033[00m")
        # time.sleep(2)
        # os.system('clear')
    print(f"won game: {game.end_of_game_points()}")
    print(f"points of: {game.player1()}")
    print(game.player1().points())
    print(f"points of: {game.player2()}")
    print(game.player2().points())

    return

if __name__ == "__main__":
    # add while loop
    player1 = User("1")
    # player2 = User("2")
    player2 = Bot()
    # player1 = Bot('Bocik')

    main(player1, player2)
