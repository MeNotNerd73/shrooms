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
    output = []
    for key, value in board.items():
        output.append([key,value])
    output.sort(key = lambda x: (x[1],x[0]))

    new_board = {}
    for ch in output:
        new_board[ch[0]] = ch[1]

    with open("board.json", "w") as f:
        json.dump(new_board, f)
    return board

# not yet sorted ung dictionary, apply name based if tie