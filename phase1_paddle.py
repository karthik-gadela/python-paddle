# ============================================================
#  PADDLE BALL - PHASE 1: A paddle that moves
#  What you will learn:
#    - turtle library  : drawing shapes on a screen
#    - dictionary      : storing settings by name
#    - functions       : small reusable blocks of code
#    - for loop        : connecting keys to functions
#    - while loop      : the "game loop" that keeps the game running
#  Controls: Left / Right arrow = move paddle, Escape = quit
# ============================================================

import turtle
import time

# ---------- 1. Make the game window ----------
screen = turtle.Screen()
screen.title("Paddle Ball - Phase 1")
screen.bgcolor("black")
screen.setup(width=600, height=600)   # x goes from -300 to 300, y from -300 to 300
screen.tracer(0)                      # don't auto-draw; we call screen.update() ourselves

# ---------- 2. Settings stored in a DICTIONARY ----------
# A dictionary links a NAME (key) to a VALUE.
settings = {
    "left_wall": -290,
    "right_wall": 290,
    "paddle_y": -250,     # how high the paddle sits
    "paddle_half": 60,    # half the paddle's width (paddle is 120 px wide)
    "paddle_step": 30,    # how many pixels the paddle moves per key press
}

# Game state (is the game still running?)
game = {"running": True}

# ---------- 3. Make the paddle ----------
paddle = turtle.Turtle()
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_wid=1, stretch_len=6)   # 1 x 20 px tall, 6 x 20 px wide
paddle.penup()                                    # don't draw a line when moving
paddle.goto(0, settings["paddle_y"])


# ---------- 4. FUNCTIONS that move the paddle ----------
def move_left():
    new_x = paddle.xcor() - settings["paddle_step"]
    # Stop at the left wall
    if new_x - settings["paddle_half"] < settings["left_wall"]:
        new_x = settings["left_wall"] + settings["paddle_half"]
    paddle.setx(new_x)


def move_right():
    new_x = paddle.xcor() + settings["paddle_step"]
    # Stop at the right wall
    if new_x + settings["paddle_half"] > settings["right_wall"]:
        new_x = settings["right_wall"] - settings["paddle_half"]
    paddle.setx(new_x)


def quit_game():
    game["running"] = False


# ---------- 5. Connect keys to functions ----------
# Another dictionary: key name -> function to call
controls = {
    "Left": move_left,
    "Right": move_right,
    "Escape": quit_game,
}

screen.listen()                      # start listening to the keyboard
for key in controls:                 # FOR loop over every key in the dictionary
    screen.onkeypress(controls[key], key)

# ---------- 6. The GAME LOOP (a WHILE loop) ----------
while game["running"]:
    screen.update()      # redraw the screen
    time.sleep(0.01)     # tiny pause so the game runs at a steady speed

screen.bye()             # close the window when the loop ends
