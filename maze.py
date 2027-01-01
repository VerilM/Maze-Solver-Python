from window import *
from cell import * 
import time
import random

class Maze():
    def __init__(self, x1: int, y1: int, num_rows: int, num_cols: int,
                 cell_size_x: float, cell_size_y: float, win: Window | None = None, 
                 seed: int | None=None):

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
        self.__break_entrance_and_exit()
        self.__break_wall_r(0,0)
        self.__reset_cells_visited()

        if seed is not None:
            random.seed(seed)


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

    def __break_wall_r(self, i: int ,j: int) -> None:
        
        self.__cells[i][j].visited = True

        while True:
            neighbours = []

            if i - 1 >= 0 and self.__cells[i-1][j].visited == False:
                pair = (i-1,j)
                neighbours.append(pair)
            if i + 1 <= self.num_cols - 1 and self.__cells[i+1][j].visited == False:
                pair = (i+1,j)
                neighbours.append(pair)
            if j - 1 >= 0 and self.__cells[i][j-1].visited == False:
                pair = (i,j-1)
                neighbours.append(pair)
            if j + 1 <= self.num_rows - 1 and self.__cells[i][j+1].visited == False:
                pair = (i,j+1)
                neighbours.append(pair)

            if len(neighbours) == 0:
                self.__draw_cell(i,j)
                return

            dirs = []
            for k in range(len(neighbours)):
                dirs.append(k)

            # Note: I was using i but that altered the value of parameter i, hence change to k

            rand_dir = random.choice(dirs)

            next_i, next_j = neighbours[rand_dir]

            if next_i == i - 1:
                self.__cells[next_i][next_j].has_right_wall = False
                self.__cells[i][j].has_left_wall = False

            if next_i == i + 1:
                self.__cells[next_i][next_j].has_left_wall = False
                self.__cells[i][j].has_right_wall = False

            if next_j == j - 1:
                self.__cells[next_i][next_j].has_bottom_wall = False
                self.__cells[i][j].has_top_wall = False

            if next_j == j + 1:
                self.__cells[next_i][next_j].has_top_wall = False
                self.__cells[i][j].has_bottom_wall = False

            self.__break_wall_r(next_i, next_j)

    def __reset_cells_visited(self) -> None:
        for i in range(self.num_cols):
            for j in range(self.num_rows):
                self.__cells[i][j].visited = False

    def solve(self) -> bool:
        return self.__solve_r(0,0)

    def __solve_r(self, i: int, j: int) -> bool:

        self.__animate()
        self.__cells[i][j].visited = True

        end_cell_i = self.num_cols - 1
        end_cell_j = self.num_rows - 1
        if self.__cells[i][j] == self.__cells[end_cell_i][end_cell_j]:
            return True

        if i - 1 >= 0 and self.__cells[i-1][j].visited == False and self.__cells[i-1][j].has_right_wall == False and self.__cells[i][j].has_left_wall == False:
            next_cell = self.__cells[i-1][j]
            self.__cells[i][j].draw_move(next_cell)
            solve = self.__solve_r(i-1, j)
            if solve == True:
                return True
            else:
                self.__cells[i][j].draw_move(next_cell, True)

        if i + 1 <= self.num_cols - 1 and self.__cells[i+1][j].visited == False and self.__cells[i+1][j].has_left_wall == False and self.__cells[i][j].has_right_wall == False:
            next_cell = self.__cells[i+1][j]
            self.__cells[i][j].draw_move(next_cell)
            solve = self.__solve_r(i+1, j)
            if solve == True:
                return True
            else:
                self.__cells[i][j].draw_move(next_cell, True)

        if j - 1 >= 0 and self.__cells[i][j-1].visited == False and self.__cells[i][j-1].has_bottom_wall == False and self.__cells[i][j].has_top_wall == False:
            next_cell = self.__cells[i][j-1]
            self.__cells[i][j].draw_move(next_cell)
            solve = self.__solve_r(i, j-1)
            if solve == True:
                return True
            else: 
                self.__cells[i][j].draw_move(next_cell, True)

        if j + 1 <= self.num_rows - 1 and self.__cells[i][j+1].visited == False and self.__cells[i][j+1].has_top_wall == False and self.__cells[i][j].has_bottom_wall == False:
            next_cell = self.__cells[i][j+1]
            self.__cells[i][j].draw_move(next_cell)
            solve = self.__solve_r(i, j+1)
            if solve == True:
                return True
            else:
                self.__cells[i][j].draw_move(next_cell, True)

        return False

        


        

    


        


        