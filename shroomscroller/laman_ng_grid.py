from gridmaker_1 import gridmaker

from pathlib import Path

file_path = Path(__file__).parent.parent / "levels" / "test_map.txt"
with open(file_path, "r") as file:
    data = file.read().splitlines()
    data = tuple(data[i].split() for i in range(int(len(data))))



print(gridmaker(data))
