# AI Disclosure Statement and Transcript

Course: CS 11: Computer Programming I

Student name(s): John Clarence M. Canja

Date: 07 November 2026

## Statement

I did use AI tools, specifically chatGPT to help me in debugging and giving me hints on how to proceed. ChatGPT was also used to generate maps as creating maps by hand is cumbersome.

Coding agents are prohibited by the project specifications. Do not use them,
even if you intend to include a transcript.

## Tools used

ChatGPT

## Complete interaction log
Date: 14 October 2026 1:22 PM
Prompt 1:
im supposed to make a python game, but i dont know where to start

Response 1:
Honestly, I think the best place to start is not by writing code yet, but by deciding what the game should do. Once you understand the rules, translating them into Python becomes much easier.

Since you're already practicing recursion, comprehensions, and nested data structures, we can choose a game that challenges you without making you learn everything at once.

We'll break the project into manageable pieces:
1. Define the rules — what the player can do and how to win or lose.
2. Identify the game state — what Python needs to keep track of, such as positions, scores, health, or available moves.
3. Build the core logic — implement one small feature at a time.
4. Make it playable — accept player input and display the results.
5. Test edge cases — check what happens when players make unexpected moves or enter invalid input.
My recommendation is to start with a small playable version, then add features gradually. You don't need to understand the entire game before writing your first function.

Prompt 2:
no i mean, how do i start coding

Response 2:
Ohhh, you mean you're staring at a blank Python file and don't know what code to write first. 😭

Here's what I'd do: start by making the game run, even if it doesn't have any actual gameplay yet.

Let's say you're making a simple game where the player has to guess a number.
1. Create your Python file
In PowerShell:
New-Item game.py -ItemType File


Open it in your code editor, then start with:
def main():    print("Welcome to my game!")if __name__ == "__main__":    main()



Run it with:
python game.py


You should see:
Welcome to my game!


Why start this way?
- main() gives your game a central starting point.
- print() lets you display information to the player.
- if __name__ == "__main__": makes main() run when you execute the file directly.
You don't have to use this structure for every tiny program, but it's a useful starting point for a game project.
2. Add one interaction
Next, let the player enter something:
def main():    print("Welcome to my game!")    name = input("What's your name? ")    print(f"Welcome, {name}!")if __name__ == "__main__":    main()



Now your program isn't just displaying text; it's responding to the player.
3. Build the actual game one mechanic at a time
For a number-guessing game, your next tasks might be:
1. Generate a secret number.
2. Ask the player to guess it.
3. Check whether the guess is correct.
4. Tell the player whether to guess higher or lower.
5. Repeat until the player wins.
Don't implement all five at once. Get one working, test it, and move on.

But here's the important part: if this is a school project, you should start with the simplest part of your actual game, not necessarily a number-guessing game.

What game are you supposed to make? Tell me the basic idea, even if you haven't figured out the rules yet, and I'll help you identify the first function you should write without doing the whole project for you.

Prompt 3: 
UTF-8 text file with exactly 2r + 1 meaning

Response 3: 
“UTF-8 text file with exactly \(2r+1\)” most likely means a plain-text file encoded using UTF-8 that contains exactly \(2r+1\) of something. The meaning depends on the full instruction.
- UTF-8: A character encoding that allows text to represent characters from many languages.
- Text file: A file containing text, commonly with an extension like .txt.
- Exactly \(2r+1\): An exact quantity, where \(r\) is some specified number. For example, if \(r=3\), then \(2r+1=7\).
If this is from your Python game assignment, could you paste the full sentence or instruction? In particular, I need to know what the \(2r+1\) is counting—characters, lines, symbols, or something else.

Prompt 4:
what is .gitkeep

Response 4:
.gitkeep is a convention used to make Git track an otherwise empty directory.

Normally, Git does not track empty directories—only files. So, if you want a folder to exist in your repository even when it has no other files, you can put a .gitkeep file inside it.

Prompt 5:
if i want to create a txt file inside that directory, should i always name it in .gitkeep?

Response:
No! You only use .gitkeep when you want to keep an otherwise empty directory in Git. If you're creating a regular text file, give it a meaningful name, such as notes.txt or data.txt.

Prompt 6:
what does encoded using utf 8 mean

Response 6:
“Encoded using UTF-8” means that the text in a file is stored as bytes according to a character-encoding standard called UTF-8.

Your computer stores files as bytes (numbers from 0 to 255). UTF-8 defines how those bytes represent characters such as letters, digits, punctuation, and symbols.

Prompt 7:
i just move a file to stage, if i shutdown my laptop, would it remain in stage

Response 7:
Yes! If you staged a file using git add, it will remain staged even after you shut down your laptop.

Git stores the staging information in your repository, so shutting down your laptop won't remove it.

Prompt 8:
whats the difference between adding and commiting?

Response 8:
The main difference is that git add prepares your changes, while git commit saves those prepared changes into your repository's history.

Prompt 9:
when commiting, should i be in the right directory or can i be in the main or different

Response 9:
You should be inside your Git repository, but you don't necessarily need to be in the directory containing the file you changed.

Prompt 10:
how can i incorporate a text code into my game, you know be used as map

Response 10:
ou can use your map.txt file as an external map that your Python game loads when it starts. That way, you can design or modify the map in Sublime Text without having to change your Python code every time.

The basic idea is:
1. Design the map in map.txt using symbols.
2. Read the file in Python.
3. Interpret each symbol according to your game's rules.
4. Use the map to determine where the player can move, where walls are, and where other objects are located.

Prompt 11:
then how can i display it in interactive?

Response 11:
You can make your text map interactive by displaying it in the terminal and letting the player move around using keyboard input.

Prompt 12:
whats the command solutions git(filename)

Response 12:
If you want to see the changes made to a specific file in Git, use:
git diff -- filename


Other useful commands:
- Check the file's status:
  git status -- filename
- See the changes you've staged:
  git diff --cached -- filename
- See the file's commit history:
  git log --oneline -- filename
- See the latest committed version of the file:
  git show HEAD:filename
Replace filename with the actual filename, such as map.txt

Prompt 13:
uv run -m filename

Response 13:
uv run -m filename
The command is:

uv run -m module_name

The -m flag tells Python to run a module by its import name, rather than by its file path.

For example, if your file is named main.py:

uv run -m main

Notice that you omit the .py extension.

If your file is inside a package, such as game/main.py, you might run:

uv run -m game.main

Prompt 14:
whats uv

Response 14:
uv is a Python project and package manager. Think of it as a tool that helps you run Python programs and manage the packages your project needs.

Prompt 15:
whats a module

Response 15:
A module in Python is basically a file containing Python code that you can use or run as a unit.

Prompt 16:
how to know if i already have uv

Response 16:
Since you're using WSL (Ubuntu), you can check whether uv is installed directly in your terminal.

#########################################################################################################################################################################
Notes to profs: 

Good day, Sir/Ma'am!

Due to the lack of time po, from this point forward po, we'll only include the prompts that we deem important to our game development. We can just email the rest of our AI interactions if needed.

Thank you po for your understanding!
#########################################################################################################################################################################

Prompt 17:
i saw a file in our homework with written notes that say starter package for the game, is it the file we should edit and put our game codes in?

Response 17:
Most likely, yes—but don't assume that every file in the starter package is meant to be edited.

A starter package usually contains files and code provided by your instructor to help you begin developing your game. Depending on the assignment, it might include:
- Python files (.py) — existing code you may need to complete or modify.
- Text files (.txt) — possibly your game's map or other data.
- Configuration files — settings or project information that you generally shouldn't change without a reason.
- Instructions or notes — explanations of how to use the starter package.

Prompt 18:
from map.txt how to access each elements in that text

Response 18:
You can use Python's open() function to access the contents of map.txt. The best approach depends on how you want to access its elements.
1. Read the entire file as a string
with open("map.txt", "r") as file:    data = file.read()



Now, data contains the entire text as a single string.
2. Read each line separately
with open("map.txt", "r") as file:    data = file.readlines()



This stores the lines in a list, with each line usually ending in \n.

For example, if map.txt contains:
abc
def
ghi


Then data will be approximately:
["abc\n", "def\n", "ghi\n"]



You can access individual lines using indexing, such as data[0] for the first line.
3. Access individual characters
If your file represents a grid or map, you can read it into a list of strings:
with open("map.txt", "r") as file:    data = file.read().splitlines()



For the same example, data becomes:
["abc", "def", "ghi"]



You can then access individual characters using two indices:
data[0][1]  # 'b'data[2][0]  # 'g'



The first index selects the row, and the second selects the column.


P19:
using import

R19:
If you want to access map.txt using import, Python has a module called map only if you create a Python file named map.py. You cannot directly import a .txt file as a Python module.

If your goal is to access the elements of map.txt, one simple approach is to create a Python file that reads it.

P20:
what is .read()

R20:
In Python, .read() is a method that reads the contents of a file and returns them as a single string.

P21:
.splitlines()

R20:
In Python, .splitlines() is a string method that splits a string at each line break and returns a list of strings, with the line-break characters removed.

P21:
with open("level1_forest.txt", "r") as file:
    data = file.read().splitlines()

R21:
If it doesn't work, the problem is likely related to the file's location or how you're running the code.
- FileNotFoundError: Python can't find level1_forest.txt in the current working directory.
- IndentationError: Make sure data = ... is indented under with.
- No output: That's normal! Your code stores the contents in data but doesn't display anything.

P22:
but my the file im currently working on is in the same directory as that map

R22:
map
If your Python file and level1_forest.txt are in the same directory, your code should work provided that Python's current working directory is also that directory.

These are two different things:

File directory: Where your .py file is saved.

Current working directory: Where Python looks for files when you use a relative path like "level1_forest.txt".

P23:
my bad, they are both inside the same directory but have different sub directory/folders

R23:
Ahh, that explains it! You need to include the subdirectory in the file path.

P24:
~/cs11261projectcore-masciya_mahusci/shroomscroller$ python3 laman_ng_grid.py
  File "/home/wanti/cs11261projectcore-masciya_mahusci/shroomscroller/laman_ng_grid.py", line 1
    from 1_gridmaker import gridmaker
          ^
SyntaxError: invalid decimal literal

R24:
The error occurs because Python module names cannot start with a number when used in an import statement.

Your line:
from 1_gridmaker import gridmaker



causes the error because Python interprets 1_gridmaker as something beginning with a number, which is invalid syntax.
How to fix it
Option 1: Rename the file (recommended)

Rename 1_gridmaker.py to gridmaker_1.py, then change your import to:
from gridmaker_1 import gridmaker



Option 2: Keep the filename

If you cannot rename 1_gridmaker.py, you can load it dynamically using importlib, but that's more complicated and usually unnecessary for a project like this.

I'd recommend Option 1. Python module names should generally start with a letter or underscore, not a number.

P25:
what if na data is a b c\na b c, i also want to remove the spaces in between elements in the same row

If your string is "a b c\na b c" and you want to remove the spaces between elements in each row, you can use .replace():
data = "a b c\na b c"grid = data.replace(" ", "").splitlines()



The result is:
['abc', 'abc']

P26:
what happened to .read

R26:
We removed .read() from the example because I assumed data was already a string. If you're reading from map.txt, you still need .read()!

P27:
other commands than replace?

R27:
Yes! There are several alternatives to .replace() in Python, depending on what you want to do.

Suppose your file contains:
a b c
a b c


And you want to get ['abc', 'abc'].
1. Using .split() and .join()
with open("map.txt", "r") as file:    grid = ["".join(row.split()) for row in file.read().splitlines()]



- .split() separates the row into elements using whitespace.
- "".join(...) joins those elements together without adding anything between them.
2. Using a loop
with open("map.txt", "r") as file:    grid = []    for row in file.read().splitlines():        grid.append("".join(row.split()))



This does the same thing, but explicitly shows each step.
3. Using filter()
with open("map.txt", "r") as file:    grid = ["".join(filter(str.isspace, row)) for row in file.read().splitlines()]



Actually, filter(str.isspace, row) keeps the whitespace characters, so this isn't the right approach for removing them. You could instead use:
grid = ["".join(filter(lambda c: not c.isspace(), row)) for row in data]



This keeps only non-whitespace characters.

###################################################################################################################################################################
LINKS of AI CONVERSATIONS

1st part:
https://chatgpt.com/share/6af33237-049c-83ec-8d22-a07baae8886d

2nd part:
https://chatgpt.com/share/6af331fb-c518-83ec-adf6-500c3b805ca5

3rd part:
https://chatgpt.com/share/6af33273-599c-83ec-8eae-fb4722a0db83

4th part:
https://chatgpt.com/share/6af33286-114c-83ec-8bb1-8917800b9802

5th part:
https://chatgpt.com/share/6af33299-2ad0-83ec-babf-c9db53f2fce9

6th part:
https://chatgpt.com/share/6af33303-4cb0-83ec-8bfc-7b16324773b4

7th part:
https://chatgpt.com/share/6af3333c-0148-83ec-8b3c-39521bcd56f9

8th part:
https://chatgpt.com/share/6af33320-01b4-83ec-9566-2c5fe88ced6f

9th part:
https://chatgpt.com/share/6af33369-59fc-83ec-91af-53a7bf123bcb

####################################################################################################################################################################

Sorry po ulit. Thank you po!
(pasensya na po if may ibang conversation dyan na iba yung topic.)


######################################################################################################
Additional AI conversations (Project Encore)
Prompt: 
  x = max((len(k) for k in leaderboard.keys()))
    x = max(17, x+8)
    y = (x-17)//2
    if y*2 != x-17:
        second_row = " "*(1+y)+"Player"+" "*(3+y)+"Moves"+" "
        entries = tuple(" "*(1+y-int(len(k))//2)+k+" "*(3+y-int(len(k))//2)+"  "+leaderboard[k]+"   " for k in leaderboard.keys())
    else:
        second_row = " "*(1+y)+"Player"+" "*(2+y)+" "+"Moves"+" "
        entries = tuple(" "*(1+y-int(len(k))//2)+k+" "*(2+y-int(len(k))//2)+"  "+str(leaderboard[k])+"   " for k in leaderboard.keys())
    first_row = "="*(x)

    return first_row+'\n'+second_row+'\n'+first_row+'\n'+f"{''.join(entry + '\n' for entry in entries)}" + first_row

I want to center-align this table I'm making, but I can't seem to figure out where I'm going wrong.

Response:
You're dividing the name's length by 2, but because of integer division, you're not accounting properly for names with odd and even lengths. More importantly, you're using the same padding formula on both sides, which doesn't always produce equal spacing.

Prompt:
but isnt it already accounted in my if else?

Response:
Yes, you're right. Your if-else already accounts for the parity issue.
- If x - 17 is odd, you use the first arrangement.
- If x - 17 is even, you use the second arrangement.
So my earlier criticism about not accounting for odd and even lengths was misplaced.

Can you show me an example of the output you're getting and what you expect it to look like? That will let me pinpoint the alignment issue rather than unnecessarily changing working parts of your code.

Prompt:
===========================
      Player        Moves
===========================
  Anonymous     36
  clarence     5
    canja       4
John Clarence Canja  100
===========================

Response:
I see the problem! Your table width is 25 characters, but your longest name, John Clarence Canja, is 19 characters. Your current padding calculation doesn't account for the fact that you're centering names relative to a fixed column width.

Your left and right padding are based on half the name length, rather than the difference between the column width and the name length.

For a centered field of width \(w\), the padding should be:
\[
L=\left\lfloor\frac{w-|k|}{2}\right\rfloor,\qquad
R=w-|k|-L
\]

You can use Python's built-in centering:
f"{k:^{column_width}}"

Prompt:
so what should be the code?

Response:
x = max(17, max(len(k) for k in leaderboard) + 8)

second_row = f"{'Player':^{x-8}}{'Moves':^8}"

entries = tuple(
    f"{k:^{x-8}}{str(leaderboard[k]):^8}"
    for k in leaderboard
)

first_row = "=" * x

return (
    first_row + '\n' +
    second_row + '\n' +
    first_row + '\n' +
    '\n'.join(entries) + '\n' +
    first_row
)
================================================================================================================
Note to Professor:

Notice, sir, that I tried my best to center-align the leaderboard, but the method I came up with simply doesn't work. On my own, I was able to construct a table that was good enough and functional, but I couldn't make it aesthetically pleasing, at least not to my standards. With the deadline approaching, and only around eight hours left while I still had many things to code, including the uv run -m -f -o part, I decided to seek help entirely for this part since it isn't really part of the logic but is purely aesthetic.
================================================================================================================
###