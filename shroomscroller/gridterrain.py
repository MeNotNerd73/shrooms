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