from tkinter import Tk, BOTH, Canvas
from window import * 
from point import *
from line import *
from cell import *
from maze import *

def main():
    win = Window(800, 600)

    maze = Maze(40, 40, 20, 30, 20, 20, win)

    win.wait_for_close()
    

if __name__ == "__main__":
    main()
