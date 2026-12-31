from window import *
from line import *

class Cell():

    def __init__(self, win: Window | None = None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1.0
        self.__x2 = -1.0
        self.__y1 = -1.0
        self.__y2 = -1.0
        self.win = win
        self.visited = False
        

    def draw(self, x1: float, y1: float, x2: float, y2: float):
        self.__x1 = x1
        self.__x2 = x2
        self.__y1 = y1
        self.__y2 = y2

        if self.win is None:
              return
        
        if self.has_left_wall:
            p1 = Point(self.__x1, self.__y1)
            p2 = Point(self.__x1, self.__y2)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "black")
        else:
            p1 = Point(self.__x1, self.__y1)
            p2 = Point(self.__x1, self.__y2)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "white") 

        if self.has_right_wall:
            p1 = Point(self.__x2, self.__y1)
            p2 = Point(self.__x2, self.__y2)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "black")
        else:
            p1 = Point(self.__x2, self.__y1)
            p2 = Point(self.__x2, self.__y2)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "white")

        if self.has_top_wall:
            p1 = Point(self.__x1, self.__y1)
            p2 = Point(self.__x2, self.__y1)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "black")
        else:
            p1 = Point(self.__x1, self.__y1)
            p2 = Point(self.__x2, self.__y1)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "white")           

        if self.has_bottom_wall:
            p1 = Point(self.__x1, self.__y2)
            p2 = Point(self.__x2, self.__y2)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "black")
        else:
            p1 = Point(self.__x1, self.__y2)
            p2 = Point(self.__x2, self.__y2)
            left_wall = Line(p1, p2)
            left_wall.draw(self.win.canvas, "white")           

    def draw_move(self, to_cell: "Cell", undo: bool = False) -> None:
        
        if self.__win is None:
            return 

        curr_centre_x = self.__x1 + (self.__x2 - self.__x1) / 2
        curr_centre_y = self.__y1 +(self.__y2 - self.__y1) / 2

        print(f"{curr_centre_x} and {curr_centre_y}")

        next_centre_x = to_cell.__x1 + (to_cell.__x2 - to_cell.__x1) / 2
        next_centre_y = to_cell.__y1 + (to_cell.__y2 - to_cell.__y1) / 2

        print(f"{next_centre_x} and {next_centre_y}")

        p1 = Point(curr_centre_x, curr_centre_y)
        p2 = Point(next_centre_x, next_centre_y)
        line = Line(p1, p2)

        if self.win == None:
            return

        if undo == False:
            line.draw(self.win.canvas, "red")
        elif undo == True:
            line.draw(self.win.canvas, "gray")

           
        
