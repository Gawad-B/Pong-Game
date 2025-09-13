from turtle import Screen
from ball import Ball
from paddle import Paddle
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor('black')
screen.title("Pong Game")
screen.tracer(0)
screen.listen()

first_paddle = Paddle((280, 0))
second_paddle = Paddle((-290, 0))
line = Paddle((0, 0))
line.shapesize(stretch_wid=40, stretch_len=1)
score = Scoreboard()
score2 = Scoreboard()
ball = Ball()
screen.onkey(first_paddle.up, "Up")
screen.onkey(second_paddle.up, "w")
screen.onkey(first_paddle.down, "Down")
screen.onkey(second_paddle.down, "s")


while True:
    screen.update()
    time.sleep(ball.move_speed)
    score.scoreboard((50, 230))
    score2.scoreboard((-60, 230))
    ball.move()
    if ball.ycor() >= 280 or ball.ycor() <= -280:
        ball.bounce_y()
    if ball.distance(first_paddle) < 40 and ball.xcor() > 260 or ball.distance(second_paddle) < 40 and ball.xcor() < -270:
        ball.bounce_x()
    if ball.xcor() > 290:
        score2.score_update()
        ball.reset_position()
    if ball.xcor() < -290:
        score.score_update()
        ball.reset_position()
    if score.score == 10 or score2.score == 10:
        score.game_over()
        break
screen.exitonclick()
