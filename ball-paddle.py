import turtle
import time


xinc = 3
yinc = 3
LEFTWALL = -300
RIGHTWALL = 300
TOPWALL = 300
BOTTOMWALL = -300

brickright= -260
brickleft= -340
bricktop= 310
brickbottom= 290

def displaybricks():
    x = -300
    y = 300
    bricks = []
    for j in range (4):
        for i in range(7):
            brick = turtle.Turtle()
            brick.shape("square")
            brick.color("blue")
            brick.shapesize(stretch_wid=1, stretch_len=4)
            brick.teleport(x,y)
            x = x + 100
            bricks.append(brick)
        x=-300
        y=y-40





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
displaybricks()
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

def paddlecheck(xball,yball, xpad, ypad):
    global xinc, yinc
    if xpad - 60 < xball < xpad + 60 and ypad - 10 < yball < ypad + 10:
        yinc = 3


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
        turtle.color("orange")
        turtle.write("Game over")
        time.sleep(3)
        quit()

    if x >= RIGHTWALL and y >= TOPWALL:
        xinc = -3
        yinc = -3

    if x >= RIGHTWALL and y <= BOTTOMWALL:
        turtle.color("orange")
        turtle.write("Game over")
        time.sleep(3)
        quit()

    if x <= LEFTWALL and y >= TOPWALL:
        xinc = 3
        yinc = -3

    if x <= LEFTWALL and y <= BOTTOMWALL:
        turtle.color("orange")
        turtle.write("Game over")
        time.sleep(3)
        quit()

#The ball starts moving

def brick_check(xball,yball):
    for k in bricks:
        (xbrick,ybrick) = brick.pos()
        if (xpad - 60 < xball < xpad + 60 and
                ypad - 10 < yball < ypad + 10):  # is the ball hitting the paddle.
            # check the ball direction
            if xinc > 0 and yinc > 0:  # going up, going right
                # where is it hitting the brick
                if (xpad - 60 < xball < xpad + 60):  # hitting bottom of brick
                    yinc = -1 * yinc
                elif (ypad - 10 < yball < ypad + 10):  # hitting left of brick
                    xinc = -1 * xinc
            elif xinc < 0 and yinc > 0:  # going up, going left
                # where is it hitting the brick
                if (xpad - 60 < xball < xpad + 60):  # hitting bottom of brick
                    yinc = -1 * yinc
                elif (ypad - 10 < yball < ypad + 10):  # hitting left of brick
                    xinc = -1 * xinc
            elif xinc > 0 and yinc < 0:  # going down, going right
                # where is it hitting the brick
                if (xpad - 60 < xball < xpad + 60):  # hitting bottom of brick
                    yinc = -1 * yinc
                elif (ypad - 10 < yball < ypad + 10):  # hitting left of brick
                    xinc = -1 * xinc
            elif xinc < 0 and yinc < 0:  # going down, going left
                # where is it hitting the brick
                if (xpad - 60 < xball < xpad + 60):  # hitting bottom of brick
                    yinc = -1 * yinc
                elif (ypad - 10 < yball < ypad + 10):  # hitting left of brick
                    xinc = -1 * xinc



def ballstart():
    while True:
        (x,y) = ball.pos()
        (xpad,ypad) = paddle.pos()
        wallcheck(x,y)
        paddlecheck(x,y,xpad,ypad)
        ball.goto(x+xinc,y+yinc)
        screen.update()



screen.onkeypress(right,"Right")
screen.onkeypress(left,"Left")
screen.onkeypress(ballstart,"space")
screen.listen()

turtle.done()