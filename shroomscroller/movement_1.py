from .gameplay import play

def game(moves, file):
	x = tuple(moves)
	if len(x) == 1:
		return movement(x[0], file)
	else:
		folder = [movement(x[0],file)]
		if "finished" in folder:
			return "finished"
		elif "retry" in folder:
			return "retry"
		else:
			folder = folder + [*game(x[1:], file)]
			if "f" in folder:
				return "finished"
			elif "r" in folder:
				return "retry"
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
		print("Player gave up. Restarting the game")
		return play("!", file)
	else:
		print("\033[33mOops! "+f"{x[0]}"+" isn't a valid move. Please check the controls and try again.\033[0m")
		return play("O", file)



#move = input("It's your turn: ")
#print(game(move))
#"Player gave up.Restating the game."
#			print("Player gave up.Restarting the game.")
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