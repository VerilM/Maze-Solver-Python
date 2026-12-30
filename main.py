from tkinter import Tk, BOTH, Canvas
from window import * 
from point import *
from line import *
from cell import *

def main():
    win = Window(800, 600)

    cell1 = Cell(win)
    cell1.draw(10,10,20,20)

    cell2 = Cell(win)
    cell2.draw(30, 30, 100, 100)

    win.wait_for_close()
    

if __name__ == "__main__":
    main()
