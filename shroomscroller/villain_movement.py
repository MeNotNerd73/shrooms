from .loc_finder import loc_finder_g #G location finder
from .loc_finder import loc_finder_v #villain location finder
from .loc_finder import loc_finder_p #player location finder



def villain_moves(file, villain):
	if villain == "M":
		return mario_moves(file)
	elif villain == "J":
		return jem_moves(file)
	else:
		return luigi_moves(file)

def mario_moves(file):
	(x,y) = loc_finder_v(file)[0]
	[x1, y1] = loc_finder_v(file)[0]
	[x2, y2] = loc_finder_p(file)
	if y1 != y2:
		if y1 < y2:
			y1 = y1+1
			if file[x1][y1] == ".":
				file[x1][y1] = "M"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			elif x1 != x2:
				y1 = y1-1
				if x1 < x2:
					x1 = x1+1
					if file[x1][y1] == ".":
						file[x1][y1] = "M"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
				else:
					x1 = x1-1
					if file[x1][y1] == ".":
						file[x1][y1] = "M"
						file[x][y] = "."
						return file
					elif file[x1][y1]=="+":
						return "talo"
					else:
						return file 
			else:
				return file
		else:
			y1 = y1-1
			if file[x1][y1] == ".":
				file[x1][y1] = "M"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			elif x1 != x2:
				y1 = y1+1
				if x1 < x2:
					x1 = x1+1
					if file[x1][y1] == ".":
						file[x1][y1] = "M"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
				else:
					x1 = x1-1
					if file[x1][y1] == ".":
						file[x1][y1] = "M"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
			else:
				return file
	else:
		if x1<x2:
			x1 = x1+1
			if file[x1][y1] == ".":
				file[x1][y1] = "M"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			else:
				return file
		else:
			x1 = x1-1
			if file[x1][y1] == ".":
				file[x1][y1] = "M"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			else:
				return file
def jem_moves(file):
	(x,y) = loc_finder_v(file)[0]
	[x1, y1] = loc_finder_v(file)[0]
	[x2, y2] = loc_finder_p(file)
	if x1 != x2:
		if x1 < x2:
			x1 = x1+1
			if file[x1][y1] == ".":
				file[x1][y1] = "J"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			elif y1 != y2:
				x1 = x1-1
				if y1 < y2:
					y1 = y1+1
					if file[x1][y1] == ".":
						file[x1][y1] = "J"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
				else:
					y1 = y1-1
					if file[x1][y1] == ".":
						file[x1][y1] = "J"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file 
			else:
				return file
		else:
			x1 = x1-1
			if file[x1][y1] == ".":
				file[x1][y1] = "J"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
						return "talo"
			elif y1 != y2:
				x1 = x1+1
				if y1 < y2:
					y1 = y1+1
					if file[x1][y1] == ".":
						file[x1][y1] = "J"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
				else:
					y1 = y1-1
					if file[x1][y1] == ".":
						file[x1][y1] = "J"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
			else:
				return file
	else:
		if y1<y2:
			y1 = y1+1
			if file[x1][y1] == ".":
				file[x1][y1] = "J"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			else:
				return file
		else:
			y1 = y1-1
			if file[x1][y1] == ".":
				file[x1][y1] = "J"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			else:
				return file

def luigi_moves(file):
	(x,y) = loc_finder_v(file)[0]
	[x1, y1] = loc_finder_v(file)[0]
	[x2, y2] = loc_finder_p(file)
	if y1 != y2:
		if y1 < y2:
			y1 = y1+1
			if file[x1][y1] == ".":
				file[x1][y1] = "L"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			elif x1 != x2:
				y1 = y1-1
				if x1 < x2:
					x1 = x1+1
					if file[x1][y1] == ".":
						file[x1][y1] = "L"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
				else:
					x1 = x1-1
					if file[x1][y1] == ".":
						file[x1][y1] = "L"
						file[x][y] = "."
						return file
					elif file[x1][y1]=="+":
						return "talo"
					else:
						return file 
			else:
				return file
		else:
			y1 = y1-1
			if file[x1][y1] == ".":
				file[x1][y1] = "L"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			elif x1 != x2:
				y1 = y1+1
				if x1 < x2:
					x1 = x1+1
					if file[x1][y1] == ".":
						file[x1][y1] = "L"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
				else:
					x1 = x1-1
					if file[x1][y1] == ".":
						file[x1][y1] = "L"
						file[x][y] = "."
						return file
					elif file[x1][y1] == "+":
						return "talo"
					else:
						return file
			else:
				return file
	else:
		if x1<x2:
			x1 = x1+1
			if file[x1][y1] == ".":
				file[x1][y1] = "L"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			else:
				return file
		else:
			x1 = x1-1
			if file[x1][y1] == ".":
				file[x1][y1] = "L"
				file[x][y] = "."
				return file
			elif file[x1][y1] == "+":
				return "talo"
			else:
				return file