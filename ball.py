from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        Turtle.__init__(self)
        self.color("white")
        self.penup()
        self.shape("square")
        self.x = 10
        self.y = 10


    def move(self):
        self.goto(self.xcor() + self.x, self.ycor() + self.y)

    def bounce_y(self):
        self.y *= -1

    def bounce_x(self):
        self.x *= -1

    def reset_ball(self):
        self.goto(0,0)
        self.bounce_x()

