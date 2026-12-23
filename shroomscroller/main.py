from .opening import opening
from .gridmaker import gridmaker
from .boardprinter import boardprinter
from .gridprinter import gridprinter
from copy import deepcopy
from .status import (win, lose, quit, error, wait, restart)
from .gridterrain import gridterrain
from .validity import (input_validity)
from .gameplay import gameplay
from .leaderboard import leaderboard
import os
import subprocess

# storage bin for all important variables
def clear_screen():
    subprocess.run(["cmd", "/c", "cls"] if os.name == "nt" else ["clear"], check=False)

levels = ("level1.txt", "level2.txt", "level3.txt")
level_num = {
    1 : "Luigi",
    2 : "Jem",
    3 : "Mario"
    }
open = opening()
hint = ("Moving isn't always the best move. Sometimes, observing is.", "A man can't outrun a wild cat. Good thing he has the most powerful weapon there is, his mind.", "Every trial we face is a ghost from the past, returning in a different guise.")

# storage bin for all colors

green = "\033[32m"
yellow = "\033[33m"
reset = "\033[0m"

# === 1 === OPENING SPIEL

while True:
    command = input("Press ENTER to continue")
    try:
        print(next(open))
    except StopIteration:
        break
clear_screen()
if boardprinter() == None:
    pass
else:
    print(yellow+"Current leaderboard:"+reset)
    print(boardprinter())


# === 2 === GAME PROPER (PER LEVEL)
name = input(f"Enter your name: {yellow}")
theta = 0
x = 0

def main():
    y = theta
    for level in level_num:
        if theta>y:
            None
        else:
            # saves immovable terrain objects

            terrain = gridterrain(levels[level - 1])

            sub_main(levels[level - 1], level, level_num[level], terrain)
    if theta>y:
        return
    else:
        global name
        name = name.strip()
        if not name:
            name = "Anonymous" 
        leaderboard(name, x)
        print(yellow+"New leaderboard:"+reset)
        print(boardprinter())
def sub_main(game_file, level, enemy, terrain):

    status = "ongoing"
    orig = deepcopy(game_file)
    grid = gridmaker(orig)
    while status == "ongoing":  

        # === [ PLAYER'S VIEW ] ===
        clear_screen()
        print(green + "Level " + str(level) + " : " + enemy + reset)
        global x
        print(f"Player: {name}   Total moves: {x}")
        print(gridprinter(grid)) # prints grid
        
        move = input(green + "It's your turn! === " + reset)
       
        # === === === === === === ===

        input_val = input_validity(move)

        if input_val == "valid":
            status, grid, n = gameplay(grid, terrain, enemy[0], move)
            x = x+n
        elif input_val == "quit":
            global theta
            theta += 1
            return(quit())
        
        elif input_val == "hint":
            print(hint[level - 1])
            input("Press ENTER to continue")
            continue
        elif input_val == "wait":
            print(wait())
            x += 1
            input("Press ENTER to continue")
            status, grid,n = gameplay(grid, terrain, enemy[0])
        elif input_val == "restart":
            print(restart())
            input("Press ENTER to continue")
            x = 0
            return sub_main(orig, level, enemy, terrain)
        else:
            clear_screen()
            print(green + "Level " + str(level) + " : " + enemy + reset)
            print(f"Player: {name}   Total moves: {x}")
            print(gridprinter(grid)) # prints grid
            print(error(move))
            input("Press ENTER to continue")
            continue
    if status == "win":
        x +=1
        None
    elif status == "lose":
        print("\033[31mYOU LOSE!\033[0m")
        while True:
            sigma = input(f"Want to continue? Y/N: ")
            if sigma.upper() == "Y":
                input("Press ENTER to continue")
                return sub_main(orig, level, enemy, terrain)
            elif sigma.upper() == "N":
                theta += 1
                return(quit())
            else:
                print("Invalid input. Please answer by Y/N")
                continue
    else:
        while True:
            sigma = input(f"Want to continue? Y/N: ")
            if sigma.upper() == "Y":
                input("Press ENTER to continue")
                x = 0
                return sub_main(orig, level, enemy, terrain)
            elif sigma.upper() == "N":
                theta += 1
                return(quit())
            else:
                print("Invalid input. Please answer by Y/N")
                continue


# === 3 === EVERY SINGLE LEVEL...I PRAY THAT MY CODE IS WORKING RIGHT...
    

    # (str of file name to retrieve as game data, level no., enemy, terrain)


# ====== UI CLEANER
# Got it from the projectcore. Purpose is to clean the UI every recursion

