import turtle as t
import random
import time
from try_try_paddle import Paddle
from try_try_ball import Ball
from try_try_scoreboard import Scoreboard
screen = t.Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.tracer(0)


#seperation

tut= t.Turtle()
tut.color("white")
tut.hideturtle()
tut.penup()
tut.goto(0, 300)
tut.setheading(270)
for i in range(30):
    tut.pensize(4)
    tut.forward(10)
    tut.penup()
    tut.forward(10)
    tut.pendown()
tut.hideturtle()

#PADDLE
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

screen.listen()
screen.onkeypress(l_paddle.go_up, "W")
screen.onkeypress(l_paddle.go_down, "S")
screen.onkeypress(r_paddle.go_up, "Up")
screen.onkeypress(r_paddle.go_down, "Down")

ball = Ball()
scoreboard = Scoreboard()



game = True
while game:
    screen.update()
    time.sleep(0.05)
    ball.move()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(r_paddle) < 50 and ball.xcor() > 320:
        ball.bounce_x()
    if ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    if ball.xcor() > 450:
        ball.reset_ball()
        scoreboard.l_point()

        # left paddle miss
    if ball.xcor() < -450:
        ball.reset_ball()
        scoreboard.r_point()







screen.exitonclick()