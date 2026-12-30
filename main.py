from tkinter import Tk, BOTH, Canvas
from window import * 
from point import *
from line import *
from cell import *

def main():
    win = Window(800, 600)

    cell1 = Cell(win)
    cell1.draw(10,10,30,30)

    cell2 = Cell(win)
    cell2.draw(10, 30, 30, 50)

    cell1.draw_move(cell2)

    win.wait_for_close()
    

if __name__ == "__main__":
    main()
