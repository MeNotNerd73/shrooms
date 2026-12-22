import json

def leaderboard(name, turns) -> dict:
    """Opens the leaderboard and updates the player's score.

    It would only update the player's score if it is lower than their 
    previous attempt or if the player has not attempted playing yet.
    """

    try:
        with open("board.json", "r") as f:
            board = json.load(f)
    except FileNotFoundError:
        board = {}

    if name not in board or board[name] > turns:
        board[name] = turns

    with open("board.json", "w") as f:
        json.dump(board, f)
    return board

# not yet sorted ung dictionary, apply name based if tie