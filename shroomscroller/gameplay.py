from .gridmaker_1 import gridmaker
from .loc_finder import loc_finder_g #G location finder
from .loc_finder import loc_finder_v #villain location finder
from .loc_finder import loc_finder_p #player location finder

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
            return file
        elif "G" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            return "finished"
        else:
            return "retry"
    elif whatever == "A":
        if "." in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            file[P[0]][P[1]-1] = "+"
            file[P[0]][P[1]] = "."
            return file
        elif "G" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            return "finished"
        else:
            return "retry"
    elif whatever == "S":
        if "." in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            file[P[0]+1][P[1]] = "+"
            file[P[0]][P[1]] = "."
            return file
        elif "G" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            return "finished"
        else:
            return "retry"
    elif whatever == "D":
        if "." in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            file[P[0]][P[1]+1] = "+"
            file[P[0]][P[1]] = "."
            return file
        elif "G" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            return "finished"
        else:
            return "retry"
    elif whatever == "!":
        return "restart"
    else:
        return "maybe"




#move = input("It's your turn: ")
#print(game(move))
#"Player gave up.Restating the game."