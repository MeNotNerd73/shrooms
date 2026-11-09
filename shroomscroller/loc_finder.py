#from .gridmaker_1 import gridmaker

#from pathlib import Path

#file_path = Path(__file__).parent.parent / "levels" / "test_map.txt"
#with open(file_path, "r") as file:
	#data = file.read().splitlines()
	#data = tuple(data[i].split() for i in range(int(len(data))))







#G location finder
def loc_finder_g(file):
	r = int(file[0][0]) #rows
	c = int(file[0][1]) #columns
	coord = (r+1,0)
	if any("G" in file[i] for i in range(r+1,2*r+1)):
		return loc_finder_g_1(file, coord)
	else: 
		return "There is no goal in this map."


def loc_finder_g_1(file, x): #defined another function since i need to have an accumulator while keeping the main function to nly one input
	if "G" in file[x[0]]:
		if "G" == file[x[0]][0+x[1]]:
			return x
		else:
	 		x = (x[0],x[1]+1)
	 		return loc_finder_g_1(file, x)
	else:
		x = (x[0]+1,x[1])
		return loc_finder_g_1(file,x)




#villain location finder
def loc_finder_v(file):
	r = int(file[0][0]) #rows
	c = int(file[0][1]) #columns
	coord = (r+1,0)
	if any("M" in file[i] for i in range(r+1,2*r+1)) or any("^M" in file[i] for i in range(r+1,2*r+1)):
		return loc_finder_v_M(file, coord)
	if any("J" in file[i] for i in range(r+1,2*r+1)) or any("^J" in file[i] for i in range(r+1,2*r+1)):
		return loc_finder_v_J(file, coord)
	if any("L" in file[i] for i in range(r+1,2*r+1)) or any("^L" in file[i] for i in range(r+1,2*r+1)):
		return loc_finder_v_L(file, coord)
	else:
		return "There is no villain in this map."

def loc_finder_v_M(file, x): #defined another function since i need to have an accumulator while keeping the main function to nly one input
	if "M" in file[x[0]] or "^M" in file[x[0]]:
		if "M" == file[x[0]][0+x[1]]:
			return x, "M"
		elif "^M" == file[x[0]][0+x[1]]:
			return x, "^M"
		else:
	 		x = (x[0],x[1]+1)
	 		return loc_finder_v_M(file, x)
	else:
		x = (x[0]+1,x[1])
		return loc_finder_v_M(file,x)

def loc_finder_v_J(file, x): #defined another function since i need to have an accumulator while keeping the main function to nly one input
	if "J" in file[x[0]] or "^J" in file[x[0]]:
		if "J" == file[x[0]][0+x[1]]:
			return x, "J"
		elif "^J" == file[x[0]][0+x[1]]:
			return x, "^J"
		else:
	 		x = (x[0],x[1]+1)
	 		return loc_finder_v_J(file, x)
	else:
		x = (x[0]+1,x[1])
		return loc_finder_v_J(file,x)

def loc_finder_v_L(file, x): #defined another function since i need to have an accumulator while keeping the main function to nly one input
	if "L" in file[x[0]] or "^L" in file[x[0]]:
		if "L" == file[x[0]][0+x[1]]:
			return x, "L"
		elif "^L" == file[x[0]][0+x[1]]:
			return x, "^L"
		else:
	 		x = (x[0],x[1]+1)
	 		return loc_finder_v_L(file, x)
	else:
		x = (x[0]+1,x[1])
		return loc_finder_v_L(file,x)



#player location finder
def loc_finder_p(file):
	r = int(file[0][0]) #rows
	c = int(file[0][1]) #columns
	coord = (r+1,0)
	if any("+" in file[i] for i in range(r+1,2*r+1)):
		return loc_finder_p_1(file, coord)
	else: 
		return "There is no player in this map."

def loc_finder_p_1(file, x): #defined another function since i need to have an accumulator while keeping the main function to nly one input
	if "+" in file[x[0]]:
		if "+" == file[x[0]][0+x[1]]:
			return x
		else:
	 		x = (x[0],x[1]+1)
	 		return loc_finder_p_1(file, x)
	else:
		x = (x[0]+1,x[1])
		return loc_finder_p_1(file,x)

#print(loc_finder_g(data))
#print(loc_finder_v(data))
#print(loc_finder_p(data))
