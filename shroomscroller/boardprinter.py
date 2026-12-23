from pathlib import Path
import json



def boardprinter():
    main_path = Path(__file__).resolve().parent.parent
    file_path = main_path / "board.json"
    try:
        with open(file_path, "r") as file:
            leaderboard = json.load(file)
    except FileNotFoundError:
        leaderboard = {}
    # game_data = gridmaker(game_data) # processes game data in a var (of the same name) in a format that this function understands
    
    # base building blocks in table

    

    if leaderboard == {}:
        return None
    else:
        entries = [(str(k).strip(), str(v).strip()) for k, v in leaderboard.items()]
        name_w = max([len("Player")] + [len(k) for k, _ in entries])
        moves_w = max([len("Moves")] + [len(v) for _, v in entries])

        border = "=" * max(19, name_w + moves_w + 5)
        header = f" {'Player':<{name_w}}   {'Moves':>{moves_w}}"
        rows = [f" {k:<{name_w}}   {v:>{moves_w}}" for k, v in entries]

        return "\n".join([border, header, border, *rows, border])



#x = max(17, max(len(k) for k in leaderboard.keys()) + 8)
#y = (x - 17) // 2

#if y * 2 != x - 17:
#    second_row = " "*(1+y) + "Player" + " "*(3+y) + "Moves" + " "
#    entries = tuple(
#        " "*(1+y+(x-17)//2-len(k)//2) + k
#        + " "*(3+y-(x-17)//2+len(k)//2) + "  "
#        + str(leaderboard[k]) + "   "
#        for k in leaderboard
#    )
#else:
#    second_row = " "*(1+y) + "Player" + " "*(2+y) + " " + "Moves" + " "
#    entries = tuple(
#        " "*(1+y+(x-17)//2-len(k)//2) + k
#        + " "*(2+y-(x-17)//2+len(k)//2) + "  "
#        + str(leaderboard[k]) + "   "
#        for k in leaderboard
#    )

#first_row = "=" * x

#return (
#    first_row + '\n' +
#    second_row + '\n' +
#    first_row + '\n' +
#    '\n'.join(entries) + '\n' +
#    first_row
#)
