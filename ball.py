from turtle import Turtle
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color('white')
        self.goto(0, 0)
        self.shapesize(0.5,0.5)
        self.x_move = 1
        self.y_move = 1
        self.move_speed = 0.1
    def move(self):
        xcor = self.xcor() + self.x_move
        ycor = self.ycor() + self.y_move
        self.setposition(xcor,ycor)
    def bounce(self):
        self.y_move *= -1
    def paddle(self):
        self.x_move *= -1
        self.move_speed /= 0.1


