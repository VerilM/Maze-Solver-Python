from tkinter import Tk, BOTH, Canvas
from window import * 
from point import *
from line import *

def main():
    win = Window(800, 600)

    p1 = Point(10, 10)
    p2 = Point(200, 200)
    
    line = Line(p1, p2)

    win.draw_line(line, "black")
    win.wait_for_close()
    

if __name__ == "__main__":
    main()
