from window import *
from cell import * 
import time

class Maze():
    def __init__(self, x1: int, y1: int, num_rows: int, num_cols: int,
                 cell_size_x: float, cell_size_y: float, win: Window | None = None):

        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.win = win
        self.__cells: list[list[Cell]] = []
        # NB 2D ARRAY!!!
        self.__create_cells()

    def __create_cells(self) -> None:

        for i in range(self.num_cols):
            col_cells = []
            for j in range(self.num_rows):
                cell = Cell(self.win)
                col_cells.append(cell)
            self.__cells.append(col_cells)

        for i in range(self.num_cols):
            for j in range(self.num_rows):        
                self.__draw_cell(i,j)

    def __draw_cell(self, i, j) -> None:
        # i = col
        # j = row
        if self.win is None:
            return
        
        x1 = self.x1 + i * self.cell_size_x
        y1 = self.y1 + j * self.cell_size_y
        x2 = x1 + self.cell_size_x
        y2 = y1 + self.cell_size_y
        
        self.__cells[i][j].draw(x1, y1, x2, y2)
        self.__animate()

    def __animate(self) -> None:

        if self.win is None:
            return

        self.win.redraw()
        time.sleep(0.05)

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False
        self.__draw_cell(0,0)
        self.__draw_cell(self.num_cols - 1, self.num_rows - 1)



        