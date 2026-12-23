from .gridmaker import gridmaker

def gridterrain(game_data) -> list:
    """Tracks all immovable objects in the map using a scanner."""

    game_data = gridmaker(game_data)
    rows = int(game_data[0][0])

    traps = []
    obstacle = []
    goal = ()

    for (y, data_pack) in enumerate(game_data[(rows + 1):]):
        for (x, data) in enumerate(data_pack):
            if data == "^":
                traps.append((y, x)) # (x, y) written as (y, x) to correspond with how python reads grid coords (row first)
            elif data == "#":
                obstacle.append((y, x))
            elif data == "G":
                goal = (y, x)

    return [traps, obstacle, goal]

def villain_who(game_data):
    file = gridmaker(game_data)
    r = int(file[0][0]) #rows
    c = int(file[0][1]) #columns
    coord = (r+1,0)
    if any("M" in file[i] for i in range(r+1,2*r+1)) or any("^M" in file[i] for i in range(r+1,2*r+1)):
        return "M"
    elif any("J" in file[i] for i in range(r+1,2*r+1)) or any("^J" in file[i] for i in range(r+1,2*r+1)):
        return "J"
    elif any("L" in file[i] for i in range(r+1,2*r+1)) or any("^L" in file[i] for i in range(r+1,2*r+1)):
        return "L"
    else:
        return "None"