from pathlib import Path

def gridmaker(map_file):
    
    main_path = Path(__file__).resolve().parent.parent
    file_path = main_path / "levels" / str(map_file)

    with open(file_path, "r") as file:
        game_data = file.read().splitlines()
        game_data = tuple(game_data[i].split() for i in range(len(game_data)))

    return game_data

