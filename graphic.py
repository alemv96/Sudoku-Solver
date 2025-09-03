
import pygame
from logic import SudokuLogic

class SudokuGraphic:
    def __init__(self, matrix):
        self.matrix = matrix
        self.size = 540
        self.screen = None
        self.font = None
        self.msg_font = None
        self.selected = None
        self.message = ""
        self.solving = False
        self.solved = False
        self.failed = False
        self.button_rect = None
        self.solver_generator = None
        self.new_game_rect = None
        self.exit_rect = None

    def draw_grid(self):
        block_size = self.size // 9
        for i in range(10):
            thickness = 2 if i % 3 == 0 else 1
            pygame.draw.line(self.screen, (0, 0, 0), (i * block_size, 0), (i * block_size, self.size), thickness)
            pygame.draw.line(self.screen, (0, 0, 0), (0, i * block_size), (self.size, i * block_size), thickness)

    def draw_numbers(self):
        block_size = self.screen.get_width() // 9
        for r in range(9):
            for c in range(9):
                if self.matrix[r][c] != 0:
                    text = self.font.render(str(self.matrix[r][c]), True, (0, 0, 0))
                    self.screen.blit(text, (c * block_size + (block_size - text.get_width()) // 2,
                                           r * block_size + (block_size - text.get_height()) // 2))

    def draw_button(self):
        color = (100, 200, 100) if not self.solving else (180, 180, 180)
        pygame.draw.rect(self.screen, color, self.button_rect)
        text = self.msg_font.render("Solve Sudoku", True, (0,0,0))
        self.screen.blit(text, (self.button_rect.x + (self.button_rect.width - text.get_width()) // 2,
                               self.button_rect.y + (self.button_rect.height - text.get_height()) // 2))

    def draw_new_game_and_exit(self):
        # Only show when solved
        if self.solved:
            # New Game button (blue)
            pygame.draw.rect(self.screen, (0, 120, 255), self.new_game_rect)
            new_game_text = self.msg_font.render("New Game", True, (255,255,255))
            self.screen.blit(new_game_text, (self.new_game_rect.x + (self.new_game_rect.width - new_game_text.get_width()) // 2,
                                            self.new_game_rect.y + (self.new_game_rect.height - new_game_text.get_height()) // 2))
            # Exit button (red)
            pygame.draw.rect(self.screen, (220, 0, 0), self.exit_rect)
            exit_text = self.msg_font.render("Exit", True, (255,255,255))
            self.screen.blit(exit_text, (self.exit_rect.x + (self.exit_rect.width - exit_text.get_width()) // 2,
                                        self.exit_rect.y + (self.exit_rect.height - exit_text.get_height()) // 2))

    def solve_sudoku_step_by_step(self):
        empty = SudokuLogic.find_empty_space(self.matrix)
        if not empty:
            yield
            return
        row, col = empty
        for num in range(1, 10):
            if not SudokuLogic.check_entered_number(self.matrix, num, row, col):
                self.matrix[row][col] = num
                self.screen.fill((255, 255, 255))
                self.draw_grid()
                self.draw_numbers()
                pygame.display.flip()
                pygame.time.wait(30)
                yield
                for _ in self.solve_sudoku_step_by_step():
                    yield
                if SudokuLogic.find_empty_space(self.matrix) is None:
                    return
                self.matrix[row][col] = 0
                self.screen.fill((255, 255, 255))
                self.draw_grid()
                self.draw_numbers()
                pygame.display.flip()
                pygame.time.wait(30)
                yield
        return

    def run(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.size, self.size + 100))
        pygame.display.set_caption("Sudoku")
        self.font = pygame.font.Font(None, 40)
        self.msg_font = pygame.font.Font(None, 32)
        block_size = self.size // 9
        button_width, button_height = 180, 40
        button_x = (self.size - button_width) // 2
        button_y = self.size + 40
        self.button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
        self.new_game_rect = pygame.Rect(button_x - 200, button_y, 160, 40)
        self.exit_rect = pygame.Rect(button_x + button_width + 40, button_y, 100, 40)
        running = True
        self.solver_generator = None

        while running:
            self.screen.fill((255, 255, 255))
            self.draw_grid()
            self.draw_numbers()
            if self.selected:
                pygame.draw.rect(
                    self.screen,
                    (200, 200, 255),
                    (self.selected[1] * block_size, self.selected[0] * block_size, block_size, block_size),
                    0
                )
            if self.message:
                msg_surface = self.msg_font.render(self.message, True, (255, 0, 0))
                self.screen.blit(msg_surface, (10, self.size + 10))
            self.draw_button()
            self.draw_new_game_and_exit()
            if self.solving and self.solver_generator:
                try:
                    for _ in range(500):
                        next(self.solver_generator)
                except StopIteration:
                    self.solving = False
                    if SudokuLogic.find_empty_space(self.matrix) is None:
                        self.solved = True
                        self.message = "Sudoku solved!"
                    else:
                        self.failed = True
                        self.message = "No solution found!"
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if pos[1] < self.size:
                        col = pos[0] // block_size
                        row = pos[1] // block_size
                        self.selected = (row, col)
                        self.message = ""
                    elif self.button_rect.collidepoint(pos) and not self.solving and not self.solved and not self.failed:
                        self.solver_generator = self.solve_sudoku_step_by_step()
                        self.solving = True
                        self.message = "Solving..."
                    # Handle new game and exit buttons when solved
                    elif self.solved:
                        if self.new_game_rect.collidepoint(pos):
                            # Reset board
                            self.matrix = SudokuLogic.create_matrix()
                            self.solved = False
                            self.failed = False
                            self.selected = None
                            self.message = ""
                        elif self.exit_rect.collidepoint(pos):
                            running = False
                elif event.type == pygame.KEYDOWN and self.selected and not self.solving:
                    if event.unicode in "123456789":
                        num = int(event.unicode)
                        row, col = self.selected
                        if self.matrix[row][col] == 0:
                            if not SudokuLogic.check_entered_number(self.matrix, num, row, col):
                                self.matrix[row][col] = num
                                self.message = ""
                            else:
                                self.message = "Wrong value, please enter a different number."
                        else:
                            self.message = "Cell already filled. Select another cell."
                    elif event.key == pygame.K_BACKSPACE:
                        row, col = self.selected
                        self.matrix[row][col] = 0
                        self.message = ""
            pygame.display.flip()
        pygame.quit()
