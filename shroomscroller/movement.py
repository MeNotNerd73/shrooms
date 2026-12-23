from .entitytracker import (player_tracker, enemy_tracker)
from .validity import validity
from .gridprinter import gridmover
from .calculator import (horizontal_calculator, vertical_calculator)
from .test import NoValidMove

# === BASE MOVEMENT FUNCTIONS ===

# ROWS
def vertical(move, entity): # (new move, previous coordinates) >> new coordinates for validation
    return (entity[0] + (move), entity[1])

# COLUMNS
def horizontal(move, entity):
    return (entity[0], entity[1] + (move))

# === PLAYER MOVEMENT ===

def player_movement(new_grid, move, enemy, traps, obstacles, goal):
    # takes in ONE player move >> checks game status >> process enemy movement >> checks game status (returns status, new_grid)
   
    player = player_tracker(new_grid)
    enemy_coord = enemy_tracker(new_grid, enemy)

    # 1. THE PLAYER MAKES A MOVE >> VALIDATE >> FINALIZE
    newc_player = move_made(move, player)

    if validity(player, newc_player, new_grid) == True: # checks height difference
        if newc_player in obstacles:
            return "mali", new_grid # no move
        elif newc_player in traps:
            return "lose", gridmover(new_grid, newc_player, player)
        elif newc_player == enemy_coord:
            return "lose", gridmover(new_grid, newc_player, player)
        elif newc_player == goal:
            return "win", new_grid
        else:
            return "ongoing", gridmover(new_grid, newc_player, player)
    else:
        return "mali", new_grid # no move
    
def move_made(move, player):
    if move.upper() == "A":
        return horizontal(-1, player)
    elif move.upper() == "D":
        return horizontal(1, player)
    elif move.upper() == "W":
        return vertical(-1, player) # up one row
    elif move.upper() == "S":
        return vertical(1, player) # down one row

# === ENEMY MOVEMENT ===

def enemy_movement(new_grid, enemy, traps, obstacles): # calculates new enemy position and returns if valid
    
    player = player_tracker(new_grid)
    enemy_coord = enemy_tracker(new_grid, enemy)

    movement_functions = {"L" : [horizontal_calculator, vertical_calculator],
                          "J" : [vertical_calculator, horizontal_calculator],
                          "M" : [horizontal_calculator, vertical_calculator]}

    if enemy_coord in traps:
        return "ongoing",new_grid # nothing happens
    else:
        if enemy == "J":
            newc_enemy = enemy_coord
            for m in movement_functions[enemy]:
                try:
                    newc_enemy = m(enemy_coord, player, new_grid, obstacles)
                    break
                except NoValidMove:
                    continue
            if newc_enemy == player:
                return "lose", new_grid
            for m in movement_functions[enemy]:
                try:
                    newc_enemy = m(newc_enemy, player, new_grid, obstacles)
                    break
                except NoValidMove:
                    continue
            if newc_enemy == player:
                return "lose", new_grid
            
            return "ongoing", gridmover(new_grid, enemy_coord, newc_enemy)
        else:
            newc_enemy = enemy_coord
            for m in movement_functions[enemy]:
                try:
                    newc_enemy = m(enemy_coord, player, new_grid, obstacles)
                    break
                except NoValidMove:
                    continue
            if newc_enemy == player:
                return "lose", new_grid
            else:
                return "ongoing", gridmover(new_grid, enemy_coord, newc_enemy)