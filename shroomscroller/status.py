from enum import Enum, auto
"""These are the statuses that will appear in the terminal during the game."""

class Status(Enum):
    ONGOING = auto()
    WIN = auto()
    LOSE = auto()
    RESTART = auto()
    QUIT = auto()
    

def win():
    return "Nicely done!"

def lose():
    return (
        "YOU LOSE! \n"
        "Oh? Wrong move. You have died. You should have "
        "been more careful with your surroundings. \n"
        "Restarting the current level."
        )

def restart():
    return "Are you sure you wanna restart? All your progress will be lost."

def quit():
    return "Are you sure you wanna quit?"

def wait():
    return "The enemy keeps on moving. What's next?"

def error(move):
    return "You typed in an invalid character " + str(move) + "." + "\nPlease retype again!"