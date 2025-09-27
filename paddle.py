from turtle import Turtle
class Paddle(Turtle):
    def __init__(self,xcor,ycor):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(6,1)
        self.goto(xcor,ycor)

    def up(self):
        current_ycor = self.ycor()
        self.sety(current_ycor+20)

    def down(self):
        current_ycor = self.ycor()
        self.sety(current_ycor - 20)
