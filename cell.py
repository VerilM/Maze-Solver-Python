from window import *
from line import *

class Cell():

    def __init__(self, win: Window):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1.0
        self.__x2 = -1.0
        self.__y1 = -1.0
        self.__y2 = -1.0
        self.win = win

    def draw(self, x1: float, y1: float, x2: float, y2: float):
        self.__x1 = x1
        self.__x2 = x2
        self.__y1 = y1
        self.__y2 = y2

        if self.has_left_wall:
            p1 = Point(self.__x1, self.__y1)
            p2 = Point(self.__x1, self.__y2)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "black")

        if self.has_right_wall:
                    p1 = Point(self.__x2, self.__y1)
                    p2 = Point(self.__x2, self.__y2)
                    left_wall = Line(p1, p2)
                    left_wall.draw(self.win.canvas, "black")

        if self.has_top_wall:
                    p1 = Point(self.__x1, self.__y1)
                    p2 = Point(self.__x2, self.__y1)
                    left_wall = Line(p1, p2)
                    left_wall.draw(self.win.canvas, "black")

        if self.has_left_wall:
                    p1 = Point(self.__x1, self.__y2)
                    p2 = Point(self.__x2, self.__y2)
                    left_wall = Line(p1, p2)
                    left_wall.draw(self.win.canvas, "black")
        
