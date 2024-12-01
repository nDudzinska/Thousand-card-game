from user import User
from game import Game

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
        print(game.current_player())
        game.play_cards()
        game.points()
        print(game.player1())

        print(game.player1().points())
        print(game.player2())
        print(game.player2().points())

    return


if __name__ == "__main__":
    player1 = User("1")
    player2 = User("2")

    main(player1, player2)
