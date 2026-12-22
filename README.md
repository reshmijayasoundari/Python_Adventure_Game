# Python Adventure Game

A beginner-friendly, text-based adventure game that runs in the terminal. You explore a dark forest or a mysterious cave, and each choice decides whether you find the legendary treasure or lose your way.

It is a single Python file that uses no external libraries.

## About the project

This project was completed as part of the **Professional Certificate Program in Generative AI, Machine Learning, and Intelligent Automation** by Technology Innovation Hub of IIT Delhi, powered by Simplilearn.

## How to run it

You need Python 3.6 or later.

1. Download or clone this repository.
2. Open a terminal in the project folder and run:

   ```bash
   python adventure_game.py
   ```

   On macOS or Linux, you may need `python3` instead of `python`.

## How to play

1. Enter your name.
2. Type `1` or `2` at each prompt to make a choice.
3. When the round ends, type `Y` to play again or `N` to quit.

If you type anything else, the game tells you the input is invalid and asks again.

## Example

The start of a round:

```text
Welcome to the Python Adventure Game!
Your quest is to find a legendary treasure hidden in an ancient land.
What is your name? Alex
Welcome, Alex!

Choose where you would like to go:
1. Explore the dark forest.
2. Enter the mysterious cave.
Enter 1 or 2: 1
Alex, you have chosen the dark forest.
```

## Story paths

**Spoiler warning:** this table shows every ending.

| First choice | Next choice | Result |
|---|---|---|
| Dark forest | Follow the river | You find the treasure and win |
| Dark forest | Climb a tree | You spot a route and continue to the cave |
| Mysterious cave | Light a torch | You find the treasure and win |
| Mysterious cave | Proceed in the dark | You lose your way and the game ends |

## How the code is organized

| Function | What it does |
|---|---|
| `play_game()` | Runs rounds and asks whether you want to play again |
| `start_game()` | Runs one round: asks your name, offers the first choice and shows the result |
| `forest_path()` | Handles the forest choices and returns `"win"` or `"cave"` |
| `cave_path()` | Handles the cave choices and returns `"win"` or `"lose"` |

## Python concepts used

- Functions and return values
- `while` loops with `break` and `return`
- `if`, `elif` and `else` conditions
- Input validation
- String methods: `strip()` and `lower()`
- f-strings
