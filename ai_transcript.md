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

Response 2:Ohhh, you mean you're staring at a blank Python file and don't know what code to write first. 😭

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

prompt

### Interaction 1

Prompt:

```text
[Paste the full prompt here.]
```

Response:

```text
[Paste the full response here.]
```
