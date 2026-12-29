# Tic Tac Toe Multiplayer

A two-player console-based Tic Tac Toe game developed using
Python to practice logical thinking, matrix operations,
modular programming and file handling.

## Features

- Two-player local multiplayer
- Player registration and validation
- Interactive 3 x 3 game board
- Automatic player switching
- Invalid move prevention
- Winner and draw detection
- Multiple rounds and replay functionality
- Live scoreboard
- Alternating starting players
- Persistent match history using JSON
- Automated unit testing

## Technologies Used

- Python 3
- JSON
- Git and GitHub
- VS Code

## Python Concepts

- Functions and modular programming
- Lists and nested lists
- Dictionaries
- Conditional statements
- Loops
- Matrix indexing
- Exception handling
- File handling
- Unit testing

## Game Rules

1. Two players participate in the game.
2. Player 1 uses X and Player 2 uses O.
3. Players select positions between 1 and 9.
4. Occupied positions cannot be selected again.
5. Three matching symbols in a row, column or diagonal win.
6. A full board without a winner results in a draw.
7. Players alternate the starting turn between rounds.

## Project Structure

```text
02-Tic-Tac-Toe/
├── main.py
├── test_tic_tac_toe.py
├── history.json
└── README.md
```

The history.json file is generated locally when a match
is completed.

## How to Run

Open the project folder in a terminal and execute the command.

```bash
python main.py
```

## Running Tests

```bash
python -m unittest -v
```

## Testing

The application includes 10 automated unit tests covering
board creation, position conversion, player switching,
move validation, winning conditions and draw boards.

## Future Enhancements

- Graphical user interface using Tkinter
- Single-player mode against the computer
- Match history viewer
- Online multiplayer functionality
