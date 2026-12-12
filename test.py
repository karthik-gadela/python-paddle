import turtle
import time


xinc = 3
yinc = 3
LEFTWALL = -300
RIGHTWALL = 300
TOPWALL = 300
BOTTOMWALL = -300


ball = turtle.Turtle()
ball.shape("circle")
ball.color("white")
ball.penup()
ball.teleport(0,-245)

paddle = turtle.Turtle()
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_wid=1,stretch_len=6)
paddle.teleport(0,-250)

screen = turtle.Screen()
screen.bgcolor("black")


def left():
    x, y = paddle.pos()
    paddle.penup()
    if x < -280:
        return
    paddle.setx(x-20)

def right():
    x, y = paddle.pos()
    paddle.penup()
    if x > 270:
        return
    paddle.setx(x+20)

def paddlecheck():
    xball,yball = ball.pos
    xpad,ypad = paddle.pos


screen.listen()
screen.onkeypress("right", right())
screen.onkeypress("left", left())
