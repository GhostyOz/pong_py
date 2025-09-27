from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self,score,which):
        super().__init__()
        self.hideturtle()
        self.color("white")
        self.score = score
        self.penup()
        if which == 1:
            self.goto(-40, 320)
        elif which == 2:
            self.goto(40, 320)
        else:
            self.goto(0, 0)
        self.write(self.score, False, 'center', ('Arial', 30, 'normal'))
        self.which = which

    def refresh(self,score):
        self.clear()
        self.write(score, False, 'center', ('Arial', 30, 'normal'))


    def game_over(self):
        self.clone()
        self.goto(0, 0)
        self.write("Game Over.", False, 'center', ('Arial', 30, 'normal'))