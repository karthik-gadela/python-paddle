import turtle
xinc = 3
yinc = 3
LEFTWALL = -300
RGHTWALL = 300

def ballstart():
    (x,y) = ball.pos()
    ball.goto(x+xinc,y+yinc)
    if ball.ycor() >=

ball = turtle.Turtle()
ball.shape("circle")
ball.color("white")
ball.penup()
ball.teleport(0,-245)


screen = turtle.Screen()
screen.bgcolor("black")
