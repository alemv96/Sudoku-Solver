# Sudoku Solver

A simple Sudoku solver and visualizer using Python and Pygame.

## Features

- Generates a random, solvable Sudoku puzzle
- Interactive grid for manual entry
- Step-by-step visual backtracking solver
- "Solve Sudoku" button to auto-solve
- "New Game" and "Exit" buttons appear after solving
- Clean separation of logic and graphics

## Requirements

- Python 3.7+
- Pygame

1. Install dependencies:
   ```sh
   pip install pygame
   ```

## Usage

Run the main file:

```POWERSHELL
python main.py
```

## File Structure

- `main.py` - Entry point, initializes and runs the game
- `logic.py` - Contains Sudoku logic and puzzle generation
- `graphic.py` - Handles all graphics and user interaction

## How to Play

- Click a cell and type a number (1-9) to fill it
- Press backspace to clear a cell
- Click "Solve Sudoku" to watch the solver
- When solved, click "New Game" for a new puzzle or "Exit" to quit

Created by Alejandro Veloz
