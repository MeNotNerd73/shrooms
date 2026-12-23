from .movement import (player_movement, enemy_movement)

def gameplay(grid, terrain, enemy, moves=" "): # returns FINAL status after all moves (or until round ends) + final grid
    
    # unpack terrain coordinates

    traps, obstacles, goal = terrain[0], terrain[1], terrain[2]
    new_grid = grid
    status = "ongoing"
    
    if moves == " ": # for wait button, enemy lang!
        status, new_grid = enemy_movement(new_grid, enemy, traps, obstacles)
        return status, new_grid, 0
    else:
        x = 0
        for move in moves:
            status, new_grid = player_movement(new_grid, move, enemy, traps, obstacles, goal)
            if status == "ongoing":
                status, new_grid = enemy_movement(new_grid, enemy, traps, obstacles)
                x += 1
                if status == "lose":
                    return status, new_grid, x
                else: 
                    continue
                continue
            elif status == "lose":
                return status, new_grid, x
            elif status == "win":
                return status, new_grid, x
            else:
                print("\033[33mINVALID move\033[0m")
                input("Press ENTER to continue")

                return "ongoing", new_grid, x
        return status, new_grid, x