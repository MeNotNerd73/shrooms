# from leaderboard import board

class NoValidMove(Exception):
    "No valid moves in enemy move search."
    pass

class Player:
    def __init__(self, name, turns):
        self.name = name
        self.turns = turns

#def name_check(self, name):
#        if name in board:
#            print("Name is already taken. Pick another name.")