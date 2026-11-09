"""Replace this stub with the required game."""
from .gridmaker_1 import gridmaker
from .movement_1 import game
from .loc_finder import loc_finder_g, loc_finder_v, loc_finder_p
from .gameplay import play
from .welcome_spiel import welcome
from copy import deepcopy
import os
import subprocess
import time

#G location finder
#villain location finder
#player location finder

from pathlib import Path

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
#a = "1/3"
#b = "Mario"

#print("Level "+f"{a}"+": "+f"{b}")
#print("Controls: W up, A left, S down, D right, X wait. ! reset. Q wait.")
#print("You may enter several moves on one line, such as WWDW")
#print(gridmaker(data))
#move = input("It's your turn: ") 
x = 0
def main():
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

def laro(seq, n):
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
            print("\033[31mOh? Wrong move. You have died. You should have been more careful with your surroundings.\nHint: Try to analyze the opponent's movements.\033[0m")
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

def sub_main(seq, n):
    a = ["1/3","2/3","3/3"]
    b = ["Luigi", "Jem", "Mario"]
    hint = ("\033[33mMoving isn't always the best move. Sometimes, observing is.\033[0m", "\033[33mA man can't outrun a cheetah \u2014 good thing he has the most powerful weapon there is, his mind.\033[0m", "\033[33mEvery trial we face is a ghost from the past, returning in a different guise.\033[0m")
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
def clear_screen():
    subprocess.run(["cmd", "/c", "cls"] if os.name == "nt" else ["clear"], check=False)
#g1 = "not yet"
    #while g1 != "finished":
       # if g1 == "restart":
            #continue
        #elif g1 == "talo":
        #    print("\033[31mYOU LOSE!\033[0m")
         #   continue
       # else:
       #     g1 = sub_main(file_1)
#print(main(move))
#print(bool("." in file_1[P[0]-1][P[1]] and (file_1[P[0]-1-r][P[1]]==int(file_1[P[0]-r][P[1]])+1 or file_1[P[0]-1-r][P[1]]==int(file_1[P[0]-r][P[1]])-1)))
    #print(type(int(file_1[P[0]-1-r][P[1]])))
    #print(type(int(file_1[P[0]-r][P[1]])-1))
    #print(bool(file_1[P[0]-1-r][P[1]]==int(file_1[P[0]-r][P[1]])-1))
    #print(bool(0==0))
   # print(P)
    #print(r)
    # print(bool((int(file_1[P[0]-r][max(P[1]-1,0)-1])==int(file_1[P[0]-r][max(P[1]-1,0)])+1 or int(file_1[P[0]-r][max(P[1]-1,0)-1])==int(file_1[P[0]-r][max(P[1]-1,0)])-1)))
    #print((P[0]-r),max(P[1]-1,0)-1)
    #print((P[0]-r),max(P[1]-1,0))
    #print(P)
    #print(int(file_1[P[0]-r][max(P[1]-1,0)])+1)
    #print(int(file_1[P[0]-r][max(P[1]-1,0)-1]))
    #print(int(file_1[P[0]-r][max(P[1]-1,0)])-1)