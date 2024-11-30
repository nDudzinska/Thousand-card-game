from player import Player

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
