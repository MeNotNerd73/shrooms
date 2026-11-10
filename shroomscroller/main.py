"""Replace this stub with the required game."""
from .gridmaker_1 import gridmaker
from .movement_1 import game
from .loc_finder import loc_finder_g, loc_finder_v, loc_finder_p
from .gameplay import play
from .welcome_spiel import welcome, welcome_1
from .custom_movement_1 import custom_game, custom_movement
from .custom_gameplay import custom_play
from copy import deepcopy
import os
import subprocess
import time
from pathlib import Path
import argparse





file_path = Path(__file__).parent.parent / "levels" / "level1.txt"
with open(file_path, "r") as file:
    data1 = file.read().splitlines()
    data1 = tuple(data1[i].split() for i in range(int(len(data1))))

from pathlib import Path

file_path = Path(__file__).parent.parent / "levels" / "level2.txt"
with open(file_path, "r") as file:
    data2 = file.read().splitlines()
    data2 = tuple(data2[i].split() for i in range(int(len(data2))))

from pathlib import Path

file_path = Path(__file__).parent.parent / "levels" / "level3.txt"
with open(file_path, "r") as file:
    data3 = file.read().splitlines()
    data3 = tuple(data3[i].split() for i in range(int(len(data3))))



parser = argparse.ArgumentParser()
parser.add_argument("-f", "--file")
parser.add_argument("-m", "--moves")
parser.add_argument("-o", "--output")
args = parser.parse_args()







x = 0
def main():                             #Main structure of the game. Divided into two parts. 1st part (if statement) is for the built in maps (required three levels).
    if args.file == None:               #2nd part (else statement) is for the custom maps                                        
        g = welcome()

        while True:
            command = input("Press ENTER to continue")
            try:
                print(next(g))
            except StopIteration:
                break
        clear_screen()

        file_1 = data1
        file_2 = data2
        file_3 = data3

        P = loc_finder_p(file_1)
        r = int(file_1[0][0])

        y = x
        laro(file_1, 0)
        if x>y:
            return "\033[31mExiting the game.\033[0m"



        print("\033[32mYou've completed level 1. You now move on to level 2\033[0m")
        input("Press ENTER to continue")
        clear_screen()

        y = x
        laro(file_2, 1)
        if x>y:
            return "\033[31mExiting the game.\033[0m"
        


        print("\033[32mYou've completed level 2. You now move on to level 3\033[0m")
        input("Press ENTER to continue")
        clear_screen()


        y = x
        laro(file_3, 2)
        if x>y:
            return "\033[31mExiting the game.\033[0m"
        

        return "\033[32mCongrats! You've reached all the goals and completed the game!\033[0m"
    else:
        if args.moves == None:
            args.file = Path("levels") / args.file
            with open(args.file, "r") as file:
                data4 = file.read().splitlines()
                data4 = tuple(data4[i].split() for i in range(int(len(data4))))

            g = welcome_1()

            while True:
                command = input("Press ENTER to continue")
                try:
                    print(next(g))
                except StopIteration:
                    break
            clear_screen()

            file_4 = data4

            

            P = loc_finder_p(file_4)
            r = int(file_4[0][0])

            y = x
            laro_1(file_4)
            if x>y:
                return "\033[31mExiting the game.\033[0m"
            return "\033[32mCongrats! You've reached the goal and completed the game!\033[0m"
        else:
            return newmap()

           
        

#############################################################################################################################################################################################
#############################################################################################################################################################################################

def laro(seq, n):                             #responsible for the flow of the whole game (whether to quit, restart, moving on to the next level, etc.)           
    a = ["1/3","2/3","3/3"]                     
    b = ["Luigi", "Jem", "Mario"]
    orig = deepcopy(seq)
    while True:
        print("\033[32mLevel \033[0m"+f"\033[32m{a[n]}\033[0m"+"\033[32m: \033[0m"+f"\033[32m{b[n]}\033[0m")
        print(gridmaker(deepcopy(orig)))
        result = sub_main(deepcopy(orig), n)
        if result == "finished":
            print("\033[32mNicely done!\033[0m")
            break
        elif result == "talo":
            print("\033[31mYOU LOSE!\033[0m")
            print("\033[31mOh? Wrong move. You have died. You should have been more careful with your surroundings.")
            print("\033[33mRestarting the current level.\033[0m")
            input("Press ENTER to continue")
            clear_screen()
        elif result == "restart":
            print("\033[33mRestarting the current level.\033[0m")

            input("Press ENTER to continue")
            clear_screen()

        else:
            global x
            x = x+1
            break




def laro_1(seq):                         #Same purpose as with the earlier laro function. The only difference is that its designated only for custom maps.
    orig = deepcopy(seq)
    V = loc_finder_v(deepcopy(orig))
    if V[1] == "M":
        k = "Mario"
    elif V[1] == "J":
        k = "Jem"
    else:
        k = "Luigi"
    while True:
        print("\033[32mLevel 1/1\033[0m"+"\033[32m: \033[0m"+f"\033[32m{k}\033[0m")
        print(gridmaker(deepcopy(orig)))
        result = sub_main_1(deepcopy(orig))
        if result == "finished":
            print("\033[32mNicely done!\033[0m")
            break
        elif result == "talo":
            print("\033[31mOh? Wrong move. You have died. You should have been more careful with your surroundings.")
            print("\033[33mRestarting the current level.\033[0m")
            input("Press ENTER to continue")
            clear_screen()
        elif result == "restart":
            print("\033[33mRestarting the current level.\033[0m")
            input("Press ENTER to continue")
            clear_screen()

        else:
            global x
            x = x+1
            break




#############################################################################################################################################################################################
#############################################################################################################################################################################################
 



def sub_main(seq, n):                         #Responsible for the recursion. Its also the one connecting main.py to other functions from other files.
    a = ["1/3","2/3","3/3"]
    b = ["Luigi", "Jem", "Mario"]
    hint = ("\033[33mMoving isn't always the best move. Sometimes, observing is.\033[0m", "\033[33mA man can't outrun a wild cat \u2014 good thing he has the most powerful weapon there is, his mind.\033[0m", "\033[33mEvery trial we face is a ghost from the past, returning in a different guise.\033[0m")
    ndata = list(seq)
    while True:
        move = input("\033[32mIt's your turn: \033[0m")
        result = game(move, ndata)
        if result == "finished":
            return "finished"
        elif result == "talo":
            return "talo"
        elif result == "restart":
            return "restart"
        elif result == "quit":
            return "quit"
        elif result == "ulit":
            continue
        else:
            if result == "again":
                input("Press ENTER to continue")
            elif result == "hint":
                print(hint[n])
                input("Press ENTER to continue")
            clear_screen()
            print("\033[32mLevel \033[0m"+f"\033[32m{a[n]}\033[0m"+"\033[32m: \033[0m"+f"\033[32m{b[n]}\033[0m")
            print(gridmaker(ndata))
            return sub_main(ndata, n)


def sub_main_1(seq):                     #Same like laro_1 function. Only differs slightly from the original sub_main.
    V = loc_finder_v(seq)
    if V[1] == "M":
        k = "Mario"
    elif V[1] == "J":
        k = "Jem"
    else:
        k = "Luigi"
    ndata = list(seq)
    while True:
        move = input("\033[32mIt's your turn: \033[0m")
        result = game(move, ndata)
        if result == "finished":
            return "finished"
        elif result == "talo":
            return "talo"
        elif result == "restart":
            return "restart"
        elif result == "quit":
            return "quit"
        elif result == "ulit":
            continue
        else:
            if result == "again":
                input("Press ENTER to continue")
            elif result == "hint":
                print(hint[n])
                input("Press ENTER to continue")
            clear_screen()
            print("\033[32mLevel 1/1\033[0m"+"\033[32m: \033[0m"+f"\033[32m{k}\033[0m")
            print(gridmaker(ndata))
            return sub_main_1(ndata)


#############################################################################################################################################################################################
#############################################################################################################################################################################################




def newmap():
    args.file = Path("levels") / args.file
    with open(args.file, "r") as file:
        data4 = file.read().splitlines()
        data4 = tuple(data4[i].split() for i in range(int(len(data4))))
    moves = args.moves
    V = loc_finder_v(data4)
    data4 = [data4, "state"]
    result = custom_game(moves, data4)
    if result[1] == "finished":
        data4 = "\n".join(" ".join(row) for row in result[0])
        args.output = Path("levels") / args.output
        with open(args.output, "w") as output:
            output.write("CLEAR\n"+data4)

    else:
        data4 = "\n".join(" ".join(row) for row in result[0])
        args.output = Path("levels") / args.output
        with open(args.output, "w") as output:
            output.write("NO CLEAR\n"+data4)
















def clear_screen():                     #Got it from the projectcore. Purpose is to clean the UI every recursion
    subprocess.run(["cmd", "/c", "cls"] if os.name == "nt" else ["clear"], check=False)
