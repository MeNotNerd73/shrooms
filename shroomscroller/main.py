"""Replace this stub with the required game."""
from .gridmaker_1 import gridmaker
from .movement_1 import game
from .loc_finder import loc_finder_g, loc_finder_v, loc_finder_p
from .gameplay import play
from .welcome_spiel import welcome
from copy import deepcopy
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
def main():
    g = welcome()

    while True:
        command = input("Press ENTER to continue")
        try:
            print(next(g))
        except StopIteration:
            break
    a = ["1/3","2/3","3/3"]
    b = ["Luigi", "Jem", "Mario"]
    file_1 = data1
    file_2 = data2
    file_3 = data3
    P = loc_finder_p(file_1)
    r = int(file_1[0][0])

    print("\033[32mLevel \033[0m"+f"\033[32m{a[0]}\033[0m"+"\033[32m: \033[0m"+f"\033[32m{b[0]}\033[0m")
    laro(file_1)
    print("\033[32mNicely done!\033[0m")

    print("\033[32mYou've completed level 1. You now move on to level 2.\033[0m")

    print("\033[32mLevel \033[0m"+f"\033[32m{a[1]}\033[0m"+"\033[32m: \033[0m"+f"\033[32m{b[1]}\033[0m")
    laro(file_2)
    print("\033[32mNicely done!\033[0m")

    print("\033[32mYou've completed level 2. You now move on to level 3.\033[0m")

    print("\033[32mLevel \033[0m"+f"\033[32m{a[2]}\033[0m"+"\033[32m: \033[0m"+f"\033[32m{b[2]}\033[0m")
    laro(file_3)
    print("\033[32mNicely done!\033[0m")

    return "\033[32mCongrats! You've reached all the goals and completed the game!\033[0m"

def laro(seq):
    orig = deepcopy(seq)
    while True:
        print(gridmaker(deepcopy(orig)))
        result = sub_main(deepcopy(orig))
        if result == "finished":
            print("\033[32mNicely done!\033[0m")
            break
        elif result == "talo":
            print("\033[31mYOU LOSE!\033[0m")
            print("\033[31mOh? Wrong move. You have died. You should have been more careful with your surroundings.\nHint: Try to analyze the opponent's movements.\033[0m")
            print("\033[33mRestarting the current level.\033[0m")
        elif result == "restart":
            print("\033[33mRestarting the current level.\033[0m")
        elif result == "quit":
            print("\033[33mFarewell, see you next time!\033[0m")
        else:
            print("\033[31mExiting the game.\033[0m")
            break

def sub_main(seq):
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
            elif result == "retry":
                continue
            else:
                print(gridmaker(ndata))
                return sub_main(ndata)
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