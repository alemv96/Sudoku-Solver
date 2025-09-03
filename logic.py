
import random

class SudokuLogic:
    list_of_numbers = [1,2,3,4,5,6,7,8,9]

    @staticmethod
    def is_valid(matrix, num, row, col):
        if num in matrix[row]:
            return False
        if num in [matrix[r][col] for r in range(9)]:
            return False
        start_row = (row // 3) * 3
        start_col = (col // 3) * 3
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                if matrix[r][c] == num:
                    return False
        return True

    @classmethod
    def fill_board(cls, matrix):
        for row in range(9):
            for col in range(9):
                if matrix[row][col] == 0:
                    random.shuffle(cls.list_of_numbers)
                    for num in cls.list_of_numbers:
                        if cls.is_valid(matrix, num, row, col):
                            matrix[row][col] = num
                            if cls.fill_board(matrix):
                                return True
                            matrix[row][col] = 0
                    return False
        return True

    @classmethod
    def create_matrix(cls):
        matrix = [[0 for _ in range(9)] for _ in range(9)]
        cls.fill_board(matrix)
        attempts = 40
        while attempts > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if matrix[row][col] != 0:
                matrix[row][col] = 0
                attempts -= 1
        return matrix

    @staticmethod
    def create_subgrids(matrix):
        subgrids = []
        for column in range(0, 9, 3):
            for row in range(0, 9, 3):
                subgrid = [matrix[x][column:column+3] for x in range(row, row +3)]
                subgrids.append(subgrid)
        return subgrids

    @staticmethod
    def print_matrix(matrix):
        for row in matrix:
            print(" ".join(str(num) for num in row))

    @staticmethod
    def place_number(matrix, row, col, num):
        matrix[row][col] = num

    @staticmethod
    def check_entered_number(matrix, entered_number, row, column):
        for r in range(9):
            if matrix[r][column] == entered_number:
                return True
        for col in range(9):
            if matrix[row][col] == entered_number:
                return True
        start_row = (row // 3) * 3
        start_col = (column // 3) * 3
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                if matrix[r][c] == entered_number:
                    return True
        return False

    @staticmethod
    def find_empty_space(matrix):
        for r in range(9):
            for c in range(9):
                if matrix[r][c] == 0:
                    return (r, c)
        return None
