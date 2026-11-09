#pretty straightforward


def welcome(): 
	x = ["\033[33mWelcome! This is shroomscroller by Masciya Mahusci. A simple game project for CS 11. \nBefore we start, here are the mechanics of the game.\033[0m", "\033[33mShroomscroller consists of three levels, each with a different villain and difficulty. \nFinish a level to move on to a more difficult one\033[0m", "\033[32mNow, for the controls:\033[0m. \033[32m\nControls: \n\nW - up \nA - left \nS - down \nD - right \n\033[0m\033[34mX - wait \n! - reset\nH - hint\n\033[0m\033[31mQ - quits\n\033[0m\033[32m\nYou may enter several moves in one line, such as WWDW.\033[0m","\033[33mEnjoy!!\033[0m"]
	y = iter(x)
	for ch in y:
		yield ch


def welcome_1():
	x = ["\033[33mWelcome! This is shroomscroller by Masciya Mahusci. A simple game project for CS 11.\033[0m", "\033[33mFor this custom map, there is only one level.\nReach the goal before the villain catches you and win the game.\033[0m", "\033[32mNow, for the controls:\033[0m. \033[32m\nControls: \n\nW - up \nA - left \nS - down \nD - right \n\033[0m\033[34mX - wait \n! - reset\n\033[0m\033[31mQ - quits\n\033[0m\033[32m\nYou may enter several moves in one line, such as WWDW.\033[0m","\033[33mEnjoy!!\033[0m"]
	y = iter(x)
	for ch in y:
		yield ch


    