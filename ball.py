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

screen = turtle.Screen()
screen.bgcolor("black")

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
        print(xinc,yinc)
        print(x,y)


screen.listen()
screen.onkeypress("Space", ballstart())