from .gridmaker_1 import gridmaker                                #this part of the game might seem convuluted but it really isnt. 
from .loc_finder import loc_finder_g #G location finder             We just didnt at first that we can write a<=b<=c, so we wrote each condition that needs to be satisfied
from .loc_finder import loc_finder_v #villain location finder       the main gist of this funct is that it checkes whether a given move is possible and what would be its output
from .loc_finder import loc_finder_p #player location finder
from .villain_movement import villain_moves
def play(whatever, file):
    P = loc_finder_p(file)
    G = loc_finder_g(file)
    V = loc_finder_v(file)
    r = int(file[0][0]) #rows
    c = int(file[0][1]) #columns
    if whatever == "W":
        #print(P,V,G) used for some verification
        if "." in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            file[P[0]-1][P[1]] = "+"
            file[P[0]][P[1]] = "."
            if V[1] == "M":
                file = villain_moves(file, "M")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^M":
                    return file
                else:
                    file = villain_moves(file, "M")
                    return file
            elif V[1] == "^M":
                return file
            elif V[1] == "J":
                file = villain_moves(file, "J")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^J":
                    return file
                else:
                    file = villain_moves(file, "J")
                    return file
            elif V[1] == "^J":
                return file
            elif V[1] == "L":
                file = villain_moves(file, "L")
                return file
            elif V[1] == "^L":
                return file
            else:
                return file
        elif "G" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            return "finished"
        elif "M" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            if "^" not in file[P[0]-1][P[1]]: 
                return "talo"
            else:
                return "ulit"
        elif "J" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            if "^" not in file[P[0]-1][P[1]]: 
                return "talo"
            else:
                return "ulit"
        elif "L" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            if "^" not in file[P[0]-1][P[1]]: 
                return "talo"
            else:
                return "ulit"
        elif "^" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            return "talo"
        else:
            return "ulit"



    elif whatever == "A":
        if "." in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            file[P[0]][P[1]-1] = "+"
            file[P[0]][P[1]] = "."
            if V[1] == "M":
                file = villain_moves(file, "M")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^M":
                    return file
                else:
                    file = villain_moves(file, "M")
                    return file
            elif V[1] == "J":
                file = villain_moves(file, "J")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^J":
                    return file
                else:
                    file = villain_moves(file, "J")
                    return file
            elif V[1] == "L":
                file = villain_moves(file, "L")
                return file
            else:
                return file
        elif "G" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            return "finished"
        elif "M" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            if "^" not in file[P[0]][max(P[1]-1,0)]:
                return "talo"
            else:
                return "ulit"
        elif "J" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            if "^" not in file[P[0]][max(P[1]-1,0)]:
                return "talo"
            else:
                return "ulit"
        elif "L" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            if "^" not in file[P[0]][max(P[1]-1,0)]:
                return "talo"
            else:
                return "ulit"
        elif "^" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            return "talo"
        else:
            return "ulit"



    elif whatever == "S":
        if "." in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            file[P[0]+1][P[1]] = "+"
            file[P[0]][P[1]] = "."
            if V[1] == "M":
                file = villain_moves(file, "M")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^M":
                    return file
                else:
                    file = villain_moves(file, "M")
                    return file
            elif V[1] == "J":
                file = villain_moves(file, "J")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^J":
                    return file
                else:
                    file = villain_moves(file, "J")
                    return file
            elif V[1] == "L":
                file = villain_moves(file, "L")
                return file
            else:
                return file
        elif "G" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            return "finished"
        elif "M" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            if "^" not in file[min(P[0]+1,2*r)][P[1]]:
                return "talo"
            else:
                "ulit"
        elif "J" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            if "^" not in file[min(P[0]+1,2*r)][P[1]]:
                return "talo"
            else:
                "ulit"
        elif "L" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            if "^" not in file[min(P[0]+1,2*r)][P[1]]:
                return "talo"
            else:
                "ulit"
        elif "^" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            return "talo"
        else:
            return "ulit"



    elif whatever == "D":
        if "." in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            file[P[0]][P[1]+1] = "+"
            file[P[0]][P[1]] = "."
            if V[1] == "M":
                file = villain_moves(file, "M")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^M":
                    return file
                else:
                    file = villain_moves(file, "M")
                    return file
            elif V[1] == "J":
                file = villain_moves(file, "J")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^J":
                    return file
                else:
                    file = villain_moves(file, "J")
                    return file
            elif V[1] == "L":
                file = villain_moves(file, "L")
                return file
            else:
                return file
        elif "G" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            return "finished"
        elif "M" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            if "^" not in file[P[0]][min(P[1]+1,c-1)]:
                return "talo"
            else:
                return "ulit"
        elif "J" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            if "^" not in file[P[0]][min(P[1]+1,c-1)]:
                return "talo"
            else:
                return "ulit"
        elif "L" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            if "^" not in file[P[0]][min(P[1]+1,c-1)]:
                return "talo"
            else:
                return "ulit"
        elif "^" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            return "talo"
        else:
            return "ulit"



    elif whatever == "!":
        return "restart"
    elif whatever == "Q":
        return "quit"
    elif whatever == "X":
        if V[1] == "M":
            file = villain_moves(file, "M")
            if file == "talo":
                return file
            elif loc_finder_v(file)[1] == "^M":
                    return file
            else:
                file = villain_moves(file, "M")
                return file
        elif V[1] == "J":
            file = villain_moves(file, "J")
            if file == "talo":
                return file
            elif loc_finder_v(file)[1] == "^J":
                    return file
            else:
                file = villain_moves(file, "J")
                return file
        elif V[1] == "L":
            file = villain_moves(file, "L")
            return file
        else:
            return file
    else:
        return "maybe"  #we used wishful thinking on this part but wast able to use it. Didnt delete it, since it doesnt affect the code.




#move = input("It's your turn: ")
#print(game(move))
#"Player gave up.Restating the game."