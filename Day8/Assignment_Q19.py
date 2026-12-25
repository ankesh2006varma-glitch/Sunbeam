# Create a class Player with name. Create a class Team that contains multiple players. Add a method to display team members.

class Player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def display_players(self):
        print("\n----- Team Members -----\n")

        for n in self.players:
            print(f"Name : {n.name}")

p1 = Player("Akhilesh")
p2 = Player("Rehan")
p3 = Player("Ankesh")

t = Team()

t.add_player(p1)
t.add_player(p2)
t.add_player(p3)

t.display_players()