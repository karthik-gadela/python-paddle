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
    print(x,y)

def right():
    x, y = paddle.pos()
    paddle.penup()
    if x > 270:
        return
    paddle.setx(x+20)
    print(x,y)

def paddlecheck():
    xball,yball = ball.pos
    xpad,ypad = paddle.pos



#The ball changes direction when touching wall
def wallcheck(x,y):
    global xinc, yinc
    if x >= RIGHTWALL:
        xinc = -3

    if x <= LEFTWALL:
        xinc = 3

    if y >= TOPWALL:
        yinc = -3

    if y <= BOTTOMWALL:
        yinc = 3

    if x >= RIGHTWALL and y >= TOPWALL:
        xinc = -3
        yinc = -3

    if x >= RIGHTWALL and y <= BOTTOMWALL:
        xinc = -3
        yinc = 3

    if x <= LEFTWALL and y >= TOPWALL:
        xinc = 3
        yinc = -3

    if x <= LEFTWALL and y <= BOTTOMWALL:
        xinc = 3
        yinc = 3


#The ball starts moving

def ballstart():
    while True:
        (x,y) = ball.pos()
        wallcheck(x,y)
        ball.goto(x+xinc,y+yinc)
        screen.update()


screen.listen()
screen.onkeypress(right(),"Right")
screen.onkeypress(left(),"Left")
screen.onkeypress(ballstart(),"Space")
