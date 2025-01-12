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
    print("\033[33m-------------\n1000 GAME\n-------------\033[00m")
    print("YOUR HAND:")
    # print(game.current_player().deck())
    print(game.player1().deck())
    game.bidding()
    game.get_packet()
    game.sort_players_cards()
    # print(game.current_player().deck())
    game.discard_cards()
    # print(game.current_player().deck())
    for i in range(10):
        print(f"\033[36m-------------\nROUND {i+1}\n-------------\033[00m")
        print(f"\n\033[35m{game.current_player()}\033[00m's turn")
        print(f"current trump: {game.trump()} {constants.SYMBOL[game.trump()]}")
        # game.play_cards()
        game.play_first_card()
        print("Table:")
        print(game.played_card1())
        print(f"{game.current_player()}'s turn")
        game.play_second_card()
        print("Table:")
        print(Deck([game.played_card1(), game.played_card2()]))
        # time.sleep(1)
        # os.system('clear')
        print(f"won player: {game.points()}")
        print(f"points of: {game.player1()}")
        print(game.player1().points())
        print(f"points of: {game.player2()}")
        print(game.player2().points())
        # time.sleep(2)
        # os.system('clear')
    print(f"won game: {game.end_of_game_points()}")
    print(f"points of: {game.player1()}")
    print(game.player1().points())
    print(f"points of: {game.player2()}")
    print(game.player2().points())

    return


if __name__ == "__main__":
    player1 = User("1")
    # player2 = User("2")
    player2 = Bot()
    player1 = Bot('Bocik')

    main(player1, player2)

    # game = Game(player1, player2)
    # game.prepare_game()
    # game.sort_players_cards()
    # print(game.current_player())
    # print(game.current_player().deck())
    # game.change_current_player()
    # print(game.current_player())
    # print(game.current_player().deck())
    # card, i = game.help(color='Diamonds')
    # print(card)
    # print(i)
