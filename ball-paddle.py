import turtle
import time
import randoms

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

bricks = []
def displaybricks():
    x = -300
    y = 300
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
        ball.setheading(random.randint(10,90))

#The ball changes direction when touching wall
def wallcheck(x,y):
    global xinc, yinc
    if x >= RIGHTWALL:
        xinc = -3
        ball.setheading(random.randint(10, 90))

    if x <= LEFTWALL:
        xinc = 3
        ball.setheading(random.randint(10, 90))

    if y >= TOPWALL:
        yinc = -3
        ball.setheading(random.randint(10, 90))

    if y <= BOTTOMWALL:
        turtle.color("orange")
        turtle.write("Game over")
        time.sleep(3)
        quit()

    if x >= RIGHTWALL and y >= TOPWALL:
        xinc = -3
        yinc = -3
        ball.setheading(random.randint(10, 90))

    if x >= RIGHTWALL and y <= BOTTOMWALL:
        turtle.color("orange")
        turtle.write("Game over")
        time.sleep(3)
        quit()

    if x <= LEFTWALL and y >= TOPWALL:
        xinc = 3
        yinc = -3
        ball.setheading(random.randint(10, 90))

    if x <= LEFTWALL and y <= BOTTOMWALL:
        turtle.color("orange")
        turtle.write("Game over")
        time.sleep(3)
        quit()

#The ball starts moving

def brick_check(xball,yball):
    global xinc, yinc
    global bricks
    for brick in bricks:
        (xbrick,ybrick) = brick.pos()
        # is the ball hitting the paddle.
        if (xbrick - 60 < xball < xbrick + 60 and ybrick - 10 < yball < ybrick + 10):
            brick.ht()
            bricks.remove(brick)
            # check the ball direction
            # going up, going right
            if xinc > 0 and yinc > 0:
                # where is it hitting the brick
                # hitting bottom of brick
                if (xbrick - 60 < xball < xbrick + 60):
                    yinc = -1 * yinc
                # hitting left of brick
                elif (ybrick - 10 < yball < ybrick + 10):
                    xinc = -1 * xinc
            # going up, going left
            elif xinc < 0 and yinc > 0:
                # where is it hitting the brick
                # hitting bottom of brick
                if (xbrick - 60 < xball < xbrick + 60):
                    yinc = -1 * yinc
                # hitting right of brick
                elif (ybrick - 10 < yball < ybrick + 10):
                    xinc = -1 * xinc
            # going down, going right
            elif xinc > 0 and yinc < 0:
                # where is it hitting the brick
                # hitting bottom of brick
                if (xbrick - 60 < xball < xbrick + 60):
                    yinc = -1 * yinc
                # hitting left of brick
                elif (ybrick - 10 < yball < ybrick + 10):
                    xinc = -1 * xinc
            # going down, going left
            elif xinc < 0 and yinc < 0:
                # where is it hitting the brick
                # hitting top of brick
                if (xbrick - 60 < xball < xbrick + 60):
                    yinc = -1 * yinc
                # hitting right of brick
                elif (ybrick - 10 < yball < ybrick + 10):
                    xinc = -1 * xinc

def ballstart():
    while True:
        (x,y) = ball.pos()
        (xpad,ypad) = paddle.pos()
        wallcheck(x,y)
        brick_check(x,y)
        paddlecheck(x,y,xpad,ypad)
        ball.goto(x+xinc,y+yinc)
        screen.update()

screen.onkeypress(right,"Right")
screen.onkeypress(left,"Left")
screen.onkeypress(ballstart,"space")
screen.listen()

turtle.done()