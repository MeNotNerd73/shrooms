from .test import NoValidMove
from .validity import validity

"""Calculates the nearest path that the enemy could take to the player."""
# enemy movement calculator (nearest path to player)

# note that ALL coordinate tuples are formatted in (y, x), not (x, y)

def horizontal_calculator(enemy_coord, player, new_grid, obstacles):
    
    newc_enemy = ()
    
    try:
        if player[1] < enemy_coord[1]: # player on west
            newc_enemy = (enemy_coord[0], enemy_coord[1] - 1)
        elif player[1] > enemy_coord[1]: # player on east
            newc_enemy = (enemy_coord[0], enemy_coord[1] + 1)
        elif player[1] == enemy_coord[1]: # same level, trigger vertical
            newc_enemy = vertical_calculator(enemy_coord, player, new_grid, obstacles)
    except RecursionError:
        return enemy_coord

    if newc_enemy not in obstacles and validity(enemy_coord, newc_enemy, new_grid):
        return newc_enemy
    else:
        raise NoValidMove

def vertical_calculator(enemy_coord, player, new_grid, obstacles):

    newc_enemy = ()

    try:
        if player[0] < enemy_coord[0]: # player on north
            newc_enemy = (enemy_coord[0] - 1, enemy_coord[1])
        elif player[0] > enemy_coord[0]: # player on south
            newc_enemy = (enemy_coord[0] + 1, enemy_coord[1])
        elif player[0] == enemy_coord[0]: # same level, trigger horizontal
            newc_enemy = horizontal_calculator(enemy_coord, player, new_grid, obstacles)
    except RecursionError:
        return enemy_coord

    if newc_enemy not in obstacles and validity(enemy_coord, newc_enemy, new_grid):
        return newc_enemy
    else:
        raise NoValidMove