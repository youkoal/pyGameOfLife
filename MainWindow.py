import sys
from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Baymax's Game of Life with python and PyQT")
        self.setGeometry(100, 100, 800, 600)

        self.grid = QGridLayout()
        self.cell_labels = []

        # Play/Pause button
        self.playing = True
        self.play_pause_btn = QPushButton("Pause")
        self.play_pause_btn.clicked.connect(self.toggle_play_pause)

        # Next Step button
        self.next_step_btn = QPushButton("Next Step")
        self.next_step_btn.clicked.connect(self.next_step)

        # Speed slider
        self.speed_slider = QSlider(Qt.Horizontal)
        self.speed_slider.setMinimum(10)
        self.speed_slider.setMaximum(1000)
        self.speed_slider.setValue(100)  # Default speed (ms)
        self.speed_slider.setTickInterval(10)
        self.speed_slider.setTickPosition(QSlider.TicksBelow)
        self.speed_slider.setToolTip("Speed (ms per step)")
        self.speed_slider.valueChanged.connect(self.change_speed)
        self.speed_slider_label = QLabel("100 ms")

        # Clear button
        self.clear_btn = QPushButton("Clear")
        self.clear_btn.clicked.connect(self.clear_board)

        # Reset Alean button
        self.reset_alean_btn = QPushButton("add Alea")
        self.reset_alean_btn.clicked.connect(self.re_add_alean)

        # Buttons and slider side by side
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.play_pause_btn)
        button_layout.addWidget(self.next_step_btn)
        button_layout.addWidget(self.clear_btn)
        button_layout.addWidget(self.reset_alean_btn)
        button_layout.addWidget(QLabel("Speed:"))
        button_layout.addWidget(self.speed_slider)
        button_layout.addWidget(self.speed_slider_label)

        # Main layout: buttons on top, grid below
        central_layout = QVBoxLayout()
        central_layout.addLayout(button_layout)
        central_layout.addLayout(self.grid)

        

        # add a right panel for custom form on the fly
        self.right_panel = QFrame()
        self.right_panel.setFrameShape(QFrame.StyledPanel)
        right_layout = QVBoxLayout()
        right_layout.addWidget(QLabel("Right Panel (Custom Form)"))
        right_layout.addStretch()
        self.right_panel.setLayout(right_layout)
        

        main_layout = QHBoxLayout()
        main_layout.addLayout(central_layout)
        main_layout.addWidget(self.right_panel)






        main_widget = QWidget()
        main_widget.setStyleSheet("background-color: black; color: white;")
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

        self.timer = None
        self.board = None  # Will be set in setup_grid

    def setup_grid(self, cells):
        """Create the grid of cell labels."""
        self.cell_labels = []
        for x in range(len(cells)):
            row_labels = []
            for y in range(len(cells[x])):
                label = QLabel(cells[x][y].toString())
                self.grid.addWidget(label, x, y)
                row_labels.append(label)
            self.cell_labels.append(row_labels)


    def update_grid(self, cells):
        for x in range(len(cells)):
            for y in range(len(cells[x])):
                label = self.cell_labels[x][y]
                label.setText(cells[x][y].toString())
                label.setFixedSize(16, 16)  # Make cells square for visible radius
                if cells[x][y].alive:
                    label.setStyleSheet("background-color: white; color: white; border: 0; border-radius: 8px;")
                else:
                    label.setStyleSheet("background-color: black; color: white; border:0; border-radius: 8px;")

    def set_timer(self, timer):
        self.timer = timer
        self.change_speed()  # Set initial speed

    def set_board(self, board):
        self.board = board

    def toggle_play_pause(self):
        if self.timer is None:
            return
        if self.playing:
            self.timer.stop()
            self.play_pause_btn.setText("Play")
        else:
            self.timer.start()
            self.play_pause_btn.setText("Pause")
        self.playing = not self.playing

    def next_step(self):
        if self.board is not None:
            self.board.set_next_state()
            self.update_grid(self.board.cells)

    def change_speed(self):
        if self.timer is not None:
            self.timer.setInterval(self.speed_slider.value())
            self.speed_slider_label.setText(f"{self.speed_slider.value()} ms")

    def clear_board(self):
        if self.board is not None:
            for row in self.board.cells:
                for cell in row:
                    cell.alive = False
            self.update_grid(self.board.cells)

    def re_add_alean(self):
        if self.board is not None:
            #self.clear_board()
            self.board.add_alean_cells(120)  # Or your preferred number
            self.update_grid(self.board.cells)