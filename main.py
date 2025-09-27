from turtle import Screen
from ball import Ball
from paddle import Paddle
import time

from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=900, height=700)
screen.bgcolor("black")
screen.title('Pong Game')
screen.tracer(0)
#Defining the objects
paddle1 = Paddle(400,0)
paddle2 = Paddle(-400,0)
ball = Ball()
score1 = 0
score2 = 0
scoreboard1 = Scoreboard(score1,1)
scoreboard2 = Scoreboard(score2,2)


#Keys to move the paddles
screen.listen()
screen.onkey(paddle1.up, 'Up')
screen.onkey(paddle1.down, 'Down')
screen.onkey(paddle2.up, 'w')
screen.onkey(paddle2.down, 's')

game_on = True
while game_on:
    ball.setposition(0,0)
    ball.move()
    game_valid = True
    ball.move_speed = 0.1
    while game_valid:
        screen.update()
        time.sleep(ball.move_speed)
        ball.move()
            #Detecting collision with paddles
        if ball.distance(paddle1)<50 and ball.xcor() >=400  or ball.distance(paddle2)<50 and ball.xcor()<-400:
            ball.paddle()
            #Bounce if collision with up / down walls
        if ball.ycor()<-340 or ball.ycor()>340:
            ball.bounce()
         #Detect collision W right / left walls
        if ball.xcor()>440:
            score1 +=1
            scoreboard1.refresh(score1)
            game_valid = False
        elif ball.xcor()<-440:
            score2 +=1
            scoreboard2.refresh(score2)
            game_valid = False
    if score1 == 5 or score2 == 5:
        game_on = False


scoreboard1.game_over()
screen.exitonclick()

