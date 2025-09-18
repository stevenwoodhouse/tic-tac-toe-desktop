# Tic Tac Toe Desktop Game

A simple desktop tic-tac-toe game where you play against the computer, built with Python and tkinter.

## Features

- **Player vs Computer**: You play as X, computer plays as O
- **Smart AI**: The computer tries to win and block your winning moves
- **Clean UI**: Simple and intuitive interface
- **Game Status**: Shows current player and game results
- **Reset Function**: Start a new game anytime

## How to Play

1. Run the game: `python3 tic_tac_toe.py`
2. Click on any empty square to make your move (X)
3. The computer will automatically make its move (O)
4. First to get 3 in a row wins!
5. Click "New Game" to start over

## Requirements

- Python 3.x
- tkinter (usually included with Python)

## Installation

No additional packages required! Just run:

```bash
python3 tic_tac_toe.py
```

## Game Strategy

The computer uses a simple but effective AI:
1. First, it tries to win
2. If it can't win, it blocks your winning moves
3. It prefers the center position
4. Then it takes corners
5. Finally, it takes any available spot

Enjoy playing! 🎮
