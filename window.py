from tkinter import Tk, BOTH, Canvas
from line import *

class Window():

    def __init__(self, width: int, height: int) -> None:
        self.root = Tk()
        self.root.title("Maze Solver")
        self.canvas = Canvas(self.root, bg="white", height=height, width=width)
        self.canvas.pack(fill=BOTH, expand=1)
        self.win_running = False
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self) -> None:
        self.root.update_idletasks()
        self.root.update()

    def wait_for_close(self) -> None:
        self.win_running = True
        
        while self.win_running == True:
            self.redraw()

    def close(self) -> None:
        self.win_running = False

    def draw_line(self, line: Line, fill_colour: str) -> None:
        line.draw(self.canvas, fill_colour)