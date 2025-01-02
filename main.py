from user import User
from game import Game
from bot import Bot
import constants

def main(player1, player2):
    game = Game(player1, player2)
    game.prepare_game()
    game.sort_players_cards()
    print("-------------\n1000 GAME\n-------------")
    print("YOUR HAND:")
    print(game.current_player().deck())
    game.bidding()
    game.get_packet()
    # print(game.current_player().deck())
    game.discard_cards()
    # print(game.current_player().deck())
    for i in range(10):
        print(f"-------------\nROUND {i+1}\n-------------")
        print(f"\n{game.current_player()}'s turn")
        print(f"current trump: {game.trump()} {constants.SYMBOL[game.trump()]}")
        game.play_cards()
        print(f"won player: {game.points()}")

        print(f"points of: {game.player1()}")
        print(game.player1().points())
        print(f"points of: {game.player2()}")
        print(game.player2().points())

    return


if __name__ == "__main__":
    player1 = User("1")
    # player2 = User("2")
    player2 = Bot()

    main(player1, player2)
