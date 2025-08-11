import sys
# import os

# parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
# sys.path.append(parent_dir)

import MainWindow
import cell as cell
from time import sleep




class board:
    """A class representing the Game of Life board."""
    
    def __init__(self, width, height):
        # super().__init__()
        self.width = width
        self.height = height
        self.cells = [[cell.cell(x, y) for y in range(height)] for x in range(width)]
        self.init_cell_neighbors()




    def open_window(self):
        app = MainWindow.QApplication(sys.argv)
        window = MainWindow.MainWindow()
        window.setup_grid(self.cells)
        window.set_board(self)  # Pass the board instance to MainWindow
        window.show()

        def update():
            self.set_next_state()
            window.update_grid(self.cells)

        timer = MainWindow.QTimer()
        timer.timeout.connect(update)
        timer.start(100)  # Update every 100 ms

        window.set_timer(timer)  # Pass timer to MainWindow for play/pause

        sys.exit(app.exec())
        # app.exec()




    def init_cell_neighbors(self):
        """Initialize neighbors for each cell."""
        for x in range(self.width):
            for y in range(self.height):
                current_cell = self.cells[x][y]
                current_cell.neighbors = [
                    self.cells[(x - 1) % self.width][(y - 1) % self.height],
                    self.cells[x % self.width][(y - 1) % self.height],
                    self.cells[(x + 1) % self.width][(y - 1) % self.height],
                    self.cells[(x - 1) % self.width][y % self.height],
                    self.cells[(x + 1) % self.width][y % self.height],
                    self.cells[(x - 1) % self.width][(y + 1) % self.height],
                    self.cells[x % self.width][(y + 1) % self.height],
                    self.cells[(x + 1) % self.width][(y + 1) % self.height]
                ]

    def set_next_state(self):
        """Set the next state for each cell based on the Game of Life rules."""
        for row in self.cells:
            for cell in row:
                alive_neighbors = sum(neighbor.alive for neighbor in cell.neighbors)
                if cell.alive:
                    cell.next_state = alive_neighbors in (2, 3)
                else:
                    cell.next_state = alive_neighbors == 3

        for row in self.cells:
            for cell in row:
                cell.alive = cell.next_state


    
    def print_board(self):
        """Print the board to the console."""
        for row in self.cells:
            print("".join(cell.toString() for cell in row))


    def main_window(self):
        """Main window for the Game of Life."""
        print("Game of Life Board:")
        self.print_board()
        print("Press Ctrl+C to exit.")
        try:
            while True:
                sleep(1)  # Update every second
                self.set_next_state()
                self.print_board()
        except KeyboardInterrupt:
            print("Exiting the Game of Life.")

    def add_alean_cells(self, num_cells):
        """Add a specified number of random alive cells to the board."""
        import random
        for _ in range(num_cells):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            self.cells[x][y].alive = True





board = board(50, 50)
board.cells[11][11].alive = True
board.cells[11][12].alive = True
board.cells[11][13].alive = True
board.cells[12][13].alive = True
board.cells[13][12].alive = True

board.cells[21][21].alive = True
board.cells[21][22].alive = True
board.cells[21][23].alive = True
board.cells[22][23].alive = True
board.cells[23][22].alive = True

board.cells[31][31].alive = True
board.cells[31][32].alive = True
board.cells[31][33].alive = True
board.cells[32][33].alive = True
board.cells[33][32].alive = True

board.cells[41][41].alive = True
board.cells[41][42].alive = True
board.cells[41][43].alive = True
board.cells[42][43].alive = True
board.cells[43][42].alive = True

board.add_alean_cells(220)

board.open_window()







# board.print_board()
# # board.set_next_state()
# # board.print_board()

# try:
#     while True:
#         sleep(0.1)
#         board.print_board()
#         # print("="*(3*5))
#         board.set_next_state()
# except KeyboardInterrupt:
#     print("Exiting the Game of Life.")




