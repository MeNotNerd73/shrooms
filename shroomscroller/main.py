from .opening import opening
from .gridmaker import gridmaker
from .boardprinter import boardprinter
from .gridprinter import gridprinter
from copy import deepcopy
from .status import (win, lose, quit, error, wait, restart)
from .gridterrain import (gridterrain, villain_who)
from .custom_gridterrain import custom_gridterrain
from .validity import (input_validity)
from .gameplay import gameplay
from .leaderboard import leaderboard
from pathlib import Path
import os
import subprocess
import argparse


parser = argparse.ArgumentParser()
parser.add_argument("-f", "--file")
parser.add_argument("-m", "--moves")
parser.add_argument("-o", "--output")
args = parser.parse_args()


# storage bin for all important variables
def clear_screen():
    subprocess.run(["cmd", "/c", "cls"] if os.name == "nt" else ["clear"], check=False)

name = ""
theta = 0
x = 0

def main():
    if args.file == None:
        levels = ("level1.txt", "level2.txt", "level3.txt")
        level_num = {
            1 : "Luigi",
            2 : "Jem",
            3 : "Mario"
            }
        is_open = opening()
        hint = ("Moving isn't always the best move. Sometimes, observing is.", "A man can't outrun a wild cat. Good thing he has the most powerful weapon there is, his mind.", "Every trial we face is a ghost from the past, returning in a different guise.")

        # storage bin for all colors


        # === 1 === OPENING SPIEL

        while True:
            command = input("Press ENTER to continue")
            try:
                print(next(is_open))
            except StopIteration:
                break
        clear_screen()
        if boardprinter() == None:
            pass
        else:
            print("\033[33m"+"Current leaderboard:"+"\033[0m")
            print(boardprinter())


        # === 2 === GAME PROPER (PER LEVEL)
        global name
        name = input(f"Enter your name: {"\033[33m"}")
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
            name = name.strip()
            if not name:
                name = "Anonymous" 
            leaderboard(name, x)
            clear_screen()
            print("\033[33m"+"New leaderboard:"+"\033[0m")
            print(boardprinter())
    else:
        if args.moves == None:
            is_open = opening()
            hint = ("Moving isn't always the best move. Sometimes, observing is.", "A man can't outrun a wild cat. Good thing he has the most powerful weapon there is, his mind.", "Every trial we face is a ghost from the past, returning in a different guise.")

            # storage bin for all colors


            # === 1 === OPENING SPIEL

            while True:
                command = input("Press ENTER to continue")
                try:
                    print(next(is_open))
                except StopIteration:
                    break

            # === 2 === GAME PROPER (PER LEVEL)
            y = theta
    
            terrain = gridterrain(args.file)

            villain = villain_who(args.file)
            if villain == "None":
                print("There is no villain in this map")
                return RaiseError
            custom_sub_main(args.file, "custom", villain, terrain)
        else:
            grid = gridmaker(args.file)
            terrain = gridterrain(args.file)
            enemy = villain_who(args.file)
            status, grid, n = gameplay(grid, terrain, enemy, args.moves)
            if status == "win":
                data4 = "\n".join(" ".join(row) for row in grid)
                args.output = Path("levels") / args.output
                with open(args.output, "w") as output:
                    output.write("CLEAR\n"+data4)

            else:
                data4 = "\n".join(" ".join(row) for row in grid)
                args.output = Path("levels") / args.output
                with open(args.output, "w") as output:
                    output.write("NO CLEAR\n"+data4)


def sub_main(game_file, level, enemy, terrain):

    status = "ongoing"
    orig = deepcopy(game_file)
    grid = gridmaker(orig)
    while status == "ongoing":  

        # === [ PLAYER'S VIEW ] ===
        clear_screen()
        print("\033[32m" + "Level " + str(level) + " : " + enemy + "\033[0m")
        global x
        print(f"Player: {name}   Total moves: {x}")
        print(gridprinter(grid)) # prints grid
        
        move = input("\033[32m" + "It's your turn! === " + "\033[0m")
       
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
            print("\033[32m" + "Level " + str(level) + " : " + enemy + "\033[0m")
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

def custom_sub_main(game_file, level, enemy, terrain):

    status = "ongoing"
    orig = deepcopy(game_file)
    grid = gridmaker(orig)
    while status == "ongoing":  

        # === [ PLAYER'S VIEW ] ===
        clear_screen()
        print("\033[32m" + "Custom map " + " : " + enemy + "\033[0m")
        print(gridprinter(grid)) # prints grid
        
        move = input("\033[32m" + "It's your turn! === " + "\033[0m")
       
        # === === === === === === ===

        input_val = input_validity(move)

        if input_val == "valid":
            status, grid, n = gameplay(grid, terrain, enemy[0], move)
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
            input("Press ENTER to continue")
            status, grid,n = gameplay(grid, terrain, enemy[0])
        elif input_val == "restart":
            print(restart())
            input("Press ENTER to continue")
            return sub_main(orig, level, enemy, terrain)
        else:
            clear_screen()
            print("\033[32m" + "Level " + str(level) + " : " + enemy + "\033[0m")
            print(gridprinter(grid)) # prints grid
            print(error(move))
            input("Press ENTER to continue")
            continue
    if status == "win":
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

