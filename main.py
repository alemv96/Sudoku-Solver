
# main.py
# Entry point for Sudoku Solver
from logic import SudokuLogic
from graphic import SudokuGraphic

if __name__ == "__main__":
   matrix = SudokuLogic.create_matrix()
   subgrids = SudokuLogic.create_subgrids(matrix)
   # Uncomment to print matrix in console
   # SudokuLogic.print_matrix(matrix)
   game = SudokuGraphic(matrix)
   game.run()