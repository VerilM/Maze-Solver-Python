from tkinter import Tk, BOTH, Canvas
from point import *

class Line():

    def __init__(self, p1: Point, p2: Point) -> None:
        self.point_1 = p1
        self.point_2 = p2

    def draw(self, canvas: Canvas, fill_colour: str) -> None:
        canvas.create_line(self.point_1.x, self.point_1.y, self.point_2.x, self.point_2.y, fill=fill_colour, width=2)
        
