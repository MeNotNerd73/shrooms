from .gameplay import play
import time

def game(moves, file):		#responsible for handling the moves
	x = tuple(moves)
	if len(x) == 0:
		return "ulit"
	if len(x) == 1:
		return movement(x[0], file)
	else:
		folder = [movement(x[0],file)]
		if "finished" in folder:
			return "finished"
		elif "restart" in folder:
			return "restart"
		elif "talo" in folder:
			return "talo"
		elif "quit" in folder:
			return "quit"
		elif "again" in folder:
			return "again"
		elif "hint" in folder:
			return "hint"
		else:
			folder = folder + [*game(x[1:], file)] #only some letters are used to confirm/check whats the output, solution we found for the side effects of splat. 
			if "f" in folder:						#We needed to make sure that the letters used are exclusive to that output to avoid bugs (look at hint).
				return "finished"
			elif "r" in folder:
				return "restart"
			elif "q" in folder:
				return "quit"
			elif "o" in folder:
				return "talo"
			elif "g" in folder:
				return "again"
			elif "h" in folder and "t" in folder:
				return "hint"
			else:
				return folder[-1]
		
	

def movement(x, file):
	if x[0] == 'W' or x[0] == 'w':
		return play("W", file)
	elif x[0] == 'A' or x[0] == 'a':
		return play("A", file)
	elif x[0] == 'S' or x[0] == 's':
		return play("S", file)
	elif x[0] == 'D' or x[0] == 'd':
		return play("D", file)
	elif x[0] == '!':
		return play("!", file)
	elif x[0] == 'Q' or x[0] == 'q':
		return play("Q", file)
	elif x[0] == 'X' or x[0] == 'x':
		return play("X", file)	
	elif x[0] == 'H' or x[0] == 'h':
		return "hint"
	else:
		print("\033[33mOops! "+f"{x[0]}"+" isn't a valid move. Please check the controls and try again.\033[0m")
		return "again"







#move = input("It's your turn: ")
#print(game(move))
#"Player gave up.Restating the game."
#print("Player gave up.Restarting the game.")
#return game(input("It's your turn: "))
#elif movement(x[0]) == 1:
#print("You pressed "+f"{x[0]}"+" which is not legal.")
#return game(input("It's your turn: "))
#else:
#nfile = movement(x[0], file)
#if movement(x[0], file) == 0:
#print("Player gave up.Restarting the game.")
#return game(input("It's your turn: "))
#elif movement(x[0], file) == 1:
#print("You pressed "+f"{x[0]}"+" which is not legal.")
#return game(input("It's your turn: "))
#else:
#return movement(x[0], file)
#game(x[1:], nfile)